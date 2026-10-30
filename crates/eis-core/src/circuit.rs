//! Equivalent-circuit elements, series/parallel AST, parser and evaluation.

use crate::math::complex_tanh;
use num_complex::Complex64;
use serde::{Deserialize, Serialize};
use std::{collections::HashSet, fmt, str::FromStr};

/// Maximum AST nesting depth (safety); a leaf counts as 1.
pub const MAX_DEPTH: usize = 16;
/// Maximum number of elements per circuit.
pub const MAX_ELEMENTS: usize = 64;

/// Supported equivalent-circuit elements.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub enum ElementKind {
    /// Ideal resistance: `Z = R`.
    R,
    /// Ideal capacitance: `Z = 1 / (j ω C)`.
    C,
    /// Ideal inductance: `Z = j ω L`.
    L,
    /// Constant phase element: `Z = 1 / (Q (j ω)^n)`.
    Cpe,
    /// Semi-infinite Warburg: `Z = (1 - j) σ / √ω`.
    W,
    /// Finite-length Warburg, open circuit: `Z = R coth(√(j ω τ)) / √(j ω τ)`.
    Wo,
    /// Finite-length Warburg, short circuit: `Z = R tanh(√(j ω τ)) / √(j ω τ)`.
    Ws,
    /// Gerischer element (diffusion with reaction): `Z = R / √(1 + j ω τ)`.
    Gerischer,
}

impl ElementKind {
    /// Number of free parameters (CPE, Wo, Ws and G consume two).
    pub fn param_count(self) -> usize {
        match self {
            ElementKind::Cpe | ElementKind::Wo | ElementKind::Ws | ElementKind::Gerischer => 2,
            _ => 1,
        }
    }

    fn from_token(token: &str) -> Option<Self> {
        Some(match token {
            "R" => ElementKind::R,
            "C" => ElementKind::C,
            "L" => ElementKind::L,
            "CPE" => ElementKind::Cpe,
            "W" => ElementKind::W,
            "Wo" => ElementKind::Wo,
            "Ws" => ElementKind::Ws,
            "G" => ElementKind::Gerischer,
            _ => return None,
        })
    }

    /// Impedance at angular frequency `w` (rad/s).
    ///
    /// `p` must contain at least `param_count()` consecutive values. Its
    /// length is not validated here; the caller upholds the invariant.
    pub fn impedance_at(self, w: f64, p: &[f64]) -> Complex64 {
        let j = Complex64::new(0.0, 1.0);
        match self {
            ElementKind::R => Complex64::new(p[0], 0.0),
            ElementKind::C => 1.0 / (j * w * p[0]),
            ElementKind::L => j * w * p[0],
            ElementKind::Cpe => 1.0 / (p[0] * (j * w).powf(p[1])),
            ElementKind::W => Complex64::new(1.0, -1.0) * p[0] / w.sqrt(),
            ElementKind::Wo => {
                let x = (j * w * p[1]).sqrt();
                p[0] / (x * complex_tanh(x))
            }
            ElementKind::Ws => {
                let x = (j * w * p[1]).sqrt();
                p[0] * complex_tanh(x) / x
            }
            ElementKind::Gerischer => p[0] / (1.0 + j * w * p[1]).sqrt(),
        }
    }
}

/// Element with a unique identifier inside the circuit (e.g. `CPE1`).
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Element {
    pub kind: ElementKind,
    pub name: String,
}

impl Element {
    /// Impedance at angular frequency `w` (rad/s) with the consecutive values
    /// of `p` that belong to this element.
    pub fn impedance_at(&self, w: f64, p: &[f64]) -> Complex64 {
        self.kind.impedance_at(w, p)
    }
}

/// Circuit AST: leaf (element), series connection or parallel connection.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub enum Node {
    Element(Element),
    /// Series connection: impedances add.
    Series(Vec<Node>),
    /// Parallel connection: admittances add.
    Parallel(Vec<Node>),
}

impl Node {
    /// Total number of elements in the subtree.
    pub fn element_count(&self) -> usize {
        match self {
            Node::Element(_) => 1,
            Node::Series(children) | Node::Parallel(children) => {
                children.iter().map(Node::element_count).sum()
            }
        }
    }

    /// Total number of free parameters in the subtree.
    pub fn param_count(&self) -> usize {
        match self {
            Node::Element(element) => element.kind.param_count(),
            Node::Series(children) | Node::Parallel(children) => {
                children.iter().map(Node::param_count).sum()
            }
        }
    }

    /// Subtree depth (a leaf is 1).
    pub fn depth(&self) -> usize {
        match self {
            Node::Element(_) => 1,
            Node::Series(children) | Node::Parallel(children) => {
                1 + children.iter().map(Node::depth).max().unwrap_or(0)
            }
        }
    }

    /// Elements in depth-first order, which is also their parameter order.
    pub fn elements(&self) -> Vec<&Element> {
        let mut out = Vec::new();
        self.collect_elements(&mut out);
        out
    }

    fn collect_elements<'a>(&'a self, out: &mut Vec<&'a Element>) {
        match self {
            Node::Element(element) => out.push(element),
            Node::Series(children) | Node::Parallel(children) => {
                for child in children {
                    child.collect_elements(out);
                }
            }
        }
    }

    /// Evaluates the impedance, consuming parameters from `cursor`.
    fn impedance_at(&self, w: f64, p: &[f64], cursor: &mut usize) -> Complex64 {
        match self {
            Node::Element(element) => {
                let count = element.kind.param_count();
                let z = element.impedance_at(w, &p[*cursor..*cursor + count]);
                *cursor += count;
                z
            }
            Node::Series(children) => children
                .iter()
                .map(|child| child.impedance_at(w, p, cursor))
                .sum(),
            Node::Parallel(children) => {
                let admittance = children
                    .iter()
                    .map(|child| 1.0 / child.impedance_at(w, p, cursor))
                    .sum::<Complex64>();
                1.0 / admittance
            }
        }
    }
}

impl fmt::Display for Node {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Node::Element(element) => write!(f, "{}", element.name),
            Node::Series(children) => {
                for (index, child) in children.iter().enumerate() {
                    if index > 0 {
                        write!(f, "-")?;
                    }
                    write!(f, "{child}")?;
                }
                Ok(())
            }
            Node::Parallel(children) => {
                write!(f, "p(")?;
                for (index, child) in children.iter().enumerate() {
                    if index > 0 {
                        write!(f, ",")?;
                    }
                    write!(f, "{child}")?;
                }
                write!(f, ")")
            }
        }
    }
}

/// Equivalent circuit declared in notation `R0-p(R1,CPE1)-Wo1`.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Circuit {
    /// Trimmed original code.
    pub code: String,
    /// AST root.
    pub root: Node,
}

impl Circuit {
    /// Number of free parameters (CPE, Wo and Ws consume two).
    pub fn param_count(&self) -> usize {
        self.root.param_count()
    }

    /// AST depth.
    pub fn depth(&self) -> usize {
        self.root.depth()
    }

    /// Elements in the order in which their parameters are consumed.
    pub fn elements(&self) -> Vec<&Element> {
        self.root.elements()
    }

    /// Complex impedance at frequency `f` (Hz) with parameters `p`.
    ///
    /// Parameters follow the order of [`Circuit::elements`].
    ///
    /// # Panics
    ///
    /// Panics if `p.len()` does not match [`Circuit::param_count`]; this is a
    /// programming error, not a data condition.
    pub fn impedance(&self, f: f64, p: &[f64]) -> Complex64 {
        assert_eq!(
            p.len(),
            self.param_count(),
            "wrong number of parameters for {}",
            self.code
        );
        let w = std::f64::consts::TAU * f;
        let mut cursor = 0;
        let z = self.root.impedance_at(w, p, &mut cursor);
        debug_assert_eq!(cursor, p.len());
        z
    }

    /// Impedance at all given frequencies.
    ///
    /// # Panics
    ///
    /// Same conditions as [`Circuit::impedance`].
    pub fn simulate(&self, frequencies: &[f64], p: &[f64]) -> Vec<Complex64> {
        frequencies.iter().map(|f| self.impedance(*f, p)).collect()
    }
}

impl FromStr for Circuit {
    type Err = anyhow::Error;

    /// Grammar:
    ///
    /// ```text
    /// circuit  := series
    /// series   := term ('-' term)*
    /// term     := element | parallel
    /// parallel := 'p' '(' series (',' series)+ ')'
    /// element  := kind identifier
    /// ```
    ///
    /// where `kind` is one of `R`, `C`, `L`, `CPE`, `W`, `Wo`, `Ws` and
    /// `identifier` is alphanumeric or `_`. Whitespace around symbols is
    /// allowed.
    ///
    /// # Errors
    ///
    /// Rejects empty codes, unknown elements, duplicate identifiers,
    /// unbalanced parentheses, parallel branches with fewer than two branches,
    /// and violations of [`MAX_DEPTH`] or [`MAX_ELEMENTS`].
    fn from_str(s: &str) -> Result<Self, Self::Err> {
        let mut parser = Parser::new(s);
        let root = parser.parse_series(0)?;
        parser.skip_ws();
        if parser.peek().is_some() {
            return Err(parser.error("unexpected content"));
        }
        // The recursion guard counts parser levels; enforcing the depth of the
        // built AST keeps `Circuit::depth()` inside the documented contract
        // (the parser check alone accepts one extra nesting level).
        anyhow::ensure!(
            root.depth() <= MAX_DEPTH,
            "circuit depth {} exceeds maximum {MAX_DEPTH}",
            root.depth()
        );
        if root.element_count() > MAX_ELEMENTS {
            anyhow::bail!(
                "circuit has {} elements; maximum is {MAX_ELEMENTS}",
                root.element_count()
            );
        }
        let mut seen = HashSet::new();
        for element in root.elements() {
            if !seen.insert(element.name.as_str()) {
                anyhow::bail!("duplicate identifier: {}", element.name);
            }
        }
        Ok(Self {
            code: s.trim().to_string(),
            root,
        })
    }
}

/// Recursive-descent parser for the circuit grammar.
struct Parser<'a> {
    src: &'a str,
    bytes: &'a [u8],
    i: usize,
}

impl<'a> Parser<'a> {
    fn new(src: &'a str) -> Self {
        Self {
            src,
            bytes: src.as_bytes(),
            i: 0,
        }
    }

    fn skip_ws(&mut self) {
        while matches!(self.peek(), Some(byte) if byte.is_ascii_whitespace()) {
            self.i += 1;
        }
    }

    fn peek(&self) -> Option<u8> {
        self.bytes.get(self.i).copied()
    }

    fn error(&self, message: impl fmt::Display) -> anyhow::Error {
        anyhow::anyhow!(
            "{message} (position {} of '{}')",
            self.i + 1,
            self.src.trim()
        )
    }

    fn parse_series(&mut self, depth: usize) -> anyhow::Result<Node> {
        if depth > MAX_DEPTH {
            return Err(self.error(format!("maximum depth {MAX_DEPTH} exceeded")));
        }
        let mut terms = vec![self.parse_term(depth)?];
        loop {
            self.skip_ws();
            if self.peek() != Some(b'-') {
                break;
            }
            self.i += 1;
            terms.push(self.parse_term(depth)?);
        }
        Ok(if terms.len() == 1 {
            terms.pop().expect("one term")
        } else {
            Node::Series(terms)
        })
    }

    fn parse_term(&mut self, depth: usize) -> anyhow::Result<Node> {
        self.skip_ws();
        let start = self.i;
        while matches!(self.peek(), Some(byte) if byte.is_ascii_alphabetic()) {
            self.i += 1;
        }
        if self.i == start {
            return Err(self.error("expected an element or `p(...)`"));
        }
        let token = &self.src[start..self.i];
        let mut lookahead = self.i;
        while matches!(self.bytes.get(lookahead), Some(byte) if byte.is_ascii_whitespace()) {
            lookahead += 1;
        }
        if token == "p" && self.bytes.get(lookahead) == Some(&b'(') {
            self.i = lookahead + 1;
            return self.parse_parallel(depth + 1);
        }
        let kind = ElementKind::from_token(token)
            .ok_or_else(|| self.error(format!("unknown element: {token}")))?;
        let id_start = self.i;
        while matches!(self.peek(), Some(byte) if byte.is_ascii_alphanumeric() || byte == b'_') {
            self.i += 1;
        }
        if self.i == id_start {
            return Err(self.error(format!("{token} is missing an identifier (e.g. {token}1)")));
        }
        Ok(Node::Element(Element {
            kind,
            name: self.src[start..self.i].to_string(),
        }))
    }

    fn parse_parallel(&mut self, depth: usize) -> anyhow::Result<Node> {
        if depth > MAX_DEPTH {
            return Err(self.error(format!("maximum depth {MAX_DEPTH} exceeded")));
        }
        let mut branches = Vec::new();
        loop {
            branches.push(self.parse_series(depth)?);
            self.skip_ws();
            match self.peek() {
                Some(b',') => self.i += 1,
                Some(b')') => {
                    self.i += 1;
                    break;
                }
                Some(_) => return Err(self.error("expected `,` or `)`")),
                None => return Err(self.error("missing `)`")),
            }
        }
        if branches.len() < 2 {
            return Err(self.error("`p(...)` needs at least two branches"));
        }
        Ok(Node::Parallel(branches))
    }
}
