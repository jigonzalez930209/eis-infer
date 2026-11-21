//! The one-edit neighbourhood of a fitted circuit.

use eis_core::Circuit;
use eis_pipeline::candidates::neighbours::{neighbours as all_neighbours, MoveOptions, Neighbour};

/// The measured band of the tests: 10 mHz – 100 kHz, 8 points per decade.
fn band() -> Vec<f64> {
    (0..=56)
        .map(|i| 1e-2 * 10f64.powf(i as f64 / 8.0))
        .collect()
}

/// The reduction tolerance of the tests: twice a 1 % noise.
const TOLERANCE: f64 = 0.02;

fn neighbours(parent: &Circuit, values: &[f64], reductions_only: bool) -> Vec<Neighbour> {
    moves(parent, values, reductions_only, true)
}

fn moves(
    parent: &Circuit,
    values: &[f64],
    reductions_only: bool,
    extended: bool,
) -> Vec<Neighbour> {
    let options = MoveOptions {
        tolerance: TOLERANCE,
        reductions_only,
        extended,
        anomalous_inductor: true,
    };
    all_neighbours(parent, values, &band(), options)
}

fn parse(code: &str) -> Circuit {
    code.parse().expect("the circuit parses")
}

fn find<'a>(list: &'a [Neighbour], code: &str) -> &'a Neighbour {
    list.iter()
        .find(|neighbour| neighbour.code == code)
        .unwrap_or_else(|| {
            panic!(
                "{code} not among {:?}",
                list.iter().map(|n| &n.code).collect::<Vec<_>>()
            )
        })
}

fn values(neighbour: &Neighbour) -> Vec<f64> {
    neighbour
        .warm
        .iter()
        .map(|value| value.expect("the warm start is complete"))
        .collect()
}

#[test]
fn every_neighbour_parses_with_a_matching_warm_start() {
    for (code, params) in [
        ("R0-p(R1,CPE1)-Wo1", vec![5.0, 100.0, 1e-4, 0.9, 80.0, 0.1]),
        (
            "R0-p(R1,C1)-p(R2,CPE2)",
            vec![5.0, 10.0, 1e-6, 100.0, 1e-3, 0.8],
        ),
        (
            "L0-R0-p(R1,CPE1)-Gf1",
            // α = ½: the fractal Gerischer reduces to the classical one.
            vec![1e-6, 5.0, 100.0, 1e-4, 0.9, 50.0, 0.1, 0.5],
        ),
    ] {
        let parent = parse(code);
        let list = neighbours(&parent, &params, false);
        assert!(!list.is_empty(), "{code}");
        for neighbour in &list {
            let circuit = parse(&neighbour.code);
            assert_eq!(
                circuit.param_count(),
                neighbour.warm.len(),
                "{}",
                neighbour.code
            );
            assert_ne!(neighbour.code, code);
        }
        // Deterministic.
        assert_eq!(list, neighbours(&parent, &params, false));
    }
}

#[test]
fn a_half_order_cpe_becomes_an_identical_warburg() {
    let parent = parse("R0-p(R1,CPE1)");
    let params = [5.0, 100.0, 0.02, 0.5];
    let list = neighbours(&parent, &params, true);
    let warburg = find(&list, "R0-p(R1,W1)");
    assert!(warburg.reduction);
    let child = parse(&warburg.code);
    for frequency in [1e-2, 1.0, 1e3] {
        let a = parent.impedance(frequency, &params);
        let b = child.impedance(frequency, &values(warburg));
        assert!((a - b).norm() < 1e-9 * a.norm(), "{a} vs {b}");
    }
}

#[test]
fn a_finite_warburg_offers_the_limit_the_band_supports() {
    let parent = parse("R0-p(R1,CPE1)-Wo1");
    // Corner at 0.3 mHz, below the band: the semi-infinite Warburg with
    // σ = R/√(2τ) reproduces it; the capacitor limit does not.
    let params = [5.0, 100.0, 1e-4, 0.9, 80.0, 500.0];
    let list = neighbours(&parent, &params, true);
    let warburg = find(&list, "R0-p(R1,CPE1)-W1");
    // Fitted in the band, close to the closed form.
    let sigma = 80.0 / 1000f64.sqrt();
    assert!((values(warburg)[4] / sigma - 1.0).abs() < 0.1);
    assert!(list.iter().all(|n| n.code != "R0-p(R1,CPE1)-C1"));
    // Corner at 160 MHz, above the band: the capacitor τ/R (plus R/3 in
    // series, inside the tolerance against a 105 Ω total).
    let params = [5.0, 100.0, 1e-4, 0.9, 3.0, 1e-9];
    let list = neighbours(&parent, &params, true);
    let capacitor = find(&list, "R0-p(R1,CPE1)-C1");
    assert!((values(capacitor)[4] / (1e-9 / 3.0) - 1.0).abs() < 0.1);
    assert!(list.iter().all(|neighbour| neighbour.reduction));
}

#[test]
fn a_reduction_the_data_reject_is_not_proposed() {
    // A CPE of n = 0.8 is not a capacitor, and a visible tail is not
    // removable.
    let parent = parse("R0-p(R1,CPE1)-W1");
    let list = neighbours(&parent, &[5.0, 100.0, 1e-4, 0.8, 30.0], true);
    assert!(list.iter().all(|n| n.code != "R0-p(R1,C1)-W1"));
    assert!(list.iter().all(|n| n.code != "R0-p(R1,CPE1)"));
    // A negligible tail is.
    let list = neighbours(&parent, &[5.0, 100.0, 1e-4, 0.8, 1e-3], true);
    find(&list, "R0-p(R1,CPE1)");
}

#[test]
fn removing_a_parallel_branch_merges_the_series_resistors() {
    let parent = parse("R0-p(R1,C1)");
    // Corner at 16 MHz, above the band: the arc is a resistor in it.
    let list = neighbours(&parent, &[5.0, 100.0, 1e-10], true);
    let resistor = find(&list, "R0");
    assert_eq!(values(resistor), vec![105.0]);
    // Corner at 0.16 µHz, below the band: the blocking limit.
    let list = neighbours(&parent, &[5.0, 1e9, 1e-3], true);
    find(&list, "R0-C1");
}

#[test]
fn the_full_neighbourhood_adds_an_inductance_and_a_tail() {
    let parent = parse("R0-p(R1,CPE1)");
    let list = neighbours(&parent, &[5.0, 100.0, 1e-4, 0.9], false);
    find(&list, "L1-R0-p(R1,CPE1)");
    find(&list, "R0-p(R1,CPE1)-W1");
    // n = 0.9 is not a capacitor; n = 0.995 is, once the capacitance is
    // matched in the band (the closed form `C = Q` is exact only at
    // ω = 1 rad/s).
    assert!(list.iter().all(|n| n.code != "R0-p(R1,C1)"));
    let params = [5.0, 100.0, 1e-4, 0.995];
    let list = neighbours(&parent, &params, false);
    let capacitor = find(&list, "R0-p(R1,C1)");
    let child = parse(&capacitor.code);
    let worst = band()
        .iter()
        .map(|&f| {
            let z = parent.impedance(f, &params);
            (child.impedance(f, &values(capacitor)) - z).norm() / z.norm()
        })
        .fold(0.0, f64::max);
    assert!(worst <= TOLERANCE, "{worst}");
}

#[test]
fn a_diffusion_element_is_exchanged_across_the_family() {
    let parent = parse("R0-p(R1,CPE1)-W1");
    let list = neighbours(&parent, &[5.0, 100.0, 1e-4, 0.9, 30.0], false);
    for code in ["R0-p(R1,CPE1)-Wo1", "R0-p(R1,CPE1)-Ws1", "R0-p(R1,CPE1)-G1"] {
        find(&list, code);
    }
    // The generalised elements are kin of the finite ones.
    let parent = parse("R0-p(R1,CPE1)-Wo1");
    let list = neighbours(&parent, &[5.0, 100.0, 1e-4, 0.9, 30.0, 0.1], false);
    find(&list, "R0-p(R1,CPE1)-Wog1");
    find(&list, "R0-p(R1,CPE1)-Wsph1");
}

#[test]
fn a_negligible_arc_is_removed_in_one_move() {
    // The third arc carries 0.1 Ω against a 150 Ω spectrum.
    let parent = parse("R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)-Wo1");
    let params = [
        5.0, 100.0, 1e-4, 0.9, 50.0, 1e-2, 0.85, 0.1, 1e-3, 0.9, 30.0, 1.0,
    ];
    let list = neighbours(&parent, &params, true);
    let reduced = find(&list, "R0-p(R1,CPE1)-p(R2,CPE2)-Wo1");
    assert!(reduced.reduction);
    // A visible arc is not.
    let params = [
        5.0, 100.0, 1e-4, 0.9, 50.0, 1e-2, 0.85, 40.0, 1e-3, 0.9, 30.0, 1.0,
    ];
    let list = neighbours(&parent, &params, true);
    assert!(list
        .iter()
        .all(|n| n.code != "R0-p(R1,CPE1)-p(R2,CPE2)-Wo1"));
}

#[test]
fn the_extended_elements_are_opt_in() {
    let parent = parse("R0-p(R1,CPE1)-Wo1");
    let params = [5.0, 100.0, 1e-4, 0.9, 30.0, 0.1];
    let default = moves(&parent, &params, false, false);
    assert!(default
        .iter()
        .all(|n| !parse(&n.code).uses_extended_elements()));
    find(&default, "R0-p(R1,CPE1)-Ws1");
    let extended = moves(&parent, &params, false, true);
    find(&extended, "R0-p(R1,CPE1)-Wog1");
}

#[test]
fn the_constant_phase_inductance_is_proposed_only_when_enabled() {
    let parent = parse("L1-R0-p(R1,C1)");
    let values = [1e-6, 0.1, 1.0, 1e-3];
    let options = |anomalous_inductor| MoveOptions {
        tolerance: TOLERANCE,
        reductions_only: false,
        extended: false,
        anomalous_inductor,
    };
    let with = all_neighbours(&parent, &values, &band(), options(true));
    let without = all_neighbours(&parent, &values, &band(), options(false));
    assert!(with.iter().any(|n| n.code.contains("La")));
    assert!(!without.iter().any(|n| n.code.contains("La")));
}
