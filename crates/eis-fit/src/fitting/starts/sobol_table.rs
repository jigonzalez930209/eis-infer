//! Joe–Kuo direction numbers for the Sobol sequence.
//!
//! Source: Joe & Kuo (2008), *Constructing Sobol sequences with better
//! two-dimensional projections*, SIAM J. Sci. Comput. 30(5), 2635–2654.
//! The rows below are the first 31 rows of `new-joe-kuo-6.21201`, covering
//! dimensions 2–32. Dimension 1 is the van der Corput sequence and is
//! generated analytically.
//!
//! Each row stores the primitive-polynomial middle coefficients (`a`) and the
//! initial direction numbers (`m_1..m_s`). The direction numbers are rebuilt
//! at run time by the standard recurrence in `sobol.rs`.

/// One primitive polynomial and its initial direction numbers.
pub(super) struct SobolRow {
    /// Middle coefficients `a_1..a_{s-1}`, packed low bit first.
    pub(super) coefficient: u32,
    /// Initial direction numbers `m_1..m_s`.
    pub(super) initial: &'static [u32],
}

/// Highest dimension with a checked-in polynomial.
pub(super) const MAX_DIMENSIONS: usize = 32;

/// Polynomial rows for dimensions 2–32.
pub(super) const ROWS: [SobolRow; MAX_DIMENSIONS - 1] = [
    SobolRow {
        coefficient: 0,
        initial: &[1],
    },
    SobolRow {
        coefficient: 1,
        initial: &[1, 3],
    },
    SobolRow {
        coefficient: 1,
        initial: &[1, 3, 1],
    },
    SobolRow {
        coefficient: 2,
        initial: &[1, 1, 1],
    },
    SobolRow {
        coefficient: 1,
        initial: &[1, 1, 3, 3],
    },
    SobolRow {
        coefficient: 4,
        initial: &[1, 3, 5, 13],
    },
    SobolRow {
        coefficient: 2,
        initial: &[1, 1, 5, 5, 17],
    },
    SobolRow {
        coefficient: 4,
        initial: &[1, 1, 5, 5, 5],
    },
    SobolRow {
        coefficient: 7,
        initial: &[1, 1, 7, 11, 19],
    },
    SobolRow {
        coefficient: 11,
        initial: &[1, 1, 5, 1, 1],
    },
    SobolRow {
        coefficient: 13,
        initial: &[1, 1, 1, 3, 11],
    },
    SobolRow {
        coefficient: 14,
        initial: &[1, 3, 5, 5, 31],
    },
    SobolRow {
        coefficient: 1,
        initial: &[1, 3, 3, 9, 7, 49],
    },
    SobolRow {
        coefficient: 13,
        initial: &[1, 1, 1, 15, 21, 21],
    },
    SobolRow {
        coefficient: 16,
        initial: &[1, 3, 1, 13, 27, 49],
    },
    SobolRow {
        coefficient: 19,
        initial: &[1, 1, 1, 15, 7, 5],
    },
    SobolRow {
        coefficient: 22,
        initial: &[1, 3, 1, 15, 13, 25],
    },
    SobolRow {
        coefficient: 25,
        initial: &[1, 1, 5, 5, 19, 61],
    },
    SobolRow {
        coefficient: 1,
        initial: &[1, 3, 7, 11, 23, 15, 103],
    },
    SobolRow {
        coefficient: 4,
        initial: &[1, 3, 7, 13, 13, 15, 69],
    },
    SobolRow {
        coefficient: 7,
        initial: &[1, 1, 3, 13, 7, 35, 63],
    },
    SobolRow {
        coefficient: 8,
        initial: &[1, 3, 5, 9, 1, 25, 53],
    },
    SobolRow {
        coefficient: 14,
        initial: &[1, 3, 1, 13, 9, 35, 107],
    },
    SobolRow {
        coefficient: 19,
        initial: &[1, 3, 1, 5, 27, 61, 31],
    },
    SobolRow {
        coefficient: 21,
        initial: &[1, 1, 5, 11, 19, 41, 61],
    },
    SobolRow {
        coefficient: 28,
        initial: &[1, 3, 5, 3, 3, 13, 69],
    },
    SobolRow {
        coefficient: 31,
        initial: &[1, 1, 7, 13, 1, 19, 1],
    },
    SobolRow {
        coefficient: 32,
        initial: &[1, 3, 7, 5, 13, 19, 59],
    },
    SobolRow {
        coefficient: 37,
        initial: &[1, 1, 3, 9, 25, 29, 41],
    },
    SobolRow {
        coefficient: 41,
        initial: &[1, 3, 5, 13, 23, 1, 55],
    },
    SobolRow {
        coefficient: 42,
        initial: &[1, 3, 7, 3, 13, 59, 17],
    },
];
