//! Nesting between candidates and the embedding of a submodel's fit.

use eis_core::Circuit;
use eis_pipeline::candidates::nesting::{contains, embeddings, extends};

fn parse(code: &str) -> Circuit {
    code.parse().expect("parses")
}

fn band() -> Vec<f64> {
    (0..=56)
        .map(|i| 1e-2 * 10f64.powf(i as f64 / 8.0))
        .collect()
}

/// The largest relative difference between two fitted responses.
fn mismatch(a: &Circuit, av: &[f64], b: &Circuit, bv: &[f64]) -> f64 {
    band()
        .iter()
        .map(|&f| {
            let za = a.impedance(f, av);
            (b.impedance(f, bv) - za).norm() / za.norm()
        })
        .fold(0.0, f64::max)
}

/// Wide boxes around every parameter, with CPE exponents in [0.4, 1].
fn boxes(circuit: &Circuit) -> Vec<(f64, f64)> {
    let mut ranges = Vec::new();
    for element in circuit.elements() {
        for suffix in element.kind.parameter_suffixes() {
            ranges.push(if *suffix == "n" {
                (0.4, 1.0)
            } else {
                (1e-12, 1e8)
            });
        }
    }
    ranges
}

#[test]
fn containment_is_one_edit_and_strict() {
    assert!(contains(
        &parse("L0-R0-p(R1,CPE1)"),
        &parse("R0-p(R1,CPE1)")
    ));
    assert!(contains(
        &parse("R0-p(R1,CPE1)-p(R2,CPE2)-W1"),
        &parse("R0-p(CPE1,R1)-p(R2,CPE2)")
    ));
    // Removing a whole arc.
    assert!(contains(
        &parse("L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)"),
        &parse("L0-R0-p(R1,CPE1)-p(R2,CPE2)")
    ));
    // Opening a branch leaves the resistor in series with R0 (merged).
    assert!(contains(&parse("R0-p(R1,C1)"), &parse("R0")));
    assert!(!contains(&parse("R0-p(R1,CPE1)"), &parse("R0-p(R1,CPE1)")));
    assert!(!contains(&parse("R0-p(R1,CPE1)"), &parse("R0-W1")));
}

#[test]
fn an_embedding_reproduces_the_submodel() {
    for (outer, inner, values) in [
        (
            "L0-R0-p(R1,CPE1)",
            "R0-p(R1,CPE1)",
            vec![5.0, 100.0, 1e-4, 0.9],
        ),
        (
            "R0-p(R1,CPE1)-p(R2,CPE2)-W1",
            "R0-p(R1,CPE1)-p(R2,CPE2)",
            vec![5.0, 100.0, 1e-4, 0.9, 50.0, 1e-2, 0.8],
        ),
        (
            "L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)",
            "L0-R0-p(R1,CPE1)-p(R2,CPE2)",
            vec![1e-7, 5.0, 100.0, 1e-4, 0.9, 50.0, 1e-2, 0.8],
        ),
        ("R0-p(R1,C1)", "R0", vec![12.0]),
    ] {
        let (outer, inner) = (parse(outer), parse(inner));
        let ranges = boxes(&outer);
        let starts = embeddings(&outer, &ranges, &inner, &values, &band());
        assert!(!starts.is_empty(), "{}", outer.code);
        let best = starts
            .iter()
            .map(|start| mismatch(&inner, &values, &outer, &start.values))
            .fold(f64::INFINITY, f64::min);
        assert!(best < 1e-3, "{}: {best}", outer.code);
        for start in &starts {
            assert_eq!(start.values.len(), outer.param_count());
            assert!(start
                .values
                .iter()
                .zip(&start.ranges)
                .all(|(v, (lo, hi))| v >= lo && v <= hi));
        }
    }
}

#[test]
fn no_embedding_without_containment() {
    let outer = parse("R0-p(R1,CPE1)-W1");
    let inner = parse("R0-Ws1");
    let starts = embeddings(&outer, &boxes(&outer), &inner, &[5.0, 10.0, 0.1], &band());
    assert!(starts.is_empty());
}

#[test]
fn the_boxes_widen_to_contain_the_submodel_optimum() {
    // The outer boxes exclude the inner R1 = 1760 and Q = 1.9e-10.
    let outer = parse("L0-R0-p(R1,CPE1)");
    let inner = parse("R0-p(R1,CPE1)");
    let values = [317.0, 1760.0, 1.89e-10, 0.728];
    let ranges = vec![
        (1e-16, 1e-6),
        (1.0, 1e4),
        (1e-3, 100.0),
        (1e-6, 1e2),
        (0.4, 1.0),
    ];
    let starts = embeddings(&outer, &ranges, &inner, &values, &band());
    let start = &starts[0];
    assert!(mismatch(&inner, &values, &outer, &start.values) < 1e-3);
    assert!(start.ranges[2].1 >= 1760.0 && start.ranges[3].0 <= 1.89e-10);
    // The widened box clears the value: it does not sit on the bound.
    assert!(start.ranges[2].1 > 1760.0 * 2.0);
}

#[test]
fn continuation_starts_branch_the_removed_element() {
    use eis_pipeline::candidates::nesting::continuation_starts;
    let outer = parse("R0-p(R1,CPE1)-W1");
    let inner = parse("R0-p(R1,CPE1)");
    let values = [5.0, 100.0, 1e-4, 0.9];
    let embedding = embeddings(&outer, &boxes(&outer), &inner, &values, &band())
        .pop()
        .expect("one embedding");
    assert_eq!(embedding.free, vec![4]);
    let starts = continuation_starts(&embedding);
    assert_eq!(starts.len(), 4);
    assert_eq!(starts[0], embedding.values);
    // The shared elements stay at the submodel's optimum; the Warburg
    // coefficient climbs through its box.
    for start in &starts {
        assert_eq!(&start[..4], &values[..]);
    }
    assert!(starts[1][4] < starts[2][4] && starts[2][4] < starts[3][4]);
}

#[test]
fn extends_follows_reductions_and_cpe_specialisation() {
    let primary = parse("R0-C1");
    for outer in [
        "R0-p(R1,C1)",
        "R0-CPE1",
        "R0-p(R1,CPE1)",
        "L0-R0-C1",
        "C1-R0-W1",
    ] {
        assert!(extends(&parse(outer), &primary), "{outer} extends R0-C1");
    }
    assert!(!extends(&primary, &primary));
    assert!(!extends(&parse("R0-p(R1,C1)"), &parse("R0-CPE1")));
    // A different arrangement of the same elements is another explanation.
    assert!(!extends(
        &parse("R0-p(R1,CPE1)-p(R2,CPE2)"),
        &parse("p(CPE1,CPE2-R0)-R1")
    ));
}

#[test]
fn submodels_are_every_reduction_and_capacitor_specialisation() {
    use eis_core::commutative_signature;
    use eis_pipeline::candidates::nesting::submodels;
    let outer: Circuit = "L0-R0-p(R1,CPE1)-p(R2,CPE2)".parse().unwrap();
    let found = submodels(&outer, usize::MAX);
    let signatures = found
        .iter()
        .map(|circuit| commutative_signature(&circuit.root))
        .collect::<Vec<_>>();
    for expected in [
        "L0-R0-p(R1,C1)-p(R2,C2)",
        "R0-p(R1,C1)",
        "R0-p(R1,CPE1)-p(R2,C2)",
        "L0-R0-p(R1,C1)",
    ] {
        let circuit: Circuit = expected.parse().unwrap();
        assert!(
            signatures.contains(&commutative_signature(&circuit.root)),
            "{expected} missing from the submodels"
        );
    }
    for circuit in &found {
        assert!(
            extends(&outer, circuit),
            "{} is not a submodel",
            circuit.code
        );
        assert!(circuit.param_count() < outer.param_count());
    }
    // Smallest first, no duplicates up to commutation.
    assert!(found
        .windows(2)
        .all(|pair| pair[0].param_count() <= pair[1].param_count()));
    let unique = signatures.iter().collect::<std::collections::HashSet<_>>();
    assert_eq!(unique.len(), signatures.len());
}
