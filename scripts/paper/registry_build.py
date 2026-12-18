#!/usr/bin/env python3
"""Build ``paper/results_registry.json`` from the paper evidence.

Every value the paper reports comes from the evidence:
``paper/evidence/engine/summary.json`` (written by
``scripts/paper/evidence_summary.py``) through ``SPEC``, and the calibrated
reanalysis of the dummy cells (``CALIBRATED_SOURCES``) through
``CALIBRATED_SPEC``: an identifier, a label, a scope, a JSON pointer and a
display kind.
``FINAL_NUMBERS.md`` is regenerated as the human index of the registry.

Display kinds: ``rate`` (percent with the fraction and a 95 % Wilson
interval), ``fraction`` (``k/n``), ``count`` (an integer), ``scalar`` (a number
with a fixed format) and ``shift`` (a difference of proportions in percentage
points with its interval).

Usage:
    python3 scripts/paper/registry_build.py --write
    python3 scripts/paper/registry_build.py --check
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
REGISTRY = ROOT / "paper" / "results_registry.json"
FINAL_NUMBERS = ROOT / "paper" / "FINAL_NUMBERS.md"
SUMMARY = "paper/evidence/engine/summary.json"
GENERATED_AT = "2026-11-22"
ENGINE_COMMIT = "1dda2ea"
Z95 = 1.959963984540054

DEV, PROSPECTIVE, EXTERNAL, DESCRIPTIVE = "development", "prospective", "external comparison", "descriptive"

# id, label, scope, pointer, kind[, scalar format]
SPEC: list[tuple] = [
    # Labelled synthetic spectra (S3).
    ("R-S3-TOP1", "S3 top-1 truth, in-library Lin-KK-consistent spectra", DEV, "/fastsuite/S3/top1", "rate"),
    ("R-S3-TOP5", "S3 truth among the five best", DEV, "/fastsuite/S3/top5", "rate"),
    ("R-S3-RESOLVED", "S3 in-library spectra with a selection state", DEV, "/fastsuite/S3/resolved_in_library", "rate"),
    ("R-S3-RESOLVED-CORRECT", "S3 selection states naming the truth", DEV, "/fastsuite/S3/resolved_correct", "rate"),
    ("R-S3-OOL-FALSE", "S3 out-of-library spectra given a selection state", DEV, "/fastsuite/S3/out_of_library_false_certainty", "rate"),
    ("R-S3-DRIFT", "S3 drifting spectra flagged (DataInvalid or DriftCorrected)", DEV, "/fastsuite/S3/drift_detected", "rate"),
    ("R-S3-FALSE-INVALID", "S3 consistent spectra flagged (DataInvalid or DriftCorrected)", DEV, "/fastsuite/S3/false_data_invalid", "rate"),
    ("R-S3-NOISEFREE", "S3 noise-free spectra flagged", DEV, "/fastsuite/S3/noise_free_flagged", "fraction"),
    ("R-S3-NOISEFREE-FALSE", "S3 noisy spectra flagged noise-free", DEV, "/fastsuite/S3/noise_free_false_flag", "fraction"),
    # Independent simulator (M9).
    ("R-M9A-TOP1", "M9 panel a top-1 truth", DEV, "/m9/a/top1", "rate"),
    ("R-M9B-TOP1", "M9 panel b top-1 truth", DEV, "/m9/b/top1", "rate"),
    ("R-M9A-POOL", "M9 panel a truth in the pool", DEV, "/m9/a/in_pool", "fraction"),
    ("R-M9B-POOL", "M9 panel b truth in the pool", DEV, "/m9/b/in_pool", "fraction"),
    ("R-M9A-FOSTER", "M9 panel a misses that are the Foster form of a Cauer truth", DEV, "/m9/a/misses_foster_cauer", "count"),
    ("R-M9A-AMBIGUOUS", "M9 panel a misses within ΔAICc 2", DEV, "/m9/a/misses_ambiguous", "count"),
    ("R-M9A-OTHER", "M9 panel a other misses", DEV, "/m9/a/misses_other", "count"),
    ("R-M9B-AMBIGUOUS", "M9 panel b misses within ΔAICc 2", DEV, "/m9/b/misses_ambiguous", "count"),
    ("R-M9B-OTHER", "M9 panel b other misses", DEV, "/m9/b/misses_other", "count"),
    ("R-M9-SECONDS", "M9 median wall time per spectrum (s)", DEV, "/m9/a/median_seconds", "scalar", "{:.1f}"),
    # AutoEIS comparison (E1).
    ("R-E1-ENGINE-ANSWERED", "E1 engine answered", EXTERNAL, "/e1/all/engine/answered", "fraction"),
    ("R-E1-ENGINE-EXACT", "E1 engine exact topology", EXTERNAL, "/e1/all/engine/exact", "rate"),
    ("R-E1-ENGINE-CLASS", "E1 engine time-constant class", EXTERNAL, "/e1/all/engine/class", "fraction"),
    ("R-E1-AUTOEIS-ANSWERED", "E1 AutoEIS answered", EXTERNAL, "/e1/all/autoeis/answered", "rate"),
    ("R-E1-AUTOEIS-EXACT", "E1 AutoEIS exact topology", EXTERNAL, "/e1/all/autoeis/exact", "rate"),
    ("R-E1-AUTOEIS-CLASS", "E1 AutoEIS time-constant class", EXTERNAL, "/e1/all/autoeis/class", "rate"),
    ("R-E1-AUTOEIS-SECONDS", "E1 AutoEIS median wall time per spectrum (s)", EXTERNAL, "/e1/autoeis_median_seconds", "scalar", "{:.0f}"),
    # Measured spectra.
    ("R-M3-COVERAGE", "M3 coverage", DEV, "/fastsuite/M3/coverage", "rate"),
    ("R-U3-COVERAGE", "U3 coverage", DEV, "/fastsuite/U3/coverage", "rate"),
    ("R-M3-RESOLVED", "M3 selection states", DEV, "/fastsuite/M3/resolved", "fraction"),
    ("R-U3-RESOLVED", "U3 selection states", DEV, "/fastsuite/U3/resolved", "fraction"),
    ("R-M3-RMSE", "M3 median held-out relative RMSE", DEV, "/fastsuite/M3/median_test_relative_rmse", "scalar", "{:.2e}"),
    ("R-U3-RMSE", "U3 median held-out relative RMSE", DEV, "/fastsuite/U3/median_test_relative_rmse", "scalar", "{:.2e}"),
    ("R-ST3-STABLE", "ST3 spectra stable across six seeds", DEV, "/fastsuite/ST3/stable", "rate"),
    ("R-BANK-MUSTAFA", "mustafa-lfp selection states", DEV, "/measured_banks/mustafa-lfp", "fraction"),
    ("R-BANK-GALEOTTI", "galeotti-lipo selection states", DEV, "/measured_banks/galeotti-lipo", "fraction"),
    ("R-BANK-LEONARDI", "leonardi-18650q selection states", DEV, "/measured_banks/leonardi-18650q", "fraction"),
    ("R-BANK-NREL", "nrel-capacity-eis selection states", DEV, "/measured_banks/nrel-capacity-eis", "fraction"),
    # Public dummy cells and physical synthetics (PH).
    ("R-PH-CLASS", "PH top-1 class match", DEV, "/fastsuite/PH/top1_class", "rate"),
    ("R-PH-TOP5", "PH constructed topology among the five best", DEV, "/fastsuite/PH/top5", "fraction"),
    ("R-PH-FALSE-CLASS", "PH selection states naming a wrong class", DEV, "/fastsuite/PH/false_certainty_class", "fraction"),
    ("R-PH-NOISEFREE", "PH noise-free flags", DEV, "/fastsuite/PH/noise_free", "fraction"),
    # Laboratory dummy cells (test 7).
    ("R-T7-Q1", "Test 7 Q1 top-1 class match, gated networks", PROSPECTIVE, "/test7/gates/Q1_top1_class", "rate"),
    ("R-T7-Q2", "Test 7 Q2 class among the five best, gated networks", PROSPECTIVE, "/test7/gates/Q2_top5_class", "rate"),
    ("R-T7-Q3", "Test 7 Q3 false certainty, every network", PROSPECTIVE, "/test7/gates/Q3_false_certainty", "fraction"),
    ("R-T7-Q4", "Test 7 Q4 noise-free flag, every network", PROSPECTIVE, "/test7/gates/Q4_noise_free", "fraction"),
    ("R-T7-CANONICAL", "Test 7 canonical top-1, gated networks", PROSPECTIVE, "/test7/top1_canonical_gated", "fraction"),
    ("R-T7-R-WITHIN", "Test 7 resistors within 2 % of the measured value", PROSPECTIVE, "/test7/resistors_within_2_percent", "fraction"),
    ("R-T7-C-WITHIN", "Test 7 capacitors within 5 % of the measured value", PROSPECTIVE, "/test7/capacitors_within_5_percent", "fraction"),
    # Reserved partition (E3).
    ("R-RES-COVERAGE", "Reserved measured coverage", PROSPECTIVE, "/reserved/measured/reserved/R1_coverage", "rate"),
    ("R-RES-COVERAGE-CONTROL", "Development-control measured coverage", DEV, "/reserved/measured/control/R1_coverage", "rate"),
    ("R-RES-COVERAGE-SHIFT", "Reserved minus control coverage (measured)", PROSPECTIVE, "/reserved/measured/shift/R1_coverage", "shift"),
    ("R-RES-STATES", "Reserved measured selection states", PROSPECTIVE, "/reserved/measured/reserved/R2_selection_state", "rate"),
    ("R-RES-STATES-CONTROL", "Development-control measured selection states", DEV, "/reserved/measured/control/R2_selection_state", "rate"),
    ("R-RES-STATES-SHIFT", "Reserved minus control selection states (measured)", PROSPECTIVE, "/reserved/measured/shift/R2_selection_state", "shift"),
    ("R-RES-KK", "Reserved measured Lin-KK failures", PROSPECTIVE, "/reserved/measured/reserved/R3_kk_fail", "rate"),
    ("R-RES-KK-CONTROL", "Development-control measured Lin-KK failures", DEV, "/reserved/measured/control/R3_kk_fail", "rate"),
    ("R-RES-KK-SHIFT", "Reserved minus control Lin-KK failures (measured)", PROSPECTIVE, "/reserved/measured/shift/R3_kk_fail", "shift"),
    ("R-RES-INVALID-SHIFT", "Reserved minus control DataInvalid (measured)", PROSPECTIVE, "/reserved/measured/shift/R3_data_invalid", "shift"),
    ("R-RES-N", "Reserved spectra", PROSPECTIVE, "/reserved/all_reserved_n", "count"),
]
# Full-corpus pass, when its summary has been collected.
CORPUS_SPEC: list[tuple] = [
    ("R-CORPUS-N", "Full-corpus spectra analysed", DESCRIPTIVE, "/corpus/n", "count"),
    ("R-CORPUS-COVERAGE", "Full-corpus coverage, measured spectra", DESCRIPTIVE, "/corpus/measured/coverage", "rate"),
    ("R-CORPUS-STATES", "Full-corpus selection states, measured spectra", DESCRIPTIVE, "/corpus/measured/states", "rate"),
    ("R-CORPUS-KK", "Full-corpus Lin-KK failures, measured spectra", DESCRIPTIVE, "/corpus/measured/kk_fail", "rate"),
    ("R-CORPUS-INVALID", "Full-corpus DataInvalid, measured spectra", DESCRIPTIVE, "/corpus/measured/data_invalid", "rate"),
    ("R-CORPUS-DRIFTCORR", "Full-corpus DriftCorrected, measured spectra", DESCRIPTIVE, "/corpus/measured/drift_corrected", "rate"),
]

# Measured-data policy (reference-standard calibration, declared accuracy,
# accuracy parsimony over all certified candidates): retrospective on the
# dummy-cell spectra, so every entry is exploratory.
EXPLORATORY = "exploratory"
CALIBRATED_ENGINE = "be536a4"
# The engine of the paper is a058d00: be536a4 plus the opt-in
# --profile-overdispersion flag and graded sweep drift. Drift correction acts
# only on a spectrum whose drift test fires, so every evidence set that held a
# flagged spectrum was re-run with it (2026-12-14); the others are carried over
# from the build that produced them (paper/evidence/equivalence/graded-drift.json).
# Each entry names the build behind its value: the pointer's longest matching
# prefix below, else ENGINE_COMMIT (summary.json) or CALIBRATED_ENGINE.
DRIFT_ENGINE = "a058d00"
ENGINE_BY_POINTER = {
    "/fastsuite": DRIFT_ENGINE, "/corpus": DRIFT_ENGINE,
    "/s3r": DRIFT_ENGINE, "/riskcov": DRIFT_ENGINE, "/sens": DRIFT_ENGINE, "/chat": DRIFT_ENGINE,
    "/qvf": DRIFT_ENGINE, "/t8p": DRIFT_ENGINE, "/pni": DRIFT_ENGINE,
    "/t9": DRIFT_ENGINE, "/t9/first_invalid": CALIBRATED_ENGINE,
    "/review/syn": DRIFT_ENGINE, "/review/s3x": DRIFT_ENGINE,
    "/review/strat": ENGINE_COMMIT, "/review/strat_n": ENGINE_COMMIT,
    "/resrerun": DRIFT_ENGINE,
}


def engine_for(pointer: str, default: str) -> str:
    matches = [p for p in ENGINE_BY_POINTER if pointer == p or pointer.startswith(p + "/")]
    return ENGINE_BY_POINTER[max(matches, key=len)] if matches else default


CALIBRATED_SOURCES = {
    "window": "paper/evidence/accuracy-window/summary.json",
    "m9rule": "paper/evidence/accuracy-window/m9-noise-rule.json",
    "factor": "paper/evidence/accuracy-window/factor-sensitivity.json",
    "s3r": "paper/evidence/s3-replicate/results.json",
    "riskcov": "paper/evidence/s3-replicate/risk-coverage.json",
    "e1sub": "paper/evidence/engine/e1_rows.json",
    "aicc": "paper/evidence/engine/e1_aicc_baseline.json",
    "sens": "paper/evidence/s3-replicate/sensitivity.json",
    # The ĉ-scaled profile threshold and its paired default rerun, both with the
    # graded-drift engine, in the sensitivity runs of S3R.
    "chat": "paper/evidence/s3-replicate/sensitivity.json",
    "e1nf": "paper/evidence/engine/e1_rows_nofilter.json",
    "cstab": "paper/evidence/engine/commitment-stability.json",
    "t7ae": "paper/evidence/test-7/autoeis.json",
    "pni": "paper/evidence/engine/pni-causes.json",
    "e1it": "paper/evidence/engine/e1_rows_iters100.json",
    "e1cfg": ["paper/evidence/engine/e1_rows.json", "paper/evidence/engine/e1_rows_nofilter.json",
              "paper/evidence/engine/e1_rows_iters100.json"],
    "t7eq": "paper/evidence/equivalence/test7-diff.json",
    "validity": "paper/evidence/engine/validity-sensitivity.json",
    "qvf": "paper/evidence/equivalence/quick-vs-full.json",
    "t8p": "paper/evidence/test-8-public/result.json",
    "t9": ["paper/evidence/test-9/result.json", "paper/evidence/test-9/confirmation.json",
           "paper/evidence/test-9/posthoc-subset.json"],
    "e1cpe": "paper/evidence/engine/e1_rows.json",
    "t7all": "paper/evidence/test-7/results.json",
    "resrerun": ["paper/evidence/reserved-e3/graded-drift-rerun/results.json",
                 "paper/evidence/reserved-e3/graded-drift-rerun/stratified.json",
                 "paper/evidence/equivalence/graded-drift.json"],
    "review": ["paper/evidence/test-7/strict.json", "paper/evidence/calibration/fixture-floor.json",
               "paper/evidence/engine/cpe-exponent.json", "paper/evidence/engine/cluster-counts.json",
               "paper/evidence/reserved-e3/stratified.json", "paper/evidence/engine/e1_reduced.json",
               "paper/evidence/engine/e1_ablation.json", "paper/evidence/engine/synthetic-metrics.json",
               "paper/evidence/engine/commitment-stability.json", "paper/evidence/engine/s3_extrapolation.json",
               "paper/evidence/engine/m9_noise.json"],
}
BLIND = "blind external"
REPLICATE = "replicate"


CALIBRATED_SPEC: list[tuple] = [
    # Reserved partition re-run with graded drift (post hoc; the plan's run is primary).
    ("R-RESX-FLAGGED", "Reserved spectra with a drift flag", EXPLORATORY, "/resrerun/flagged", "count"),
    ("R-RESX-COVERAGE-SHIFT", "Reserved minus control coverage (measured), graded-drift re-run", EXPLORATORY, "/resrerun/shift/R1_coverage", "shift"),
    ("R-RESX-STATES-SHIFT", "Reserved minus control selection states (measured), graded-drift re-run", EXPLORATORY, "/resrerun/shift/R2_selection_state", "shift"),
    ("R-RESX-INVALID-SHIFT", "Reserved minus control DataInvalid (measured), graded-drift re-run", EXPLORATORY, "/resrerun/shift/R3_data_invalid", "shift"),
    ("R-RESX-COVERAGE-MH", "Reserved minus control coverage, Mantel–Haenszel, graded-drift re-run", EXPLORATORY, "/resrerun/strat/R1_coverage/mantel_haenszel", "shift"),
    ("R-CAL-CHAIN", "Chain floor of the standards, largest over the three calibrations (%)", EXPLORATORY, "/window/chain_percent", "scalar", "{:.1f} %"),
    ("R-T7C-CLASS", "Laboratory cells calibrated, chain-floor accuracy, class match", EXPLORATORY, "/window/t7_chain/class", "fraction"),
    ("R-T7C-CANONICAL", "Laboratory cells calibrated, chain-floor accuracy, canonical topology", EXPLORATORY, "/window/t7_chain/canonical", "fraction"),
    ("R-T7C-TOP5", "Laboratory cells calibrated, chain-floor accuracy, class among the five best", EXPLORATORY, "/window/t7_chain/top5", "fraction"),
    ("R-T7C-FALSE", "Laboratory cells calibrated, chain-floor accuracy, selection states on a wrong class", EXPLORATORY, "/window/t7_chain/false_certainty", "fraction"),
    ("R-T7C-NOISEFREE", "Laboratory cells calibrated, chain-floor accuracy, noise-free flags", EXPLORATORY, "/window/t7_chain/noise_free", "fraction"),
    ("R-T7C-AICC-CLASS", "Laboratory cells calibrated, chain-floor accuracy in the error model only, class match", EXPLORATORY, "/window/t7_chain_aicc/class", "fraction"),
    ("R-T7C-NOISE-CLASS", "Laboratory cells calibrated, noise-floor accuracy, class match", EXPLORATORY, "/window/t7_noise/class", "fraction"),
    ("R-T7C-NOISE-FALSE", "Laboratory cells calibrated, noise-floor accuracy, selection states on a wrong class", EXPLORATORY, "/window/t7_noise/false_certainty", "fraction"),
    ("R-T7R-NOISE-CLASS", "Laboratory cells without calibration, noise-floor accuracy, class match", EXPLORATORY, "/window/t7_raw_noise/class", "fraction"),
    ("R-T7R-NOISE-FALSE", "Laboratory cells without calibration, noise-floor accuracy, selection states on a wrong class", EXPLORATORY, "/window/t7_raw_noise/false_certainty", "fraction"),
    ("R-D12-CLASS", "Public dummy cells D1+D2, noise-floor accuracy, class match", EXPLORATORY, "/window/public_noise/class", "fraction"),
    ("R-D12-TOP5", "Public dummy cells D1+D2, noise-floor accuracy, class among the five best", EXPLORATORY, "/window/public_noise/top5", "fraction"),
    ("R-D12-FALSE", "Public dummy cells D1+D2, noise-floor accuracy, selection states on a wrong class", EXPLORATORY, "/window/public_noise/false_certainty", "fraction"),
    ("R-L-CLASS", "Laboratory RC networks L1–L3, noise-floor accuracy, class match", EXPLORATORY, "/window/earlier_noise/class", "fraction"),
    ("R-L-TOP5", "Laboratory RC networks L1–L3, noise-floor accuracy, class among the five best", EXPLORATORY, "/window/earlier_noise/top5", "fraction"),
    ("R-L-FALSE", "Laboratory RC networks L1–L3, noise-floor accuracy, selection states on a wrong class", EXPLORATORY, "/window/earlier_noise/false_certainty", "fraction"),
    ("R-LL-CLASS", "Laboratory LC networks L4–L5, noise-floor accuracy, class match", EXPLORATORY, "/window/inductive_noise/class", "fraction"),
    ("R-LL-FALSE", "Laboratory LC networks L4–L5, noise-floor accuracy, selection states on a wrong class", EXPLORATORY, "/window/inductive_noise/false_certainty", "fraction"),
    ("R-LL-DEFAULT-FALSE", "Laboratory LC networks L4–L5, default configuration, selection states on a wrong class", EXPLORATORY, "/window/inductive_default/false_certainty", "fraction"),
    ("R-T7C-DEFAULT-CLASS", "Laboratory cells calibrated, default 0.3 % accuracy, class match", EXPLORATORY, "/window/t7_fixture_default/class", "fraction"),
    ("R-M9N-A-TOP1", "M9 panel a, noise-floor accuracy, top-1 truth", EXPLORATORY, "/m9rule/a/top1", "fraction"),
    ("R-M9N-B-TOP1", "M9 panel b, noise-floor accuracy, top-1 truth", EXPLORATORY, "/m9rule/b/top1", "fraction"),
    ("R-AW-RATIO-MIN", "Smallest ratio of the built circuit's residual to the Lin-KK residual, calibrated laboratory cells", EXPLORATORY, "/window/ratio_min", "scalar", "{:.1f}"),
    ("R-AW-RATIO", "Largest ratio of the built circuit's residual to the Lin-KK residual, calibrated laboratory cells", EXPLORATORY, "/window/ratio_max", "scalar", "{:.1f}"),
    ("R-FK-CAL-MIN", "Laboratory cells calibrated, noise-floor rule, fewest class matches over factors 2 to 7", EXPLORATORY, "/factor/cal_min", "fraction"),
    ("R-FK-CAL-LONO", "Laboratory cells calibrated, noise-floor rule with the factor chosen leaving each network out, class match", EXPLORATORY, "/factor/cal_lono", "fraction"),
    ("R-FK-RAW-LONO", "Laboratory cells without calibration, factor chosen leaving each network out, class match", EXPLORATORY, "/factor/raw_lono", "fraction"),
    ("R-FK-LC-K4-FALSE", "Laboratory networks L1–L5, noise-floor rule with factor 4, selection states on a wrong class", EXPLORATORY, "/factor/earlier_k4_false", "fraction"),
    ("R-S3R-TOP1", "S3R replicate, in-library Kramers–Kronig-consistent spectra, top-1 truth", REPLICATE, "/s3r/top1", "rate"),
    ("R-S3R-RESOLVED", "S3R replicate, commitments correct", REPLICATE, "/s3r/resolved", "rate"),
    ("R-S3R-OOL", "S3R replicate, out-of-library false certainty", REPLICATE, "/s3r/ool", "rate"),
    ("R-RC-ENGINE-COV", "S3R, engine commitments over the Kramers–Kronig-consistent spectra", REPLICATE, "/riskcov/engine_cov", "fraction"),
    ("R-RC-ENGINE-RISK", "S3R, wrong engine commitments", REPLICATE, "/riskcov/engine_risk", "fraction"),
    ("R-RC-NAIVE-COV", "S3R, naive commitments (plain-AICc gap at least 4)", REPLICATE, "/riskcov/naive_cov", "fraction"),
    ("R-RC-NAIVE-RISK", "S3R, wrong naive commitments (plain-AICc gap at least 4)", REPLICATE, "/riskcov/naive_risk", "fraction"),
    ("R-E1X-ENGINE", "E1, circuits AutoEIS can express, EIS-Infer exact topology", "external comparison", "/e1sub/engine", "fraction"),
    ("R-E1X-AUTOEIS", "E1, circuits AutoEIS can express, AutoEIS exact topology", "external comparison", "/e1sub/autoeis", "fraction"),
    ("R-E1X-AUTOEIS-CLASS", "E1, circuits AutoEIS can express, AutoEIS class", "external comparison", "/e1sub/autoeis_class", "fraction"),
    ("R-E1-AICC", "E1, plain AICc over a fixed list fitted by impedance.py, exact topology", "external comparison", "/aicc/exact", "fraction"),
    ("R-SENS-TOP1-MIN", "S3R, fewest top-1 truths over the effective-fraction floor 0.1–0.4 and identifiability ratio 0.25–1.0", REPLICATE, "/sens/top1_min", "fraction"),
    ("R-SENS-TOP1-MAX", "S3R, most top-1 truths over the effective-fraction floor 0.1–0.4 and identifiability ratio 0.25–1.0", REPLICATE, "/sens/top1_max", "fraction"),
    ("R-SENS-PREC-MIN", "S3R, lowest share of correct commitments over the same constants", REPLICATE, "/sens/prec_min", "fraction"),
    ("R-SENS-PREC-MAX", "S3R, highest share of correct commitments over the same constants", REPLICATE, "/sens/prec_max", "fraction"),
    ("R-SENS-PARS2", "S3R, parsimony window 2, top-1 truth", REPLICATE, "/sens/pars2", "fraction"),
    ("R-SENS-PARS16", "S3R, parsimony window 16, top-1 truth", REPLICATE, "/sens/pars16", "fraction"),
    ("R-SENS-OOL", "S3R, out-of-library false certainty, largest over every variant", REPLICATE, "/sens/ool_max", "fraction"),
    ("R-T7EQ", "Test-7 reports of the paper engine identical to the frozen opening, except timing", "equivalence", "/t7eq/identical", "fraction"),
    ("R-VAL-PROD", "Measured corpus, DataInvalid at the production thresholds (re-evaluated)", DESCRIPTIVE, "/validity/prod", "rate"),
    ("R-VAL-MIN", "Measured corpus, DataInvalid, lowest over the threshold grid", DESCRIPTIVE, "/validity/min", "rate"),
    ("R-VAL-MAX", "Measured corpus, DataInvalid, highest over the threshold grid", DESCRIPTIVE, "/validity/max", "rate"),
    ("R-VAL-KK20", "Measured corpus, Lin-KK failures with the threshold raised from 5 % to 20 %", DESCRIPTIVE, "/validity/kk20", "rate"),
    ("R-QF-STATES-FULL", "Measured corpus, full mode, selection states", DESCRIPTIVE, "/qvf/states_full", "rate"),
    ("R-QF-STATES-QUICK", "Measured corpus, quick mode, selection states (same spectra)", DESCRIPTIVE, "/qvf/states_quick", "rate"),
    ("R-QF-COVERAGE-FULL", "Measured corpus, full mode, coverage", DESCRIPTIVE, "/qvf/coverage_full", "rate"),
    ("R-QF-STATE-AGREE", "Measured corpus, same validity or selection state in quick and full mode", DESCRIPTIVE, "/qvf/state_agree", "rate"),
    ("R-QF-RESOLVED-AGREE", "Measured corpus, same answer to whether a selection state is reached", DESCRIPTIVE, "/qvf/resolved_agree", "rate"),
    ("R-QF-SELECTED-AGREE", "Measured corpus, same selected circuit where both modes reach a selection state", DESCRIPTIVE, "/qvf/selected_agree", "rate"),
    ("R-T9-FIRST-INVALID", "Test 9, first opening (frozen engine), spectra DataInvalid", BLIND, "/t9/first_invalid", "fraction"),
    ("R-T9-CONF-INVALID", "Test 9, confirmation (graded drift), spectra DataInvalid", DEV, "/t9/conf_invalid", "fraction"),
    ("R-T9-CONF-T1", "Test 9, confirmation, diffusion element selected (T1, ferricyanide spectra)", DEV, "/t9/conf_t1", "fraction"),
    ("R-T9-GC-DIFF", "Test 9 post hoc, GC at 110 mV, diffusion element selected", DEV, "/t9/gc_diff", "fraction"),
    ("R-T9-GC-TOP5", "Test 9 post hoc, GC at 110 mV, diffusion element among the five best", DEV, "/t9/gc_top5", "fraction"),
    ("R-T9-AU-DIFF", "Test 9 post hoc, Au at 110 mV, diffusion element selected", DEV, "/t9/au_diff", "fraction"),
    ("R-T9-AU-TOP5", "Test 9 post hoc, Au at 110 mV, diffusion element among the five best", DEV, "/t9/au_top5", "fraction"),
    ("R-T9-SLOPE", "Test 9 post hoc, GC at 110 mV, slope of ln Z_diff(1 Hz) against ln c", DEV, "/t9/slope", "scalar", "{:.2f}"),
    ("R-T9-SLOPE-SE", "Test 9 post hoc, standard error of that slope", DEV, "/t9/slope_se", "scalar", "{:.2f}"),
    ("R-T9-SLOPE-N", "Test 9 post hoc, spectra in that slope", DEV, "/t9/slope_n", "count"),
    ("R-T9-COMMIT", "Test 9 post hoc subset, spectra with a commitment", DEV, "/t9/commitments", "fraction"),
    ("R-T8P-N", "Test 8P, spectra analysed (groups A and D)", BLIND, "/t8p/n", "count"),
    ("R-T8P-G", "Test 8P, gated RC spectra (group A)", BLIND, "/t8p/g", "count"),
    ("R-T8P-Q1", "Test 8P, noise-floor rule, built class selected, group A", BLIND, "/t8p/q1", "fraction"),
    ("R-T8P-Q1-LOW", "Test 8P, noise-floor rule, Wilson 95 % lower bound of Q1", BLIND, "/t8p/q1_low", "scalar", "{:.3f}"),
    ("R-T8P-Q2", "Test 8P, noise-floor rule, built class among the five best, group A", BLIND, "/t8p/q2", "fraction"),
    ("R-T8P-Q3", "Test 8P, noise-floor rule, wrong commitments, groups A and D", BLIND, "/t8p/q3", "fraction"),
    ("R-T8P-Q5", "Test 8P, noise-floor rule, Warburg element selected, ferri/ferrocyanide spectra", BLIND, "/t8p/q5", "fraction"),
    ("R-T8P-COMMIT", "Test 8P, noise-floor rule, spectra with a selection state", BLIND, "/t8p/committed", "fraction"),
    ("R-T8P-UDC", "Test 8P, noise-floor rule, built class selected, Gamry UDC4 spectra", BLIND, "/t8p/udc", "fraction"),
    ("R-T8P-DEF-Q1", "Test 8P, default configuration, built class selected, group A", BLIND, "/t8p/def_q1", "fraction"),
    ("R-T8P-DEF-Q3", "Test 8P, default configuration, wrong commitments, groups A and D", BLIND, "/t8p/def_q3", "fraction"),
    ("R-T8P-DEF-Q5", "Test 8P, default configuration, Warburg element selected, ferri/ferrocyanide spectra", BLIND, "/t8p/def_q5", "fraction"),
    ("R-T8P-RULE-MIN", "Test 8P, smallest declared accuracy of the rule on the ferri/ferrocyanide spectra (%)", BLIND, "/t8p/d_level_min", "scalar", "{:.0f} %"),
    ("R-T8P-RULE-MAX", "Test 8P, largest declared accuracy of the rule on the ferri/ferrocyanide spectra (%)", BLIND, "/t8p/d_level_max", "scalar", "{:.0f} %"),
    ("R-AW-T7C-LOW", "Smallest declared accuracy of the sweep at which every calibrated laboratory spectrum matches (%)", EXPLORATORY, "/window/t7_all_from_percent", "scalar", "{:.0f} %"),
    ("R-T8P-FLOOR", "Test 8P, RC spectra (group A) whose rule accuracy is the 1 % minimum", BLIND, "/t8p/at_floor", "fraction"),
    ("R-T8P-FERRI-KK-MIN", "Test 8P, smallest Lin-KK relative residual of the ferri/ferrocyanide spectra (%)", BLIND, "/t8p/d_kk_min", "scalar", "{:.0f} %"),
    ("R-T8P-FERRI-KK-MAX", "Test 8P, largest Lin-KK relative residual of the ferri/ferrocyanide spectra (%)", BLIND, "/t8p/d_kk_max", "scalar", "{:.0f} %"),
    ("R-E1-AUTOEIS-CPE", "E1, AutoEIS exact topology counting a CPE in place of a capacitor as a match", "external comparison", "/e1cpe/autoeis", "fraction"),
    ("R-E1-ENGINE-CPE", "E1, EIS-Infer exact topology counting a CPE in place of a capacitor as a match", "external comparison", "/e1cpe/engine", "fraction"),
    ("R-T7-ALL-CLASS", "Test 7, top-1 class match over every network (all 33 sweeps)", PROSPECTIVE, "/t7all/class", "fraction"),
    ("R-E1NF-ANSWERED", "E1, AutoEIS without its plausibility filter, answered", "external comparison", "/e1cfg/nofilter/answered", "fraction"),
    ("R-E1NF-EXACT", "E1, AutoEIS without its plausibility filter, exact topology", "external comparison", "/e1cfg/nofilter/exact", "fraction"),
    ("R-E1NF-CLASS", "E1, AutoEIS without its plausibility filter, time-constant class", "external comparison", "/e1cfg/nofilter/class", "fraction"),
    ("R-E1NF-SECONDS", "E1, AutoEIS without its plausibility filter, median wall time per spectrum (s)", "external comparison", "/e1cfg/nofilter/median_seconds", "scalar", "{:.0f}"),
    ("R-E1IT-ANSWERED", "E1, AutoEIS with 100 generation iterations, answered", "external comparison", "/e1cfg/iters100/answered", "fraction"),
    ("R-E1IT-EXACT", "E1, AutoEIS with 100 generation iterations, exact topology", "external comparison", "/e1cfg/iters100/exact", "fraction"),
    ("R-E1IT-CLASS", "E1, AutoEIS with 100 generation iterations, time-constant class", "external comparison", "/e1cfg/iters100/class", "fraction"),
    ("R-E1IT-SECONDS", "E1, AutoEIS with 100 generation iterations, median wall time per spectrum (s)", "external comparison", "/e1cfg/iters100/median_seconds", "scalar", "{:.0f}"),
    ("R-E1-AUTOEIS-HOURS", "E1, AutoEIS documented configuration, total wall time over the 80 spectra (h)", "external comparison", "/e1cfg/doc/hours", "scalar", "{:.0f}"),
    ("R-E1NF-HOURS", "E1, AutoEIS without its plausibility filter, total wall time (h)", "external comparison", "/e1cfg/nofilter/hours", "scalar", "{:.0f}"),
    ("R-E1IT-HOURS", "E1, AutoEIS with 100 generation iterations, total wall time (h)", "external comparison", "/e1cfg/iters100/hours", "scalar", "{:.0f}"),
    ("R-PNI-N", "Seed-42 reports in ParametersNotIdentifiable on S3, ST3 and test 7", DESCRIPTIVE, "/pni/only_exponent_near_one/denominator", "scalar", "{:.0f}"),
    ("R-PNI-ONLY-N1", "ParametersNotIdentifiable reports whose only undetermined parameter is a CPE exponent of 0.95 or more", DESCRIPTIVE, "/pni/only_exponent_near_one/numerator", "scalar", "{:.0f}"),
    ("R-PNI-WITH-N1", "ParametersNotIdentifiable reports with a CPE exponent of 0.95 or more among several undetermined parameters", DESCRIPTIVE, "/pni/exponent_near_one_among_others/numerator", "scalar", "{:.0f}"),
    ("R-T7AE-ANSWERED", "Test 7 post hoc, AutoEIS returned a circuit", EXPLORATORY, "/t7ae/summary/autoeis_answered", "fraction"),
    ("R-T7AE-EXACT", "Test 7 post hoc, AutoEIS circuit equal to the built network", EXPLORATORY, "/t7ae/summary/autoeis_exact", "fraction"),
    ("R-T7AE-CLASS", "Test 7 post hoc, AutoEIS circuit with the built number of time constants", EXPLORATORY, "/t7ae/summary/autoeis_class", "fraction"),
    ("R-T7AE-ENGINE-EXACT", "Test 7 post hoc, engine seed-42 selection equal to the built network", EXPLORATORY, "/t7ae/summary/engine_exact", "fraction"),
    ("R-T7AE-ENGINE-CLASS", "Test 7 post hoc, engine seed-42 selection with the built number of time constants", EXPLORATORY, "/t7ae/summary/engine_class", "fraction"),
    ("R-T7AE-GENERATED", "Test 7 post hoc, built network among the circuits AutoEIS generated", EXPLORATORY, "/t7ae/summary/truth_generated", "fraction"),
    ("R-T7AE-SECONDS", "Test 7 post hoc, AutoEIS median wall time per sweep (s)", EXPLORATORY, "/t7ae/summary/autoeis_median_seconds", "scalar", "{:.0f}"),
    ("R-T7AE-HOURS", "Test 7 post hoc, AutoEIS total wall time over the 33 sweeps (h)", EXPLORATORY, "/t7ae/summary/autoeis_total_hours", "scalar", "{:.0f}"),
    ("R-T7AE-ENGINE-SECONDS", "Test 7, engine median wall time per sweep and seed, full mode (s)", EXPLORATORY, "/t7ae/summary/engine_median_seconds", "scalar", "{:.0f}"),
    ("R-E1-ENGINE-SECONDS", "E1, EIS-Infer median wall time per spectrum, full mode (s)", "external comparison", "/e1cfg/engine/median_seconds", "scalar", "{:.1f}"),
    ("R-E1-ENGINE-MINUTES", "E1, EIS-Infer total wall time over the 80 spectra (min)", "external comparison", "/e1cfg/engine/minutes", "scalar", "{:.0f}"),
    ("R-ST3-COMMIT-SAME", "ST3, other seeds committing to the circuit a single-seed commitment named (seed pairs)", DESCRIPTIVE, "/cstab/ST3/same_commitment", "rate"),
    ("R-ST3-COMMIT-ALL", "ST3, spectra with a commitment on which every seed committed to the same circuit", DESCRIPTIVE, "/cstab/ST3/every_seed_same_commitment", "fraction"),
    ("R-T7-COMMIT-SAME", "Test 7, other seeds committing to the circuit a single-seed commitment named (seed pairs)", PROSPECTIVE, "/cstab/T7/same_commitment", "fraction"),
    ("R-CHAT-TOP1", "S3R, profile threshold scaled by ĉ (post hoc), top-1 truth", REPLICATE, "/chat/chat/top1", "fraction"),
    ("R-CHAT-RESOLVED", "S3R, profile threshold scaled by ĉ (post hoc), commitments correct", REPLICATE, "/chat/chat/resolved", "fraction"),
    ("R-CHAT-WRONG", "S3R, profile threshold scaled by ĉ (post hoc), wrong commitments", REPLICATE, "/chat/chat/wrong", "count"),
    ("R-CHAT-OOL", "S3R, profile threshold scaled by ĉ (post hoc), out-of-library false certainty", REPLICATE, "/chat/chat/ool", "fraction"),
    ("R-CHAT-BASE-RESOLVED", "S3R, paired default rerun of the ĉ analysis, commitments correct", REPLICATE, "/chat/default/resolved", "fraction"),
    ("R-CORPUS-STABLE", "Measured corpus, quick mode, stable selections among the selection states", DESCRIPTIVE, "/qvf/stable_of_states", "fraction"),
    ("R-CORPUS-BATTERY", "Measured corpus, spectra of battery datasets", DESCRIPTIVE, "/qvf/battery_share", "fraction"),
    # Analyses of the internal review of 2026-12-11 (stored reports and post hoc reruns).
    ("R-T7S-Q1", "Test 7, gated spectra, class match requiring the built number of series resistors", PROSPECTIVE, "/review/t7s/gated/class_strict", "fraction"),
    ("R-T7S-Q2", "Test 7, gated spectra, strict class among the five best", PROSPECTIVE, "/review/t7s/gated/top5_strict", "fraction"),
    ("R-T7S-ALL", "Test 7, all sweeps, strict class match", PROSPECTIVE, "/review/t7s/all/class_strict", "fraction"),
    ("R-T7S-WRONG", "Test 7, commitments to a wrong strict class (all sweeps)", PROSPECTIVE, "/review/t7s/all/wrong_commitment_strict", "fraction"),
    ("R-T7S-R0-MIN", "Test 7, smallest fitted series resistance of a match by the series-resistor allowance (Ω)", PROSPECTIVE, "/review/t7s/r0_min", "scalar", "{:.2f} Ω"),
    ("R-T7S-R0-MAX", "Test 7, largest fitted series resistance of a match by the series-resistor allowance (Ω)", PROSPECTIVE, "/review/t7s/r0_max", "scalar", "{:.2f} Ω"),
    ("R-T7CS-CLASS", "Laboratory cells calibrated, chain-floor accuracy, strict class match", EXPLORATORY, "/review/t7cs/class_strict", "fraction"),
    ("R-T7CS-WRONG", "Laboratory cells calibrated, chain-floor accuracy, commitments to a wrong strict class", EXPLORATORY, "/review/t7cs/wrong_strict", "fraction"),
    ("R-T7CS-R0-MIN", "Calibrated cells, smallest fitted series resistance of a match by the series-resistor allowance (Ω)", EXPLORATORY, "/review/t7cs/r0_min", "scalar", "{:.2f} Ω"),
    ("R-T7CS-R0-MAX", "Calibrated cells, largest fitted series resistance of a match by the series-resistor allowance (Ω)", EXPLORATORY, "/review/t7cs/r0_max", "scalar", "{:.2f} Ω"),
    ("R-T7NS-CLASS", "Laboratory cells calibrated, noise-floor accuracy, strict class match", EXPLORATORY, "/review/t7ns/class_strict", "fraction"),
    ("R-T7RS-CLASS", "Laboratory cells without calibration, noise-floor accuracy, strict class match", EXPLORATORY, "/review/t7rs/class_strict", "fraction"),
    ("R-CALF-S1", "Calibrated cells, fixture S1 at its own chain floor, class match", EXPLORATORY, "/review/calf/S1/class", "fraction"),
    ("R-CALF-S2", "Calibrated cells, fixture S2 at its own chain floor, class match", EXPLORATORY, "/review/calf/S2/class", "fraction"),
    ("R-CALF-S3", "Calibrated cells, fixture S3 at its own chain floor, class match", EXPLORATORY, "/review/calf/S3/class", "fraction"),
    ("R-CALF-S1-FLOOR", "Chain floor of fixture S1, the fixture used in the reanalysis (%)", EXPLORATORY, "/review/calf/S1/floor", "scalar", "{:.2f} %"),
    ("R-CALF-FALSE", "Calibrated cells, fixtures S1–S3 at their own floors, commitments to a wrong class (all three)", EXPLORATORY, "/review/calf/false", "fraction"),
    ("R-CPE-ABOVE", "Stored runs (S3, ST3, M3, U3, M9, test 7), selected circuits with a CPE exponent above 1", DESCRIPTIVE, "/review/cpe/above", "fraction"),
    ("R-CPE-COMMIT", "Selected circuits with a CPE exponent above 1 that ended in a commitment", DESCRIPTIVE, "/review/cpe/committed", "fraction"),
    ("R-CPE-T7", "Test 7, selected circuits with a CPE exponent above 1", PROSPECTIVE, "/review/cpe/t7", "fraction"),
    ("R-CL-T7", "Test 7, networks matched in the majority of their sweeps", PROSPECTIVE, "/review/cl/t7", "fraction"),
    ("R-CL-T7C", "Calibrated cells, chain-floor accuracy, networks matched in every sweep", EXPLORATORY, "/review/cl/t7c", "fraction"),
    ("R-CL-T8P", "Test 8P, noise-floor rule, RC devices matched in the majority of their sweeps", BLIND, "/review/cl/t8p", "fraction"),
    ("R-CL-T8P-DEF", "Test 8P, default configuration, RC devices with a wrong commitment", BLIND, "/review/cl/t8p_def_wrong", "fraction"),
    ("R-S3X-RANDOM-TOP1", "S3 rerun with the random split (control of the extrapolation), top-1 truth", DEV, "/review/s3x/random-log-frequency/top1", "fraction"),
    ("R-S3X-HIGH-TOP1", "S3 with the highest 20 % of the frequencies held out, top-1 truth", DEV, "/review/s3x/high-tail/top1", "fraction"),
    ("R-S3X-LOW-TOP1", "S3 with the lowest 20 % of the frequencies held out, top-1 truth", DEV, "/review/s3x/low-tail/top1", "fraction"),
    ("R-S3X-HIGH-CORRECT", "S3 high-tail split, correct commitments", DEV, "/review/s3x/high-tail/correct", "fraction"),
    ("R-S3X-LOW-CORRECT", "S3 low-tail split, correct commitments", DEV, "/review/s3x/low-tail/correct", "fraction"),
    ("R-S3X-HIGH-OOL", "S3 high-tail split, out-of-library spectra with a commitment", DEV, "/review/s3x/high-tail/ool", "fraction"),
    ("R-S3X-LOW-OOL", "S3 low-tail split, out-of-library spectra with a commitment", DEV, "/review/s3x/low-tail/ool", "fraction"),
    ("R-S3X-RANDOM-PU", "S3 random split, PredictionUnstable", DEV, "/review/s3x/random-log-frequency/unstable", "fraction"),
    ("R-S3X-HIGH-PU", "S3 high-tail split, PredictionUnstable", DEV, "/review/s3x/high-tail/unstable", "fraction"),
    ("R-S3X-LOW-PU", "S3 low-tail split, PredictionUnstable", DEV, "/review/s3x/low-tail/unstable", "fraction"),
    ("R-M9-OZA-TOP1", "M9 panel a, Orazem error structure, generating circuit selected", DEV, "/review/m9n/orazem-a/exact", "fraction"),
    ("R-M9-OZA-CLASS", "M9 panel a, Orazem error structure, class match (series inductance and CPE as C accepted)", DEV, "/review/m9n/orazem-a/class", "fraction"),
    ("R-M9-OZA-COMMIT", "M9 panel a, Orazem error structure, spectra with a commitment", DEV, "/review/m9n/orazem-a/committed", "fraction"),
    ("R-M9-OZA-WRONG", "M9 panel a, Orazem error structure, commitments to a wrong class", DEV, "/review/m9n/orazem-a/wrong_commitment", "fraction"),
    ("R-M9-OZB-TOP1", "M9 panel b, Orazem error structure, generating circuit selected", DEV, "/review/m9n/orazem-b/exact", "fraction"),
    ("R-M9-OZB-CLASS", "M9 panel b, Orazem error structure, class match (series inductance and CPE as C accepted)", DEV, "/review/m9n/orazem-b/class", "fraction"),
    ("R-M9-OZB-COMMIT", "M9 panel b, Orazem error structure, spectra with a commitment", DEV, "/review/m9n/orazem-b/committed", "fraction"),
    ("R-M9-OZB-WRONG", "M9 panel b, Orazem error structure, commitments to a wrong class", DEV, "/review/m9n/orazem-b/wrong_commitment", "fraction"),
    ("R-M9-OZCA-TOP1", "M9 panel a, Orazem error structure through the laboratory chain, generating circuit selected", DEV, "/review/m9n/orazem-chain-a/exact", "fraction"),
    ("R-M9-OZCA-CLASS", "M9 panel a, Orazem error structure through the laboratory chain, class match (series inductance and CPE as C accepted)", DEV, "/review/m9n/orazem-chain-a/class", "fraction"),
    ("R-M9-OZCA-COMMIT", "M9 panel a, Orazem error structure through the laboratory chain, spectra with a commitment", DEV, "/review/m9n/orazem-chain-a/committed", "fraction"),
    ("R-M9-OZCA-WRONG", "M9 panel a, Orazem error structure through the laboratory chain, commitments to a wrong class", DEV, "/review/m9n/orazem-chain-a/wrong_commitment", "fraction"),
    ("R-M9-OZCB-TOP1", "M9 panel b, Orazem error structure through the laboratory chain, generating circuit selected", DEV, "/review/m9n/orazem-chain-b/exact", "fraction"),
    ("R-M9-OZCB-CLASS", "M9 panel b, Orazem error structure through the laboratory chain, class match (series inductance and CPE as C accepted)", DEV, "/review/m9n/orazem-chain-b/class", "fraction"),
    ("R-M9-OZCB-COMMIT", "M9 panel b, Orazem error structure through the laboratory chain, spectra with a commitment", DEV, "/review/m9n/orazem-chain-b/committed", "fraction"),
    ("R-M9-OZCB-WRONG", "M9 panel b, Orazem error structure through the laboratory chain, commitments to a wrong class", DEV, "/review/m9n/orazem-chain-b/wrong_commitment", "fraction"),
    ("R-M9-OZRA-TOP1", "M9 panel a, through the laboratory chain, noise-floor accuracy rule, generating circuit selected", DEV, "/review/m9n/chain-rule-a/exact", "fraction"),
    ("R-M9-OZRA-CLASS", "M9 panel a, through the laboratory chain, noise-floor accuracy rule, class match (series inductance and CPE as C accepted)", DEV, "/review/m9n/chain-rule-a/class", "fraction"),
    ("R-M9-OZRA-COMMIT", "M9 panel a, through the laboratory chain, noise-floor accuracy rule, spectra with a commitment", DEV, "/review/m9n/chain-rule-a/committed", "fraction"),
    ("R-M9-OZRA-WRONG", "M9 panel a, through the laboratory chain, noise-floor accuracy rule, commitments to a wrong class", DEV, "/review/m9n/chain-rule-a/wrong_commitment", "fraction"),
    ("R-M9-OZRB-TOP1", "M9 panel b, through the laboratory chain, noise-floor accuracy rule, generating circuit selected", DEV, "/review/m9n/chain-rule-b/exact", "fraction"),
    ("R-M9-OZRB-CLASS", "M9 panel b, through the laboratory chain, noise-floor accuracy rule, class match (series inductance and CPE as C accepted)", DEV, "/review/m9n/chain-rule-b/class", "fraction"),
    ("R-M9-OZRB-COMMIT", "M9 panel b, through the laboratory chain, noise-floor accuracy rule, spectra with a commitment", DEV, "/review/m9n/chain-rule-b/committed", "fraction"),
    ("R-M9-OZRB-WRONG", "M9 panel b, through the laboratory chain, noise-floor accuracy rule, commitments to a wrong class", DEV, "/review/m9n/chain-rule-b/wrong_commitment", "fraction"),
    ("R-M9-PROPA-COMMIT", "M9 panel a, proportional noise, spectra with a commitment", DEV, "/review/m9n/proportional-a/committed", "fraction"),
    ("R-M9-PROPA-WRONG", "M9 panel a, proportional noise, commitments to a wrong class", DEV, "/review/m9n/proportional-a/wrong_commitment", "fraction"),
    ("R-M9-PROPB-COMMIT", "M9 panel b, proportional noise, spectra with a commitment", DEV, "/review/m9n/proportional-b/committed", "fraction"),
    ("R-M9-PROPB-WRONG", "M9 panel b, proportional noise, commitments to a wrong class", DEV, "/review/m9n/proportional-b/wrong_commitment", "fraction"),
    ("R-RES-N-RESERVED", "Reserved spectra of the measured datasets with a control (stratified analysis)", PROSPECTIVE, "/review/strat_n/reserved", "count"),
    ("R-RES-N-CONTROL", "Control spectra of the measured datasets (stratified analysis)", DEV, "/review/strat_n/control", "count"),
    ("R-RES-STATES-MH", "Reserved minus control selection states, Mantel–Haenszel over datasets", PROSPECTIVE, "/review/strat/R2_selection_state/mantel_haenszel", "shift"),
    ("R-RES-STATES-BOOT", "Reserved minus control selection states, bootstrap over datasets", PROSPECTIVE, "/review/strat/R2_selection_state/dataset_bootstrap", "shift"),
    ("R-RES-COVERAGE-MH", "Reserved minus control coverage, Mantel–Haenszel over datasets", PROSPECTIVE, "/review/strat/R1_coverage/mantel_haenszel", "shift"),
    ("R-RES-COVERAGE-BOOT", "Reserved minus control coverage, bootstrap over datasets", PROSPECTIVE, "/review/strat/R1_coverage/dataset_bootstrap", "shift"),
    ("R-E1R-ENGINE", "E1, EIS-Infer, reduced form up to a response-equivalent form", "external comparison", "/review/e1r/engine/reduced_equivalent", "fraction"),
    ("R-E1R-AUTOEIS", "E1, AutoEIS documented, reduced form up to a response-equivalent form", "external comparison", "/review/e1r/autoeis_documented/reduced_equivalent", "fraction"),
    ("R-E1R-ENGINE-C", "E1, EIS-Infer, reduced form, CPE read as a capacitor in both circuits", "external comparison", "/review/e1r/engine/reduced_cpe_as_c", "fraction"),
    ("R-E1R-AUTOEIS-C", "E1, AutoEIS documented, reduced form, CPE read as a capacitor in both circuits", "external comparison", "/review/e1r/autoeis_documented/reduced_cpe_as_c", "fraction"),
    ("R-AB-LIST-PLAIN", "E1 ablation, fixed list of 29 circuits, engine optimizer, plain AICc, exact", "external comparison", "/review/ab/list-plain", "fraction"),
    ("R-AB-LIST-PARS", "E1 ablation, fixed list, parsimony rule, no correlation factor, exact", "external comparison", "/review/ab/list-parsimony", "fraction"),
    ("R-AB-LIST-DEFAULT", "E1 ablation, fixed list, default ranking, exact", "external comparison", "/review/ab/list-default", "fraction"),
    ("R-AB-LIB-PLAIN", "E1 ablation, full candidate generation, plain AICc, exact", "external comparison", "/review/ab/library-plain", "fraction"),
    ("R-S3-CLASS", "S3, in-library consistent spectra, class match of the dummy cells", DEV, "/review/syn/S3/class", "rate"),
    ("R-M9A-CLASS", "M9 panel a, class match of the dummy cells", DEV, "/review/syn/M9A/class", "rate"),
    ("R-M9B-CLASS", "M9 panel b, class match of the dummy cells", DEV, "/review/syn/M9B/class", "rate"),
    ("R-M9A-TOP5", "M9 panel a, generating circuit among the five best", DEV, "/review/syn/M9A/top5", "rate"),
    ("R-M9B-TOP5", "M9 panel b, generating circuit among the five best", DEV, "/review/syn/M9B/top5", "rate"),
    ("R-M9A-FITTED", "M9 panel a, generating circuit among the fitted candidates", DEV, "/review/syn/M9A/fitted", "fraction"),
    ("R-ST3-CONSENSUS", "ST3, seed-42 commitments kept by a majority consensus over six seeds", DESCRIPTIVE, "/review/cons", "fraction"),
]


def _frac(numerator: int, denominator: int) -> dict:
    return {"numerator": numerator, "denominator": denominator}


def _load(key: str) -> dict:
    return json.loads((ROOT / CALIBRATED_SOURCES[key]).read_text(encoding="utf-8"))


def factor_block() -> dict:
    arms = _load("factor")["arms"]
    cal, raw, earlier = arms["lab-calibrated"], arms["lab-raw"], arms["lab-earlier"]
    return {"cal_min": _frac(min(v["class"] for k, v in cal["factors"].items() if 2 <= float(k) <= 7), cal["n"]),
            "cal_lono": _frac(cal["leave_one_network_out"]["class"], cal["n"]),
            "raw_lono": _frac(raw["leave_one_network_out"]["class"], raw["n"]),
            "earlier_k4_false": _frac(earlier["factors"]["4"]["false_certainty"], earlier["n"])}


def s3r_block() -> dict:
    e = _load("s3r")["endpoints"]
    return {"top1": _frac(e["E1"]["candidate_top1_truth"], e["E1"]["population"]),
            "resolved": _frac(e["E3"]["correct"], e["E3"]["resolved"]),
            "ool": _frac(e["E4"]["resolved"], e["E4"]["population"])}


def riskcov_block() -> dict:
    d = _load("riskcov")
    engine, naive = d["engine"]["production"], d["naive_aicc_gap"]["4"]
    return {"engine_cov": _frac(*engine["coverage"]), "engine_risk": _frac(*engine["risk"]),
            "naive_cov": _frac(*naive["coverage"]), "naive_risk": _frac(*naive["risk"])}


def e1sub_block() -> dict:
    import re
    rows = [r for r in _load("e1sub") if not re.search(r"(W|Wo|Ws|G)\d", r["truth"])]
    return {"engine": _frac(sum(r["engine_exact"] for r in rows), len(rows)),
            "autoeis": _frac(sum(r["autoeis_exact"] for r in rows), len(rows)),
            "autoeis_class": _frac(sum(r["autoeis_class"] for r in rows), len(rows))}


def aicc_block() -> dict:
    summary = _load("aicc")["summary"]["all"]
    return {"exact": _frac(summary["exact"], summary["n"])}


def sens_block() -> dict:
    v = _load("sens")["variants"]
    core = [v[k]["endpoints"] for k in v if not k.startswith("parsimony")]
    top1 = [(e["E1"]["candidate_top1_truth"], e["E1"]["population"]) for e in core]
    prec = sorted(((e["E3"]["correct"], e["E3"]["resolved"]) for e in core), key=lambda t: t[0] / t[1])
    e1 = lambda name: _frac(v[name]["endpoints"]["E1"]["candidate_top1_truth"], v[name]["endpoints"]["E1"]["population"])  # noqa: E731
    ool = max(((x["endpoints"]["E4"]["resolved"], x["endpoints"]["E4"]["population"]) for x in v.values()))
    return {"top1_min": _frac(*min(top1)), "top1_max": _frac(*max(top1)),
            "prec_min": _frac(*prec[0]), "prec_max": _frac(*prec[-1]),
            "pars2": e1("parsimony-2"), "pars16": e1("parsimony-16"), "ool_max": _frac(*ool)}


def e1cfg_block() -> dict:
    """The three AutoEIS configurations of E1 and the run times of both tools."""
    out = {}
    for label, key in (("doc", "e1sub"), ("nofilter", "e1nf"), ("iters100", "e1it")):
        rows = _load(key)
        n = len(rows)
        seconds = [r["autoeis_seconds"] for r in rows]
        out[label] = {"answered": _frac(sum(bool(r["autoeis"]) for r in rows), n),
                      "exact": _frac(sum(r["autoeis_exact"] for r in rows), n),
                      "class": _frac(sum(r["autoeis_class"] for r in rows), n),
                      "median_seconds": statistics.median(seconds),
                      "hours": sum(seconds) / 3600}
    rows = _load("e1sub")
    engine = [r["engine_seconds"] for r in rows]
    out["engine"] = {"median_seconds": statistics.median(engine), "minutes": sum(engine) / 60}
    return out


def chat_block() -> dict:
    """S3R with the profile threshold scaled by ĉ (post hoc), and its paired default rerun."""
    v = _load("chat")["variants"]
    out = {}
    for name, label in (("default", "default"), ("profile-chat", "chat")):
        e = v[name]["endpoints"]
        out[label] = {"top1": _frac(e["E1"]["candidate_top1_truth"], e["E1"]["population"]),
                      "resolved": _frac(e["E3"]["correct"], e["E3"]["resolved"]),
                      "wrong": e["E3"]["resolved"] - e["E3"]["correct"],
                      "ool": _frac(e["E4"]["resolved"], e["E4"]["population"])}
    return out


def validity_block() -> dict:
    d = _load("validity")
    n = d["spectra"] - d["errors"]
    grid = d["grid"]
    return {"prod": _frac(d["reevaluated_at_production"], n), "min": _frac(min(g["invalid"] for g in grid), n),
            "max": _frac(max(g["invalid"] for g in grid), n), "kk20": _frac(d["kk_fail_at"]["0.2"], n)}


def qvf_block() -> dict:
    d = _load("qvf")
    n, a, t = d["paired"], d["agreement"], d["selection_state_transitions"]
    return {"states_full": _frac(d["full"]["states"], n), "states_quick": _frac(d["quick"]["states"], n),
            "coverage_full": _frac(d["full"]["coverage"], n), "state_agree": _frac(a["state"], n),
            "resolved_agree": _frac(t["quick_and_full"] + t["neither"], n),
            "selected_agree": _frac(a["selected_when_both_states"], t["quick_and_full"]),
            "stable_of_states": _frac(d["quick"]["state_counts"]["stable_selection"], d["quick"]["states"]),
            "battery_share": _frac(d["by_sector"]["batteries"]["quick"]["n"], n)}


def e1cpe_block() -> dict:
    """Exact topology on E1 when a CPE in place of a capacitor counts as a
    match: a CPE with an exponent near one is a capacitor, and AutoEIS
    generates CPEs rather than capacitors."""
    import re
    sys.path.insert(0, str(ROOT / "scripts"))
    from evaluation.reports import canonical

    rows = _load("e1sub")
    as_cpe = lambda e: re.sub(r"(?<![A-Za-z])C(?=\d)", "CPE", e)  # noqa: E731
    exact = lambda tool: sum(bool(r[tool]) and canonical(as_cpe(r[tool])) == canonical(as_cpe(r["truth"]))  # noqa: E731
                             for r in rows)
    return {tool: _frac(exact(tool), len(rows)) for tool in ("autoeis", "engine")}


def t9_block() -> dict:
    """Test 9: first opening (frozen engine), confirmation (graded drift), post hoc subset."""
    first = json.loads((ROOT / "paper/evidence/test-9/result.json").read_text(encoding="utf-8"))
    conf = json.loads((ROOT / "paper/evidence/test-9/confirmation.json").read_text(encoding="utf-8"))
    sub = json.loads((ROOT / "paper/evidence/test-9/posthoc-subset.json").read_text(encoding="utf-8"))
    invalid = lambda doc: _frac(sum(r["default"]["state"] == "data_invalid" for r in doc["rows"]), len(doc["rows"]))
    pair = lambda v: _frac(v[0], v[1])
    return {"first_invalid": invalid(first), "conf_invalid": invalid(conf),
            "conf_t1": _frac(conf["default"]["T1"]["k"], conf["default"]["T1"]["n"]) if isinstance(conf["default"].get("T1"), dict) else None,
            "gc_diff": pair(sub["diffusion_selected"]["GC"]), "gc_top5": pair(sub["diffusion_top5"]["GC"]),
            "au_diff": pair(sub["diffusion_selected"]["Au"]), "au_top5": pair(sub["diffusion_top5"]["Au"]),
            "slope": sub["gc_slope_ln_zdiff_ln_c"]["slope"], "slope_se": sub["gc_slope_ln_zdiff_ln_c"]["standard_error"],
            "slope_n": sub["gc_slope_ln_zdiff_ln_c"]["n"],
            "commitments": _frac(sub["commitments"], len(sub["rows"]) + len(sub["blanks"]))}


def t8p_block() -> dict:
    d = _load("t8p")
    r, f = d["rule_runs"], d["default_runs"]
    levels = [100 * row["rule_level"] for row in d["rows"] if row["group"] == "D"]
    kk = [100 * row["default"]["linkk_rms"] for row in d["rows"] if row["group"] == "D"]
    group_a = [row for row in d["rows"] if row["group"] == "A"]
    udc = d["by_source"]["rule"]["P1"]
    return {"n": d["n"], "g": r["G"], "q1": _frac(r["Q1"]["k"], r["Q1"]["n"]), "q1_low": r["Q1"]["wilson_lower"],
            "q2": _frac(r["Q2"]["k"], r["Q2"]["n"]), "q3": _frac(r["Q3"]["wrong"], r["Q3"]["n"]),
            "q5": _frac(r["Q5"]["k"], r["Q5"]["n"]), "committed": _frac(r["committed"], d["n"]),
            "udc": _frac(udc["class"], udc["n"]), "def_q1": _frac(f["Q1"]["k"], f["Q1"]["n"]),
            "def_q3": _frac(f["Q3"]["wrong"], f["Q3"]["n"]), "def_q5": _frac(f["Q5"]["k"], f["Q5"]["n"]),
            "d_level_min": min(levels), "d_level_max": max(levels),
            "d_kk_min": min(kk), "d_kk_max": max(kk),
            "at_floor": _frac(sum(row["rule_level"] <= d["rule"]["minimum"] + 1e-12 for row in group_a), len(group_a))}


def review_block() -> dict:
    """Analyses of the internal review of 2026-12-11, read from their evidence files."""
    (strict, calf, cpe, cluster, strat, e1r, ablation, synth, cstab, s3x, m9n) = (
        json.loads((ROOT / path).read_text(encoding="utf-8")) for path in CALIBRATED_SOURCES["review"])
    post = strict["post_hoc_rules"]
    chain = post["lab-calibrated/chain_rule"]
    arms = calf["arms"]
    tot = cpe["total"]
    above = sum(v["above_one"] for v in cpe["sets"].values())
    t8 = cluster["test8p_rule"]
    return {
        "t7s": {"gated": {k: _frac(v, strict["gated"]["n"]) for k, v in strict["gated"].items() if k != "n"},
                "all": {k: _frac(v, strict["all"]["n"]) for k, v in strict["all"].items() if k != "n"},
                "r0_min": strict["changed_series_resistor_ohm"][0], "r0_max": strict["changed_series_resistor_ohm"][1]},
        "t7cs": {"class_strict": _frac(chain["class_strict"], chain["n"]),
                 "wrong_strict": _frac(chain["wrong_commitment_strict"], chain["commitments"]),
                 "r0_min": chain["series_resistor_ohm"][0], "r0_max": chain["series_resistor_ohm"][1]},
        "t7ns": {"class_strict": _frac(post["lab-calibrated/noise_rule"]["class_strict"], post["lab-calibrated/noise_rule"]["n"])},
        "t7rs": {"class_strict": _frac(post["lab-raw/noise_rule"]["class_strict"], post["lab-raw/noise_rule"]["n"])},
        "calf": {**{name: {"class": _frac(a["class"], a["n"]), "floor": 100 * a["chain_floor"]} for name, a in arms.items()},
                 "false": _frac(sum(a["false_certainty"] for a in arms.values()), sum(a["n"] for a in arms.values()))},
        "cpe": {"above": _frac(tot["above_one"], tot["reports"]), "committed": _frac(tot["above_one_committed"], above),
                "t7": _frac(cpe["sets"]["T7"]["above_one"], cpe["sets"]["T7"]["reports"])},
        "cl": {"t7": _frac(cluster["test7_default"]["clusters_majority_class"], cluster["test7_default"]["clusters"]),
               "t7c": _frac(cluster["lab-calibrated/chain_rule"]["clusters_all_class"], cluster["lab-calibrated/chain_rule"]["clusters"]),
               "t8p": _frac(t8["clusters_majority_class"], t8["clusters"]),
               "t8p_def_wrong": _frac(cluster["test8p_default"]["clusters_with_wrong_commitment"], cluster["test8p_default"]["clusters"])},
        "strat": strat["endpoints"],
        "strat_n": {"reserved": strat["reserved_n"], "control": strat["control_n"]},
        "e1r": {tool: {k: _frac(v, e1r["n"]) for k, v in scores.items()} for tool, scores in e1r["tools"].items()},
        "ab": {name: _frac(v["exact"], v["n"]) for name, v in ablation["summary"].items()},
        "syn": {name: {k: _frac(v, block["n"]) for k, v in block.items() if k != "n"} for name, block in synth.items()},
        "cons": _frac(cstab["ST3"]["seed42_commitments_kept_by_consensus"], cstab["ST3"]["seed42_commitments"]),
        "s3x": {name: {"top1": _frac(b["E1"]["candidate_top1_truth"], b["E1"]["population"]),
                       "correct": _frac(b["E3"]["correct"], b["E3"]["resolved"]),
                       "ool": _frac(b["E4"]["resolved"], b["E4"]["population"]),
                       "unstable": _frac(b["states"].get("prediction_unstable", 0), sum(b["states"].values())),
                       "held_out": 100 * b["held_out_rmse_median"]}
                for name, b in s3x["summary"].items()},
        "m9n": {name: {k: _frac(v, a["committed"] if k == "wrong_commitment" else a["n"]) for k, v in a.items() if k not in ("n", "rows")}
                for name, a in m9n["arms"].items()},
    }


def resrerun_block() -> dict:
    """Reserved partition re-run with the graded-drift engine (post hoc)."""
    results, strat, drift = (json.loads((ROOT / f).read_text(encoding="utf-8")) for f in CALIBRATED_SOURCES["resrerun"])
    return {"flagged": drift["drift_flagged_by_input_set"]["reserved"]["drift"],
            "shift": results["measured"]["shift"], "strat": strat["endpoints"]}


def calibrated_document() -> dict:
    """Numerator/denominator pairs of the declared-accuracy evidence."""
    window = json.loads((ROOT / CALIBRATED_SOURCES["window"]).read_text(encoding="utf-8"))
    rows = window["rows"]
    keys = ("class", "canonical", "top5", "false_certainty", "noise_free")

    def counts(arms, rule, keep=lambda row: True):
        selected = [r[rule] for r in rows if r["arm"] in arms and rule in r and keep(r)]
        return {key: {"numerator": sum(bool(r[key]) for r in selected), "denominator": len(selected)} for key in keys}

    for r in rows:
        r["default"] = r["levels"].get("0.003", {})
    calibrated = [r for r in rows if r["arm"] == "lab-calibrated"]
    ratios = [min(v["built_rmse"] for v in r["levels"].values() if v["built_rmse"] is not None) / r["linkk_rms"]
              for r in calibrated if any(v["built_rmse"] is not None for v in r["levels"].values())]
    block = window["arms"]["lab-calibrated"]
    complete = [float(level) for level, k in block["class"].items() if k == block["n"]]
    return {"window": {
        "chain_percent": 100 * window["chain_floor"],
        "t7_chain": counts({"lab-calibrated"}, "chain_rule"),
        "t7_chain_aicc": counts({"lab-calibrated"}, "chain_rule_aicc"),
        "t7_noise": counts({"lab-calibrated"}, "noise_rule"),
        "t7_fixture_default": counts({"lab-calibrated"}, "default"),
        "t7_raw_noise": counts({"lab-raw"}, "noise_rule"),
        "public_noise": counts({"public-randles", "public-beaunier"}, "noise_rule"),
        "earlier_noise": counts({"lab-earlier"}, "noise_rule", lambda r: "L" not in r["built"]),
        "inductive_noise": counts({"lab-earlier"}, "noise_rule", lambda r: "L" in r["built"]),
        "inductive_default": counts({"lab-earlier"}, "default", lambda r: "L" in r["built"]),
        "ratio_min": min(ratios),
        "ratio_max": max(ratios),
        "t7_all_from_percent": 100 * min(complete) if complete else float("nan"),
    },
        "factor": factor_block(),
        "s3r": s3r_block(),
        "riskcov": riskcov_block(),
        "e1sub": e1sub_block(),
        "aicc": aicc_block(),
        "sens": sens_block(),
        "chat": chat_block(),
        "e1cfg": e1cfg_block(),
        "cstab": _load("cstab"),
        "t7ae": _load("t7ae"),
        "pni": _load("pni"),
        "t7eq": {"identical": _frac(_load("t7eq")["reports"] - len(_load("t7eq")["differing_reports"]), _load("t7eq")["reports"])},
        "validity": validity_block(),
        "qvf": qvf_block(),
        "t8p": t8p_block(),
        "t9": t9_block(),
        "e1cpe": e1cpe_block(),
        "review": review_block(),
        "resrerun": resrerun_block(),
        "t7all": {"class": _frac(sum(bool(r["top1_class"]) for r in _load("t7all")["rows"]), len(_load("t7all")["rows"]))},
        "m9rule": {name: {"top1": {"numerator": panel["rule_top1"], "denominator": panel["n"]}}
                   for name, panel in json.loads((ROOT / CALIBRATED_SOURCES["m9rule"]).read_text(encoding="utf-8"))["panels"].items()},
    }


def resolve(document, pointer: str):
    node = document
    for token in pointer.strip("/").split("/"):
        node = node[token]
    return node


def grouped(value: int) -> str:
    return f"{value:,}".replace(",", " ") if value >= 10000 else str(value)


def wilson(k: int, n: int) -> dict:
    p = k / n
    centre = (p + Z95 ** 2 / (2 * n)) / (1 + Z95 ** 2 / n)
    half = Z95 * math.sqrt(p * (1 - p) / n + Z95 ** 2 / (4 * n * n)) / (1 + Z95 ** 2 / n)
    return {"low": max(0.0, centre - half), "high": min(1.0, centre + half)}


def entry(identifier, label, scope, pointer, kind, fmt=None, document=None) -> dict:
    node = resolve(document, pointer)
    out = {"id": identifier, "label": label, "kind": kind, "scope": scope, "status": "certified", "notes": ""}
    if kind in ("rate", "fraction"):
        k, n = node["numerator"], node["denominator"]
        fraction = f"{grouped(k)}/{grouped(n)}"
        out.update(value=k / n, numerator=k, denominator=n, rate=k / n, unit="fraction")
        if kind == "rate":
            ci = wilson(k, n)
            display = f"{100 * k / n:.1f} % ({fraction})"
            out.update(ci95=ci, display=display,
                       display_ci=f"{display}; 95 % CI {100 * ci['low']:.1f}–{100 * ci['high']:.1f}")
        else:
            out.update(display=fraction)
    elif kind == "count":
        out.update(value=int(node), unit="count", display=grouped(int(node)))
    elif kind == "scalar":
        text = fmt.format(float(node))
        # A leading minus is the typographic minus sign, as in the shifts; exponents keep theirs.
        out.update(value=float(node), unit="", display="\u2212" + text[1:] if text.startswith("-") else text)
    elif kind == "shift":
        d, (lo, hi) = node["difference"], node["ci95"]
        sign = lambda x: f"{100 * x:+.1f}".replace("-", "−")  # noqa: E731
        out.update(value=d, ci95={"low": lo, "high": hi}, unit="fraction",
                   display=f"{sign(d)} pp", display_ci=f"{sign(d)} pp (95 % CI {sign(lo)} to {sign(hi)})")
    out["source"] = {"files": [SUMMARY], "json_pointers": [pointer], "script": "scripts/paper/registry_build.py",
                     "engine_commit": engine_for(pointer, ENGINE_COMMIT), "generated_at": GENERATED_AT}
    return out


USED_IN = ("paper/MANUSCRIPT.md", "paper/SUPPLEMENT.md")


def used_in(identifier: str) -> list[str]:
    found = []
    for relative in USED_IN:
        path = ROOT / relative
        if path.exists() and "{{" + identifier in path.read_text(encoding="utf-8"):
            found.append(relative)
    return found


def build() -> dict:
    document = json.loads((ROOT / SUMMARY).read_text(encoding="utf-8"))
    spec = SPEC + (CORPUS_SPEC if "corpus" in document else [])
    entries = []
    for item in spec:
        record = entry(*item, document=document)
        record["used_in"] = used_in(record["id"])
        entries.append(record)
    calibrated = calibrated_document()
    for item in CALIBRATED_SPEC:
        record = entry(*item, document=calibrated)
        source = CALIBRATED_SOURCES[item[3].strip("/").split("/")[0]]
        record["source"].update(files=source if isinstance(source, list) else [source], engine_commit=engine_for(item[3], CALIBRATED_ENGINE))
        record["derivation"] = ("counted over the per-spectrum rows of the source by "
                                "scripts/paper/registry_build.py::calibrated_document")
        record["used_in"] = used_in(record["id"])
        entries.append(record)
    lock = ROOT / "Cargo.lock"
    return {
        "schema_version": "2.0",
        "release": (f"engine {DRIFT_ENGINE} ({CALIBRATED_ENGINE} with graded drift); each entry's source.engine_commit "
                    f"names the build that produced it; build {ENGINE_COMMIT} ran the prospective evaluations"),
        "note": "Every value is computed from the paper evidence; do not edit by hand.",
        "entries": entries,
        "generated_from": {"engine_commit": DRIFT_ENGINE, "environment_lock": "Cargo.lock",
                           "environment_lock_sha256": hashlib.sha256(lock.read_bytes()).hexdigest(),
                           "generated_at": GENERATED_AT, "generator": "scripts/paper/registry_build.py"},
    }


def final_numbers(payload: dict) -> str:
    lines = ["# Final numbers", "",
             f"Index of `paper/results_registry.json` (engine `{CALIBRATED_ENGINE}`); generated by "
             "`scripts/paper/registry_build.py`.", "",
             "| id | label | value | scope |", "| --- | --- | --- | --- |"]
    for record in payload["entries"]:
        lines.append(f"| {record['id']} | {record['label']} | {record.get('display_ci', record['display'])} | {record['scope']} |")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    payload = build()
    text = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    index = final_numbers(payload)
    if args.check:
        current = REGISTRY.read_text(encoding="utf-8") if REGISTRY.exists() else ""
        if text != current or index != FINAL_NUMBERS.read_text(encoding="utf-8"):
            print("stale registry: run scripts/paper/registry_build.py --write", file=sys.stderr)
            return 1
        print(f"registry current ({len(payload['entries'])} entries)")
        return 0
    REGISTRY.write_text(text, encoding="utf-8")
    FINAL_NUMBERS.write_text(index, encoding="utf-8")
    print(f"wrote {len(payload['entries'])} entries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
