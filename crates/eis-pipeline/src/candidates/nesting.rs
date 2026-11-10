//! Nesting between candidate circuits and the embedding of a submodel's fit.
//!
//! A circuit `B` **contains** `A` when one edit — removing a leaf or a whole
//! arc, then merging the series resistors it leaves — turns `B` into a
//! circuit commutatively equal to `A`. At the global optimum `B` then fits
//! at least as well as `A`: some value of the removed element makes it
//! negligible. An optimizer that returns a worse `B` has missed that
//! optimum; [`embeddings`] gives the start that cannot miss it: `A`'s fitted
//! values on the shared elements and, on the removed ones, the values inside
//! their boxes that make `B` reproduce `A` best.
//!
//! The data-derived boxes depend on the circuit's structure (a leading
//! inductance changes which resistors count as the series spine), so `A`'s
//! optimum can lie outside `B`'s boxes; an embedding therefore carries `B`'s
//! boxes **widened to contain it**, and the refit uses them.

use eis_core::edit::{
    edit_leaf, match_elements, merge_series_resistors, values_by_name, NamedValues,
};
use eis_core::{commutative_signature, Circuit, Element, ElementKind, Node};
use std::collections::{HashMap, HashSet};

/// At most this many free parameters are searched on the full
/// `{low, middle, high}` grid; beyond, on the box corners only.
const FULL_GRID_PARAMETERS: usize = 4;
/// The grid is not searched beyond this many free parameters.
const MAX_FREE_PARAMETERS: usize = 8;
/// Margin (a factor) by which a widened box clears the embedded value, so
/// the start does not sit on the bound where the transform freezes it.
const BOX_MARGIN: f64 = 4.0;

/// A start for the outer circuit and the boxes that contain it.
#[derive(Clone, Debug, PartialEq)]
pub struct Embedding {
    /// The start, in the outer circuit's depth-first order.
    pub values: Vec<f64>,
    /// The outer circuit's boxes, widened to contain `values`.
    pub ranges: Vec<(f64, f64)>,
    /// The slots of the removed element(s): the ones set to their null.
    pub free: Vec<usize>,
}

/// Log-quantiles of the box at which [`continuation_starts`] places the
/// removed element besides its null.
const BRANCH_QUANTILES: [f64; 3] = [0.25, 0.5, 0.75];

/// The embedding itself and its branches: the removed element at
/// [`BRANCH_QUANTILES`] of its box (log scale), the shared elements at the
/// submodel's optimum. A continuation from the submodel along the added
/// element, deterministic given the submodel's fit.
pub fn continuation_starts(embedding: &Embedding) -> Vec<Vec<f64>> {
    let mut starts = vec![embedding.values.clone()];
    for q in BRANCH_QUANTILES {
        let mut start = embedding.values.clone();
        for &slot in &embedding.free {
            let (lo, hi) = embedding.ranges[slot];
            start[slot] = (lo.ln() + q * (hi.ln() - lo.ln())).exp();
        }
        starts.push(start);
    }
    starts
}

/// The one-edit reductions of `circuit`: the reduced tree after merging the
/// series resistors (the kept resistor carries its own name).
fn reductions(root: &Node) -> Vec<Node> {
    let mut out = Vec::new();
    for index in 0..root.element_count() {
        if let Some(root) = edit_leaf(root, index, None) {
            out.push(root);
        }
    }
    if let Node::Series(children) = root {
        for (position, child) in children.iter().enumerate() {
            if matches!(child, Node::Parallel(_)) {
                let mut kept = children.clone();
                kept.remove(position);
                out.push(if kept.len() == 1 {
                    kept.remove(0)
                } else {
                    Node::Series(kept)
                });
            }
        }
    }
    out.into_iter()
        .map(|root| merge_series_resistors(root, &mut NamedValues::new()))
        .collect()
}

/// True when `outer` contains `inner` (one edit away, fewer parameters).
pub fn contains(outer: &Circuit, inner: &Circuit) -> bool {
    if inner.param_count() >= outer.param_count() {
        return false;
    }
    let target = commutative_signature(&inner.root);
    reductions(&outer.root)
        .iter()
        .any(|root| commutative_signature(root) == target)
}

/// Every circuit `outer` [`extends`]: the distinct results (up to commutation)
/// of chains of reductions and CPE-to-capacitor specialisations, the smallest
/// first, at most `limit` of them. Element names are renumbered per kind so
/// each code parses.
pub fn submodels(outer: &Circuit, limit: usize) -> Vec<Circuit> {
    let own = commutative_signature(&outer.root);
    let mut seen = HashSet::from([own]);
    let mut frontier = vec![outer.root.clone()];
    let mut found: Vec<Node> = Vec::new();
    // The lattice of an 11-parameter circuit has a few hundred members; the
    // cap only guards against a pathological code.
    const VISIT_CAP: usize = 4096;
    while let Some(root) = frontier.pop() {
        let mut next = reductions(&root);
        next.extend(
            root.elements()
                .iter()
                .enumerate()
                .filter(|(_, element)| element.kind == ElementKind::Cpe)
                .filter_map(|(index, element)| {
                    let capacitor = Node::Element(Element {
                        kind: ElementKind::C,
                        name: element.name.clone(),
                    });
                    edit_leaf(&root, index, Some(&capacitor))
                }),
        );
        for node in next {
            if node.param_count() == 0 || !seen.insert(commutative_signature(&node)) {
                continue;
            }
            if seen.len() > VISIT_CAP {
                break;
            }
            found.push(node.clone());
            frontier.push(node);
        }
    }
    found.sort_by_key(Node::param_count);
    found
        .into_iter()
        .filter_map(|node| renumbered(&node).to_string().parse::<Circuit>().ok())
        .take(limit)
        .collect()
}

/// The tree with its elements renamed `<kind><n>`, numbered per kind in
/// depth-first order from 0.
fn renumbered(root: &Node) -> Node {
    fn walk(node: &Node, counters: &mut HashMap<&'static str, usize>) -> Node {
        match node {
            Node::Element(element) => {
                let token = element.kind.token();
                let counter = counters.entry(token).or_insert(0);
                let name = format!("{token}{counter}");
                *counter += 1;
                Node::Element(Element {
                    kind: element.kind,
                    name,
                })
            }
            Node::Series(children) => {
                Node::Series(children.iter().map(|child| walk(child, counters)).collect())
            }
            Node::Parallel(children) => {
                Node::Parallel(children.iter().map(|child| walk(child, counters)).collect())
            }
        }
    }
    walk(root, &mut HashMap::new())
}

/// True when `outer` is `inner` plus structure: a chain of edits, each one a
/// reduction or a CPE specialised to an ideal capacitor (`n = 1`), turns
/// `outer` into a circuit commutatively equal to `inner`. Every edit fixes
/// or removes parameters, so `outer` reproduces any fit of `inner`.
pub fn extends(outer: &Circuit, inner: &Circuit) -> bool {
    let parameters = inner.param_count();
    if parameters >= outer.param_count() {
        return false;
    }
    let target = commutative_signature(&inner.root);
    let mut seen = HashSet::new();
    let mut frontier = vec![outer.root.clone()];
    while let Some(root) = frontier.pop() {
        let signature = commutative_signature(&root);
        if signature == target {
            return true;
        }
        if !seen.insert(signature) {
            continue;
        }
        let specialised = root
            .elements()
            .iter()
            .enumerate()
            .filter(|(_, element)| element.kind == ElementKind::Cpe)
            .filter_map(|(index, element)| {
                let capacitor = Node::Element(Element {
                    kind: ElementKind::C,
                    name: element.name.clone(),
                });
                edit_leaf(&root, index, Some(&capacitor))
            })
            .collect::<Vec<_>>();
        frontier.extend(
            reductions(&root)
                .into_iter()
                .chain(specialised)
                .filter(|node| node.param_count() >= parameters),
        );
    }
    false
}

/// Starts for `outer` (boxes `ranges`) that reproduce `inner` fitted at
/// `inner_values`, one per way `outer` reduces to `inner`, measured at
/// `frequencies` (Hz). Empty when `outer` does not contain `inner`.
pub fn embeddings(
    outer: &Circuit,
    ranges: &[(f64, f64)],
    inner: &Circuit,
    inner_values: &[f64],
    frequencies: &[f64],
) -> Vec<Embedding> {
    let Some(inner_named) = values_by_name(inner, inner_values) else {
        return Vec::new();
    };
    if ranges.len() != outer.param_count() || frequencies.is_empty() {
        return Vec::new();
    }
    let target = commutative_signature(&inner.root);
    let targets = frequencies
        .iter()
        .map(|&f| {
            let z = inner.impedance(f, inner_values);
            (z.re, z.im)
        })
        .collect::<Vec<_>>();
    // The parameter slots of every element of `outer`.
    let mut slots: HashMap<String, (usize, usize)> = HashMap::new();
    let mut cursor = 0;
    for element in outer.elements() {
        let count = element.kind.param_count();
        slots.insert(element.name.clone(), (cursor, count));
        cursor += count;
    }
    let mut out: Vec<Embedding> = Vec::new();
    for root in reductions(&outer.root) {
        if commutative_signature(&root) != target {
            continue;
        }
        let Some(pairs) = match_elements(&inner.root, &root) else {
            continue;
        };
        let mut values = vec![f64::NAN; outer.param_count()];
        let mut boxes = ranges.to_vec();
        for (inner_name, outer_name) in &pairs {
            let (Some(own), Some(&(start, count))) =
                (inner_named.get(inner_name), slots.get(outer_name))
            else {
                continue;
            };
            for k in 0..count {
                let value = own[k];
                let (lo, hi) = &mut boxes[start + k];
                if value.is_finite() && value > 0.0 {
                    if value <= *lo {
                        *lo = value / BOX_MARGIN;
                    }
                    if value >= *hi {
                        *hi = value * BOX_MARGIN;
                    }
                }
                values[start + k] = value.clamp(*lo, *hi);
            }
        }
        let free = (0..values.len())
            .filter(|&index| values[index].is_nan())
            .collect::<Vec<_>>();
        if free.len() > MAX_FREE_PARAMETERS {
            continue;
        }
        if let Some(best) = null_values(outer, &mut boxes, &values, &free, frequencies, &targets) {
            let embedding = Embedding {
                values: best,
                ranges: boxes,
                free,
            };
            if !out.contains(&embedding) {
                out.push(embedding);
            }
        }
    }
    out
}

/// How far outside its box the grid looks for a removed element's null (a
/// factor): the data-derived boxes stop at the scales a fit needs, not at
/// the element's negligible limit (a Warburg of `σ/10⁴` still dominates a
/// milliohm spectrum), and the embedding widens them where the null lies.
const NULL_REACH: f64 = 1e6;

/// Fills the `free` slots of `values` with the grid point whose response
/// deviates least from `targets`, and widens `ranges` to contain it. Scale
/// parameters (resistances, capacitances, time constants) are also tried
/// [`NULL_REACH`] beyond their box; exponents stay inside theirs.
fn null_values(
    outer: &Circuit,
    ranges: &mut [(f64, f64)],
    values: &[f64],
    free: &[usize],
    frequencies: &[f64],
    targets: &[(f64, f64)],
) -> Option<Vec<f64>> {
    let exponents = exponent_slots(outer);
    let levels: Vec<Vec<f64>> = free
        .iter()
        .map(|&index| {
            let (lo, hi) = ranges[index];
            let mut options = if free.len() <= FULL_GRID_PARAMETERS {
                vec![lo, (lo * hi).sqrt(), hi]
            } else {
                vec![lo, hi]
            };
            if !exponents.contains(&index) {
                options.push(lo / NULL_REACH);
                options.push(hi * NULL_REACH);
            }
            options
        })
        .collect();
    let mut trial = values.to_vec();
    let mut best: Option<(f64, Vec<f64>)> = None;
    let total: usize = levels.iter().map(Vec::len).product();
    for combination in 0..total {
        let mut rest = combination;
        for (slot, options) in free.iter().zip(&levels) {
            trial[*slot] = options[rest % options.len()];
            rest /= options.len();
        }
        let deviation = frequencies
            .iter()
            .zip(targets)
            .map(|(&f, &(re, im))| {
                let z = outer.impedance(f, &trial);
                (z.re - re).hypot(z.im - im) / re.hypot(im)
            })
            .fold(0.0, f64::max);
        if deviation.is_finite() && best.as_ref().is_none_or(|(d, _)| deviation < *d) {
            best = Some((deviation, trial.clone()));
        }
    }
    let (_, values) = best?;
    for &slot in free {
        let (lo, hi) = &mut ranges[slot];
        if values[slot] < *lo {
            *lo = values[slot] / BOX_MARGIN;
        }
        if values[slot] > *hi {
            *hi = values[slot] * BOX_MARGIN;
        }
    }
    Some(values)
}

/// The depth-first slots of the bounded shape parameters (CPE `n`, the
/// generalised exponents): their boxes are physical limits, not scales.
fn exponent_slots(circuit: &Circuit) -> Vec<usize> {
    let mut slots = Vec::new();
    let mut cursor = 0;
    for element in circuit.elements() {
        for suffix in element.kind.parameter_suffixes() {
            if matches!(*suffix, "n" | "phi" | "alpha") {
                slots.push(cursor);
            }
            cursor += 1;
        }
    }
    slots
}
