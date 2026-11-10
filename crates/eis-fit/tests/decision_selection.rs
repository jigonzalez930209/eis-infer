//! Integration tests of the selection that follows the ranking: parsimony
//! never drops an evidenced diffusion element, and adequacy comes first.

mod common;

use common::fit;
use eis_fit::decision::{decide, DecisionConfig, DecisionStatus};
use eis_fit::stats::{rank_candidates, Candidate};

#[test]
fn parsimony_promotion_never_drops_diffusion() {
    // the promotion is blocked when it would remove a diffusion
    // element. This is the nrel case: the unguarded promotion lifted a
    // no-diffusion 2-arc model over the published 2-arc+Wo1+C3 truth and
    // cost 17.7 pp top-1. Dropping an L/R/C stays allowed.
    let mut truth = fit(
        "L0-R0-p(R1,C1)-p(R2,C2)-Wo1-C3",
        &[1e-7, 5.0, 100.0, 1e-3, 80.0, 1e-2, 10.0, 1.0, 1e-4],
        1.0e-3,
        true,
    );
    truth.rss = 1e-6; // the lower AICc: the truth leads
    let mut promoted = fit(
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)",
        &[1e-7, 5.0, 100.0, 1e-3, 0.8, 80.0, 1e-2, 0.9],
        9.5e-4,
        true,
    );
    promoted.rss = 1.095e-6; // ΔAICc ≈ +0.3: inside the tie window
    let ranked = rank_candidates(
        &[
            Candidate {
                name: "truth",
                fit: &truth,
            },
            Candidate {
                name: "promoted",
                fit: &promoted,
            },
        ],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    assert_eq!(ranked[0].name, "truth", "{ranked:?}");
    assert_eq!(ranked[1].name, "promoted", "{ranked:?}");
}

#[test]
fn an_inadequate_preferred_model_yields_to_an_identifiable_one_that_fits() {
    // The simpler model ranks first (same RSS, fewer parameters) but fits
    // above the 10 % limit; the larger identifiable model fits below it.
    let simple = fit("R0-p(R1,C1)", &[5.0, 90.0, 3e-4], 0.11, true);
    let larger = fit(
        "R0-p(R1,C1)-p(R2,C2)",
        &[5.0, 90.0, 3e-4, 40.0, 1e-2],
        0.095,
        true,
    );
    let ranked = rank_candidates(
        &[
            Candidate {
                name: "simple",
                fit: &simple,
            },
            Candidate {
                name: "larger",
                fit: &larger,
            },
        ],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    assert_eq!(ranked[0].name, "simple");
    let decision = decide(&ranked, &DecisionConfig::default());
    assert_eq!(decision.selected.as_deref(), Some("larger"), "{decision:?}");
    assert_eq!(decision.status, DecisionStatus::Qualified);
    assert!(decision
        .warnings
        .iter()
        .any(|warning| warning.contains("fits above the acceptance limit")));
}
