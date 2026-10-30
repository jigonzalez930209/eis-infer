//! The structural enumeration: the generic topologies the DRT evidence
//! proposes.
//!
//! The enumeration is the only *generic* source of candidates: everything
//! else in the pool is a shape somebody wrote down. It reads the DRT's
//! **in-band** peak count, so a relaxation outside the measured band (the
//! low-frequency tail the band cannot resolve) never becomes an arc
//!.
//!
//! The enumeration proposes more shapes than the budget can fit, so they are
//! ordered by a **cheap pre-rank** — no fit, no optimizer, only the DRT's
//! evidence and the shape itself. The order decides which of them survive
//! the budget cut.

use eis_fit::drt::DrtReport;

/// Candidate slots reserved for the structural enumeration.
///
/// The enumeration is the only *generic* source of topologies: everything
/// else in the pool is a shape somebody wrote down. A prefix cut removes it
/// first, so the engine could not even try a topology the library did not
/// anticipate.
pub(super) const STRUCTURAL_BUDGET: usize = 4;

/// One enumerated topology and its pre-rank keys.
struct Entry {
    name: String,
    code: String,
    /// Number of relaxation blocks (the arcs).
    arcs: usize,
    /// The shape carries a diffusion tail (an extra element).
    tail: bool,
    /// The element kinds of the arcs: `0` all CPE, `1` mixed, `2` all
    /// ideal capacitors.
    kind: u8,
}

/// Enumerates topologies from the DRT evidence: up to one arc more than the
/// number of DRT peaks (a fallback when DRT under-resolves processes), with
/// optional series inductance and optional diffusion term.
///
/// `in_band_peaks` is the number of peaks **inside the measured band**: a
/// peak outside it is the tail the band cannot resolve, not an arc
///.
///
/// The entries are returned in **pre-rank order** (see [`pre_rank_key`]), so
/// the budget cut keeps the shapes the evidence supports best.
pub(super) fn structural_entries(
    drt: &DrtReport,
    diffusion: bool,
    max_elements: usize,
    in_band_peaks: usize,
) -> Vec<(String, String, String)> {
    let peaks = in_band_peaks;
    // The DRT's point estimate is trusted when it resolved something: the
    // extra arc counts are a hedge against its *blindness*, and a hedge that
    // competes with a well-resolved spectrum's own topology costs more than
    // it buys.
    let blind = peaks <= 1;
    let suggestion = (peaks.clamp(1, 3) + 1).min(3);
    let mut arc_counts = (1..=suggestion).collect::<Vec<usize>>();
    if blind {
        // One arc more than the DRT suggests: it may have missed one.
        let extra = suggestion + 1;
        let max_arcs = (max_elements.saturating_sub(1 + usize::from(drt.inductive))) / 2;
        if extra <= max_arcs.max(1) {
            arc_counts.push(extra);
        }
    }
    let mut entries: Vec<Entry> = Vec::new();
    for arc_count in arc_counts {
        for kind in ["CPE", "C"] {
            let mut code = String::from("R0");
            if drt.inductive {
                code.push_str("-L0");
            }
            for index in 1..=arc_count {
                code.push_str(&format!("-p(R{index},{kind}{index})"));
            }
            let elements = 1 + 2 * arc_count + usize::from(drt.inductive);
            if elements <= max_elements {
                entries.push(Entry {
                    name: format!("struct_{arc_count}{}", kind.to_lowercase()),
                    code: code.clone(),
                    arcs: arc_count,
                    tail: false,
                    kind: if kind == "CPE" { 0 } else { 2 },
                });
            }
            if diffusion {
                for (suffix, name) in [("-W1", "w"), ("-Wo1", "wo"), ("-Ws1", "ws"), ("-G1", "g")] {
                    if elements < max_elements {
                        entries.push(Entry {
                            name: format!("struct_{arc_count}{}{name}", kind.to_lowercase()),
                            code: format!("{code}{suffix}"),
                            arcs: arc_count,
                            tail: true,
                            kind: if kind == "CPE" { 0 } else { 2 },
                        });
                    }
                }
            }
        }
        // Mixed arcs (CPE + ideal C) for two or more relaxations.
        if arc_count >= 2 {
            let mut code = String::from("R0");
            if drt.inductive {
                code.push_str("-L0");
            }
            code.push_str("-p(R1,CPE1)-p(R2,C2)");
            for index in 3..=arc_count {
                code.push_str(&format!("-p(R{index},CPE{index})"));
            }
            if 1 + 2 * arc_count + usize::from(drt.inductive) <= max_elements {
                entries.push(Entry {
                    name: format!("struct_{arc_count}_mixed"),
                    code,
                    arcs: arc_count,
                    tail: false,
                    kind: 1,
                });
            }
        }
    }
    // The pre-rank: the distance to the **arc count the DRT suggests**
    // dominates, then the diffusion tails (they cost an element and only
    // describe the spectrum when a tail is visible), then the CPE over the
    // ideal capacitor (a depressed arc is the usual signature; an ideal
    // capacitor is its special case). A tie on the arc count prefers *more*
    // arcs: the DRT's blindness is the measured failure mode.
    //
    // The reference count is the DRT's own point estimate wherever it
    // resolved **something**: a spectrum with one resolved peak is not a
    // one-arc spectrum, but it is usually closer to one than to the blind
    // extra, and treating "one peak" as blindness spent the reserved slice
    // on three-arc shapes that displaced the truth
    //. Where the DRT resolved **nothing**, the
    // reference is the blind extra — one arc more than the hedge — because
    // a blind spectrum is never a one-arc spectrum.
    let reference = if peaks == 0 { suggestion + 1 } else { peaks };
    entries.sort_by_key(|entry| {
        (
            entry.arcs.abs_diff(reference),
            u8::from(entry.tail),
            entry.kind,
            usize::MAX - entry.arcs,
            entry.name.clone(),
        )
    });
    entries
        .into_iter()
        .map(|entry| (entry.name, entry.code, "structural".to_string()))
        .collect()
}
