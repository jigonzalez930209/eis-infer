//! Frequency-split preparation and held-out evaluation.

use crate::config::SplitConfig;
use crate::report::model::analysis::{
    PredictionMetrics, PredictionSample, PredictionSeries, Top5PredictionEnvelope,
};
use crate::report::{
    full_measurement_scope, train_only_scope, ModelPredictionMetrics, SplitEvidence,
};
use eis_core::commutative_signature;
use eis_core::ingest::ImportedSpectrum;
use eis_core::split::FrequencySplitPlan;
use eis_core::{Circuit, Point, Spectrum};
use eis_fit::decision::Decision;
use eis_fit::fitting::FitResult;
use eis_fit::stats::RankedCandidate;

/// Training spectrum and split evidence of one run.
pub(super) struct PreparedSplit {
    pub(super) spectrum: Spectrum,
    pub(super) evidence: SplitEvidence,
}

pub(super) fn prepare_split(
    imported: &ImportedSpectrum,
    split: &SplitConfig,
) -> anyhow::Result<PreparedSplit> {
    let frequencies = imported
        .spectrum
        .points
        .iter()
        .map(|point| point.frequency_hz)
        .collect::<Vec<_>>();
    let plan = FrequencySplitPlan::from_frequencies(
        &frequencies,
        split.scheme,
        split.fraction,
        split.seed,
    )
    .map_err(anyhow::Error::msg)?;
    let points = plan
        .train_indices
        .iter()
        .filter_map(|index| imported.spectrum.points.get(*index))
        .copied()
        .collect::<Vec<_>>();
    let spectrum = Spectrum::new(points)?;
    let evidence = SplitEvidence {
        train_points: plan.train_indices.len(),
        test_points: plan.test_indices.len(),
        strict_train_only: true,
        test_evaluated: false,
        test_relative_rmse: None,
        top5_prediction: None,
        support_prediction: None,
        prediction: None,
        top5_metrics: Vec::new(),
        test_relative_residuals: Vec::new(),
        top5_best_relative_rmse: None,
        top5_median_relative_rmse: None,
        top5_worst_relative_rmse: None,
        top1_advantage: None,
        train_sufficiency: None,
        qc_scope: full_measurement_scope(),
        modeling_scope: train_only_scope(),
        plan,
    };
    Ok(PreparedSplit { spectrum, evidence })
}

pub(super) fn evaluate_test_split(
    evidence: &mut SplitEvidence,
    imported: &ImportedSpectrum,
    fits: &[Option<FitResult>],
    decision: &Decision,
    ranked: &[RankedCandidate],
) {
    let Some(selected) = decision.selected_circuit.as_deref() else {
        return;
    };
    let Some(fit) = fits.iter().flatten().find(|fit| fit.circuit == selected) else {
        return;
    };
    let Ok(circuit) = selected.parse::<Circuit>() else {
        return;
    };
    let parameters = fit
        .parameters
        .iter()
        .map(|parameter| parameter.value)
        .collect::<Vec<_>>();
    let test_points = evidence
        .plan
        .test_indices
        .iter()
        .filter_map(|index| imported.spectrum.points.get(*index))
        .copied()
        .collect::<Vec<_>>();
    evidence.test_relative_rmse = test_relative_rmse(&circuit, &parameters, &test_points);
    evidence.test_evaluated = evidence.test_relative_rmse.is_some();
    let observed = test_points
        .iter()
        .map(|point| PredictionSample {
            frequency_hz: point.frequency_hz,
            real_ohm: point.z_re,
            imag_ohm: point.z_im,
        })
        .collect::<Vec<_>>();
    let predicted = test_points
        .iter()
        .map(|point| {
            let value = circuit.impedance(point.frequency_hz, &parameters);
            PredictionSample {
                frequency_hz: point.frequency_hz,
                real_ohm: value.re,
                imag_ohm: value.im,
            }
        })
        .collect::<Vec<_>>();
    evidence.prediction = PredictionMetrics::from_samples(&observed, &predicted).ok();
    evidence.test_relative_residuals = observed
        .iter()
        .zip(&predicted)
        .filter_map(|(observed, predicted)| {
            let denominator = observed.real_ohm.hypot(observed.imag_ohm);
            if denominator <= 0.0 {
                return None;
            }
            let error = (predicted.real_ohm - observed.real_ohm)
                .hypot(predicted.imag_ohm - observed.imag_ohm);
            let value = error / denominator;
            value.is_finite().then_some(value)
        })
        .collect();
    let (envelope, support, metrics) = top5_envelope(fits, ranked, &test_points);
    let mut values = metrics
        .iter()
        .map(|model| model.metrics.relative_rmse)
        .filter(|value| value.is_finite())
        .collect::<Vec<_>>();
    values.sort_by(f64::total_cmp);
    if !values.is_empty() {
        evidence.top5_best_relative_rmse = values.first().copied();
        evidence.top5_worst_relative_rmse = values.last().copied();
        evidence.top5_median_relative_rmse = median(&values);
        if let (Some(median), Some(selected)) = (
            evidence.top5_median_relative_rmse,
            evidence
                .prediction
                .as_ref()
                .map(|model| model.relative_rmse),
        ) {
            evidence.top1_advantage = Some(median - selected);
        }
    }
    evidence.top5_prediction = envelope;
    evidence.support_prediction = support;
    evidence.top5_metrics = metrics;
}

fn median(sorted: &[f64]) -> Option<f64> {
    if sorted.is_empty() {
        return None;
    }
    let middle = sorted.len() / 2;
    if sorted.len().is_multiple_of(2) {
        Some((sorted[middle - 1] + sorted[middle]) / 2.0)
    } else {
        Some(sorted[middle])
    }
}

fn test_relative_rmse(circuit: &Circuit, parameters: &[f64], points: &[Point]) -> Option<f64> {
    if points.is_empty() {
        return None;
    }
    let mut sum = 0.0;
    for point in points {
        let observed = point.z();
        let denominator = observed.norm_sqr();
        if denominator <= 0.0 {
            return None;
        }
        let predicted = circuit.impedance(point.frequency_hz, parameters);
        sum += (predicted - observed).norm_sqr() / denominator;
    }
    Some((sum / points.len() as f64).sqrt())
}

/// The Top-5 envelope, the support-set envelope and the Top-5 metrics.
type Envelopes = (
    Option<Top5PredictionEnvelope>,
    Option<Top5PredictionEnvelope>,
    Vec<ModelPredictionMetrics>,
);

fn top5_envelope(
    fits: &[Option<FitResult>],
    ranked: &[RankedCandidate],
    test_points: &[Point],
) -> Envelopes {
    if test_points.is_empty() {
        return (None, None, Vec::new());
    }
    let observed = test_points
        .iter()
        .map(|point| PredictionSample {
            frequency_hz: point.frequency_hz,
            real_ohm: point.z_re,
            imag_ohm: point.z_im,
        })
        .collect::<Vec<_>>();
    let mut seen = std::collections::BTreeSet::new();
    let mut series = Vec::new();
    let mut metrics = Vec::new();
    // The prediction envelope is the raw AICc Top-5, before the parsimony
    // policy; `ranked` is in policy order, so sort a copy by AICc first.
    let mut raw = ranked
        .iter()
        .filter(|entry| entry.converged && entry.discarded.is_none())
        .collect::<Vec<_>>();
    raw.sort_by(|left, right| {
        left.statistics
            .aicc
            .total_cmp(&right.statistics.aicc)
            .then_with(|| left.name.cmp(&right.name))
    });
    let best_aicc = raw.first().map(|entry| entry.statistics.aicc);
    let mut support = Vec::new();
    for candidate in raw {
        let canonical = candidate
            .circuit
            .parse::<Circuit>()
            .map(|circuit| commutative_signature(&circuit.root))
            .unwrap_or_else(|_| candidate.circuit.clone());
        if !seen.insert(canonical.clone()) {
            continue;
        }
        let Some(fit) = fits
            .iter()
            .flatten()
            .find(|fit| fit.circuit == candidate.circuit)
        else {
            continue;
        };
        let Ok(circuit) = candidate.circuit.parse::<Circuit>() else {
            continue;
        };
        let parameters = fit
            .parameters
            .iter()
            .map(|parameter| parameter.value)
            .collect::<Vec<_>>();
        let points = test_points
            .iter()
            .map(|point| {
                let z = circuit.impedance(point.frequency_hz, &parameters);
                PredictionSample {
                    frequency_hz: point.frequency_hz,
                    real_ohm: z.re,
                    imag_ohm: z.im,
                }
            })
            .collect::<Vec<_>>();
        if let Ok(metric) = PredictionMetrics::from_samples(&observed, &points) {
            metrics.push(ModelPredictionMetrics {
                model: candidate.name.clone(),
                canonical: Some(canonical.clone()),
                metrics: metric,
            });
        }
        let in_support = best_aicc.is_some_and(|best| {
            candidate.statistics.aicc - best <= crate::report::model::analysis::SUPPORT_WINDOW
        });
        if in_support {
            support.push(PredictionSeries {
                model: candidate.name.clone(),
                points: points.clone(),
            });
        }
        series.push(PredictionSeries {
            model: candidate.name.clone(),
            points,
        });
        if series.len() == 5 {
            break;
        }
    }
    let envelope_of = |series: &[PredictionSeries]| {
        (series.len() >= 2)
            .then(|| Top5PredictionEnvelope::from_series(series).ok())
            .flatten()
    };
    (envelope_of(&series), envelope_of(&support), metrics)
}
