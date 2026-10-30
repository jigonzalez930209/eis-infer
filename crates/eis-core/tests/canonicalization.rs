//! Property-style tests of circuit canonicalization.

use eis_core::{commutative_signature, equivalence_signature, Circuit};

fn commutative(code: &str) -> String {
    commutative_signature(&code.parse::<Circuit>().unwrap().root)
}

fn class(code: &str) -> String {
    equivalence_signature(&code.parse::<Circuit>().unwrap().root)
}

#[test]
fn series_permutations_share_one_signature() {
    let variants = [
        "R0-L0-p(R1,CPE1)-p(R2,CPE2)",
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)",
        "R0-p(R1,CPE1)-L0-p(R2,CPE2)",
        "p(R2,CPE2)-R0-L0-p(R1,CPE1)",
    ];
    let expected = commutative(variants[0]);
    for variant in &variants[1..] {
        assert_eq!(commutative(variant), expected, "{variant}");
    }
}

#[test]
fn parallel_permutations_share_one_signature() {
    assert_eq!(
        commutative("R0-p(R1,CPE1,C1)"),
        commutative("R0-p(C1,R1,CPE1)")
    );
    assert_eq!(
        commutative("p(R1,C1)-p(R2,CPE2)"),
        commutative("p(R2,CPE2)-p(R1,C1)")
    );
}

#[test]
fn physically_distinct_elements_do_not_collide() {
    assert_ne!(commutative("R0-p(R1,C1)"), commutative("R0-p(R1,CPE1)"));
    assert_ne!(commutative("R0-W1"), commutative("R0-Wo1"));
    assert_ne!(commutative("R0-C1"), commutative("R0-L1"));
}

#[test]
fn the_equivalence_signature_groups_capacitive_variants() {
    assert_eq!(class("R0-p(R1,C1)"), class("R0-p(R1,CPE1)"));
    assert_eq!(class("R0-W1"), class("R0-Wo1"));
    assert_eq!(class("R0-W1"), class("R0-Ws1"));
    assert_eq!(class("R0-W1"), class("R0-G1"));
    assert_ne!(class("R0-p(R1,C1)"), class("R0-p(R1,L1)"));
}

#[test]
fn the_signature_is_stable_across_repeated_calls() {
    let first = commutative("R0-p(R1,CPE1)-p(R2,C2)");
    for _ in 0..20 {
        assert_eq!(commutative("R0-p(R1,CPE1)-p(R2,C2)"), first);
    }
}
