//! Depth-first parameter vectors bound to a circuit AST.

use crate::circuit::Circuit;
use serde::{Deserialize, Serialize};

/// Ordered parameter vector in the depth-first order of [`Circuit::elements`].
///
/// The type is the compile-time contract for D1.2: a raw `Vec` cannot be
/// stored on a fitter configuration without going through [`ParameterOrder`].
/// Length is still checked when [`ParameterOrder::bind`] or the fitter runs.
#[derive(Clone, Debug, Default, PartialEq, Eq, Serialize, Deserialize)]
#[serde(transparent)]
pub struct ParameterOrder<T> {
    values: Vec<T>,
}

impl<T> ParameterOrder<T> {
    /// Empty vector: “no values supplied” (every parameter free, no guesses).
    pub fn empty() -> Self {
        Self { values: Vec::new() }
    }

    /// Wraps `values` without checking a circuit.
    ///
    /// Prefer [`ParameterOrder::bind`] at call sites that have a circuit. The
    /// fitter still rejects a length that does not match the circuit.
    pub fn from_values(values: Vec<T>) -> Self {
        Self { values }
    }

    /// Number of stored entries.
    pub fn len(&self) -> usize {
        self.values.len()
    }

    /// True when no entries are stored.
    pub fn is_empty(&self) -> bool {
        self.values.is_empty()
    }

    /// Borrowed slice in depth-first order.
    pub fn as_slice(&self) -> &[T] {
        &self.values
    }

    /// Owned vector in depth-first order.
    pub fn into_vec(self) -> Vec<T> {
        self.values
    }
}

impl ParameterOrder<f64> {
    /// Binds `values` to `circuit` when the lengths match.
    ///
    /// # Errors
    ///
    /// Fails when `values.len()` is not [`Circuit::param_count`].
    pub fn bind(circuit: &Circuit, values: Vec<f64>) -> anyhow::Result<Self> {
        anyhow::ensure!(
            values.len() == circuit.param_count(),
            "parameter vector has {} values but circuit {} has {} parameters",
            values.len(),
            circuit.code,
            circuit.param_count()
        );
        Ok(Self { values })
    }
}

impl ParameterOrder<Option<f64>> {
    /// Binds optional fixed values to `circuit` when the lengths match.
    ///
    /// # Errors
    ///
    /// Fails when `values.len()` is not [`Circuit::param_count`].
    pub fn bind_fixed(circuit: &Circuit, values: Vec<Option<f64>>) -> anyhow::Result<Self> {
        anyhow::ensure!(
            values.len() == circuit.param_count(),
            "fixed vector has {} values but circuit {} has {} parameters",
            values.len(),
            circuit.code,
            circuit.param_count()
        );
        Ok(Self { values })
    }
}

impl<T> AsRef<[T]> for ParameterOrder<T> {
    fn as_ref(&self) -> &[T] {
        &self.values
    }
}

impl<T> From<Vec<T>> for ParameterOrder<T> {
    fn from(values: Vec<T>) -> Self {
        Self::from_values(values)
    }
}
