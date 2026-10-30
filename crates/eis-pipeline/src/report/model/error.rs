//! Typed scientific errors for the the result contract contract.
//!
//! The the legacy report path reports scientific failures as free-form strings. the result contract keeps a
//! machine-readable code and a context vector, so a consumer can branch on
//! the reason without parsing prose.

use serde::{Deserialize, Serialize};

/// Stable error taxonomy.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum ErrorCode {
    InputInvalid,
    NoCandidates,
    AllFitsFailed,
    UncertifiedFit,
    ThresholdRejection,
    InternalError,
}

/// One key/value context item.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ErrorContext {
    pub key: String,
    pub value: String,
}

/// Machine-readable scientific error.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct TypedError {
    pub code: ErrorCode,
    pub message: String,
    pub context: Vec<ErrorContext>,
}

impl TypedError {
    /// Builds one error with no context.
    pub fn new(code: ErrorCode, message: impl Into<String>) -> Self {
        Self {
            code,
            message: message.into(),
            context: Vec::new(),
        }
    }

    /// Adds a context item and returns the error.
    pub fn with(mut self, key: impl Into<String>, value: impl Into<String>) -> Self {
        self.context.push(ErrorContext {
            key: key.into(),
            value: value.into(),
        });
        self
    }
}
