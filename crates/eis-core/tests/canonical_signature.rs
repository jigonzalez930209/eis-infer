//! The commutative signature collapses circuits that differ only in the order
//! of their series/parallel elements.

use eis_core::{commutative_signature, Circuit};

fn signature(code: &str) -> String {
    let circuit: Circuit = code.parse().expect("valid circuit");
    commutative_signature(&circuit.root)
}

#[test]
fn series_order_does_not_change_the_signature() {
    assert_eq!(signature("R0-L0-p(R1,CPE1)"), signature("L0-R0-p(R1,CPE1)"));
    assert_eq!(
        signature("R0-L0-p(R1,CPE1)-p(R2,CPE2)"),
        signature("L0-R0-p(R2,CPE2)-p(R1,CPE1)")
    );
}

#[test]
fn parallel_branch_order_does_not_change_the_signature() {
    assert_eq!(signature("R0-p(R1,CPE1)"), signature("R0-p(CPE1,R1)"));
}

#[test]
fn different_element_kinds_keep_different_signatures() {
    assert_ne!(signature("R0-p(R1,C1)"), signature("R0-p(R1,CPE1)"));
    assert_ne!(signature("R0-W1"), signature("R0-Wo1"));
    assert_ne!(
        signature("R0-p(R1,CPE1)"),
        signature("R0-p(R1,CPE1)-p(R2,CPE2)")
    );
}
