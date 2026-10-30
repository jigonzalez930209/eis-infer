//! Native Top-5 comparison against an external tool ranking.

use crate::report::model::TopKModels;
use serde::{Deserialize, Serialize};
use std::collections::BTreeSet;

/// Overlap between the workspace Top-K and an external tool Top-K.
///
/// The object reports what the external tool actually stored. When the tool
/// only keeps its best model, `external_available` is false and the overlap is
/// `None`; absence is not converted into a fabricated ranking.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Top5ExternalComparison {
    pub spectrum_id: String,
    pub tool: String,
    pub tool_version: Option<String>,
    pub workspace: TopKModels,
    pub external: TopKModels,
    /// Number of canonical models present in both Top-K sets.
    pub overlap: usize,
    /// Canonical Jaccard; `None` when either set is empty.
    pub jaccard: Option<f64>,
    /// Number of structural classes present in both Top-K sets.
    pub class_overlap: usize,
    /// Class Jaccard; `None` when either set is empty.
    pub class_jaccard: Option<f64>,
    /// The external tool stored more than its best model.
    pub external_available: bool,
    pub note: String,
}

impl Top5ExternalComparison {
    /// Compares two stored Top-K views.
    ///
    /// # Errors
    ///
    /// Returns an error when the workspace Top-K has no models; the external
    /// set may be empty and is then marked unavailable.
    pub fn from_rankings(
        spectrum_id: impl Into<String>,
        tool: impl Into<String>,
        tool_version: Option<String>,
        workspace: &TopKModels,
        external: &TopKModels,
    ) -> anyhow::Result<Self> {
        anyhow::ensure!(!workspace.models.is_empty(), "the workspace Top-K is empty");
        let workspace_canonical = workspace
            .models
            .iter()
            .map(|model| model.canonical.clone())
            .collect::<BTreeSet<_>>();
        let external_canonical = external
            .models
            .iter()
            .map(|model| model.canonical.clone())
            .collect::<BTreeSet<_>>();
        let workspace_classes = workspace
            .models
            .iter()
            .map(|model| model.class.clone())
            .collect::<BTreeSet<_>>();
        let external_classes = external
            .models
            .iter()
            .map(|model| model.class.clone())
            .collect::<BTreeSet<_>>();
        let overlap = workspace_canonical
            .intersection(&external_canonical)
            .count();
        let class_overlap = workspace_classes.intersection(&external_classes).count();
        let external_available = !external.models.is_empty();
        Ok(Self {
            spectrum_id: spectrum_id.into(),
            tool: tool.into(),
            tool_version,
            workspace: workspace.clone(),
            external: external.clone(),
            overlap,
            jaccard: external_available
                .then(|| jaccard(&workspace_canonical, &external_canonical))
                .flatten(),
            class_overlap,
            class_jaccard: external_available
                .then(|| jaccard(&workspace_classes, &external_classes))
                .flatten(),
            external_available,
            note: if external_available {
                "External Top-K stored by the tool; overlap is descriptive, not a leaderboard."
                    .to_string()
            } else {
                "The external tool did not store a Top-K; overlap is unavailable, not zero."
                    .to_string()
            },
        })
    }
}

fn jaccard(left: &BTreeSet<String>, right: &BTreeSet<String>) -> Option<f64> {
    let union = left.union(right).count();
    if union == 0 {
        None
    } else {
        Some(left.intersection(right).count() as f64 / union as f64)
    }
}
