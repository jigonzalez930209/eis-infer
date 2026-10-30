//! Canonical permutation of identical series relaxation blocks by time constant.

use crate::circuit::{Circuit, ElementKind, Node};

/// Index-free structural signature of a subtree (kinds only, no identifiers).
pub fn index_free_signature(node: &Node) -> String {
    match node {
        Node::Element(element) => kind_token(element.kind).to_string(),
        Node::Series(children) => {
            let inner = children
                .iter()
                .map(index_free_signature)
                .collect::<Vec<_>>()
                .join("-");
            format!("s({inner})")
        }
        Node::Parallel(children) => {
            let inner = children
                .iter()
                .map(index_free_signature)
                .collect::<Vec<_>>()
                .join(",");
            format!("p({inner})")
        }
    }
}

fn kind_token(kind: ElementKind) -> &'static str {
    match kind {
        ElementKind::R => "R",
        ElementKind::C => "C",
        ElementKind::L => "L",
        ElementKind::Cpe => "CPE",
        ElementKind::W => "W",
        ElementKind::Wo => "Wo",
        ElementKind::Ws => "Ws",
        ElementKind::Gerischer => "G",
    }
}

/// Structural equivalence signature: like [`index_free_signature`] but with
/// element kinds collapsed to their physical class — ideal `C` and `CPE` are
/// capacitive, `W`, `Wo`, `Ws` and `Gerischer` are diffusion. Two circuits
/// with the same signature are variants of one another: the free fit can
/// separate them only through their extra degrees of freedom, so the decision
/// reports the class alongside the winner (`docs/DATA.md`, the
/// `galeotti-lipo` `...-W1` / `...-Wo1` / `...-Ws1` split).
pub fn equivalence_signature(node: &Node) -> String {
    match node {
        Node::Element(element) => class_token(element.kind).to_string(),
        Node::Series(children) => {
            let inner = children
                .iter()
                .map(equivalence_signature)
                .collect::<Vec<_>>()
                .join("-");
            format!("s({inner})")
        }
        Node::Parallel(children) => {
            let inner = children
                .iter()
                .map(equivalence_signature)
                .collect::<Vec<_>>()
                .join(",");
            format!("p({inner})")
        }
    }
}

/// Commutative structural signature: like [`index_free_signature`], but the
/// children of a series or a parallel node are sorted, so two circuits that
/// differ only in the order of their series/parallel elements share it.
///
/// Element kinds stay exact: an ideal capacitor and a CPE are different
/// models, and so are the diffusion elements. Use [`equivalence_signature`]
/// when the physical class (not the exact element) is what matters.
pub fn commutative_signature(node: &Node) -> String {
    match node {
        Node::Element(element) => kind_token(element.kind).to_string(),
        Node::Series(children) => {
            let mut inner = children
                .iter()
                .map(commutative_signature)
                .collect::<Vec<_>>();
            inner.sort();
            format!("s({})", inner.join("-"))
        }
        Node::Parallel(children) => {
            let mut inner = children
                .iter()
                .map(commutative_signature)
                .collect::<Vec<_>>();
            inner.sort();
            format!("p({})", inner.join(","))
        }
    }
}

fn class_token(kind: ElementKind) -> &'static str {
    match kind {
        ElementKind::R => "R",
        ElementKind::L => "L",
        ElementKind::C | ElementKind::Cpe => "C",
        ElementKind::W | ElementKind::Wo | ElementKind::Ws | ElementKind::Gerischer => "D",
    }
}

/// Characteristic time constant of a `p(R,C)` or `p(R,CPE)` block, in seconds.
///
/// Returns `None` when the subtree is not one of those two signatures or when
/// a parameter is non-positive.
pub fn block_time_constant(node: &Node, params: &[f64]) -> Option<f64> {
    match index_free_signature(node).as_str() {
        "p(R,C)" if params.len() == 2 => Some(params[0] * params[1]),
        "p(R,CPE)" if params.len() == 3 && params[2] > 0.0 => Some(
            (params[0] * params[1])
                .max(f64::MIN_POSITIVE)
                .powf(1.0 / params[2]),
        ),
        _ => None,
    }
}

/// Permutes parameter sub-vectors of contiguous identical series blocks so
/// that their time constants are non-decreasing.
///
/// Impedance is invariant under the permutation. Parameter names stay tied to
/// depth-first positions (`R1` is always the faster of two swapped Debye
/// arcs). Does nothing when `params.len()` does not match the circuit.
pub fn canonicalize_series_time_constants(circuit: &Circuit, params: &mut [f64]) {
    if params.len() != circuit.param_count() {
        return;
    }
    canonicalize_node(&circuit.root, params, &mut 0);
}

fn canonicalize_node(node: &Node, params: &mut [f64], cursor: &mut usize) {
    match node {
        Node::Element(element) => {
            *cursor += element.kind.param_count();
        }
        Node::Parallel(children) => {
            for child in children {
                canonicalize_node(child, params, cursor);
            }
        }
        Node::Series(children) => {
            let mut starts = Vec::with_capacity(children.len());
            let mut local = *cursor;
            for child in children {
                starts.push(local);
                walk_count(child, &mut local);
            }
            let mut index = 0usize;
            while index < children.len() {
                let signature = index_free_signature(&children[index]);
                let mut end = index + 1;
                while end < children.len() && index_free_signature(&children[end]) == signature {
                    end += 1;
                }
                if end - index >= 2 {
                    permute_group(&children[index..end], &starts[index..end], params);
                }
                index = end;
            }
            for child in children {
                canonicalize_node(child, params, cursor);
            }
        }
    }
}

fn walk_count(node: &Node, cursor: &mut usize) {
    match node {
        Node::Element(element) => *cursor += element.kind.param_count(),
        Node::Series(children) | Node::Parallel(children) => {
            for child in children {
                walk_count(child, cursor);
            }
        }
    }
}

fn permute_group(blocks: &[Node], starts: &[usize], params: &mut [f64]) {
    let mut keyed = Vec::with_capacity(blocks.len());
    for (block, &start) in blocks.iter().zip(starts) {
        let count = block.param_count();
        let slice = params[start..start + count].to_vec();
        let Some(tau) = block_time_constant(block, &slice) else {
            return;
        };
        keyed.push((tau, start, slice));
    }
    let mut order = (0..keyed.len()).collect::<Vec<_>>();
    order.sort_by(|&a, &b| keyed[a].0.total_cmp(&keyed[b].0));
    let sorted = order
        .iter()
        .map(|&index| keyed[index].2.clone())
        .collect::<Vec<_>>();
    for (slot, values) in sorted.into_iter().enumerate() {
        let start = keyed[slot].1;
        params[start..start + values.len()].copy_from_slice(&values);
    }
}
