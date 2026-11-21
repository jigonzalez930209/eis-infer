//! The one-edit neighbourhood of a fitted circuit.
//!
//! The candidate library proposes shapes before any fit; the neighbourhood
//! proposes them *after* one: around the best-ranked models it tries every
//! circuit one edit away — an element replaced by a physically related one,
//! an inductance added or removed, a diffusion tail added or removed. The
//! AICc ranking then decides, so a substitution only survives when the data
//! prefer it.
//!
//! Two kinds of moves matter:
//!
//! - **reductions** (fewer parameters): the in-band limits of the distributed
//!   elements (`Ws`, `G` → `R`; `Wo`, `Wsph` → `C`; any diffusion element →
//!   `W` far above its corner), a CPE with `n ≈ ½` → `W` (exact: `σ = 1/(Q√2)`),
//!   a CPE with `n ≈ 1` → `C`, a generalised element → its classical one, and
//!   the removal of an element or a parallel branch. A reduction is proposed
//!   only when, with the converted values and before any refit, it
//!   reproduces the parent's impedance within the noise (`tolerance`, the
//!   caller passes twice the parent's relative RMSE) at every measured
//!   frequency: the band cannot tell the two apart. A looser gate lets the
//!   parsimony window promote a simplification the data reject (a CPE of
//!   `n = 0.95` replaced by a capacitor);
//! - **exchanges** inside the diffusion family, along physical kinship: the
//!   semi-infinite `W` and the finite `Wo`, `Ws`, `G`, and each finite element
//!   and its generalisation (`Wo` → `Wog`, `Wsph`; `Ws` → `Wsg`; `G` → `Gf`,
//!   `Gs`). The shapes overlap inside a narrow phase window, so the library
//!   cannot propose all of them for every spectrum, but around a winner that
//!   already carries diffusion they are cheap to try.
//!
//! Every neighbour carries a warm start: the parent's fitted values for the
//! untouched elements and, for the replaced one, the closed-form value that
//! matches the parent's response in the limit the move represents.

use eis_core::edit::{
    bind_by_name, edit_leaf, fresh_element, leaf_in_parallel, merge_series_resistors,
    values_by_name, NamedValues,
};
use eis_core::{Circuit, ElementKind, Node};

/// What the neighbourhood of one parent may contain.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct MoveOptions {
    /// A reduction must reproduce the parent within this relative
    /// difference at every frequency (the caller passes twice the parent's
    /// relative RMSE).
    pub tolerance: f64,
    /// Only the moves that remove parameters.
    pub reductions_only: bool,
    /// Allow the extended distributed elements (`Wog`, `Wsg`, `Gf`, `Gs`,
    /// `Wsph`) as replacements.
    pub extended: bool,
    /// Allow the constant-phase inductance `La` as the replacement of `L`.
    pub anomalous_inductor: bool,
}

/// One neighbour of a fitted circuit.
#[derive(Clone, Debug, PartialEq)]
pub struct Neighbour {
    /// The neighbour's circuit code.
    pub code: String,
    /// A short description of the move (`W1->Wo`, `+L`, `-W1`).
    pub label: String,
    /// The warm start, one entry per parameter of the neighbour in
    /// depth-first order: `Some` where the parent's fit determines the value.
    pub warm: Vec<Option<f64>>,
    /// True when the neighbour has fewer parameters than the parent.
    pub reduction: bool,
}

/// The neighbours of `parent` fitted at `values` (depth-first order),
/// measured at `frequencies` (Hz), under `options`.
///
/// Neighbours that do not parse (an impossible move) are skipped; the list
/// is in a deterministic order: element substitutions in depth-first order,
/// then the removals, then the additions.
pub fn neighbours(
    parent: &Circuit,
    values: &[f64],
    frequencies: &[f64],
    options: MoveOptions,
) -> Vec<Neighbour> {
    let MoveOptions {
        tolerance,
        reductions_only,
        extended,
        anomalous_inductor,
    } = options;
    let Some(fitted) = values_by_name(parent, values) else {
        return Vec::new();
    };
    let elements = parent.elements();
    let parent_count = parent.param_count();
    let mut out = Vec::new();
    let mut emit = |root: Option<Node>, label: String, extra: Option<(String, Vec<f64>)>| {
        let Some(root) = root else {
            return;
        };
        let mut named = fitted.clone();
        let replaced = extra.as_ref().map(|(name, _)| name.clone());
        named.extend(extra);
        let root = merge_series_resistors(root, &mut named);
        let Ok(circuit) = root.to_string().parse::<Circuit>() else {
            return;
        };
        let reduction = circuit.param_count() < parent_count;
        if reduction {
            if let Some(name) = &replaced {
                match_in_band(parent, values, &circuit, &mut named, name, frequencies);
            }
        }
        let warm = bind_by_name(&circuit, &named);
        if reduction && !reproduces(parent, values, &circuit, &warm, frequencies, tolerance) {
            return;
        }
        out.push(Neighbour {
            reduction,
            code: circuit.code,
            label,
            warm,
        });
    };
    // Substitutions.
    for (index, element) in elements.iter().enumerate() {
        let own = &fitted[&element.name];
        for target in replacements(element.kind)
            .into_iter()
            .filter(|kind| extended || !kind.is_extended())
            .filter(|kind| anomalous_inductor || *kind != ElementKind::InductorAnomalous)
        {
            if reductions_only && target.param_count() >= element.kind.param_count() {
                continue;
            }
            let leaf = fresh_element(target, parent);
            let Node::Element(new_element) = &leaf else {
                continue;
            };
            let extra = convert(element.kind, own, target).map(|v| (new_element.name.clone(), v));
            emit(
                edit_leaf(&parent.root, index, Some(&leaf)),
                format!("{}->{}", element.name, target.token()),
                extra,
            );
        }
    }
    // Removals: a series inductance or diffusion element, one branch of a
    // parallel group (`p(R1,C1)` → `C1`, the blocking limit) or a whole arc.
    for (index, element) in elements.iter().enumerate() {
        let removable = matches!(
            element.kind,
            ElementKind::L | ElementKind::InductorAnomalous
        ) || element.kind.is_diffusion()
            || leaf_in_parallel(&parent.root, index);
        if removable {
            emit(
                edit_leaf(&parent.root, index, None),
                format!("-{}", element.name),
                None,
            );
        }
    }
    // Removal of a whole arc (a parallel group on the series spine): two
    // leaf removals in one move.
    if let Node::Series(children) = &parent.root {
        for (position, child) in children.iter().enumerate() {
            if !matches!(child, Node::Parallel(_)) {
                continue;
            }
            let mut kept = children.clone();
            kept.remove(position);
            let root = if kept.len() == 1 {
                kept.remove(0)
            } else {
                Node::Series(kept)
            };
            emit(Some(root), format!("-arc{}", position), None);
        }
    }
    if reductions_only {
        return out;
    }
    let series: Vec<Node> = match &parent.root {
        Node::Series(children) => children.clone(),
        other => vec![other.clone()],
    };
    // Add a series inductance at the high-frequency end.
    if !elements
        .iter()
        .any(|e| matches!(e.kind, ElementKind::L | ElementKind::InductorAnomalous))
    {
        let mut children = vec![fresh_element(ElementKind::L, parent)];
        children.extend(series.iter().cloned());
        emit(Some(Node::Series(children)), "+L".to_string(), None);
    }
    // Add a series Warburg tail when the parent carries no diffusion.
    if !elements.iter().any(|e| e.kind.is_diffusion()) {
        let mut children = series;
        children.push(fresh_element(ElementKind::W, parent));
        emit(Some(Node::Series(children)), "+W".to_string(), None);
    }
    out
}

/// The kinds an element of `kind` may be replaced by: its in-band limits
/// and its physical kin.
fn replacements(kind: ElementKind) -> Vec<ElementKind> {
    use ElementKind::{
        Cpe, GerischerFinite, GerischerFractal, WarburgSpherical, Wo, WoGeneral, Ws, WsGeneral, C,
        R, W,
    };
    match kind {
        ElementKind::R => Vec::new(),
        // The ideal inductance and its constant-phase form, as C and CPE.
        ElementKind::L => vec![ElementKind::InductorAnomalous],
        ElementKind::InductorAnomalous => vec![ElementKind::L],
        C => vec![Cpe],
        Cpe => vec![C, W],
        W => vec![Wo, Ws, ElementKind::Gerischer],
        Wo => vec![
            W,
            Ws,
            ElementKind::Gerischer,
            WoGeneral,
            WarburgSpherical,
            C,
        ],
        Ws => vec![W, Wo, ElementKind::Gerischer, WsGeneral, R],
        ElementKind::Gerischer => vec![W, Wo, Ws, GerischerFractal, GerischerFinite, R],
        WoGeneral => vec![Wo, Cpe, C],
        WsGeneral => vec![Ws, Cpe, R],
        GerischerFractal => vec![ElementKind::Gerischer, Cpe, R],
        GerischerFinite => vec![ElementKind::Gerischer, W, R],
        WarburgSpherical => vec![Wo, W, C],
    }
}

/// Decades searched on either side of the closed-form value of a replaced
/// one-parameter element.
const MATCH_DECADES: f64 = 3.0;
/// Grid points of the search (then refined by golden section).
const MATCH_GRID: usize = 61;

/// Fits the value of the replaced one-parameter element `name` of `child`
/// so that `child` matches `parent` best over `frequencies` (the smallest
/// largest relative difference), starting from its closed-form value in
/// `named`. The closed forms are exact only at one frequency (a CPE of
/// `n = 0.97` turned into a capacitor at `ω = 1 rad/s`); the in-band match
/// is the reduction's best case, which is what the noise gate must judge.
fn match_in_band(
    parent: &Circuit,
    values: &[f64],
    child: &Circuit,
    named: &mut NamedValues,
    name: &str,
    frequencies: &[f64],
) {
    let Some(start) = named.get(name).filter(|v| v.len() == 1).map(|v| v[0]) else {
        return;
    };
    if !(start.is_finite() && start > 0.0) || frequencies.is_empty() {
        return;
    }
    let targets = frequencies
        .iter()
        .map(|&f| parent.impedance(f, values))
        .collect::<Vec<_>>();
    let mut trial = named.clone();
    let mut cost = |log_value: f64| -> f64 {
        trial.insert(name.to_string(), vec![log_value.exp()]);
        let Some(child_values) = bind_by_name(child, &trial)
            .into_iter()
            .collect::<Option<Vec<_>>>()
        else {
            return f64::INFINITY;
        };
        frequencies
            .iter()
            .zip(&targets)
            .map(|(&f, z)| (child.impedance(f, &child_values) - z).norm() / z.norm())
            .fold(0.0, f64::max)
    };
    let span = MATCH_DECADES * std::f64::consts::LN_10;
    let (low, high) = (start.ln() - span, start.ln() + span);
    let step = (high - low) / (MATCH_GRID - 1) as f64;
    let (mut best, mut best_cost) = (start.ln(), cost(start.ln()));
    for index in 0..MATCH_GRID {
        let x = low + step * index as f64;
        let c = cost(x);
        if c < best_cost {
            (best, best_cost) = (x, c);
        }
    }
    // Golden-section refinement inside the best grid cell.
    let ratio = (5f64.sqrt() - 1.0) / 2.0;
    let (mut a, mut b) = (best - step, best + step);
    for _ in 0..40 {
        let x1 = b - ratio * (b - a);
        let x2 = a + ratio * (b - a);
        if cost(x1) < cost(x2) {
            b = x2;
        } else {
            a = x1;
        }
    }
    let refined = 0.5 * (a + b);
    if cost(refined) < best_cost {
        best = refined;
    }
    named.insert(name.to_string(), vec![best.exp()]);
}

/// True when `child` at `warm` reproduces `parent` at `values` within the
/// relative `tolerance` at every frequency (a missing warm value fails).
fn reproduces(
    parent: &Circuit,
    values: &[f64],
    child: &Circuit,
    warm: &[Option<f64>],
    frequencies: &[f64],
    tolerance: f64,
) -> bool {
    let Some(child_values) = warm.iter().copied().collect::<Option<Vec<_>>>() else {
        return false;
    };
    frequencies.iter().all(|&frequency| {
        let z = parent.impedance(frequency, values);
        let difference = (child.impedance(frequency, &child_values) - z).norm();
        difference.is_finite() && difference <= tolerance * z.norm()
    })
}

/// The closed-form value of `to` that matches `from` (with parameters
/// `own`) in the limit the move represents; `None` when there is none.
fn convert(from: ElementKind, own: &[f64], to: ElementKind) -> Option<Vec<f64>> {
    let generalised = |kind: ElementKind| {
        matches!(
            kind,
            ElementKind::WoGeneral | ElementKind::WsGeneral | ElementKind::GerischerFractal
        )
    };
    Some(match (from, to) {
        (ElementKind::Cpe, ElementKind::C) => vec![own[0]],
        (ElementKind::Cpe, ElementKind::W) => vec![1.0 / (own[0] * std::f64::consts::SQRT_2)],
        (ElementKind::C, ElementKind::Cpe) => vec![own[0], 0.98],
        (ElementKind::L, ElementKind::InductorAnomalous) => vec![own[0], 0.98],
        (ElementKind::InductorAnomalous, ElementKind::L) => vec![own[0]],
        (ElementKind::W, ElementKind::Cpe) => vec![1.0 / (own[0] * std::f64::consts::SQRT_2), 0.5],
        (ElementKind::W, _) => return None,
        // The high-frequency asymptote R / √(j ω τ) = σ (1 - j) / √ω.
        (_, ElementKind::W) => vec![own[0] / (2.0 * own[1]).sqrt()],
        // The asymptote R / (j ω τ)^φ is a CPE with Q = τ^φ / R and n = φ.
        (_, ElementKind::Cpe) => {
            let phi = if generalised(from) { own[2] } else { 0.5 };
            vec![own[1].powf(phi) / own[0], phi]
        }
        (_, ElementKind::R) => vec![own[0]],
        (_, ElementKind::C) => vec![own[1] / own[0]],
        // A generalised element at φ = ½ (α = ½, a long finite line) is its
        // classical one.
        (
            ElementKind::WoGeneral
            | ElementKind::WsGeneral
            | ElementKind::GerischerFractal
            | ElementKind::GerischerFinite,
            _,
        ) if to.param_count() == 2 => vec![own[0], own[1]],
        (_, target) => {
            let mut converted = vec![own[0], own[1]];
            if target.param_count() == 3 {
                converted.push(if generalised(target) { 0.5 } else { 3.0 });
            }
            converted
        }
    })
}
