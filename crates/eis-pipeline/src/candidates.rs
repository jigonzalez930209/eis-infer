//! Candidate circuit generation from DRT evidence, heuristics and ML proposals.

mod fixed;
pub mod neighbours;
pub mod nesting;
mod shape;
mod structural;

use eis_core::{Circuit, DataScale, Spectrum};
use eis_fit::drt::DrtReport;
use eis_fit::fitting::FitConfig;
use eis_ml::Model;
use serde::{Deserialize, Serialize};
use std::collections::{HashMap, HashSet};

pub use fixed::fixed_candidates;
pub use shape::data_ranges;
use shape::{blocking_suspected, diffusion_suspected};
pub(crate) use shape::{low_frequency_inductive, parallel_first_suspected, resonance_suspected};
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

/// The classical distributed elements in their canonical positions not
/// already in the literature tier: the series Randles form with a Gerischer
/// element and the two classical Randles circuits.
///
/// The classical Randles circuit puts the diffusion element in series with
/// the charge-transfer resistance, inside the branch parallel to the
/// double-layer element (`R0-p(CPE1,R1-W1)`); the series forms above
/// (`warburg`, `randles_g`) place it after the arc. Up to v0.3 the library
/// carried only the series forms, and a classical Randles spectrum could
/// reach the pool only through the neighbourhood search. The finite-length
/// forms (`Wo`, reflective; `Ws`, transmissive) join them: the independent
/// simulator bank (M9, impedance.py) showed that a classical Randles circuit
/// with a finite Warburg never reached the pool otherwise (0/24); the
/// semi-infinite Warburg alone (`R0-W1`, panel b) neither did.
const DIFFUSION_TIER: [(&str, &str); 6] = [
    ("randles_g", "R0-p(R1,CPE1)-G1"),
    ("warburg_series", "R0-W1"),
    ("randles_classic_w", "R0-p(CPE1,R1-W1)"),
    ("randles_classic_g", "R0-p(CPE1,R1-G1)"),
    ("randles_classic_wo", "R0-p(CPE1,R1-Wo1)"),
    ("randles_classic_ws", "R0-p(CPE1,R1-Ws1)"),
];

/// The extended distributed elements in their canonical positions: after
/// the charge-transfer arc (Randles) and alone in series with the ohmic
/// resistance. Proposed only with `extended_diffusion`.
const EXTENDED_TIER: [(&str, &str); 8] = [
    ("randles_wog", "R0-p(R1,CPE1)-Wog1"),
    ("randles_wsg", "R0-p(R1,CPE1)-Wsg1"),
    ("randles_gf", "R0-p(R1,CPE1)-Gf1"),
    ("randles_gs", "R0-p(R1,CPE1)-Gs1"),
    ("randles_wsph", "R0-p(R1,CPE1)-Wsph1"),
    ("tline_blocking", "R0-Wog1"),
    ("wsg_series", "R0-Wsg1"),
    ("gf_series", "R0-Gf1"),
];

/// A candidate circuit with its parameter ranges and origin.
#[derive(Clone, Debug)]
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
    /// Propose the extended distributed elements (`Wog`, `Wsg`, `Gf`, `Gs`,
    /// `Wsph`).
    #[serde(default)]
    pub extended_diffusion: bool,
    /// Reserve a slot for the ideal-capacitor two-arc network
    /// `R0-p(R1,C1)-p(R2,C2)` (on with instrument-accuracy selection).
    #[serde(default)]
    pub ideal_two_arc: bool,
    /// Propose the ideal-capacitor networks beside their CPE forms
    /// (`R0-p(R1,C1)-p(R2,C2)` always, `p(R1,C1)-p(R2,C2)` with the
    /// parallel-first shape). On by default since the unsealed revision.
    #[serde(default = "default_true")]
    pub ideal_variants: bool,
}

fn default_true() -> bool {
    true
}

impl Default for CandidateOptions {
    fn default() -> Self {
        Self {
            top_k: 5,
            max_candidates: 16,
            structural_search: true,
            max_elements: 10,
            disabled_sources: Vec::new(),
            extended_diffusion: false,
            ideal_two_arc: false,
            ideal_variants: true,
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
        // The ideal-capacitor form of the two-arc parallel-first network is
        // the Foster form of the coating ladder `p(C1,R1-p(R2,C2))` (the
        // Beaunier dummy cell). Its CPE version alone reached the pool when
        // the DRT resolved no peak, so the ideal network could not win.
        let ideal: &[(&str, &str)] = if options.ideal_variants {
            &[("rc2_parallel", "p(R1,C1)-p(R2,C2)")]
        } else {
            &[]
        };
        let parallel = [
            ("zarc2_parallel", "p(R1,CPE1)-p(R2,CPE2)"),
            ("zarc3_parallel", "p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)"),
            (
                "zarc4_parallel",
                "p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)-p(R4,CPE4)",
            ),
        ];
        extra_budget = ideal.len() + parallel.len();
        for &(name, code) in ideal.iter().chain(parallel.iter()) {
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
    // The blocking pair is proposed for every spectrum when the ideal
    // variants are on: the shape gate misses a blocking CPE of low exponent
    // (n ≈ 0.7, `frozen500` blocking_cpe-20), whose pool then holds only the
    // forms with a parallel or series extra element. Two- and three-parameter
    // fits cost nothing, and the reserved slots keep them through the cut.
    let blocking = options.ideal_variants || blocking_suspected(spectrum);
    if options.ideal_variants {
        protected.insert("R0-C1".to_string());
        protected.insert("R0-CPE1".to_string());
        extra_budget += 2;
    }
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
    // The bounded-diffusion and Gerischer families are always proposed: the
    // phase signatures of a CPE arc, a finite Warburg and a Gerischer overlap
    // inside a narrow window, and the corpus spans all of them
    // (external-validation finding 4: BatteryDEV `Rs_Ws`/`RC-G-G`, frozen
    // `ws_series`/`gerischer`/`randles_ws`/`randles_no_c`/`finite_open`).
    // The AICc ranking decides; each extra fit is cheap.
    //
    // The semi-infinite Randles circuit (`warburg`) joined them in v0.3: it
    // was gated on the low-frequency tail and the in-band DRT peaks, and the
    // gate missed 19 of the 22 `frozen500` `randles_w` spectra whose truth
    // never reached the pool (the finite variants, always proposed, won by
    // default).
    //
    // These seven shapes are the **literature** tier: they are the published
    // equivalent circuits of the development banks, proposed for every
    // spectrum. The source tag says so, and the run manifest publishes the
    // tally (`docs/LIMITATIONS.md` §3).
    for (name, code) in [
        ("warburg", "R0-p(R1,CPE1)-W1"),
        ("ws_series", "R0-Ws1"),
        ("gerischer", "R0-G1"),
        ("rc_g_g", "p(R0,C0)-G1-G2"),
        ("randles_ws", "R0-p(R1,CPE1)-Ws1"),
        ("randles_no_c", "R0-p(R1,W1)"),
        ("finite_open", "R0-p(R1,CPE1)-Wo1"),
    ] {
        entries.push((name.to_string(), code.to_string(), "literature".to_string()));
    }
    // The diffusion-complete tier (v0.3): every distributed element in its
    // canonical position. A finite element's in-band shape is otherwise
    // absorbed by a ladder of two or three RC arcs (the DRT picture), and the
    // neighbourhood search cannot reach the Randles form from the ladder in
    // one edit: on `eisbench-d` the Gerischer, generalised-Warburg and
    // transmission-line families never reached the pool without it. The
    // tier keeps reserved slots, so it never displaces the two-arc families.
    let tier: &[(&str, &str)] = if options.extended_diffusion {
        &[DIFFUSION_TIER.as_slice(), EXTENDED_TIER.as_slice()].concat()
    } else {
        &DIFFUSION_TIER
    };
    extra_budget += tier.len();
    for &(name, code) in tier {
        protected.insert(code.to_string());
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
    // The ideal-capacitor two-arc network (Voigt form): the network of dummy
    // cells and of dielectric coatings. Its CPE versions are proposed above,
    // but the DRT does not always resolve two blocks (a GΩ coating defeats
    // it), so it keeps a reserved slot instead of depending on its peaks. The
    // coating ladder `R0-p(C1,R1-p(R2,C2))` is not proposed beside it: it has
    // the same impedance for every parameter set (the Cauer and Foster forms
    // of one network), so it would only add a tie.
    // Proposed for every spectrum since the unsealed revision: before, it
    // was reserved only with instrument-accuracy selection, and on the
    // public dummy cells the ideal network entered the pool only in CPE
    // forms. `ideal_two_arc` is kept for configuration compatibility.
    if options.ideal_two_arc || options.ideal_variants {
        protected.insert("R0-p(R1,C1)-p(R2,C2)".to_string());
        extra_budget += 1;
        entries.push((
            "rc2".to_string(),
            "R0-p(R1,C1)-p(R2,C2)".to_string(),
            "heuristic".to_string(),
        ));
    }
    entries.push((
        "zarc2_w".to_string(),
        "R0-p(R1,CPE1)-p(R2,CPE2)-W1".to_string(),
        "heuristic".to_string(),
    ));
    // The canonical lithium-ion cell circuit (surface film, charge transfer,
    // finite-length solid-state diffusion) was proposed only behind the
    // high-frequency inductance gate; a cell measured without the cable
    // inductance never saw it.
    entries.push((
        "zarc2_wo".to_string(),
        "R0-p(R1,CPE1)-p(R2,CPE2)-Wo1".to_string(),
        "literature".to_string(),
    ));
    protected.insert("R0-p(R1,CPE1)-p(R2,CPE2)-Wo1".to_string());
    extra_budget += 1;
    // A low-frequency inductive loop (an adsorbed intermediate: corrosion,
    // electrodeposition, fuel-cell oxide coverage) cannot be written with
    // capacitive elements, and the series inductance of the cable sits at the
    // other end of the band. The Armstrong-type shape is proposed when the
    // data show the loop.
    if low_frequency_inductive(spectrum) {
        for (name, code) in [
            ("adsorption_loop", "R0-p(CPE1,R1-p(R2,L1))"),
            ("adsorption_loop_rl", "R0-p(CPE1,R1-p(R2,L1))-p(R3,CPE2)"),
        ] {
            protected.insert(code.to_string());
            extra_budget += 1;
            entries.push((name.to_string(), code.to_string(), "literature".to_string()));
        }
    }
    // A coil in parallel with a capacitor (a resonant network): a real coil
    // carries its winding resistance in series with L, and core losses as a
    // parallel resistance. Without this family 7 of the 17 laboratory
    // dummy-cell spectra of known construction had no candidate that could
    // express them (relative RMSE 0.080 for the best candidate against
    // 0.028 for `R0-p(C1,R1-L1)` on `r1-p_c4_l1`).
    if resonance_suspected(spectrum) || low_frequency_inductive(spectrum) {
        for (name, code) in [
            ("lc_resonant", "R0-p(C1,R1-L1)"),
            ("lc_resonant_cpe", "R0-p(CPE1,R1-L1)"),
            ("lc_resonant_loss", "R0-p(C1,R1-L1,R2)"),
            ("lc_resonant_rc", "R0-p(C1,R1-L1)-p(R2,C2)"),
            ("lc_resonant_zarc", "R0-p(C1,R1-L1)-p(R2,CPE2)"),
        ] {
            protected.insert(code.to_string());
            extra_budget += 1;
            entries.push((name.to_string(), code.to_string(), "literature".to_string()));
        }
    }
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
    // The two-time-constant coating model (coating capacitance over the pore
    // resistance in series with the charge-transfer arc): on the
    // independent-simulator bank (M9 panel b) it reached the pool on 2 of 24
    // spectra without its own slot.
    entries.push((
        "coating_two_time_constants".to_string(),
        "R0-p(CPE1,R1-p(R2,CPE2))".to_string(),
        "literature".to_string(),
    ));
    protected.insert("p(CPE1,CPE2-R0)-R1".to_string());
    protected.insert("R0-p(CPE1,R1-p(CPE2,R2-CPE3))".to_string());
    protected.insert("R0-p(CPE1,R1-p(R2,CPE2))".to_string());
    extra_budget += 3;
    // The ionic-conductor cell with blocking electrodes: a bulk arc in series
    // with the electrode-polarisation CPE (and its ideal-capacitor bulk). On
    // the independent-simulator bank (M9 panel b) the ideal form reached the
    // pool only as a submodel of a richer fit, on 14 of 24 spectra.
    let mut blocking_arc = vec![("zarc_blocking", "R0-p(R1,CPE1)-CPE2")];
    if options.ideal_variants {
        blocking_arc.push(("rc_blocking", "R0-p(R1,C1)-CPE2"));
    }
    for (name, code) in blocking_arc {
        protected.insert(code.to_string());
        extra_budget += 1;
        entries.push((name.to_string(), code.to_string(), "literature".to_string()));
    }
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
    // The ideal-capacitor form of the one-arc inductive cell: without it the
    // pool held only the CPE form, and an ideal arc behind a lead inductance
    // (`frozen500` inductive_rc, 6 of 32) never reached the ranking.
    let inductive_ideal: &[(&str, &str)] = if options.ideal_variants {
        &[("rc_inductive", "L0-R0-p(R1,C1)")]
    } else {
        &[]
    };
    extra_budget += inductive_plain.len() + inductive_ideal.len();
    for &(name, code) in inductive_plain.iter().chain(inductive_ideal.iter()) {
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
