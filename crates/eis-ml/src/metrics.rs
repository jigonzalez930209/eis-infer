//! Per-class metrics, top-k accuracy and calibration error.

use serde::{Deserialize, Serialize};

/// Metrics of one class.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ClassMetrics {
    pub name: String,
    pub support: usize,
    pub precision: f64,
    pub recall: f64,
    pub f1: f64,
}

/// Evaluation report for a labelled dataset.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct EvaluationReport {
    pub accuracy: f64,
    pub top_k_accuracy: f64,
    /// Mean F1 over classes present in the labels.
    pub macro_f1: f64,
    /// Expected calibration error over 10 confidence bins.
    pub expected_calibration_error: f64,
    pub mean_entropy: f64,
    pub classes: Vec<ClassMetrics>,
    /// `confusion[true][predicted]`.
    pub confusion: Vec<Vec<usize>>,
}

/// Evaluates probability rows against labels.
///
/// `class_names` defines the class set; `top_k` is clamped to the class count.
/// An empty `class_names` returns a zeroed report with empty `classes` and
/// `confusion` sections instead of panicking.
pub fn evaluate(
    probabilities: &[Vec<f32>],
    labels: &[usize],
    class_names: &[String],
    top_k: usize,
) -> EvaluationReport {
    if class_names.is_empty() {
        return EvaluationReport {
            accuracy: 0.0,
            top_k_accuracy: 0.0,
            macro_f1: 0.0,
            expected_calibration_error: 0.0,
            mean_entropy: 0.0,
            classes: Vec::new(),
            confusion: Vec::new(),
        };
    }
    let class_count = class_names.len();
    let mut confusion = vec![vec![0usize; class_count]; class_count];
    let mut correct = 0usize;
    let mut top_k_correct = 0usize;
    let mut entropy_sum = 0.0f64;
    let mut confidence_bins = vec![(0usize, 0.0f64, 0.0f64); 10];
    for (row, &label) in probabilities.iter().zip(labels) {
        let prediction = argmax(row);
        if label < class_count && prediction < class_count {
            confusion[label][prediction] += 1;
        }
        if prediction == label {
            correct += 1;
        }
        let k = top_k.clamp(1, class_count);
        let mut order = (0..row.len()).collect::<Vec<_>>();
        order.sort_by(|&a, &b| row[b].total_cmp(&row[a]));
        if order.iter().take(k).any(|&index| index == label) {
            top_k_correct += 1;
        }
        entropy_sum += entropy(row) as f64;
        if let Some(&confidence) = row.get(prediction) {
            let bin = ((confidence.clamp(0.0, 1.0) * 10.0) as usize).min(9);
            let entry = &mut confidence_bins[bin];
            entry.0 += 1;
            entry.1 += f64::from(confidence);
            entry.2 += if prediction == label { 1.0 } else { 0.0 };
        }
    }
    let n = probabilities.len().max(1) as f64;
    let accuracy = correct as f64 / n;
    let top_k_accuracy = top_k_correct as f64 / n;
    let mean_entropy = entropy_sum / n;
    let expected_calibration_error = confidence_bins
        .iter()
        .filter(|(count, _, _)| *count > 0)
        .map(|(count, confidence, accuracy)| {
            let count = *count as f64;
            (count / n) * (confidence / count - accuracy / count).abs()
        })
        .sum();

    let mut classes = Vec::with_capacity(class_count);
    for index in 0..class_count {
        let true_positive = confusion[index][index] as f64;
        let false_positive = (0..class_count)
            .filter(|&row| row != index)
            .map(|row| confusion[row][index])
            .sum::<usize>() as f64;
        let false_negative = (0..class_count)
            .filter(|&column| column != index)
            .map(|column| confusion[index][column])
            .sum::<usize>() as f64;
        let precision = ratio(true_positive, true_positive + false_positive);
        let recall = ratio(true_positive, true_positive + false_negative);
        let f1 = if precision + recall > 0.0 {
            2.0 * precision * recall / (precision + recall)
        } else {
            0.0
        };
        classes.push(ClassMetrics {
            name: class_names[index].clone(),
            support: confusion[index].iter().sum(),
            precision,
            recall,
            f1,
        });
    }
    let present = classes
        .iter()
        .filter(|class| class.support > 0)
        .collect::<Vec<_>>();
    let macro_f1 = if present.is_empty() {
        0.0
    } else {
        present.iter().map(|class| class.f1).sum::<f64>() / present.len() as f64
    };

    EvaluationReport {
        accuracy,
        top_k_accuracy,
        macro_f1,
        expected_calibration_error,
        mean_entropy,
        classes,
        confusion,
    }
}

fn ratio(numerator: f64, denominator: f64) -> f64 {
    if denominator > 0.0 {
        numerator / denominator
    } else {
        0.0
    }
}

fn argmax(values: &[f32]) -> usize {
    let mut best = 0;
    for (index, value) in values.iter().enumerate() {
        if *value > values[best] {
            best = index;
        }
    }
    best
}

/// Shannon entropy of a probability row (nats).
pub fn entropy(probabilities: &[f32]) -> f32 {
    -probabilities
        .iter()
        .filter(|probability| **probability > 0.0)
        .map(|probability| probability * probability.ln())
        .sum::<f32>()
}
