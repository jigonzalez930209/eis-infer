//! The Kramers–Kronig-consistent band of a spectrum that fails Lin-KK.
//!
//! A measurement can violate Kramers–Kronig at one edge only: a battery
//! drifting at its lowest frequencies, an instrument artefact at its highest.
//! Rejecting the whole spectrum then discards a consistent band. When the full
//! spectrum fails, the band is searched by removing points from one edge, the
//! lowest frequencies first and then the highest, one at a time, until the
//! remainder passes Lin-KK. The cut is accepted only when it keeps at least
//! [`MIN_KEPT_FRACTION`] of the points and [`MIN_KEPT_DECADES`] decades;
//! otherwise the inconsistency is not confined to an edge and the spectrum
//! stays invalid. The report keeps the full spectrum's verdict and the cut.

use eis_core::ingest::ImportedSpectrum;
use eis_core::Spectrum;
use eis_fit::kk::{lin_kk, KkConfig, KkReport};

/// Fewest points the consistent band keeps, as a fraction of the spectrum.
const MIN_KEPT_FRACTION: f64 = 2.0 / 3.0;
/// Narrowest consistent band, in decades.
const MIN_KEPT_DECADES: f64 = 2.0;

/// The edge a cut removes points from.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub(super) enum Edge {
    Low,
    High,
}

/// A consistent band found by removing points from one edge.
pub(super) struct Band {
    pub imported: ImportedSpectrum,
    pub report: KkReport,
}

/// Searches the consistent band of a spectrum whose full Lin-KK failed.
///
/// Returns `None` when no single-edge cut inside the limits passes.
pub(super) fn consistent_band(
    imported: &ImportedSpectrum,
    full: &KkReport,
    config: &KkConfig,
) -> anyhow::Result<Option<Band>> {
    if full.status != "fail" {
        return Ok(None);
    }
    let mut points = imported.spectrum.points.clone();
    points.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
    let total = points.len();
    let max_removed = total - (MIN_KEPT_FRACTION * total as f64).ceil() as usize;
    for edge in [Edge::Low, Edge::High] {
        for removed in 1..=max_removed {
            let kept = match edge {
                Edge::Low => &points[removed..],
                Edge::High => &points[..total - removed],
            };
            let span = (kept[kept.len() - 1].frequency_hz / kept[0].frequency_hz).log10();
            if span < MIN_KEPT_DECADES {
                break;
            }
            // The band keeps the measurement's own point order, so a
            // frequency split indexes it like any ingested spectrum.
            let (low, high) = (kept[0].frequency_hz, kept[kept.len() - 1].frequency_hz);
            let in_band = imported
                .spectrum
                .points
                .iter()
                .filter(|point| point.frequency_hz >= low && point.frequency_hz <= high)
                .copied()
                .collect::<Vec<_>>();
            let spectrum = Spectrum::new(in_band)?;
            let report = lin_kk(&spectrum, config)?;
            // The band must be consistent on its own residual: a status
            // downgraded by the approximation or noise rules would accept a
            // band that still carries the other edge's inconsistency.
            if report.status != "fail" && report.relative_rms <= config.conditional_rms {
                let cut_hz = match edge {
                    Edge::Low => points[removed - 1].frequency_hz,
                    Edge::High => points[total - removed].frequency_hz,
                };
                let mut report = report;
                report.full_spectrum_status = Some(full.status.clone());
                report.band_cut = Some(eis_fit::kk::BandCut {
                    edge: match edge {
                        Edge::Low => "low".to_string(),
                        Edge::High => "high".to_string(),
                    },
                    removed_points: removed,
                    cut_frequency_hz: cut_hz,
                });
                report.warnings.push(format!(
                    "Kramers-Kronig inconsistent at the {} edge: {removed} of {total} points removed (cut at {cut_hz:.4} Hz); the analysis uses the consistent band",
                    match edge {
                        Edge::Low => "low-frequency",
                        Edge::High => "high-frequency",
                    }
                ));
                let mut trimmed = imported.clone();
                trimmed.spectrum = spectrum;
                return Ok(Some(Band {
                    imported: trimmed,
                    report,
                }));
            }
        }
    }
    Ok(None)
}

#[cfg(test)]
mod tests {
    use super::*;
    use eis_core::ingest::IngestConfig;

    /// `R0 + R1 / (1 + j w R1 C1)`, 40 points over 1 mHz-100 kHz, with the
    /// real part of the `corrupt` lowest-frequency points (or of eight points at
    /// each edge when `everywhere`) tripled to break Kramers-Kronig.
    fn spectrum(corrupt: usize, everywhere: bool) -> ImportedSpectrum {
        let (r0, r1, c1) = (10.0_f64, 100.0_f64, 1e-3_f64);
        let mut csv = String::from("frequency_hz,z_re,z_im\n");
        for index in 0..40 {
            let f = 10f64.powf(-3.0 + 8.0 * index as f64 / 39.0);
            let w = 2.0 * std::f64::consts::PI * f;
            let denominator = 1.0 + (w * r1 * c1).powi(2);
            let re = r0 + r1 / denominator;
            let im = -r1 * w * r1 * c1 / denominator;
            let broken = if everywhere {
                !(8..32).contains(&index)
            } else {
                index < corrupt
            };
            if broken {
                // A real part three times too large with the imaginary part
                // unchanged: no causal impedance pairs them.
                csv.push_str(&format!("{f},{},{im}\n", 3.0 * re));
                continue;
            }
            csv.push_str(&format!("{f},{re},{im}\n"));
        }
        ImportedSpectrum::from_csv_str(&csv, "test.csv", &IngestConfig::default())
            .expect("valid spectrum")
    }

    #[test]
    fn an_inconsistent_low_edge_is_cut_and_the_rest_kept() {
        let imported = spectrum(4, false);
        let config = KkConfig::default();
        let full = lin_kk(&imported.spectrum, &config).expect("Lin-KK");
        assert_eq!(full.status, "fail");
        let band = consistent_band(&imported, &full, &config)
            .expect("search runs")
            .expect("a consistent band exists");
        let cut = band.report.band_cut.as_ref().expect("cut recorded");
        assert_eq!(cut.edge, "low");
        assert!(
            cut.removed_points >= 4 && cut.removed_points <= 6,
            "{cut:?}"
        );
        assert_eq!(band.report.full_spectrum_status.as_deref(), Some("fail"));
        assert_ne!(band.report.status, "fail");
    }

    #[test]
    fn an_inconsistency_at_both_edges_is_not_cut() {
        let imported = spectrum(0, true);
        let config = KkConfig::default();
        let full = lin_kk(&imported.spectrum, &config).expect("Lin-KK");
        assert_eq!(full.status, "fail");
        assert!(consistent_band(&imported, &full, &config)
            .expect("search runs")
            .is_none());
    }
}
