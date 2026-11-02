//! Structural edits of a circuit AST that keep the parameter values attached.
//!
//! Parameters are positional (depth-first order), so an edit that removes or
//! replaces an element shifts every later value. The helpers here carry the
//! values **by element name** instead: [`values_by_name`] detaches them,
//! the edits work on the tree, and [`bind_by_name`] re-attaches them to the
//! edited circuit. The candidate neighbourhood and the in-band limits share
//! them.

use crate::circuit::{Circuit, Element, ElementKind, Node};
use std::collections::HashMap;

/// Parameter values keyed by element name (`"CPE1" → [Q, n]`).
pub type NamedValues = HashMap<String, Vec<f64>>;

/// The values of `circuit` keyed by element name; `None` when the length of
/// `values` is not the circuit's parameter count.
pub fn values_by_name(circuit: &Circuit, values: &[f64]) -> Option<NamedValues> {
    if values.len() != circuit.param_count() {
        return None;
    }
    let mut named = NamedValues::new();
    let mut cursor = 0;
    for element in circuit.elements() {
        let count = element.kind.param_count();
        named.insert(
            element.name.clone(),
            values[cursor..cursor + count].to_vec(),
        );
        cursor += count;
    }
    Some(named)
}

/// The depth-first values of `circuit` from `named`: `None` for every
/// parameter of an element that `named` does not carry (or carries with the
/// wrong length).
pub fn bind_by_name(circuit: &Circuit, named: &NamedValues) -> Vec<Option<f64>> {
    let mut values = Vec::with_capacity(circuit.param_count());
    for element in circuit.elements() {
        let count = element.kind.param_count();
        match named.get(&element.name) {
            Some(own) if own.len() == count => values.extend(own.iter().map(|v| Some(*v))),
            _ => values.extend(std::iter::repeat_n(None, count)),
        }
    }
    values
}

/// The first `<token><k>` name that `taken` does not contain.
pub fn fresh_name(kind: ElementKind, taken: &dyn Fn(&str) -> bool) -> String {
    (1..)
        .map(|k| format!("{}{k}", kind.token()))
        .find(|name| !taken(name))
        .expect("an unused name exists")
}

/// A new leaf of `kind` whose name is unused in `circuit`.
pub fn fresh_element(kind: ElementKind, circuit: &Circuit) -> Node {
    let names = circuit
        .elements()
        .iter()
        .map(|element| element.name.clone())
        .collect::<Vec<_>>();
    Node::Element(Element {
        kind,
        name: fresh_name(kind, &|name| names.iter().any(|taken| taken == name)),
    })
}

/// A copy of `node` with its `index`-th leaf (depth-first) replaced by
/// `replacement`, or removed when it is `None`. A group left with one child
/// collapses to it; `None` when the removal empties the circuit.
pub fn edit_leaf(node: &Node, index: usize, replacement: Option<&Node>) -> Option<Node> {
    fn walk(
        node: &Node,
        index: usize,
        position: &mut usize,
        replacement: Option<&Node>,
    ) -> Option<Node> {
        match node {
            Node::Element(_) => {
                let current = *position;
                *position += 1;
                if current == index {
                    replacement.cloned()
                } else {
                    Some(node.clone())
                }
            }
            Node::Series(children) | Node::Parallel(children) => {
                let mut kept = children
                    .iter()
                    .filter_map(|child| walk(child, index, position, replacement))
                    .collect::<Vec<_>>();
                match kept.len() {
                    0 => None,
                    1 => kept.pop(),
                    _ => Some(if matches!(node, Node::Series(_)) {
                        Node::Series(kept)
                    } else {
                        Node::Parallel(kept)
                    }),
                }
            }
        }
    }
    walk(node, index, &mut 0, replacement)
}

/// True when the `index`-th leaf (depth-first) is a direct branch of a
/// parallel group.
pub fn leaf_in_parallel(root: &Node, index: usize) -> bool {
    fn walk(node: &Node, index: usize, position: &mut usize, parallel: bool) -> Option<bool> {
        match node {
            Node::Element(_) => {
                let current = *position;
                *position += 1;
                (current == index).then_some(parallel)
            }
            Node::Series(children) => children
                .iter()
                .find_map(|child| walk(child, index, position, false)),
            Node::Parallel(children) => children
                .iter()
                .find_map(|child| walk(child, index, position, true)),
        }
    }
    walk(root, index, &mut 0, false).unwrap_or(false)
}

/// Merges the bare resistors of every series group into its first one and
/// adds their values in `named`: two resistors in series are one parameter
/// the data cannot split.
pub fn merge_series_resistors(node: Node, named: &mut NamedValues) -> Node {
    match node {
        Node::Element(_) => node,
        Node::Parallel(children) => Node::Parallel(
            children
                .into_iter()
                .map(|child| merge_series_resistors(child, named))
                .collect(),
        ),
        Node::Series(children) => {
            let mut kept: Vec<Node> = Vec::new();
            let mut first: Option<String> = None;
            for child in children {
                let child = merge_series_resistors(child, named);
                if let Node::Element(element) = &child {
                    if element.kind == ElementKind::R {
                        if let Some(first) = &first {
                            let extra = named.get(&element.name).map_or(0.0, |v| v[0]);
                            if let Some(values) = named.get_mut(first) {
                                values[0] += extra;
                            }
                            continue;
                        }
                        first = Some(element.name.clone());
                    }
                }
                kept.push(child);
            }
            if kept.len() == 1 {
                kept.remove(0)
            } else {
                Node::Series(kept)
            }
        }
    }
}

/// Parses an edited tree back into a circuit and binds `named` to it.
///
/// Returns `None` when the tree does not form a valid circuit or a value is
/// missing.
pub fn rebuild(root: Node, named: &NamedValues) -> Option<(Circuit, Vec<f64>)> {
    let circuit: Circuit = root.to_string().parse().ok()?;
    let values = bind_by_name(&circuit, named)
        .into_iter()
        .collect::<Option<Vec<_>>>()?;
    Some((circuit, values))
}

/// Pairs the elements of two commutatively equal trees
/// ([`crate::commutative_signature`]): `(name in a, name in b)` for every
/// leaf. Children of a series or parallel node are matched by signature;
/// identical sibling subtrees (two equal arcs) are paired in order, which is
/// as valid as any other pairing because they are interchangeable. `None`
/// when the trees are not commutatively equal.
pub fn match_elements(a: &Node, b: &Node) -> Option<Vec<(String, String)>> {
    use crate::commutative_signature;
    match (a, b) {
        (Node::Element(x), Node::Element(y)) => {
            (x.kind == y.kind).then(|| vec![(x.name.clone(), y.name.clone())])
        }
        (Node::Series(xs), Node::Series(ys)) | (Node::Parallel(xs), Node::Parallel(ys))
            if std::mem::discriminant(a) == std::mem::discriminant(b) && xs.len() == ys.len() =>
        {
            let mut left = xs
                .iter()
                .map(|node| (commutative_signature(node), node))
                .collect::<Vec<_>>();
            let mut right = ys
                .iter()
                .map(|node| (commutative_signature(node), node))
                .collect::<Vec<_>>();
            left.sort_by(|p, q| p.0.cmp(&q.0));
            right.sort_by(|p, q| p.0.cmp(&q.0));
            let mut pairs = Vec::new();
            for ((sa, na), (sb, nb)) in left.iter().zip(&right) {
                if sa != sb {
                    return None;
                }
                pairs.extend(match_elements(na, nb)?);
            }
            Some(pairs)
        }
        _ => None,
    }
}
