//! Candidate circuit generation from DRT evidence, heuristics and ML proposals.

mod structural;

use eis_core::{Circuit, DataScale, Spectrum};
use eis_fit::drt::DrtReport;
use eis_fit::fitting::FitConfig;
use eis_ml::Model;
use serde::{Deserialize, Serialize};
use std::collections::{HashMap, HashSet};

use structural::{structural_entries, STRUCTURAL_BUDGET};

/// Fitting configuration of the production baseline.
///
/// The multistart count is 1024: the default 32-start lottery stalls early in
/// a local minimum on the multi-block and inductive real families (the wider
/// coverage lowered their median relative RSS several-fold at 256,
/// docs/DATA.md §10 finding 3), and the 7-9 parameter
/// researcher topologies (`L0-R0-2ZARC-W`, the Denso `...-Wo-C3`) only reach
/// the published-fit quality from ~1024 log-uniform starts (the 256-start
/// sweep lands in bound-saturated corners on part of the leonardi spectra,
/// docs/DATA.md). The evaluation cap leaves room for the occasional
/// converging start without truncating the sweep.
pub fn baseline_fit_config() -> FitConfig {
    FitConfig {
        multistarts: 1024,
        max_evaluations: 100_000,
        ..FitConfig::default()
    }
}

/// A candidate circuit with its parameter ranges and origin.
pub struct Candidate {
    pub name: String,
    pub circuit: Circuit,
    /// Parameter ranges in the depth-first order of the circuit.
    pub ranges: Vec<(f64, f64)>,
    /// Evidence that proposed this candidate, as a **tier**:
    /// `heuristic` (a generic shape), `drt` (the DRT evidence of the
    /// spectrum), `literature` (a published equivalent circuit, proposed for
    /// every spectrum), `structural` (the DRT-driven enumeration) and `ml`
    /// (the classifier's proposal). A candidate can carry several tiers; the
    /// run manifest publishes the tally (`docs/LIMITATIONS.md`).
    pub sources: Vec<String>,
}

/// Candidate generation options.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct CandidateOptions {
    /// Number of ML proposals kept.
    pub top_k: usize,
    /// Maximum number of fitted candidates.
    pub max_candidates: usize,
    /// Enumerate additional topologies from the DRT evidence.
    pub structural_search: bool,
    /// Maximum number of elements in structurally generated circuits.
    pub max_elements: usize,
    /// Candidate sources disabled for an evaluation ablation.
    ///
    /// The production default is empty. `drt` and `heuristic` are the
    /// sources the roadmap ablations B3/B4 need; disabling a source only
    /// removes candidates that carry it, so the production behaviour is
    /// unchanged when the list is empty.
    #[serde(default)]
    pub disabled_sources: Vec<String>,
}

impl Default for CandidateOptions {
    fn default() -> Self {
        Self {
            top_k: 5,
            max_candidates: 16,
            structural_search: true,
            max_elements: 10,
            disabled_sources: Vec::new(),
        }
    }
}

/// Builds candidate circuits from heuristics, DRT peaks, ML top-K and the
/// structural search.
///
/// The heuristic set is always present; DRT adds a second arc, an inductance
/// or diffusion terms when the data supports them; ML proposals are appended
/// in probability order; the structural search enumerates topologies with up
/// to `max_elements` elements. Duplicates by circuit code are merged.
///
/// The budget (`max_candidates` plus the room granted to the evidence-gated
/// entries) is a *priority* cut, not a prefix cut: the specific circuits —
/// parallel-first Zarcs, corrosion ECMs, plain inductive variants and the
/// researcher diffusion tails — keep their reserved slots first, and the
/// remaining slots go to the generic heuristics, the ML proposals and the
/// structural search in generation order. A prefix cut would drop the
/// specific entries because they are appended last.
pub fn generate_candidates(
    spectrum: &Spectrum,
    drt: &DrtReport,
    model: Option<&Model>,
    options: &CandidateOptions,
) -> Vec<Candidate> {
    let mut entries: Vec<(String, String, String)> = vec![
        (
            "zarc".to_string(),
            "R0-p(R1,CPE1)".to_string(),
            "heuristic".to_string(),
        ),
        (
            "rc".to_string(),
            "R0-p(R1,C1)".to_string(),
            "heuristic".to_string(),
        ),
    ];
    let mut extra_budget = 0usize;
    // The number of relaxation blocks the DRT resolved **inside the measured
    // band**: a peak outside the band describes a process the measurement
    // cannot see (the low-frequency tail), not an arc of the circuit
    //.
    let scale = DataScale::from_spectrum(spectrum);
    let in_band_peaks = drt.in_band_peaks(scale.tau_min, scale.tau_max).len();
    // Circuits whose slots the budget reserves (the entries that raise
    // `extra_budget`). They are matched by circuit code so a specific shape
    // that duplicates an earlier generic entry still keeps its reservation.
    let mut protected: HashSet<String> = HashSet::new();
    if parallel_first_suspected(spectrum) {
        let parallel = [
            ("zarc2_parallel", "p(R1,CPE1)-p(R2,CPE2)"),
            ("zarc3_parallel", "p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)"),
            (
                "zarc4_parallel",
                "p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)-p(R4,CPE4)",
            ),
        ];
        extra_budget = parallel.len();
        for (name, code) in parallel {
            protected.insert(code.to_string());
            entries.push((name.to_string(), code.to_string(), "literature".to_string()));
        }
    }
    if drt.inductive {
        entries.push((
            "inductive".to_string(),
            "R0-L0-p(R1,CPE1)".to_string(),
            "drt".to_string(),
        ));
    }
    let blocking = blocking_suspected(spectrum);
    if blocking {
        entries.push((
            "blocking".to_string(),
            "R0-C1".to_string(),
            "heuristic".to_string(),
        ));
        entries.push((
            "blocking_cpe".to_string(),
            "R0-CPE1".to_string(),
            "heuristic".to_string(),
        ));
    }
    let diffusion = diffusion_suspected(spectrum);
    if diffusion && in_band_peaks > 0 {
        entries.push((
            "warburg".to_string(),
            "R0-p(R1,CPE1)-W1".to_string(),
            "drt".to_string(),
        ));
        entries.push((
            "finite_open".to_string(),
            "R0-p(R1,CPE1)-Wo1".to_string(),
            "drt".to_string(),
        ));
    }
    // The bounded-diffusion and Gerischer families are always proposed: the
    // phase signatures of a CPE arc, a finite Warburg and a Gerischer overlap
    // inside a narrow window, and the corpus spans all of them
    // (external-validation finding 4: BatteryDEV `Rs_Ws`/`RC-G-G`, frozen
    // `ws_series`/`gerischer`/`randles_ws`/`randles_no_c`/`finite_open`).
    // The AICc ranking decides; each extra fit is cheap.
    //
    // These six shapes are the **literature** tier: they are the published
    // equivalent circuits of the development banks, proposed for every
    // spectrum. The source tag says so, and the run manifest publishes the
    // tally (`docs/LIMITATIONS.md` §3).
    for (name, code) in [
        ("ws_series", "R0-Ws1"),
        ("gerischer", "R0-G1"),
        ("rc_g_g", "p(R0,C0)-G1-G2"),
        ("randles_ws", "R0-p(R1,CPE1)-Ws1"),
        ("randles_no_c", "R0-p(R1,W1)"),
        ("finite_open", "R0-p(R1,CPE1)-Wo1"),
    ] {
        entries.push((name.to_string(), code.to_string(), "literature".to_string()));
    }
    // Two-arc families are always proposed too, after the evidence-gated and
    // series families so a tight candidate budget (Quick) keeps the shapes
    // the data actually shows: the DRT under-resolves the second arc on some
    // spectra (one peak) and the ranking — not the generation — should decide
    // between one and two blocks.
    entries.push((
        "zarc2".to_string(),
        "R0-p(R1,CPE1)-p(R2,CPE2)".to_string(),
        "heuristic".to_string(),
    ));
    entries.push((
        "zarc2_mixed".to_string(),
        "R0-p(R1,CPE1)-p(R2,C2)".to_string(),
        "heuristic".to_string(),
    ));
    entries.push((
        "zarc2_w".to_string(),
        "R0-p(R1,CPE1)-p(R2,CPE2)-W1".to_string(),
        "heuristic".to_string(),
    ));
    // The canonical corrosion ECMs of the Bayesian-generated sets
    // (Zenodo 13351508; docs/DATA.md): a CPE in series inside a
    // parallel branch (passivating) and a nested parallel chain
    // (coating). These shapes are otherwise never proposed and their
    // recovery was 0 % without them.
    entries.push((
        "corrosion_passivating".to_string(),
        "p(CPE1,CPE2-R0)-R1".to_string(),
        "literature".to_string(),
    ));
    entries.push((
        "corrosion_coating".to_string(),
        "R0-p(CPE1,R1-p(CPE2,R2-CPE3))".to_string(),
        "literature".to_string(),
    ));
    protected.insert("p(CPE1,CPE2-R0)-R1".to_string());
    protected.insert("R0-p(CPE1,R1-p(CPE2,R2-CPE3))".to_string());
    extra_budget += 2;
    // The plain inductive series variants are always proposed: the L in real
    // cell data is often below the detection floor (`Z'' > 0` fires on only
    // 29-61 % of the BatteryDEV L-families, docs/DATA.md) while
    // the labels `L-R-RCPE[-RCPE[-RCPE]]` are 0-14 % covered without them.
    // The diffusion-tailed inductive variants stay gated on the DRT.
    let inductive_plain = [
        ("zarc_inductive", "L0-R0-p(R1,CPE1)"),
        ("zarc2_inductive", "L0-R0-p(R1,CPE1)-p(R2,CPE2)"),
        ("zarc3_inductive", "L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)"),
    ];
    extra_budget += inductive_plain.len();
    for (name, code) in inductive_plain {
        protected.insert(code.to_string());
        entries.push((name.to_string(), code.to_string(), "literature".to_string()));
    }
    // BatteryDEV `RC-RC-RCPE-RCPE` (four blocks, no series R): AutoECM's
    // mixed label, never proposed before (docs/DATA.md).
    entries.push((
        "rc_rc_rcpe_rcpe".to_string(),
        "p(R0,C0)-p(R1,C1)-p(R2,CPE2)-p(R3,CPE3)".to_string(),
        "literature".to_string(),
    ));
    protected.insert("p(R0,C0)-p(R1,C1)-p(R2,CPE2)-p(R3,CPE3)".to_string());
    extra_budget += 1;
    // Inductive variants of the two-arc families. The DRT under-resolves the
    // second arc on part of the real banks (one peak at low temperature or
    // low SoC), so the gate is the inductance alone: the researcher circuits
    // `L0-R0-2ZARC-{W,Wo,Ws}` (galeotti/leonardi fits) and the Denso-style
    // `L0-R0-p(R1,C1)-p(R2,C2)-Wo1-C3` (NREL `circuit_def`) are otherwise
    // never proposed. Each entry is one extra fit and the
    // budget grows accordingly.
    if drt.inductive {
        let inductive_tails = [
            ("zarc2_w_inductive", "L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1"),
            ("zarc2_wo_inductive", "L0-R0-p(R1,CPE1)-p(R2,CPE2)-Wo1"),
            ("zarc2_ws_inductive", "L0-R0-p(R1,CPE1)-p(R2,CPE2)-Ws1"),
            ("denso_inductive", "L0-R0-p(R1,C1)-p(R2,C2)-Wo1-C3"),
        ];
        extra_budget += inductive_tails.len();
        for (name, code) in inductive_tails {
            protected.insert(code.to_string());
            entries.push((name.to_string(), code.to_string(), "literature".to_string()));
        }
    }
    if let Some(model) = model {
        let probabilities = model.predict(spectrum);
        let mut indices = (0..probabilities.len()).collect::<Vec<_>>();
        indices.sort_by(|&a, &b| probabilities[b].total_cmp(&probabilities[a]));
        for &index in indices.iter().take(options.top_k) {
            let class = &model.taxonomy.classes[index];
            entries.push((class.name.clone(), class.circuit.clone(), "ml".to_string()));
        }
    }
    if options.structural_search {
        entries.extend(structural_entries(
            drt,
            diffusion,
            options.max_elements,
            in_band_peaks,
        ));
    }

    // Evaluation ablations: remove an entry at its source. A candidate that
    // is also proposed by an allowed source survives under that source.
    if !options.disabled_sources.is_empty() {
        entries
            .retain(|(_, _, source)| !options.disabled_sources.iter().any(|item| item == source));
    }
    let mut candidates: Vec<Candidate> = Vec::new();
    let mut reserved: Vec<bool> = Vec::new();
    // The generic tier (the structural enumeration) is reserved its own
    // slice of the budget, so a prefix cut cannot remove it first. The slice
    // is spent where the DRT is blind: with a resolved distribution the
    // literature tier's own shapes are the plausible ones, and the
    // enumeration only competes with them.
    let mut generic: Vec<bool> = Vec::new();
    let mut index_of: HashMap<String, usize> = HashMap::new();
    for (name, code, source) in entries {
        let Ok(circuit) = code.parse::<Circuit>() else {
            continue;
        };
        let is_reserved = protected.contains(&circuit.code);
        let is_generic = source == "structural";
        if let Some(&index) = index_of.get(&circuit.code) {
            let existing = &mut candidates[index];
            if !existing.sources.contains(&source) {
                existing.sources.push(source);
            }
            reserved[index] |= is_reserved;
            generic[index] |= is_generic && !is_reserved;
            continue;
        }
        index_of.insert(circuit.code.clone(), candidates.len());
        let ranges = data_ranges(&circuit, spectrum, drt);
        candidates.push(Candidate {
            name,
            circuit,
            ranges,
            sources: vec![source],
        });
        reserved.push(is_reserved);
        generic.push(is_generic && !is_reserved);
    }
    // Priority cut: reserved specific circuits first, then the remaining
    // slots in generation order (generic heuristics, ML proposals and the
    // structural enumeration last). The budget is unchanged; only the
    // composition of the kept set changes.
    //
    // The structural enumeration's reserved slice is spent where the DRT is
    // blind. The **global** variant (the slice
    // everywhere) reproduced the trade-off exactly: the held-out front
    // gained the same (+2.4/+3.7/+6.2 pp) and the published banks lost 8 pp
    // of composite class top-3 — the gain comes entirely from the *blind*
    // spectra (the held-out front resolves no peak at all) and the damage
    // entirely from the *resolved* ones, where the enumeration's shapes
    // compete with the published circuits and fit better.
    //
    // What made the blind slice useless before was the *order*: the
    // enumeration's first shapes are the one-arc ones, which duplicate the
    // heuristics and cost the slice nothing. The pre-rank now puts the
    // shapes the evidence supports first, and the slice buys a topology the
    // data supports.
    let structural_budget = if options.structural_search && in_band_peaks <= 1 {
        STRUCTURAL_BUDGET
    } else {
        0
    };
    let budget = options.max_candidates.max(1) + extra_budget + structural_budget;
    if candidates.len() > budget {
        let reserved_count = reserved.iter().filter(|&&flag| flag).count();
        let mut generic_slots = structural_budget;
        let mut unreserved_slots = budget.saturating_sub(reserved_count + structural_budget);
        let mut kept = Vec::with_capacity(budget.max(reserved_count));
        for (candidate, (flag, is_generic)) in candidates
            .into_iter()
            .zip(reserved.into_iter().zip(generic))
        {
            if flag {
                kept.push(candidate);
            } else if is_generic && generic_slots > 0 {
                generic_slots -= 1;
                kept.push(candidate);
            } else if unreserved_slots > 0 {
                unreserved_slots -= 1;
                kept.push(candidate);
            }
        }
        candidates = kept;
    }
    candidates
}

/// True when the high-frequency real intercept is a small fraction of |Z|.
pub(crate) fn parallel_first_suspected(spectrum: &Spectrum) -> bool {
    let max_abs = spectrum
        .points
        .iter()
        .map(|point| point.z().norm())
        .fold(0.0, f64::max);
    let min_re = spectrum
        .points
        .iter()
        .map(|point| point.z_re)
        .fold(f64::INFINITY, f64::min);
    max_abs > 0.0 && min_re <= 0.03 * max_abs
}

/// True when the low-frequency tail suggests diffusion control.
/// A blocking (ideally polarizable) electrode: the low-frequency phase is
/// steeply capacitive and the magnitude still grows toward the lowest
/// measured frequency (a relaxation would flatten into a plateau).
fn blocking_suspected(spectrum: &Spectrum) -> bool {
    let mut points = spectrum.points.clone();
    points.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
    if points.len() < 6 {
        return false;
    }
    let low_phase = points[0].z().arg().to_degrees();
    let low_abs = points[0].z().norm();
    let mid_abs = points[points.len() / 2].z().norm();
    low_phase < -60.0 && low_abs > 1.5 * mid_abs
}

fn diffusion_suspected(spectrum: &Spectrum) -> bool {
    let mut points = spectrum.points.clone();
    points.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
    if points.len() < 6 {
        return false;
    }
    let low_phase = points[0].z().arg().to_degrees();
    let low_abs_im = points[0].z_im.abs();
    let mid_abs_im = points[points.len() / 2].z_im.abs();
    let max_abs_im = points
        .iter()
        .map(|point| point.z_im.abs())
        .fold(0.0, f64::max);
    (low_phase < -40.0 && low_abs_im > mid_abs_im)
        || (low_abs_im > 1.2 * mid_abs_im && low_abs_im > 0.05 * max_abs_im)
}

/// Parameter ranges derived from the data and the DRT peaks.
///
/// Only the peaks **inside the measured band** are read: a distribution
/// whose grid extends beyond the band carries a relaxation the measurement
/// cannot see (the low-frequency tail), and that relaxation is not an arc
/// of the measured circuit.
///
/// The heuristic itself lives in [`eis_fit::fitting::data_ranges`], beside
/// the DRT, so the production pipeline and the WASM surface apply the same
/// boxes.
pub fn data_ranges(circuit: &Circuit, spectrum: &Spectrum, drt: &DrtReport) -> Vec<(f64, f64)> {
    eis_fit::fitting::data_ranges(circuit, spectrum, drt)
}
