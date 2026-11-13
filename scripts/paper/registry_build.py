#!/usr/bin/env python3
"""Rebuild the engine-dependent values of ``paper/results_registry.json``.

Every entry listed in ``POINTERS`` or ``DERIVED`` is recomputed from the
committed evidence in ``paper/evidence/``: a JSON pointer to the value (or to
the numerator and denominator), or a short derivation that is recorded in the
entry. Labels, units, scopes and notes stay as they are; values, displays,
95 % Wilson intervals and sources are rewritten. The display keeps the
format of the existing entry (decimals, scientific notation, fraction).
Entries not listed here (the external-tool sides, the equation and
same-topology controls, the negative decisions) are left untouched.

Usage:
    python3 scripts/paper/registry_build.py --write
    python3 scripts/paper/registry_build.py --check
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
REGISTRY = ROOT / "paper" / "results_registry.json"
EVIDENCE = "paper/evidence"
GENERATED_AT = "2026-11-09"
# The engine commit whose `eval` build (SHA-256 79d228d68ff0…) ran every
# campaign, and the commit that imported the campaigns' evidence.
ENGINE_COMMIT = "f848220fba10a885f65289bc1351c39797758da9"
EVALUATION_COMMIT = "4190acee9e65d3c4400525b0a58cd64908baad04"
Z95 = 1.959963984540054

REEVAL = "reevaluation/summary.json"
STAB = "stability_100x20_full/summary.json"
LAYERS = "review/stability_layers.json"
CAUSAL = "stability_causal/summary.json"
DRT = "drt_ablation_frozen500_300/summary.json"
IDENT = "identifiability_states/summary.json"
SEEDS = "robustness/seeds/summary.json"
FINAL_STAB = "robustness/seeds/final_stability.json"
QUAD = "robustness/seeds/quadrants.json"
FH = "frequency_holdout/summary.json"
CORPUS = "corpus_survey/summary.json"


def split(name: str, metric: str) -> tuple:
    return (REEVAL, f"/splits/{name}/{metric}")


# id -> (file, pointer to a {numerator, denominator} object or to a value)
#    or (file, numerator pointer, denominator pointer)
POINTERS: dict[str, tuple] = {
    "R-DEV-COVERAGE": split("development", "coverage"),
    "R-DEV-HISTORICAL": split("development", "historical_clause_rate_all_reports"),
    "R-DEV-CPR": split("development", "positive_certified_response"),
    "R-DEV-NONID": split("development", "non_identifiable_rate_answered"),
    "R-DEV-EXACT": split("development", "exact_label_agreement"),
    "R-DEV-CLASS": split("development", "conditional_class_agreement"),
    "R-DEV-RESPONSE": split("development", "conditional_response_equivalence"),
    "R-DEV-DOMINANCE": split("development", "certified_reference_dominance"),
    "R-HELD-COVERAGE": split("internal_held_out", "coverage"),
    "R-HELD-HISTORICAL": split("internal_held_out", "historical_clause_rate_all_reports"),
    "R-HELD-CPR": split("internal_held_out", "positive_certified_response"),
    "R-HELD-RESPONSE": split("internal_held_out", "conditional_response_equivalence"),
    "R-HELD-DOMINANCE": split("internal_held_out", "certified_reference_dominance"),
    "R-HELD-NONID": split("internal_held_out", "non_identifiable_rate_answered"),
    "R-EXT-COVERAGE": split("external_unlabeled", "coverage"),
    "R-EXT-NONID": split("external_unlabeled", "non_identifiable_rate_answered"),
    "R-POOLED-NONID": (REEVAL, "/pooled/non_identifiable_rate_answered"),
    "R-FROZEN500-CANONICAL": (REEVAL, "/banks/frozen500/conditional_canonical_agreement"),
    "R-SEED-TOP1": (SEEDS, "/causes/stable", "/spectra"),
    "R-SEED-CLASS": ("robustness/seeds/class_stability.json", "/structural_class", "/spectra"),
    "R-SEED-CANONICAL": (FINAL_STAB, "/canonical_stable", "/spectra"),
    "R-SEED42-BEST": (FINAL_STAB, "/seed42_best", "/spectra"),
    "R-QUADRANT-SS": (QUAD, "/overall/stable~1stable"),
    "R-QUADRANT-SU": (QUAD, "/overall/stable~1unstable"),
    "R-QUADRANT-US": (QUAD, "/overall/unstable~1stable"),
    "R-QUADRANT-UU": (QUAD, "/overall/unstable~1unstable"),
    "R-ALIAS-ONLY": (FINAL_STAB, "/alias_only_transitions"),
    "R-ALIAS-SELECTED": (FINAL_STAB, "/selected_aliases"),
    "R-ALIAS-CANDIDATES": ("robustness/candidates/summary.json", "/aliases"),
    "R-NATIVE-147-ENGINE": ("autoeis_native_147/engine_summary.json", "/answered", "/spectra"),
    "R-NATIVE-147-ENGINE-TRUTH": ("autoeis_native_147/engine_summary.json", "/canonical_matches", "/spectra"),
    "R-PARSIMONY-CHANGES": None,  # derived
    "R-FH-PROD-RMSE": (FH, "/production/median_relative_rmse"),
    "R-FH-AICC-RMSE": (FH, "/aicc_winner/median_relative_rmse"),
    "R-FH-PROD-EVALUATED": (FH, "/production/evaluated", "/runs"),
    "R-FH-AICC-EVALUATED": (FH, "/aicc_winner/evaluated", "/runs"),
    "R-FH-BLOCK-COVERAGE": (FH, "/by_scheme/block/successful", "/by_scheme/block/runs"),
    "R-FH-BLOCK-RMSE": (FH, "/by_scheme/block/median_relative_rmse"),
    "R-FH-HIGH-TAIL-COVERAGE": (FH, "/by_scheme/high_tail/successful", "/by_scheme/high_tail/runs"),
    "R-FH-HIGH-TAIL-RMSE": (FH, "/by_scheme/high_tail/median_relative_rmse"),
    "R-FH-INTERLEAVED-COVERAGE": (FH, "/by_scheme/interleaved/successful", "/by_scheme/interleaved/runs"),
    "R-FH-INTERLEAVED-RMSE": (FH, "/by_scheme/interleaved/median_relative_rmse"),
    "R-FH-LOW-TAIL-COVERAGE": (FH, "/by_scheme/low_tail/successful", "/by_scheme/low_tail/runs"),
    "R-FH-LOW-TAIL-RMSE": (FH, "/by_scheme/low_tail/median_relative_rmse"),
    "R-FH-RANDOM-1-COVERAGE": (FH, "/by_scheme/random-1/successful", "/by_scheme/random-1/runs"),
    "R-FH-RANDOM-5-COVERAGE": (FH, "/by_scheme/random-5/successful", "/by_scheme/random-5/runs"),
    "R-B7-DEV-CPR": ("internal_baselines/stored_baselines.json", "/B7_no_abstention/cpr/development/positive"),
    "R-FIRST-COVERAGE": ("first-confirmation/summary.json", "/answered", "/sample"),
    "R-FIRST-TOP5": ("first-confirmation/summary.json", "/top5_truth", "/labelled"),
    "R-FIRST-RMSE": ("first-confirmation/summary.json", "/median_test_rmse"),
    "R-CORR1-COVERAGE": ("confirmation-set-a/summary.json", "/answered", "/sample"),
    "R-CORR1-TRAIN": ("confirmation-set-a/summary.json", "/train_subset_insufficient", "/sample"),
    "R-CORR1-RMSE": ("confirmation-set-a/summary.json", "/median_test_rmse"),
    "R-CORR2-COVERAGE": ("confirmation-set-b/summary.json", "/answered", "/sample"),
    "R-CORR2-TOP1": ("confirmation-set-b/summary.json", "/top1_truth", "/labelled"),
    "R-CORR2-TOP5": ("confirmation-set-b/summary.json", "/top5_truth", "/labelled"),
    "R-CORR2-TRAIN": ("confirmation-set-b/summary.json", "/train_subset_insufficient", "/sample"),
    "R-CORR2-RMSE": ("confirmation-set-b/summary.json", "/median_test_rmse"),
    "R-CORR2-MRR": ("confirmation-set-b/summary.json", "/mrr"),
    "R-FINAL-COVERAGE": ("sealed-final-test/summary.json", "/answered", "/sample"),
    "R-FINAL-TOP5": ("sealed-final-test/summary.json", "/top5_truth", "/labelled"),
    "R-FINAL-TRAIN": ("sealed-final-test/summary.json", "/train_subset_insufficient", "/sample"),
    "R-FINAL-RMSE": ("sealed-final-test/summary.json", "/median_test_rmse"),
    "R-STAB-20-TOP1": (STAB, "/aggregate/top1_stable", "/aggregate/spectra"),
    "R-STAB-20-RAW-TOP5": (STAB, "/aggregate/raw_top5_stable", "/aggregate/spectra"),
    "R-STAB-20-PROD-TOP5": (STAB, "/aggregate/production_top5_stable", "/aggregate/spectra"),
    "R-STAB-20-JACCARD-RAW": (STAB, "/aggregate/median_jaccard_raw"),
    "R-STAB-20-JACCARD-PROD": (STAB, "/aggregate/median_jaccard_production"),
    "R-STAB-20-ENTROPY": (STAB, "/aggregate/median_entropy"),
    "R-STAB-20-MODAL": (STAB, "/aggregate/median_modal_frequency"),
    "R-DESIGN-300-CANONICAL": ("stability_design/summary.json", "/canonical_stable", "/sample"),
    "R-DESIGN-300-TOP5": ("stability_design/summary.json", "/top5_set_stable", "/sample"),
    "R-DESIGN-300-JACCARD": ("stability_design/summary.json", "/median_jaccard"),
    "R-REPLICATION-150-CANONICAL": ("stability_replication/summary.json", "/canonical_stable", "/sample"),
    "R-REPLICATION-150-TOP5": ("stability_replication/summary.json", "/top5_set_stable", "/sample"),
    "R-REPLICATION-150-JACCARD": ("stability_replication/summary.json", "/median_jaccard"),
    "R-IDENT-STABLE": (IDENT, "/by_state/within_model_stable"),
    "R-IDENT-TOPOLOGY": (IDENT, "/by_state/topology_dependent"),
    "R-IDENT-BOUND": (IDENT, "/by_state/bound_limited"),
    "R-IDENT-NONID": (IDENT, "/by_state/not_identifiable"),
    "R-IDENT-PARAMS": (IDENT, "/parameters"),
    "R-IDENT-SPECTRA": (IDENT, "/spectra"),
    "R-IDENT-MODELS": (IDENT, "/models"),
    "R-IDENT-TOPO-SPECTRA": (IDENT, "/topology_dependent_spectra", "/spectra"),
    "R-CORPUS-SPECTRA": (CORPUS, "/spectra"),
    "R-CORPUS-ANSWERED": (CORPUS, "/answered"),
    "R-CORPUS-ABSTAINED": (CORPUS, "/abstained", "/spectra"),
    "R-CORPUS-VALID": (CORPUS, "/valid"),
    "R-CORPUS-QUALIFIED": (CORPUS, "/qualified"),
    "R-CORPUS-REJECTED": (CORPUS, "/rejected"),
    "R-CORPUS-REAL-ABSTAINED": (CORPUS, "/groups/real/abstained", "/groups/real/spectra"),
    "R-CORPUS-SYNTHETIC-ABSTAINED": (CORPUS, "/groups/synthetic/abstained", "/groups/synthetic/spectra"),
    "R-CORPUS-KK-FAIL": (CORPUS, "/kk_fail", "/spectra"),
    "R-CORPUS-ERRORS": (CORPUS, "/errors"),
    "R-CAUSE-STABLE": (CAUSAL, "/taxonomy/causes/stable", "/taxonomy/pairs"),
    "R-CAUSE-AICC": (CAUSAL, "/taxonomy/causes/aicc_order_change", "/taxonomy/pairs"),
    "R-CAUSE-CANDIDATE": (CAUSAL, "/taxonomy/causes/candidate_set_change", "/taxonomy/pairs"),
    "R-DRT-TOP5-DEFAULT": (DRT, "/by_arm/default/top5_recall", "/by_arm/default/labelled"),
    "R-DRT-TOP5-NODRT": (DRT, "/by_arm/no-drt/top5_recall", "/by_arm/no-drt/labelled"),
    "R-DRT-TOP1-DEFAULT": (DRT, "/by_arm/default/top1_truth", "/by_arm/default/labelled"),
    "R-DRT-TOP1-NODRT": (DRT, "/by_arm/no-drt/top1_truth", "/by_arm/no-drt/labelled"),
    "R-HARMONIZED-147-TOP1": ("harmonized_150/summary.json", "/top1_agreement", "/spectra"),
    "R-HARMONIZED-147-ENGINE": ("harmonized_150/summary.json", "/engine_truth", "/spectra"),
    "R-HARMONIZED-147-AUTOEIS": ("harmonized_150/summary.json", "/autoeis_truth", "/spectra"),
    "R-T4-E1-ENGINE": ("test-4/summary.json", "/primary/E1/candidate_top1_truth", "/primary/E1/population"),
    "R-T4-E1-COMPARATOR": ("test-4/summary.json", "/primary/E1/baseline_top1_truth", "/primary/E1/population"),
    "R-T4-E2-ENGINE": ("test-4/summary.json", "/primary/E2/candidate_stable", "/primary/E2/population"),
    "R-T4-E2-COMPARATOR": ("test-4/summary.json", "/primary/E2/baseline_stable", "/primary/E2/population"),
    "R-T4-E2-P": ("test-4/summary.json", "/primary/E2/p_one_sided"),
    "R-T4-E3": ("test-4/summary.json", "/primary/E3/correct", "/primary/E3/resolved"),
    "R-T5-P1": ("test-5/summary.json", "/gates/P1_top1_match/k", "/gates/P1_top1_match/n"),
    "R-T5-P2": ("test-5/summary.json", "/gates/P2_top5_contains/k", "/gates/P2_top5_contains/n"),
    "R-T5-P3": ("test-5/summary.json", "/gates/P3_false_certainty/count", "/gates/P3_false_certainty/n"),
    "R-T6-CLASS": ("test-6/summary.json", "/arms/released/gated/top1_class/k", "/arms/released/gated/top1_class/n"),
    "R-T6-CANON": ("test-6/summary.json", "/arms/released/gated/top1_canonical/k", "/arms/released/gated/top1_canonical/n"),
    "R-T6-TOP5": ("test-6/summary.json", "/arms/released/gated/top5_class/k", "/arms/released/gated/top5_class/n"),
    "R-T6-FALSE": ("test-6/summary.json", "/arms/released/known_network/false_certainty/k", "/arms/released/known_network/false_certainty/n"),
    "R-T6-ACC-CLASS": ("test-6/summary.json", "/arms/accuracy_mode/gated/top1_class/k", "/arms/accuracy_mode/gated/top1_class/n"),
    "R-T6-ACC-CANON": ("test-6/summary.json", "/arms/accuracy_mode/gated/top1_canonical/k", "/arms/accuracy_mode/gated/top1_canonical/n"),
    "R-T6-ACC-TOP5": ("test-6/summary.json", "/arms/accuracy_mode/gated/top5_class/k", "/arms/accuracy_mode/gated/top5_class/n"),
    "R-T6-ACC-FALSE": ("test-6/summary.json", "/arms/accuracy_mode/known_network/false_certainty/k", "/arms/accuracy_mode/known_network/false_certainty/n"),
    "R-T5-D1-KK": ("test-5/stages.json", "/aggregate/d1/lin_kk_relative_rms_clean/min",
                   "/aggregate/d1/lin_kk_relative_rms_clean/max"),
    "R-T5-D1-BUILT-RMSE": ("test-5/stages.json", "/aggregate/d1/constructed_relative_rmse_clean/min",
                           "/aggregate/d1/constructed_relative_rmse_clean/max"),
    "R-T5-D1-BUILT-OVER-KK": ("test-5/stages.json", "/aggregate/d1/constructed_over_lin_kk_clean/min",
                              "/aggregate/d1/constructed_over_lin_kk_clean/max"),
    "R-T5-D1-RESID-HF": ("test-5/stages.json", "/aggregate/d1/constructed_band_rms_clean/above 1 kHz/min",
                         "/aggregate/d1/constructed_band_rms_clean/above 1 kHz/max"),
    "R-T5-D1-RESID-LF": ("test-5/stages.json", "/aggregate/d1/constructed_band_rms_clean/below 1 Hz/min",
                         "/aggregate/d1/constructed_band_rms_clean/below 1 Hz/max"),
    "R-T5-D1-ELEMENTS": ("test-5/posthoc.json", "/d1_all_three_nominal_elements_within_tolerance/k",
                         "/d1_all_three_nominal_elements_within_tolerance/n"),
    "R-ACC-PHYS-RULE": ("accuracy-mode/summary.json", "/physical/totals/gated/rule_applied/k", "/physical/totals/gated/rule_applied/n"),
    "R-ACC-PHYS-CLASS": ("accuracy-mode/summary.json", "/physical/totals/gated/top1_class/k", "/physical/totals/gated/top1_class/n"),
    "R-ACC-PHYS-CLASS-DEFAULT": ("accuracy-mode/summary.json", "/physical/totals/gated_released_top1_class/k", "/physical/totals/gated_released_top1_class/n"),
    "R-ACC-PHYS-EQUIV": ("accuracy-mode/summary.json", "/physical/totals/gated/top1_equiv/k", "/physical/totals/gated/top1_equiv/n"),
    "R-ACC-PHYS-TOP1": ("accuracy-mode/summary.json", "/physical/totals/gated/top1/k", "/physical/totals/gated/top1/n"),
    "R-ACC-PHYS-TOP5": ("accuracy-mode/summary.json", "/physical/totals/gated/top5/k", "/physical/totals/gated/top5/n"),
    "R-ACC-PHYS-RESOLVED": ("accuracy-mode/summary.json", "/physical/totals/gated/resolved/k", "/physical/totals/gated/resolved/n"),
    "R-ACC-PHYS-FALSE": ("accuracy-mode/summary.json", "/physical/totals/gated/false_certainty_class/k", "/physical/totals/gated/false_certainty_class/n"),
    "R-ACC-PHYS-STABLE": ("accuracy-mode/summary.json", "/physical/totals/gated/canonical_top1_stable_11/k", "/physical/totals/gated/canonical_top1_stable_11/n"),
    "R-ACC-PS-MODE": ("accuracy-mode/summary.json", "/synthetic_bank/mode/top1_class", "/synthetic_bank/mode/n"),
    "R-ACC-PS-DEFAULT": ("accuracy-mode/summary.json", "/synthetic_bank/default/top1_class", "/synthetic_bank/default/n"),
    "R-ACC-PS-STRICT-MODE": ("accuracy-mode/summary.json", "/synthetic_bank/mode/top1", "/synthetic_bank/mode/n"),
    "R-ACC-PS-FALSE-MODE": ("accuracy-mode/summary.json", "/synthetic_bank/mode/false_certainty", "/synthetic_bank/mode/n"),
    "R-ACC-PS-FALSE-DEFAULT": ("accuracy-mode/summary.json", "/synthetic_bank/default/false_certainty", "/synthetic_bank/default/n"),
    "R-ACC-PS-FALSE-CLASS-MODE": ("accuracy-mode/summary.json", "/synthetic_bank/mode/false_certainty_class", "/synthetic_bank/mode/n"),
    "R-ACC-T4-E1": ("accuracy-mode/summary.json", "/sealed_sets_replay/E1/candidate_top1_truth", "/sealed_sets_replay/E1/population"),
    "R-ACC-T4-E2": ("accuracy-mode/summary.json", "/sealed_sets_replay/E2/stable/0", "/sealed_sets_replay/E2/population"),
    "R-ACC-T4-E3": ("accuracy-mode/summary.json", "/sealed_sets_replay/E3/correct", "/sealed_sets_replay/E3/resolved"),
    "R-ACC-T4-U-RESOLVED": ("accuracy-mode/summary.json", "/sealed_sets_replay/U/resolved/0", "/sealed_sets_replay/U/population"),
    "R-ACC-BATT-APPLIED": ("accuracy-mode/summary.json", "/clean_battery_sample/applied", "/clean_battery_sample/n"),
    "R-ACC-BATT-FEWER-ARCS": ("accuracy-mode/summary.json", "/clean_battery_sample/applied_fewer_arcs", "/clean_battery_sample/applied"),
    "R-ACC-BATT-RESOLVED-MODE": ("accuracy-mode/summary.json", "/clean_battery_sample/resolved/mode", "/clean_battery_sample/n"),
    "R-ACC-BATT-RESOLVED-DEFAULT": ("accuracy-mode/summary.json", "/clean_battery_sample/resolved/default", "/clean_battery_sample/n"),
    "R-ACC-BATT-RMSE": ("accuracy-mode/summary.json", "/clean_battery_sample/applied_held_out_rmse/median"),
    "R-ACC-BATT-RMSE-MAX": ("accuracy-mode/summary.json", "/clean_battery_sample/applied_held_out_rmse/max"),
    "R-ACC-PHYS-ELEMENT-ERR": ("accuracy-mode/summary.json", "/physical/totals/built_element_abs_error_max_percent"),
    "R-ACC-PS-GAINED": ("accuracy-mode/summary.json", "/synthetic_bank/top1_class_mcnemar/gained"),
    "R-ACC-PS-LOST": ("accuracy-mode/summary.json", "/synthetic_bank/top1_class_mcnemar/lost"),
    "R-ACC-T4-E2-DEFAULT": ("accuracy-mode/summary.json", "/sealed_sets_replay/E2/stable/1", "/sealed_sets_replay/E2/population"),
    "R-ACC-T4-U-RESOLVED-DEFAULT": ("accuracy-mode/summary.json", "/sealed_sets_replay/U/resolved/1", "/sealed_sets_replay/U/population"),
    "R-ACC-BATT-LABEL": ("accuracy-mode/summary.json", "/clean_battery_sample/label_agreement/mode", "/clean_battery_sample/n"),
    "R-ACC-BATT-LABEL-DEFAULT": ("accuracy-mode/summary.json", "/clean_battery_sample/label_agreement/default", "/clean_battery_sample/n"),
    "R-ACC-ABL-RULE-CLASS": ("accuracy-mode/summary.json", "/ablation/rule/physical_gated/top1_class/k", "/ablation/rule/physical_gated/top1_class/n"),
    "R-ACC-ABL-RESERVE-CLASS": ("accuracy-mode/summary.json", "/ablation/reserve/physical_gated/top1_class/k", "/ablation/reserve/physical_gated/top1_class/n"),
    "R-ACC-PHYS-EQUIV-DEFAULT": ("accuracy-mode/summary.json", "/physical/totals/gated_released_top1_equiv/k", "/physical/totals/gated_released_top1_equiv/n"),
    "R-ACC-ABL-RULE-EQUIV": ("accuracy-mode/summary.json", "/ablation/rule/physical_gated/top1_equiv/k", "/ablation/rule/physical_gated/top1_equiv/n"),
    "R-ACC-ABL-RESERVE-EQUIV": ("accuracy-mode/summary.json", "/ablation/reserve/physical_gated/top1_equiv/k", "/ablation/reserve/physical_gated/top1_equiv/n"),
    "R-ACC-CAMPAIGN": ("accuracy-mode/precondition.json", "/runs_meeting", "/runs"),
    "R-T4-E4": ("test-4/summary.json", "/primary/E4/resolved", "/primary/E4/population"),
    "R-T4-E5-DETECTED": ("test-4/summary.json", "/primary/E5/detected", "/primary/E5/drift"),
    "R-T4-E5-FALSE": ("test-4/summary.json", "/primary/E5/false_data_invalid", "/primary/E5/kk_consistent"),
    "R-T4-E6-COVERAGE": ("test-4/summary.json", "/primary/E6/answered", "/primary/E6/population"),
    "R-T4-E6-RMSE": ("test-4/summary.json", "/primary/E6/median_test_relative_rmse"),
    "R-T4-E7-COVERAGE": ("test-4/summary.json", "/primary/E7/answered", "/primary/E7/population"),
    "R-T4-E7-COMPARATOR": ("test-4/summary.json", "/primary/E7/baseline_answered", "/primary/E7/population"),
    "R-T4-E7-P": ("test-4/summary.json", "/primary/E7/answered_p_one_sided"),
    "R-T4-E7-RMSE": ("test-4/summary.json", "/primary/E7/median_test_relative_rmse"),
    "R-T4-E8-FLAGGED": ("test-4/summary.json", "/primary/E8/flagged", "/primary/E8/exact"),
    "R-T4-E8-FALSE": ("test-4/summary.json", "/primary/E8/false_flag", "/primary/E8/noisy"),
    "R-HARMONIZED-147-AICC": ("harmonized_150/aicc_rescore.json", "/exact/aicc_shared", "/spectra"),
    "R-CONSENSUS-STABLE": ("stability_100x20_full/decision_states.json", "/consensus_axis/stable_selection", "/spectra"),
    "R-CONSENSUS-AMBIGUOUS": ("stability_100x20_full/decision_states.json", "/consensus_axis/ambiguous_selection", "/spectra"),
    "R-CONSENSUS-NONE": ("stability_100x20_full/decision_states.json", "/consensus_axis/no_consensus", "/spectra"),
}
POINTERS.update({
    # Stability layers, fixed candidate pool and causes of change
    # (scripts/review/stability_layers.py, scripts/review/union_rerun.py).
    "R-STAB-20-SUPPORT": (LAYERS, "/critical_100x20/stable/support_set", "/critical_100x20/spectra"),
    "R-FIXED-TOP1": (LAYERS, "/critical_100x20_fixed_union_pool/stable/raw_rank_1", "/critical_100x20_fixed_union_pool/spectra"),
    "R-FIXED-SUPPORT": (LAYERS, "/critical_100x20_fixed_union_pool/stable/support_set", "/critical_100x20_fixed_union_pool/spectra"),
    "R-FIXED-TOP5": (LAYERS, "/critical_100x20_fixed_union_pool/stable/raw_top5_set", "/critical_100x20_fixed_union_pool/spectra"),
    "R-DESIGN-RAW-TOP1": (LAYERS, "/design_300x11/stable/raw_rank_1", "/design_300x11/spectra"),
    "R-DESIGN-RAW-TOP5": (LAYERS, "/design_300x11/stable/raw_top5_set", "/design_300x11/spectra"),
    "R-DESIGN-SUPPORT": (LAYERS, "/design_300x11/stable/support_set", "/design_300x11/spectra"),
    "R-REPLICATION-RAW-TOP1": (LAYERS, "/replication_150x11/stable/raw_rank_1", "/replication_150x11/spectra"),
    "R-REPLICATION-RAW-TOP5": (LAYERS, "/replication_150x11/stable/raw_top5_set", "/replication_150x11/spectra"),
    "R-REPLICATION-SUPPORT": (LAYERS, "/replication_150x11/stable/support_set", "/replication_150x11/spectra"),
    "R-CAUSE-ORDERED": (LAYERS, "/critical_100x20/ordered_pairs_with_a_change"),
    "R-CAUSE-NOT-GENERATED": (LAYERS, "/critical_100x20/change_causes/not_generated", "/critical_100x20/ordered_pairs_with_a_change"),
    "R-CAUSE-NOT-CERTIFIED": (LAYERS, "/critical_100x20/change_causes/not_certified", "/critical_100x20/ordered_pairs_with_a_change"),
    "R-DESIGN-CAUSE-ORDERED": (LAYERS, "/design_300x11/ordered_pairs_with_a_change"),
    "R-DESIGN-CAUSE-NOT-GENERATED": (LAYERS, "/design_300x11/change_causes/not_generated", "/design_300x11/ordered_pairs_with_a_change"),
    "R-DESIGN-CAUSE-NOT-CERTIFIED": (LAYERS, "/design_300x11/change_causes/not_certified", "/design_300x11/ordered_pairs_with_a_change"),
    "R-FIXED-CAUSE-ORDERED": (LAYERS, "/critical_100x20_fixed_union_pool/ordered_pairs_with_a_change"),
    "R-FIXED-CAUSE-NOT-CERTIFIED": (LAYERS, "/critical_100x20_fixed_union_pool/change_causes/not_certified", "/critical_100x20_fixed_union_pool/ordered_pairs_with_a_change"),

})
POINTERS = {key: value for key, value in POINTERS.items() if value is not None}


def load(relative: str):
    path = ROOT / EVIDENCE / relative
    return json.loads(path.read_text(encoding="utf-8"))


def resolve(document, pointer: str):
    node = document
    for token in pointer.strip("/").split("/"):
        token = token.replace("~1", "/").replace("~0", "~")
        node = node[int(token)] if isinstance(node, list) else node[token]
    return node


# --- derivations ------------------------------------------------------------

def inconclusive(split_name: str):
    counts = load(REEVAL)["splits"][split_name]["counts"]
    # The summary lists only the outcome classes that occur.
    classes = {"inconclusive_reference_uncertified": 0, "inconclusive_selected_uncertified": 0,
               **counts["outcome_classes"]}
    numerator = classes["inconclusive_reference_uncertified"] + classes["inconclusive_selected_uncertified"]
    return (numerator, counts["answered"], [REEVAL], [f"/splits/{split_name}/counts"],
            f"outcome_classes.inconclusive_reference_uncertified ({classes['inconclusive_reference_uncertified']}) + "
            f"outcome_classes.inconclusive_selected_uncertified ({classes['inconclusive_selected_uncertified']}) "
            f"of splits/{split_name}.")


LABELLED = ("batterydev500", "corrosion-bayesian-sets", "frozen500")
DEVELOPMENT = ("batterydev500", "corrosion-bayesian-sets", "frozen500", "galeotti-lipo",
               "leonardi-18650q", "nrel-capacity-eis", "single-dispersion")


def parsimony(config: str, metric: str, banks: tuple, denominator_key: str):
    rows = [row for row in load("parsimony/summary.json")["rows"]
            if row["config"] == config and row["split"] in banks]
    numerator = round(sum(row[metric] * row["answered"] for row in rows))
    if denominator_key == "label":
        denominator = load(REEVAL)["splits"]["development"]["counts"]["label_eligible_answered"]
    else:
        denominator = sum(row["answered"] for row in rows)
    return (numerator, denominator, ["parsimony/summary.json"], ["/rows"],
            f"Sum over {', '.join(banks)} of {metric} x answered in row {config}.")


def parsimony_changes():
    rows = [row for row in load("parsimony/summary.json")["rows"]
            if row["config"] == "aicc-w8-d0-l0" and row["split"] in DEVELOPMENT]
    return (sum(row["changed_vs_production"] for row in rows), sum(row["answered"] for row in rows),
            ["parsimony/summary.json"], ["/rows"],
            "Sum over the development banks of changed_vs_production in row aicc-w8-d0-l0.")


def identifiability_rows() -> list[dict]:
    with (ROOT / EVIDENCE / "identifiability_states" / "per_parameter.csv").open(newline="") as handle:
        return list(csv.DictReader(handle))


def bootstrap():
    models = {}
    for row in identifiability_rows():
        models[(row["spectrum_id"], row["rank"])] = int(row["bootstrap_successful"] or 0)
    return (sum(models.values()), 20 * len(models), ["identifiability_states/per_parameter.csv"], ["/"],
            "Sum of bootstrap_successful over the Top-5 models (one value per model) out of 20 samples per model.")


def profiles():
    rows = identifiability_rows()
    return (sum(1 for row in rows if row["profile_finite"].lower() == "true"), len(rows),
            ["identifiability_states/per_parameter.csv"], ["/"], "Parameters with a finite profile interval.")


def certified_heldout():
    with (ROOT / EVIDENCE / "reevaluation" / "outcomes.csv").open(newline="") as handle:
        lines = [line for line in handle if not line.startswith("#")]
        rows = [row for row in csv.DictReader(lines)
                if row["split"] == "internal_held_out" and row["answered"].lower() == "true"]
    numerator = sum(1 for row in rows if row["selection_fit_certified"].lower() == "true"
                    and row["reference_fit_certified"].lower() == "false")
    return (numerator, len(rows), ["reevaluation/outcomes.csv"], ["/banks/batterydev-all"],
            "Answered internal_held_out rows with selection_fit_certified = True and reference_fit_certified = False.")


def random_range():
    schemes = load(FH)["by_scheme"]
    values = [schemes[f"random-{k}"]["median_relative_rmse"] for k in range(1, 6)]
    return (min(values), max(values), [FH], ["/by_scheme"], "Range over the five repeated missing-at-random splits.")


def ranked_lower(sample: str):
    """Changes whose selection was certified but ranked lower: new plus same candidates."""
    document = load(LAYERS)
    causes = document[sample]["change_causes"]
    numerator = causes["ranked_lower_new_candidate"] + causes["ranked_lower_same_candidates"]
    pointers = [f"/{sample}/change_causes/ranked_lower_new_candidate",
                f"/{sample}/change_causes/ranked_lower_same_candidates",
                f"/{sample}/ordered_pairs_with_a_change"]
    return (numerator, document[sample]["ordered_pairs_with_a_change"], [LAYERS], pointers,
            "sum of ranked_lower_new_candidate and ranked_lower_same_candidates")


DERIVED = {
    "R-CAUSE-RANKED-LOWER": lambda: ranked_lower("critical_100x20"),
    "R-DESIGN-CAUSE-RANKED-LOWER": lambda: ranked_lower("design_300x11"),
    "R-DEV-INCONCLUSIVE": lambda: inconclusive("development"),
    "R-HELD-INCONCLUSIVE": lambda: inconclusive("internal_held_out"),
    "R-PARSIMONY-CHANGES": parsimony_changes,
    "R-PARSIMONY-CANONICAL-OFF": lambda: parsimony("aicc-w8-d0-l0", "canonical", LABELLED, "label"),
    "R-PARSIMONY-CLASS-OFF": lambda: parsimony("aicc-w8-d0-l0", "class", LABELLED, "label"),
    "R-PARSIMONY-CANONICAL-ON": lambda: parsimony("aicc-w8-d1-l0", "canonical", LABELLED, "label"),
    "R-PARSIMONY-CLASS-ON": lambda: parsimony("aicc-w8-d1-l0", "class", LABELLED, "label"),
    "R-PARSIMONY-DIFFUSION-ON": lambda: parsimony("aicc-w8-d1-l0", "diffusion_rate", DEVELOPMENT, "rows"),
    "R-PARSIMONY-DIFFUSION-OFF": lambda: parsimony("aicc-w8-d0-l0", "diffusion_rate", DEVELOPMENT, "rows"),
    "R-IDENT-BOOTSTRAP": bootstrap,
    "R-IDENT-PROFILES": profiles,
    "R-CERT-HELDOUT-SEL-ONLY": certified_heldout,
    "R-FH-RANDOM-RMSE": random_range,
}


# --- formatting ---------------------------------------------------------------

def grouped(value: int) -> str:
    return f"{value:,}".replace(",", " ")


def wilson(successes: int, total: int) -> dict:
    p = successes / total
    denominator = 1 + Z95 * Z95 / total
    centre = (p + Z95 * Z95 / (2 * total)) / denominator
    half = Z95 * math.sqrt(p * (1 - p) / total + Z95 * Z95 / (4 * total * total)) / denominator
    return {"low": centre - half, "high": centre + half}


def scalar_like(old: str, value: float) -> str:
    """Formats ``value`` like the old display (scientific digits or decimals, unit suffix)."""
    match = re.match(r"^\s*-?([0-9.]+)(e-?\d+)?(.*)$", old)
    mantissa, exponent, suffix = match.groups()
    decimals = len(mantissa.split(".")[1]) if "." in mantissa else 0
    if exponent:
        text = f"{value:.{decimals}e}"
        base, power = text.split("e")
        return f"{base}e{int(power)}{suffix}"
    # `+ 0.0` turns a negative zero (e.g. an entropy of -0.0) into 0.
    return f"{round(value, decimals) + 0.0:.{decimals}f}{suffix}"


def percent(rate: float, digits: int = 1) -> str:
    """A rate as a percentage, ties rounded half up (45/80 is 56.3, not 56.2)."""
    from decimal import ROUND_HALF_UP, Decimal

    return str((Decimal(repr(rate)) * 100).quantize(Decimal(1).scaleb(-digits), ROUND_HALF_UP))


def percent_decimals(old: str) -> int:
    match = re.match(r"^\s*[0-9]+\.?([0-9]*)\s*%", old)
    return len(match.group(1)) if match else 1


def rewrite(entry: dict, numerator, denominator, files, pointers, derivation=None) -> dict:
    old = entry["display"]
    fresh = dict(entry)
    if isinstance(numerator, float) and isinstance(denominator, float):
        # a range of two scalars
        low_old, high_old = old.split("–")
        fresh.update(value=None, display=f"{scalar_like(low_old, numerator)}–{scalar_like(high_old, denominator)}")
    elif entry["kind"] == "scalar":
        fresh.update(value=float(numerator), display=scalar_like(old, float(numerator)))
    elif denominator is None:
        fresh.update(value=int(numerator), display=grouped(int(numerator)))
    else:
        numerator, denominator = int(numerator), int(denominator)
        rate = numerator / denominator
        fraction = f"{grouped(numerator)}/{grouped(denominator)}"
        if entry["kind"] == "count" or "%" not in old:
            keeps_rate = entry.get("rate") is not None and entry.get("value") == entry.get("rate")
            fresh.update(value=rate if keeps_rate else numerator, numerator=numerator,
                         denominator=denominator, rate=rate, display=fraction)
        else:
            digits = percent_decimals(old)
            ci = wilson(numerator, denominator)
            display = f"{percent(rate, digits)} % ({fraction})"
            fresh.update(value=rate, numerator=numerator, denominator=denominator, rate=rate, ci95=ci,
                         display=display,
                         display_ci=f"{display}; 95 % CI {100 * ci['low']:.1f}–{100 * ci['high']:.1f}")
    fresh["source"] = {
        "files": [f"{EVIDENCE}/{name}" for name in files],
        "json_pointers": pointers,
        "script": "scripts/paper/registry_build.py",
        "commit": "public-release",
        "generated_at": GENERATED_AT,
    }
    if derivation:
        fresh["derivation"] = derivation
    else:
        fresh.pop("derivation", None)
    return fresh


def compute(entry: dict) -> dict:
    identifier = entry["id"]
    if identifier in DERIVED:
        numerator, denominator, files, pointers, derivation = DERIVED[identifier]()
        return rewrite(entry, numerator, denominator, files, pointers, derivation)
    spec = POINTERS[identifier]
    document = load(spec[0])
    if len(spec) == 3:
        numerator = resolve(document, spec[1])
        denominator = resolve(document, spec[2])
        return rewrite(entry, numerator, denominator, [spec[0]], [spec[1], spec[2]])
    try:
        node = resolve(document, spec[1])
    except KeyError:
        if spec[0] != QUAD:
            raise
        node = 0  # the quadrant file omits empty cells
    if isinstance(node, dict):
        return rewrite(entry, node["numerator"], node["denominator"], [spec[0]], [spec[1]])
    return rewrite(entry, node, None, [spec[0]], [spec[1]])


USED_IN = ("paper/MANUSCRIPT.md", "paper/SUPPLEMENT.md", "paper/FINAL_NUMBERS.md")


def used_in(identifier: str) -> list[str]:
    """Paper documents that cite the entry by token or by identifier."""
    hits = []
    for relative in USED_IN:
        text = (ROOT / relative).read_text(encoding="utf-8")
        if "{{" + identifier in text or f"| {identifier} |" in text:
            hits.append(relative)
    return hits


FINAL_NUMBERS = ROOT / "paper" / "FINAL_NUMBERS.md"
INDEX_ROW = re.compile(r"^\| (R-[A-Z0-9-]+) \| [^|]*\| [^|]*\|$", re.MULTILINE)


def final_numbers(entries: list[dict]) -> str:
    """The human index with every row's label and value taken from the registry."""
    by_id = {entry["id"]: entry for entry in entries}

    def row(match: re.Match) -> str:
        entry = by_id[match.group(1)]
        return f"| {entry['id']} | {entry['label']} | {entry.get('display_ci') or entry['display']} |"

    return INDEX_ROW.sub(row, FINAL_NUMBERS.read_text(encoding="utf-8"))


def build(payload: dict) -> dict:
    entries = []
    for entry in payload["entries"]:
        # Always recomputed, so the list follows the documents as they change.
        entry = {**entry, "used_in": used_in(entry["id"])}
        if entry["id"].startswith("R-V03-"):
            continue
        if entry["id"] in POINTERS or entry["id"] in DERIVED:
            entry = compute(entry)
        entries.append(entry)
    lock = ROOT / "Cargo.lock"
    provenance = {
        "engine_commit": ENGINE_COMMIT,
        "evaluation_commit": EVALUATION_COMMIT,
        "environment_lock": "Cargo.lock",
        "environment_lock_sha256": hashlib.sha256(lock.read_bytes()).hexdigest(),
        "generated_at": GENERATED_AT,
        "generator": "scripts/paper/registry_build.py",
    }
    return {**payload, "generated_from": provenance, "entries": entries}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    payload = json.loads(REGISTRY.read_text(encoding="utf-8"))
    fresh = build(payload)
    index = final_numbers(fresh["entries"])
    if args.check:
        if fresh != payload or index != FINAL_NUMBERS.read_text(encoding="utf-8"):
            print("stale registry values: run scripts/paper/registry_build.py --write", file=sys.stderr)
            return 1
        print(f"registry values current ({len(POINTERS) + len(DERIVED)} engine-dependent entries)")
        return 0
    REGISTRY.write_text(json.dumps(fresh, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    FINAL_NUMBERS.write_text(index, encoding="utf-8")
    print(f"rebuilt {len(POINTERS) + len(DERIVED)} entries in {REGISTRY.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
