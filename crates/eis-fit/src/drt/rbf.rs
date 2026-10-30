//! Tikhonov-regularized Gaussian RBF representation of the DRT.
//!
//! The distribution is `γ(ln τ) = Σ w_k φ_k(ln τ)`, where each `φ_k` is a
//! normalized Gaussian in log time. The impedance columns are integrated over
//! a fine quadrature grid, and the weights are regularized with the same
//! second-difference operator and L-curve selection as the grid solver.

use super::solver::GridSolution;
use super::DrtConfig;
use crate::linalg::lstsq_qr;
use crate::weighting::Weighting;
use num_complex::Complex64;

/// Precomputed RBF design matrix; the regularization rows are added per λ.
struct RbfSystem {
    /// Data rows without the regularization block.
    data: Vec<Vec<f64>>,
    /// Right-hand side of the data rows.
    rhs: Vec<f64>,
    /// Squared norm of the distribution columns of the data rows.
    data_norm2: f64,
    /// Total number of columns (centers + series R + optional L).
    columns: usize,
    /// RBF centers in `ln τ`.
    centers: Vec<f64>,
    /// Gaussian width in `ln τ`.
    sigma: f64,
    /// Density evaluation grid.
    taus: Vec<f64>,
    /// `Δln τ` of the density grid.
    spacing: f64,
    /// Scalar residual weights per frequency.
    scalar_weights: Vec<f64>,
    /// Measured impedances.
    impedances: Vec<Complex64>,
    /// Whether the series inductance column exists.
    has_inductance: bool,
}

/// Solves the RBF system for every regularization strength.
pub(super) fn solve_grid(
    frequencies: &[f64],
    impedances: &[Complex64],
    taus: &[f64],
    config: &DrtConfig,
    lambdas: &[f64],
) -> anyhow::Result<Vec<GridSolution>> {
    let system = RbfSystem::new(frequencies, impedances, taus, config)?;
    lambdas.iter().map(|lambda| system.solve(*lambda)).collect()
}

impl RbfSystem {
    /// Builds the RBF data matrix and its quadrature support.
    fn new(
        frequencies: &[f64],
        impedances: &[Complex64],
        taus: &[f64],
        config: &DrtConfig,
    ) -> anyhow::Result<Self> {
        anyhow::ensure!(taus.len() >= 2, "the DRT grid needs at least two cells");
        anyhow::ensure!(
            config.max_terms >= 3,
            "TR-RBF needs max_terms >= 3 for the second-difference regularizer"
        );
        let x_min = taus[0].ln();
        let x_max = taus[taus.len() - 1].ln();
        let decades = (x_max - x_min) / std::f64::consts::LN_10;
        let centers_count = ((decades * config.rbf_centers_per_decade as f64).round() as usize + 1)
            .clamp(3, config.max_terms);
        let sigma = config.rbf_width_decades * std::f64::consts::LN_10;
        anyhow::ensure!(sigma > 0.0, "TR-RBF width must be positive");
        let centers = (0..centers_count)
            .map(|index| x_min + (x_max - x_min) * index as f64 / (centers_count - 1) as f64)
            .collect::<Vec<_>>();
        let quadrature = quadrature_grid(x_min, x_max, sigma);
        let has_inductance = config.include_inductance;
        let columns = centers_count + 1 + usize::from(has_inductance);
        let data_rows = frequencies.len() * 2;
        let mut data = vec![vec![0.0f64; columns]; data_rows];
        let mut rhs = vec![0.0f64; data_rows];
        let mut scalar_weights = Vec::with_capacity(frequencies.len());
        let mut data_norm2 = 0.0f64;

        for (index, (&frequency, impedance)) in frequencies.iter().zip(impedances).enumerate() {
            let omega = std::f64::consts::TAU * frequency;
            let weight = match config.weighting {
                Weighting::Unit => 1.0,
                Weighting::Modulus => 1.0 / impedance.norm().max(1e-300),
            };
            scalar_weights.push(weight);
            let real_row = 2 * index;
            let imag_row = real_row + 1;
            data[real_row][centers_count] = weight;
            rhs[real_row] = impedance.re * weight;
            if has_inductance {
                data[imag_row][centers_count + 1] = weight * omega;
            }
            rhs[imag_row] = impedance.im * weight;

            for (column, center) in centers.iter().enumerate() {
                let mut real = 0.0;
                let mut imag = 0.0;
                for &(x, quadrature_weight) in &quadrature {
                    let z = (x - center) / sigma;
                    if z.abs() > 4.5 {
                        continue;
                    }
                    let phi = (-0.5 * z * z).exp() / (sigma * std::f64::consts::TAU.sqrt())
                        * quadrature_weight;
                    let tau = x.exp();
                    let denominator = 1.0 + (omega * tau).powi(2);
                    real += phi / denominator;
                    imag -= phi * omega * tau / denominator;
                }
                data[real_row][column] = weight * real;
                data[imag_row][column] = weight * imag;
            }
            for value in data[real_row].iter().take(centers_count) {
                data_norm2 += value * value;
            }
            for value in data[imag_row].iter().take(centers_count) {
                data_norm2 += value * value;
            }
        }

        Ok(Self {
            data,
            rhs,
            data_norm2,
            columns,
            centers,
            sigma,
            taus: taus.to_vec(),
            spacing: (taus[1] / taus[0]).ln(),
            scalar_weights,
            impedances: impedances.to_vec(),
            has_inductance,
        })
    }

    /// Solves one regularization strength.
    fn solve(&self, lambda: f64) -> anyhow::Result<GridSolution> {
        anyhow::ensure!(lambda > 0.0, "regularization must be positive");
        let centers = self.centers.len();
        let regular_rows = centers.saturating_sub(2);
        let rows = self.data.len() + regular_rows;
        let mut design = vec![vec![0.0f64; self.columns]; rows];
        let mut rhs = vec![0.0f64; rows];
        for (row, values) in self.data.iter().enumerate() {
            design[row].copy_from_slice(values);
            rhs[row] = self.rhs[row];
        }
        let d_norm = (6.0 * regular_rows as f64).sqrt().max(f64::MIN_POSITIVE);
        let scale = self.data_norm2.sqrt() / d_norm;
        let factor = lambda.sqrt() * scale;
        for column in 1..centers - 1 {
            let row = self.data.len() + column - 1;
            design[row][column - 1] = factor;
            design[row][column] = -2.0 * factor;
            design[row][column + 1] = factor;
        }

        let mut norms = vec![0.0f64; self.columns];
        for row in &design {
            for (column, value) in row.iter().enumerate() {
                norms[column] += value * value;
            }
        }
        for (column, norm) in norms.iter_mut().enumerate() {
            *norm = norm.sqrt();
            anyhow::ensure!(
                *norm > 0.0,
                "RBF column {column} carries no information in the DRT"
            );
            for row in &mut design {
                row[column] /= *norm;
            }
        }
        let scaled = lstsq_qr(design, rhs)
            .ok_or_else(|| anyhow::anyhow!("could not solve the RBF DRT system"))?;
        let solution = scaled
            .iter()
            .zip(&norms)
            .map(|(value, norm)| value / norm)
            .collect::<Vec<_>>();
        let weights = &solution[..centers];
        let series_resistance = solution[centers];
        let inductance = if self.has_inductance {
            solution[centers + 1]
        } else {
            0.0
        };

        let mut coefficients = Vec::with_capacity(self.taus.len());
        for &tau in &self.taus {
            let x = tau.ln();
            let mut gamma = 0.0;
            for (center, weight) in self.centers.iter().zip(weights) {
                let z = (x - center) / self.sigma;
                if z.abs() <= 4.5 {
                    gamma +=
                        weight * (-0.5 * z * z).exp() / (self.sigma * std::f64::consts::TAU.sqrt());
                }
            }
            coefficients.push(gamma * self.spacing);
        }

        let mut squared = 0.0;
        for index in 0..self.impedances.len() {
            let real_row = 2 * index;
            let imag_row = real_row + 1;
            let fit_real = self.data[real_row]
                .iter()
                .zip(&solution)
                .map(|(value, coefficient)| value * coefficient)
                .sum::<f64>();
            let fit_imag = self.data[imag_row]
                .iter()
                .zip(&solution)
                .map(|(value, coefficient)| value * coefficient)
                .sum::<f64>();
            let weight = self.scalar_weights[index];
            let residual = Complex64::new(
                (fit_real - self.rhs[real_row]) / weight,
                (fit_imag - self.rhs[imag_row]) / weight,
            );
            let relative = residual.norm() / self.impedances[index].norm().max(1e-300);
            squared += relative * relative;
        }
        let residual_rms = (squared / self.impedances.len() as f64).sqrt();

        let mut roughness2 = 0.0;
        for index in 1..coefficients.len() - 1 {
            let second =
                coefficients[index - 1] - 2.0 * coefficients[index] + coefficients[index + 1];
            roughness2 += second * second;
        }
        let roughness = roughness2.sqrt() * scale;

        Ok(GridSolution {
            lambda,
            coefficients,
            series_resistance,
            inductance,
            residual_rms,
            roughness,
        })
    }
}

/// Trapezoidal quadrature over the support of the RBF centers.
fn quadrature_grid(x_min: f64, x_max: f64, sigma: f64) -> Vec<(f64, f64)> {
    let low = x_min - 4.5 * sigma;
    let high = x_max + 4.5 * sigma;
    let step = (sigma / 8.0).min((high - low) / 2.0);
    let intervals = (((high - low) / step).ceil() as usize).clamp(2, 4_000);
    let width = (high - low) / intervals as f64;
    (0..=intervals)
        .map(|index| {
            let x = low + width * index as f64;
            let weight = if index == 0 || index == intervals {
                0.5 * width
            } else {
                width
            };
            (x, weight)
        })
        .collect()
}
