//! Integration tests of the candidate generator (external-validation
//! finding 4: the Gerischer and the bounded-diffusion families).

use eis_core::{Circuit, Point, Spectrum};
use eis_fit::drt::{drt, DrtConfig, DrtMethod, DrtPeak, DrtReport};
use eis_pipeline::candidates::{generate_candidates, CandidateOptions};

fn grid(points: usize, low: f64, high: f64) -> Vec<f64> {
    let ratio = (high / low).powf(1.0 / (points - 1) as f64);
    (0..points)
        .map(|index| low * ratio.powi(index as i32))
        .collect()
}

fn synthetic(code: &str, parameters: &[f64]) -> Spectrum {
    let circuit: Circuit = code.parse().expect("valid expression");
    let points = grid(41, 1e-2, 1e5)
        .into_iter()
        .map(|frequency| {
            let z = circuit.impedance(frequency, parameters);
            Point {
                frequency_hz: frequency,
                z_re: z.re,
                z_im: z.im,
            }
        })
        .collect::<Vec<_>>();
    Spectrum::new(points).expect("valid spectrum")
}

fn codes_for(spectrum: &Spectrum) -> Vec<String> {
    let report = drt(spectrum, &DrtConfig::default()).expect("drt");
    generate_candidates(
        spectrum,
        &report,
        None,
        &CandidateOptions {
            max_candidates: 64,
            ..CandidateOptions::default()
        },
    )
    .into_iter()
    .map(|candidate| candidate.circuit.code)
    .collect()
}

#[test]
fn a_series_finite_warburg_adds_ws_and_gerischer() {
    // Frozen `ws_series`: a bounded diffusion without an arc.
    let spectrum = synthetic("R0-Ws1", &[5.0, 50.0, 0.05]);
    let codes = codes_for(&spectrum);
    assert!(codes.iter().any(|code| code == "R0-Ws1"), "{codes:?}");
    assert!(codes.iter().any(|code| code == "R0-G1"), "{codes:?}");
}

#[test]
fn a_series_gerischer_adds_both_bounded_families() {
    // Frozen `gerischer`.
    let spectrum = synthetic("R0-G1", &[5.0, 30.0, 0.01]);
    let codes = codes_for(&spectrum);
    assert!(codes.iter().any(|code| code == "R0-G1"), "{codes:?}");
    assert!(codes.iter().any(|code| code == "R0-Ws1"), "{codes:?}");
}

#[test]
fn the_batterydev_rc_g_g_is_generated_when_blocking() {
    // BatteryDEV `RC-G-G`: `p(R0,C0)-G1-G2`.
    let spectrum = synthetic("p(R0,C0)-G1-G2", &[200.0, 1e-4, 50.0, 0.05, 80.0, 0.5]);
    let codes = codes_for(&spectrum);
    assert!(
        codes.iter().any(|code| code == "p(R0,C0)-G1-G2"),
        "{codes:?}"
    );
}

#[test]
fn arc_bounded_diffusion_families_are_generated() {
    // Frozen `randles_ws` and `randles_no_c`.
    let randles_ws = synthetic("R0-p(R1,CPE1)-Ws1", &[5.0, 100.0, 1e-3, 0.8, 50.0, 0.1]);
    let codes = codes_for(&randles_ws);
    assert!(
        codes.iter().any(|code| code == "R0-p(R1,CPE1)-Ws1"),
        "{codes:?}"
    );
    let randles_no_c = synthetic("R0-p(R1,W1)", &[5.0, 100.0, 50.0]);
    let codes = codes_for(&randles_no_c);
    assert!(codes.iter().any(|code| code == "R0-p(R1,W1)"), "{codes:?}");
}

#[test]
fn a_clean_arc_keeps_its_family_first() {
    let spectrum = synthetic("R0-p(R1,CPE1)", &[5.0, 100.0, 1e-3, 0.8]);
    let codes = codes_for(&spectrum);
    // The matching heuristic stays first; the always-proposed bounded
    // diffusion families follow (the AICc ranking decides among them).
    assert_eq!(codes.first().map(String::as_str), Some("R0-p(R1,CPE1)"));
    for expected in ["R0-Ws1", "R0-G1", "R0-p(R1,CPE1)-Ws1", "R0-p(R1,W1)"] {
        assert!(
            codes.iter().any(|code| code == expected),
            "{expected} missing: {codes:?}"
        );
    }
}

#[test]
fn an_inductive_two_arc_spectrum_proposes_the_researcher_variants() {
    // The researcher circuits of the real banks: galeotti
    // and leonardi fit `L0-R0-2ZARC-W`, NREL fits the Denso-style
    // `L0-R0-2RC-Wo-C`. The DRT under-resolves the second arc on part of
    // the real spectra, so the gate is the inductance alone.
    let spectrum = synthetic(
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1",
        &[1e-7, 0.05, 0.02, 0.5, 0.6, 0.01, 0.9, 0.8, 2e-3],
    );
    let codes = codes_for(&spectrum);
    for expected in [
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1",
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)-Wo1",
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)-Ws1",
        "L0-R0-p(R1,C1)-p(R2,C2)-Wo1-C3",
    ] {
        assert!(
            codes.iter().any(|code| code == expected),
            "{expected} missing: {codes:?}"
        );
    }
}

#[test]
fn a_corrosion_spectrum_proposes_the_canonical_corrosion_ecms() {
    // The canonical corrosion ECMs of the Bayesian sets:
    // a CPE in series inside a parallel branch and a nested parallel
    // chain. Without these entries their recovery was 0 %.
    let spectrum = synthetic(
        "R0-p(CPE1,R1-p(CPE2,R2-CPE3))",
        &[150.0, 1e8, 0.9, 3e5, 8e6, 0.95, 1e5, 1e4, 0.5],
    );
    let codes = codes_for(&spectrum);
    for expected in ["p(CPE1,CPE2-R0)-R1", "R0-p(CPE1,R1-p(CPE2,R2-CPE3))"] {
        assert!(
            codes.iter().any(|code| code == expected),
            "{expected} missing: {codes:?}"
        );
    }
}

#[test]
fn the_quick_budget_keeps_the_specific_researcher_circuits() {
    // the budget is a priority cut. In Quick the pool exceeds the
    // budget, and the specific shapes (appended last) must survive anyway.
    let spectrum = synthetic(
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1",
        &[1e-7, 0.05, 0.02, 0.5, 0.6, 0.01, 0.9, 0.8, 2e-3],
    );
    let report = drt(&spectrum, &DrtConfig::default()).expect("drt");
    let candidates = generate_candidates(
        &spectrum,
        &report,
        None,
        &CandidateOptions {
            max_candidates: 4,
            structural_search: false,
            ..CandidateOptions::default()
        },
    );
    let codes = candidates
        .iter()
        .map(|candidate| candidate.circuit.code.as_str())
        .collect::<Vec<_>>();
    for expected in [
        "L0-R0-p(R1,CPE1)",
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)",
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)",
        "p(R0,C0)-p(R1,C1)-p(R2,CPE2)-p(R3,CPE3)",
        "p(CPE1,CPE2-R0)-R1",
        "R0-p(CPE1,R1-p(CPE2,R2-CPE3))",
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1",
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)-Wo1",
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)-Ws1",
        "L0-R0-p(R1,C1)-p(R2,C2)-Wo1-C3",
    ] {
        assert!(codes.contains(&expected), "{expected} missing: {codes:?}");
    }
}

#[test]
fn a_batterydev_l_family_proposes_the_plain_inductive_variants() {
    // BatteryDEV `L-R-RCPE-RCPE` (docs/DATA.md): the DRT misses
    // the inductance on most of these spectra (`Z'' > 0` fires on only
    // 30 %), so the plain inductive shapes are always proposed, and the
    // mixed `RC-RC-RCPE-RCPE` label is always present too.
    let spectrum = synthetic(
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)",
        &[1e-7, 5.0, 100.0, 1e-3, 0.8, 80.0, 1e-2, 0.9],
    );
    let codes = codes_for(&spectrum);
    for expected in [
        "L0-R0-p(R1,CPE1)",
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)",
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)",
        "p(R0,C0)-p(R1,C1)-p(R2,CPE2)-p(R3,CPE3)",
    ] {
        assert!(
            codes.iter().any(|code| code == expected),
            "{expected} missing: {codes:?}"
        );
    }
}

/// A DRT report with a controlled number of resolved peaks.
fn drt_with_peaks(count: usize) -> DrtReport {
    let peaks = (1..=count)
        .map(|index| {
            let tau_s = 10f64.powi(index as i32);
            DrtPeak {
                tau_s,
                frequency_hz: 1.0 / (std::f64::consts::TAU * tau_s),
                amplitude: 10.0,
                width_decades: 0.5,
                persistence: 0.9,
                amplitude_std: 0.1,
            }
        })
        .collect();
    DrtReport {
        method: DrtMethod::default(),
        tau_s: Vec::new(),
        gamma: Vec::new(),
        regularization: 1e-6,
        regularization_grid: Vec::new(),
        residual_rms: 0.01,
        polarization_resistance_ohm: 10.0 * count as f64,
        series_resistance_ohm: 1.0,
        inductance_h: 0.0,
        inductive: false,
        peaks,
        discarded_peaks: Vec::new(),
        warnings: Vec::new(),
    }
}

fn codes_for_report(
    spectrum: &Spectrum,
    report: &DrtReport,
    options: &CandidateOptions,
) -> Vec<String> {
    generate_candidates(spectrum, report, None, options)
        .into_iter()
        .map(|candidate| candidate.circuit.code)
        .collect()
}

#[test]
fn the_enumeration_covers_one_more_arc_only_where_the_drt_is_blind() {
    // The DRT under-resolves (it reports nothing on a quarter of the
    // corpus), so where it is blind the enumeration proposes one arc more
    // than the DRT suggests; where it resolved something, its point
    // estimate is trusted (the extra arcs would compete with a
    // well-resolved spectrum's own topology, the design notes).
    let spectrum = synthetic("R0-p(R1,CPE1)", &[5.0, 100.0, 1e-3, 0.8]);
    let options = CandidateOptions {
        max_candidates: 64,
        structural_search: true,
        ..CandidateOptions::default()
    };
    let codes = codes_for_report(&spectrum, &drt_with_peaks(0), &options);
    assert!(
        codes
            .iter()
            .any(|code| code == "R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)"),
        "the three-arc chain is missing: {codes:?}"
    );
    let codes = codes_for_report(&spectrum, &drt_with_peaks(2), &options);
    assert!(
        codes
            .iter()
            .any(|code| code == "R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)"),
        "the three-arc chain is missing: {codes:?}"
    );
    assert!(
        !codes
            .iter()
            .any(|code| { code == "R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)-p(R4,CPE4)" }),
        "the four-arc chain must not compete with a resolved spectrum: {codes:?}"
    );
}

#[test]
fn the_generic_tier_survives_a_tight_budget_where_the_drt_is_blind() {
    // The structural enumeration is the only generic source of topologies;
    // a prefix cut used to remove it first.
    let spectrum = synthetic("R0-p(R1,CPE1)", &[5.0, 100.0, 1e-3, 0.8]);
    let tight = CandidateOptions {
        max_candidates: 1,
        structural_search: true,
        ..CandidateOptions::default()
    };
    let candidates = generate_candidates(&spectrum, &drt_with_peaks(0), None, &tight);
    let generic = candidates
        .iter()
        .filter(|candidate| {
            candidate
                .sources
                .iter()
                .any(|source| source == "structural")
        })
        .count();
    let codes = candidates
        .iter()
        .map(|candidate| candidate.circuit.code.clone())
        .collect::<Vec<_>>();
    assert!(generic > 0, "the generic tier was cut away: {codes:?}");
}

#[test]
fn the_generic_tier_is_reserved_where_the_drt_resolved_peaks_too() {
    // The reserved slice is global: the v24c restriction (the slice spent
    // only where the DRT is blind) was a compensation for an *unordered*
    // enumeration. The pre-rank orders it by the evidence, so the slice
    // buys a supported topology everywhere.
    let spectrum = synthetic(
        "R0-p(R1,CPE1)-p(R2,CPE2)",
        &[5.0, 100.0, 1e-3, 0.8, 50.0, 2e-4, 0.85],
    );
    let tight = CandidateOptions {
        max_candidates: 1,
        structural_search: true,
        ..CandidateOptions::default()
    };
    let candidates = generate_candidates(&spectrum, &drt_with_peaks(2), None, &tight);
    let generic = candidates
        .iter()
        .filter(|candidate| {
            candidate
                .sources
                .iter()
                .any(|source| source == "structural")
        })
        .count();
    assert!(
        generic > 0,
        "the generic tier was cut away where the DRT resolved peaks"
    );
}

#[test]
fn the_structural_entries_are_pre_ranked_by_the_drt_evidence() {
    // The order decides which of the enumerated shapes survive the budget
    // cut: the arc count closest to the DRT's in-band peaks first, the
    // diffusion tails last, the CPE before the ideal capacitor
    //.
    let spectrum = synthetic(
        "R0-p(R1,CPE1)-p(R2,CPE2)",
        &[5.0, 100.0, 1e-3, 0.8, 50.0, 2e-4, 0.85],
    );
    let options = CandidateOptions {
        max_candidates: 64,
        structural_search: true,
        ..CandidateOptions::default()
    };
    let candidates = generate_candidates(&spectrum, &drt_with_peaks(2), None, &options);
    let structural = candidates
        .iter()
        .filter(|candidate| {
            candidate
                .sources
                .iter()
                .any(|source| source == "structural")
        })
        .map(|candidate| candidate.name.clone())
        .collect::<Vec<_>>();
    let position = |name: &str| structural.iter().position(|entry| entry == name);
    let two_arc_cpe = position("struct_2cpe");
    let three_arc_cpe = position("struct_3cpe");
    if let (Some(two), Some(three)) = (two_arc_cpe, three_arc_cpe) {
        assert!(
            two < three,
            "the two-arc shape (the DRT's own count) must come first: {structural:?}"
        );
    }
    if let Some(tail) = position("struct_2cpew") {
        if let Some(two) = two_arc_cpe {
            assert!(
                two < tail,
                "the diffusion tail must come last: {structural:?}"
            );
        }
    }
}

#[test]
fn disabling_the_heuristic_source_removes_the_generic_zarc() {
    // B4 ablation: the generic `zarc` is proposed only by the heuristic
    // tier, so disabling that source must remove it while the literature
    // and structural tiers keep working.
    let spectrum = synthetic("R0-p(R1,CPE1)", &[5.0, 100.0, 1e-3, 0.8]);
    let report = drt(&spectrum, &DrtConfig::default()).expect("drt");
    let candidates = generate_candidates(
        &spectrum,
        &report,
        None,
        &CandidateOptions {
            max_candidates: 64,
            disabled_sources: vec!["heuristic".to_string()],
            ..CandidateOptions::default()
        },
    );
    let codes = candidates
        .iter()
        .map(|candidate| candidate.circuit.code.as_str())
        .collect::<Vec<_>>();
    assert!(
        candidates
            .iter()
            .all(|candidate| !candidate.sources.iter().any(|source| source == "heuristic")),
        "a heuristic source survived: {codes:?}"
    );
}

#[test]
fn a_low_frequency_inductive_loop_adds_the_adsorption_shape() {
    // Armstrong-type adsorbed intermediate: the loop sits near 0.02 Hz.
    let spectrum = synthetic(
        "R0-p(CPE1,R1-p(R2,L1))",
        &[10.0, 1e-5, 0.9, 50.0, 100.0, 1e3],
    );
    let codes = codes_for(&spectrum);
    assert!(
        codes.iter().any(|code| code == "R0-p(CPE1,R1-p(R2,L1))"),
        "{codes:?}"
    );
    // A purely capacitive Randles spectrum does not get it, but always gets
    // the two-arc finite-diffusion cell circuit.
    let capacitive = synthetic("R0-p(R1,CPE1)-Wo1", &[5.0, 20.0, 1e-4, 0.9, 30.0, 10.0]);
    let codes = codes_for(&capacitive);
    assert!(!codes.iter().any(|code| code.contains("L1")), "{codes:?}");
    assert!(
        codes
            .iter()
            .any(|code| code == "R0-p(R1,CPE1)-p(R2,CPE2)-Wo1"),
        "{codes:?}"
    );
}

#[test]
fn the_ideal_two_arc_network_keeps_a_slot_only_at_instrument_accuracy() {
    // A DRT without peaks (a GOhm coating) leaves the ideal network to the
    // structural enumeration, which a tight budget cuts; the
    // instrument-accuracy mode reserves a slot for it.
    let spectrum = synthetic("R0-p(R1,CPE1)", &[5.0, 100.0, 1e-3, 0.8]);
    let ideal = "R0-p(R1,C1)-p(R2,C2)";
    let tight = CandidateOptions {
        max_candidates: 1,
        ideal_variants: false,
        ..CandidateOptions::default()
    };
    let default = codes_for_report(&spectrum, &drt_with_peaks(0), &tight);
    assert!(!default.iter().any(|code| code == ideal), "{default:?}");
    let accuracy = CandidateOptions {
        ideal_two_arc: true,
        ..tight
    };
    let codes = codes_for_report(&spectrum, &drt_with_peaks(0), &accuracy);
    assert!(codes.iter().any(|code| code == ideal), "{codes:?}");
}

#[test]
fn a_parallel_resonance_proposes_the_coil_networks() {
    // A coil (winding resistance 50 Ohm, 0.1 H) in parallel with 1 uF:
    // inductive below the 503 Hz resonance, capacitive above it. The
    // lowest-frequency fifth of the grid is almost resistive, so only the
    // resonance gate fires.
    let spectrum = synthetic("R0-p(C1,R1-L1)", &[25.0, 1e-6, 50.0, 0.1]);
    let codes = codes_for(&spectrum);
    for code in [
        "R0-p(C1,R1-L1)",
        "R0-p(C1,R1-L1,R2)",
        "R0-p(C1,R1-L1)-p(R2,C2)",
    ] {
        assert!(
            codes.iter().any(|item| item == code),
            "{code} missing: {codes:?}"
        );
    }
    // A cable inductance gives the opposite order (capacitive below,
    // inductive above) and does not get the coil networks.
    let cable = synthetic("L0-R0-p(R1,C1)", &[1e-5, 5.0, 100.0, 1e-4]);
    let codes = codes_for(&cable);
    assert!(
        !codes.iter().any(|code| code.contains("R1-L1")),
        "{codes:?}"
    );
}

#[test]
fn the_ideal_networks_are_proposed_beside_their_cpe_forms() {
    let spectrum = synthetic("p(R1,C1)-p(R2,C2)", &[1e3, 1e-6, 1e4, 1e-5]);
    let codes = codes_for(&spectrum);
    assert!(
        codes.iter().any(|code| code == "p(R1,C1)-p(R2,C2)"),
        "{codes:?}"
    );
    assert!(
        codes.iter().any(|code| code == "R0-p(R1,C1)-p(R2,C2)"),
        "{codes:?}"
    );
    let off = CandidateOptions {
        ideal_variants: false,
        ..CandidateOptions::default()
    };
    let codes = codes_for_report(&spectrum, &drt_with_peaks(0), &off);
    assert!(
        !codes.iter().any(|code| code == "p(R1,C1)-p(R2,C2)"),
        "{codes:?}"
    );
}
