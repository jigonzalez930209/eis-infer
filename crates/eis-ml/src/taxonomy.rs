//! Circuit taxonomy: classes, equivalent circuits and parameter ranges.

use serde::{Deserialize, Serialize};

/// Problem class: name, equivalent circuit and parameter ranges.
///
/// `ranges` follows the depth-first parameter order of the circuit AST.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Class {
    pub name: String,
    pub circuit: String,
    pub ranges: Vec<(f64, f64)>,
}

/// Set of classes the model can propose.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Taxonomy {
    pub classes: Vec<Class>,
}

impl Default for Taxonomy {
    fn default() -> Self {
        let classes = [
            (
                "zarc",
                "R0-p(R1,CPE1)",
                vec![(1e-2, 1e3), (1e-2, 1e5), (1e-9, 1.), (0.5, 1.)],
            ),
            (
                "rc",
                "R0-p(R1,C1)",
                vec![(1e-2, 1e3), (1e-2, 1e5), (1e-9, 1.)],
            ),
            (
                "zarc2",
                "R0-p(R1,CPE1)-p(R2,CPE2)",
                vec![
                    (1e-2, 1e3),
                    (1e-2, 1e5),
                    (1e-9, 1.),
                    (0.5, 1.),
                    (1e-2, 1e5),
                    (1e-9, 1.),
                    (0.5, 1.),
                ],
            ),
            (
                "warburg",
                "R0-p(R1,CPE1)-W1",
                vec![(1e-2, 1e3), (1e-2, 1e5), (1e-9, 1.), (0.5, 1.), (1e-4, 1e4)],
            ),
            (
                "finite_open",
                "R0-p(R1,CPE1)-Wo1",
                vec![
                    (1e-2, 1e3),
                    (1e-2, 1e5),
                    (1e-9, 1.),
                    (0.5, 1.),
                    (1e-4, 1e4),
                    (1e-5, 1e5),
                ],
            ),
            (
                "finite_short",
                "R0-p(R1,CPE1)-Ws1",
                vec![
                    (1e-2, 1e3),
                    (1e-2, 1e5),
                    (1e-9, 1.),
                    (0.5, 1.),
                    (1e-4, 1e4),
                    (1e-5, 1e5),
                ],
            ),
            (
                "inductive",
                "R0-L0-p(R1,CPE1)",
                vec![(1e-2, 1e3), (1e-12, 1.), (1e-2, 1e5), (1e-9, 1.), (0.5, 1.)],
            ),
        ];
        Self {
            classes: classes
                .into_iter()
                .map(|(name, circuit, ranges)| Class {
                    name: name.to_string(),
                    circuit: circuit.to_string(),
                    ranges,
                })
                .collect(),
        }
    }
}
