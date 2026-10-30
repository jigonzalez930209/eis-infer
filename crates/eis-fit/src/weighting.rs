//! Residual weighting shared by the fitting routines.

use serde::{Deserialize, Serialize};

/// Weighting of the residuals during a least-squares fit.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub enum Weighting {
    /// Real and imaginary parts weigh the same.
    Unit,
    /// Each point weighs `1/|Z|` (relative residual).
    Modulus,
}
