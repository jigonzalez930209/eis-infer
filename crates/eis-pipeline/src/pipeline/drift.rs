//! Correction of a measurement that drifted during the sweep.
//!
//! A real cell changes while it is measured: a growing diffusion layer under a
//! DC bias, an electrode still conditioning, a temperature settling. The
//! Lin-KK drift test fits that change as `Z_k (1 + β t_k)`, `t_k` from 0 to 1
//! over the points in increasing frequency. When it is significant, the
//! measurement is divided by `1 + β t_k` and checked again. If the corrected
//! spectrum no longer drifts and does not fail Lin-KK, the analysis continues
//! on it and the report records the drift removed; otherwise the measurement
//! stays invalid. The correction is graded by what it leaves: a linear drift
//! leaves residuals at the noise level, while a change that is not linear (a
//! step, a settling) leaves serially correlated Lin-KK residuals, which the
//! decision does not treat as independent.
use eis_core::ingest::ImportedSpectrum;
use eis_core::{Point, Spectrum};
use eis_fit::kk::{lin_kk, CorrectedDrift, KkConfig, KkReport};

/// The measurement divided by its fitted linear drift, with its Lin-KK report.
pub(super) struct Corrected {
    pub imported: ImportedSpectrum,
    pub report: KkReport,
}

/// The measurement divided by `1 + fraction · t_k`, in its own point order.
fn divided(spectrum: &Spectrum, fraction: f64) -> anyhow::Result<Option<Spectrum>> {
    let n = spectrum.points.len();
    let mut order = (0..n).collect::<Vec<_>>();
    order.sort_by(|&a, &b| {
        spectrum.points[a]
            .frequency_hz
            .total_cmp(&spectrum.points[b].frequency_hz)
    });
    let mut position = vec![0.0f64; n];
    for (rank, &index) in order.iter().enumerate() {
        position[index] = rank as f64 / (n - 1).max(1) as f64;
    }
    let mut points = Vec::with_capacity(n);
    for (point, t) in spectrum.points.iter().zip(&position) {
        let factor = 1.0 + fraction * t;
        // A drift that reverses the sign of the impedance is not a drift.
        if factor.is_nan() || factor <= 0.0 {
            return Ok(None);
        }
        points.push(Point {
            frequency_hz: point.frequency_hz,
            z_re: point.z_re / factor,
            z_im: point.z_im / factor,
        });
    }
    Ok(Some(Spectrum::new(points)?))
}

/// The drift-corrected measurement when the Lin-KK report flags a sweep drift
/// that a linear correction removes; `None` when there is no drift to correct
/// or the correction does not remove it.
pub(super) fn corrected_for_drift(
    imported: &ImportedSpectrum,
    report: &KkReport,
    config: &KkConfig,
) -> anyhow::Result<Option<Corrected>> {
    let (Some(fraction), Some(f_statistic)) = (report.drift_fraction, report.drift_f_statistic)
    else {
        return Ok(None);
    };
    if !report.sweep_drift {
        return Ok(None);
    }
    let Some(spectrum) = divided(&imported.spectrum, fraction)? else {
        return Ok(None);
    };
    let mut corrected = lin_kk(&spectrum, config)?;
    if corrected.sweep_drift || corrected.status == "fail" {
        return Ok(None);
    }
    corrected.corrected_drift = Some(CorrectedDrift {
        fraction,
        f_statistic,
    });
    // A band cut made before the correction still describes the measurement.
    corrected.full_spectrum_status = report.full_spectrum_status.clone();
    corrected.band_cut = report.band_cut.clone();
    corrected.warnings.push(format!(
        "The measurement changed linearly during the sweep (about {:.1} % of |Z|, drift test F = {:.0}): the analysis uses the measurement divided by that drift",
        100.0 * fraction.abs(),
        f_statistic
    ));
    let mut out = imported.clone();
    out.spectrum = spectrum;
    Ok(Some(Corrected {
        imported: out,
        report: corrected,
    }))
}

#[cfg(test)]
mod tests {
    use super::*;
    use eis_core::ingest::IngestConfig;

    /// A Randles cell `R0 + 1/(jωC + 1/(R1 + σ(1-j)/√ω))`, 60 points from
    /// 100 kHz to 0.1 Hz swept from high to low frequency, multiplied by
    /// `drift(t)` with `t` the position in the sweep, plus 0.3 % noise.
    fn spectrum(drift: impl Fn(f64) -> f64) -> ImportedSpectrum {
        let (r0, r1, c1, sigma) = (50.0_f64, 200.0_f64, 2e-5_f64, 300.0_f64);
        let mut state = 12345u64;
        let mut noise = || {
            state = state
                .wrapping_mul(6364136223846793005)
                .wrapping_add(1442695040888963407);
            ((state >> 11) as f64 / (1u64 << 53) as f64 - 0.5) * 0.006
        };
        let mut csv = String::from("frequency_hz,z_re,z_im\n");
        for index in 0..60 {
            let f = 10f64.powf(5.0 - 6.0 * index as f64 / 59.0);
            let w = 2.0 * std::f64::consts::PI * f;
            let warburg = num_complex::Complex64::new(sigma, -sigma) / w.sqrt();
            let faradaic = num_complex::Complex64::new(r1, 0.0) + warburg;
            let z = r0 + 1.0 / (num_complex::Complex64::new(0.0, w * c1) + 1.0 / faradaic);
            let z = z * drift(index as f64 / 59.0);
            let z = z * num_complex::Complex64::new(1.0 + noise(), noise());
            csv.push_str(&format!("{f},{},{}\n", z.re, z.im));
        }
        ImportedSpectrum::from_csv_str(&csv, "drift.csv", &IngestConfig::default())
            .expect("spectrum")
    }

    #[test]
    fn a_stationary_measurement_is_left_alone() {
        let imported = spectrum(|_| 1.0);
        let report = lin_kk(&imported.spectrum, &KkConfig::default()).expect("Lin-KK");
        assert!(!report.sweep_drift);
        let corrected =
            corrected_for_drift(&imported, &report, &KkConfig::default()).expect("runs");
        assert!(corrected.is_none());
    }

    #[test]
    fn a_linear_drift_is_corrected() {
        let imported = spectrum(|t| 1.0 + 0.2 * t);
        let report = lin_kk(&imported.spectrum, &KkConfig::default()).expect("Lin-KK");
        assert!(report.sweep_drift, "the drift test must see a 20 % drift");
        let corrected = corrected_for_drift(&imported, &report, &KkConfig::default())
            .expect("runs")
            .expect("a linear drift is corrected");
        assert!(!corrected.report.sweep_drift);
        assert_ne!(corrected.report.status, "fail");
        let removed = corrected.report.corrected_drift.as_ref().expect("recorded");
        assert!(
            removed.fraction.abs() > 0.1,
            "fraction {}",
            removed.fraction
        );
        assert_eq!(corrected.imported.spectrum.points.len(), 60);
    }

    #[test]
    fn a_drift_that_is_not_linear_leaves_structured_residuals() {
        // A step of 30 % halfway through the sweep: dividing by a linear drift
        // cannot remove it, so the corrected spectrum is either still invalid
        // or carries serially correlated residuals, which the decision does
        // not treat as independent.
        let imported = spectrum(|t| if t < 0.5 { 1.0 } else { 1.3 });
        let report = lin_kk(&imported.spectrum, &KkConfig::default()).expect("Lin-KK");
        assert!(report.sweep_drift, "the drift test must see the step");
        let corrected =
            corrected_for_drift(&imported, &report, &KkConfig::default()).expect("runs");
        if let Some(corrected) = corrected {
            let z = corrected.report.residual_runs_z.expect("runs test");
            assert!(z < eis_fit::kk::STRUCTURED_RUNS_Z, "runs z {z}");
        }
    }
}
