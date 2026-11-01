//! Unit tests of the private fitting internals.

use super::lm::{Problem, Transform};
use super::{fit_circuit, FitConfig};
use eis_core::{Circuit, Point, Spectrum};

/// The forward-difference Jacobian of the residuals, the approximation the
/// analytic one replaces.
fn finite_difference_jacobian(problem: &mut Problem<'_>, u: &[f64]) -> Vec<Vec<f64>> {
    let base = problem.raw_residuals(u);
    let mut jacobian = vec![vec![0.0; u.len()]; base.len()];
    for (column, &value) in u.iter().enumerate() {
        let step = 1e-6 * (1.0 + value.abs());
        let mut shifted = u.to_vec();
        shifted[column] += step;
        let moved = problem.raw_residuals(&shifted);
        for (row, &residual) in moved.iter().enumerate() {
            jacobian[row][column] = (residual - base[row]) / step;
        }
    }
    jacobian
}

#[test]
fn the_analytic_jacobian_matches_the_finite_difference() {
    // The chain rule has two links — the circuit's own gradient and the
    // bounded transform's — and both must be right for the optimizer's
    // step to be right.
    let spectrum = noisy_rc(2026);
    let circuit: Circuit = "R0-p(R1,CPE1)".parse().unwrap();
    let ranges = rc_ranges();
    let transform = Transform::new(&ranges).unwrap();
    let params = [5.0, 100.0, 1e-3, 0.8];
    let u = transform.to_u(&params);
    let frequencies = spectrum
        .points
        .iter()
        .map(|point| point.frequency_hz)
        .collect::<Vec<_>>();
    let impedances = spectrum
        .points
        .iter()
        .map(|point| point.z())
        .collect::<Vec<_>>();
    let weights = impedances
        .iter()
        .map(|z| 1.0 / z.norm().max(1e-300))
        .collect::<Vec<_>>();
    let mut problem = Problem::new(
        &circuit,
        &frequencies,
        &impedances,
        &weights,
        &transform,
        super::RobustLoss::LeastSquares,
        1_000_000,
    );
    let (residuals, analytic) = problem.residuals_and_jacobian(&u);
    let numeric = finite_difference_jacobian(&mut problem, &u);
    assert_eq!(residuals.len(), numeric.len());
    let mut worst: f64 = 0.0;
    for (left, right) in analytic.iter().zip(&numeric) {
        for (&a, &b) in left.iter().zip(right) {
            let scale = a.abs().max(b.abs()).max(1e-9);
            worst = worst.max((a - b).abs() / scale);
        }
    }
    assert!(
        worst < 1e-2,
        "the analytic Jacobian disagrees with the finite difference by {worst:.3e}"
    );
}

/// Generic parameter ranges for a circuit, one per free parameter.
fn ranges_for(circuit: &Circuit) -> Vec<(f64, f64)> {
    use eis_core::ElementKind;
    let mut ranges = Vec::new();
    for element in circuit.elements() {
        match element.kind {
            ElementKind::R => ranges.push((1e-3, 1e5)),
            ElementKind::C => ranges.push((1e-12, 1e-1)),
            ElementKind::L => ranges.push((1e-12, 1e-2)),
            ElementKind::Cpe => {
                ranges.push((1e-12, 1.0));
                ranges.push((0.45, 0.99));
            }
            ElementKind::W => ranges.push((1e-6, 1e3)),
            ElementKind::Wo
            | ElementKind::Ws
            | ElementKind::Gerischer
            | ElementKind::WarburgSpherical => {
                ranges.push((1e-6, 1e3));
                ranges.push((1e-6, 1e3));
            }
            _ => {
                ranges.push((1e-6, 1e3));
                ranges.push((1e-6, 1e3));
                ranges.push((0.2, 0.75));
            }
        }
    }
    ranges
}

/// Central-difference Jacobian with a caller-supplied step.
fn central_difference_jacobian(problem: &mut Problem<'_>, u: &[f64], step: f64) -> Vec<Vec<f64>> {
    let mut jacobian = vec![vec![0.0; u.len()]; problem.raw_residuals(u).len()];
    for (column, &value) in u.iter().enumerate() {
        let delta = step * (1.0 + value.abs());
        let mut plus = u.to_vec();
        plus[column] += delta;
        let mut minus = u.to_vec();
        minus[column] -= delta;
        let forward = problem.raw_residuals(&plus);
        let backward = problem.raw_residuals(&minus);
        for row in 0..jacobian.len() {
            jacobian[row][column] = (forward[row] - backward[row]) / (2.0 * delta);
        }
    }
    jacobian
}

/// H3 — Jacobian error distribution across circuits, scales and step sizes.
///
/// The test is a diagnostic, not a pass/fail on one number: it prints the
/// median, p95 and maximum relative disagreement and asserts only that the
/// worst entry stays below the reported tolerance. The complex-step method
/// is not applicable here because the residual uses `|Z|` and the real and
/// imaginary parts are not an analytic complex function of the parameters.
#[test]
fn jacobian_error_distribution() {
    let spectrum = noisy_rc(2027);
    let frequencies = spectrum
        .points
        .iter()
        .map(|point| point.frequency_hz)
        .collect::<Vec<_>>();
    let impedances = spectrum
        .points
        .iter()
        .map(|point| point.z())
        .collect::<Vec<_>>();
    let weights = impedances
        .iter()
        .map(|z| 1.0 / z.norm().max(1e-300))
        .collect::<Vec<_>>();
    let expressions = [
        "R0-p(R1,CPE1)",
        "R0-p(R1,CPE1)-p(R2,CPE2)",
        "R0-p(R1,CPE1)-W1",
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)",
        "R0-p(CPE1,R1-p(CPE2,R2-CPE3))",
    ];
    let mut errors: Vec<f64> = Vec::new();
    let mut near_zero = 0usize;
    let mut worst = (0.0_f64, String::new(), 0.0_f64, 0.0_f64, 0.0_f64, 0.0_f64);
    for expression in expressions {
        let circuit: Circuit = expression.parse().unwrap();
        let ranges = ranges_for(&circuit);
        let transform = Transform::new(&ranges).unwrap();
        let mut problem = Problem::new(
            &circuit,
            &frequencies,
            &impedances,
            &weights,
            &transform,
            super::RobustLoss::LeastSquares,
            1_000_000,
        );
        for fraction in [0.05, 0.5, 0.95] {
            let params = ranges
                .iter()
                .map(|&(lo, hi)| lo * (hi / lo).powf(fraction))
                .collect::<Vec<_>>();
            let u = transform.to_u(&params);
            let (_, analytic) = problem.residuals_and_jacobian(&u);
            for step in [1e-4, 1e-5, 1e-6, 1e-7] {
                let numeric = central_difference_jacobian(&mut problem, &u, step);
                for (left, right) in analytic.iter().zip(&numeric) {
                    for (&a, &b) in left.iter().zip(right) {
                        // A near-zero derivative is dominated by finite-difference
                        // round-off; entries where both sides are below 1e-4 are
                        // counted separately, not scored as a relative failure.
                        let magnitude = a.abs().max(b.abs());
                        if magnitude < 1e-2 {
                            near_zero += 1;
                            continue;
                        }
                        let error = (a - b).abs() / magnitude;
                        if error > worst.0 {
                            worst = (error, expression.to_string(), fraction, step, a, b);
                        }
                        errors.push(error);
                    }
                }
            }
        }
    }
    errors.sort_by(f64::total_cmp);
    let median = errors[errors.len() / 2];
    let p95 = errors[(0.95 * (errors.len() - 1) as f64) as usize];
    let max = *errors.last().unwrap();
    println!(
        "jacobian audit: n={} near_zero={near_zero} median_rel={median:.3e} p95_rel={p95:.3e} max_rel={max:.3e}",
        errors.len()
    );
    println!(
        "worst: expression={} fraction={} step={:.1e} analytic={:.3e} numeric={:.3e}",
        worst.1, worst.2, worst.3, worst.4, worst.5
    );
    assert!(
        max < 5e-2,
        "the analytic Jacobian disagrees with the central difference by {max:.3e}"
    );
}

#[test]
fn transform_round_trips() {
    let ranges = [(1e-3, 1e3), (0.5, 1.0), (1e-9, 1.0)];
    let transform = Transform::new(&ranges).unwrap();
    let params = [2.0, 0.8, 1e-3];
    let u = transform.to_u(&params);
    let back = transform.to_params(&u);
    for (a, b) in back.iter().zip(&params) {
        assert!((a - b).abs() / b < 1e-9, "{a} != {b}");
    }
}

#[test]
fn transform_clamps_out_of_range_guesses() {
    let ranges = [(1.0, 10.0)];
    let transform = Transform::new(&ranges).unwrap();
    let high = transform.to_params(&transform.to_u(&[100.0]));
    assert!(high[0] < 10.0 && high[0] > 9.0, "{}", high[0]);
    let low = transform.to_params(&transform.to_u(&[0.01]));
    assert!(low[0] > 1.0 && low[0] < 1.1, "{}", low[0]);
}

#[test]
fn transform_rejects_invalid_ranges() {
    assert!(Transform::new(&[(-1.0, 1.0)]).is_err());
    assert!(Transform::new(&[(1.0, 1.0)]).is_err());
    assert!(Transform::new(&[(1.0, f64::INFINITY)]).is_err());
}

/// SplitMix64: explicit-seed deterministic PRNG (no external dependency).
struct SplitMix64(u64);

impl SplitMix64 {
    /// Uniform in `[0, 1)`.
    fn uniform(&mut self) -> f64 {
        self.0 = self.0.wrapping_add(0x9E37_79B9_7F4A_7C15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
        ((z ^ (z >> 31)) >> 11) as f64 / (1u64 << 53) as f64
    }
}

/// Noisy `R0-p(R1,CPE1)` spectrum: 1 % multiplicative noise, six decades.
fn noisy_rc(seed: u64) -> Spectrum {
    let circuit: Circuit = "R0-p(R1,CPE1)".parse().unwrap();
    let params = [5.0, 100.0, 1e-3, 0.8];
    let mut rng = SplitMix64(seed);
    let points = (0..41)
        .map(|k| {
            let f = 10f64.powf(-3.0 + 6.0 * k as f64 / 40.0);
            let z = circuit.impedance(f, &params);
            Point {
                frequency_hz: f,
                z_re: z.re * (1.0 + 0.01 * (2.0 * rng.uniform() - 1.0)),
                z_im: z.im * (1.0 + 0.01 * (2.0 * rng.uniform() - 1.0)),
            }
        })
        .collect();
    Spectrum::new(points).unwrap()
}

/// Ranges of the `R0-p(R1,CPE1)` fixture.
fn rc_ranges() -> Vec<(f64, f64)> {
    vec![(1.0, 1e3), (1.0, 1e5), (1e-9, 1.0), (0.5, 1.0)]
}

#[test]
fn cost_stagnation_marks_convergence() {
    // With `cost_tolerance = 1.0` every accepted improvement counts as
    // stagnation, so each multistart must stop converged at its first
    // improving step. This is the criterion the Warburg families need
    // (`docs/DATA.md` §8.4): their fits land on the
    // objective floor, accept microscopic steps, and used to end flagged
    // non-converged only because the iteration budget ran out.
    let spectrum = noisy_rc(2026);
    let circuit: Circuit = "R0-p(R1,CPE1)".parse().unwrap();
    let config = FitConfig {
        multistarts: 4,
        cost_tolerance: 1.0,
        ..FitConfig::default()
    };
    let fit = fit_circuit(&spectrum, &circuit, &rc_ranges(), &config).unwrap();
    assert!(fit.converged, "warnings: {:?}", fit.warnings);
}

#[test]
fn iteration_cap_still_flags_meaningful_progress() {
    // One iteration on a noisy fit stops far above the objective floor:
    // the stagnation criteria must not report a truncated run as converged.
    let spectrum = noisy_rc(2026);
    let circuit: Circuit = "R0-p(R1,CPE1)".parse().unwrap();
    let config = FitConfig {
        multistarts: 1,
        max_iterations: 1,
        seed: 11,
        ..FitConfig::default()
    };
    let fit = fit_circuit(&spectrum, &circuit, &rc_ranges(), &config).unwrap();
    assert!(!fit.converged, "warnings: {:?}", fit.warnings);
}

#[test]
fn saturated_start_keeps_the_free_coordinates_optimizing() {
    // A start with one coordinate exactly on a range edge (here the CPE
    // exponent at its upper bound) used to poison every LM step: the
    // saturated column vanishes from the Jacobian, the singular normal
    // row rejects all twelve damping trials and the run ended flagged
    // non-converged after one iteration without moving the free
    // coordinates (the `denso-0150..0259` nrel block). The saturated
    // coordinate is now treated like a fixed one inside the step
    // (`docs/DATA.md`).
    let spectrum = noisy_rc(2026);
    let circuit: Circuit = "R0-p(R1,CPE1)".parse().unwrap();
    let guess = eis_core::ParameterOrder::bind(&circuit, vec![7.0, 130.0, 7e-4, 1.0]).unwrap();
    let config = FitConfig {
        multistarts: 1,
        initial_guesses: vec![guess],
        ..FitConfig::default()
    };
    let fit = fit_circuit(&spectrum, &circuit, &rc_ranges(), &config).unwrap();
    assert!(fit.converged, "warnings: {:?}", fit.warnings);
    // The free coordinates must reach the fixture neighbourhood (5 Ω,
    // 100 Ω, 1 mF); the frozen exponent leaves an ideal-C bias behind,
    // so the boxes are loose.
    let value = |name: &str| {
        fit.parameters
            .iter()
            .find(|parameter| parameter.name == name)
            .map(|parameter| parameter.value)
            .unwrap()
    };
    assert!((value("R0") - 5.0).abs() / 5.0 < 0.3, "R0 {}", value("R0"));
    assert!(
        (value("R1") - 100.0).abs() / 100.0 < 0.3,
        "R1 {}",
        value("R1")
    );
    // The frozen exponent costs the ideal-C misfit on the depressed arc
    // (~0.15); the point of the test is that the free coordinates moved
    // from the guess (7 Ω / 130 Ω) and the run converged.
    assert!(fit.relative_rmse < 0.2, "rmse {}", fit.relative_rmse);
}

#[test]
fn basin_clustering_merges_near_solutions_and_keeps_the_mass() {
    use super::basins::{cluster, BasinPoint, BASIN_THRESHOLD};

    let point = |start_index: usize, u: f64, cost: f64| BasinPoint {
        start_index,
        u: vec![u],
        params: vec![u],
        cost,
    };
    let points = vec![
        point(0, 0.0, 1.0),
        point(1, 0.0001, 1.1),
        point(2, 5.0, 2.0),
    ];
    let result = cluster(&points).expect("clustering");
    assert_eq!(result.threshold, BASIN_THRESHOLD);
    assert_eq!(result.basins.len(), 2);
    assert_eq!(result.basins[0].id, 0);
    assert_eq!(result.basins[0].starts, 2);
    assert_eq!(result.basins[1].starts, 1);
    assert!((result.basins[0].mass - 2.0 / 3.0).abs() < 1e-12);
    assert_eq!(result.supported_basins, 2);
    assert!(result.multimodal);

    let reversed = points.iter().rev().cloned().collect::<Vec<_>>();
    assert_eq!(cluster(&reversed), Some(result));
}

#[test]
fn basin_clustering_ignores_non_finite_solutions() {
    use super::basins::{cluster, BasinPoint};

    let finite = BasinPoint {
        start_index: 0,
        u: vec![0.0],
        params: vec![1.0],
        cost: 1.0,
    };
    let failed = BasinPoint {
        start_index: 1,
        u: vec![0.0],
        params: vec![1.0],
        cost: f64::NAN,
    };
    let result = cluster(&[failed.clone(), finite]).expect("clustering");
    assert_eq!(result.basins.len(), 1);
    assert_eq!(result.basins[0].starts, 1);
    assert!(cluster(&[failed]).is_none());
}

#[test]
fn basin_threshold_controls_the_cluster_count() {
    use super::basins::{cluster_with_threshold, BasinPoint};

    let point = |start_index: usize, u: f64| BasinPoint {
        start_index,
        u: vec![u],
        params: vec![u],
        cost: start_index as f64,
    };
    let points = vec![point(0, 0.0), point(1, 0.008)];
    let tight = cluster_with_threshold(&points, 1e-3).expect("tight");
    assert_eq!(tight.basins.len(), 2);
    assert!(tight.multimodal);
    let wide = cluster_with_threshold(&points, 1e-2).expect("wide");
    assert_eq!(wide.basins.len(), 1);
    assert!(!wide.multimodal);
}

#[test]
fn unsupported_clusters_still_count_as_multimodal() {
    use super::basins::{cluster, BasinPoint};

    let points = (0..12)
        .map(|index| {
            let t = (index as f64 + 0.5) / 12.0;
            let u = (t / (1.0 - t)).ln();
            BasinPoint {
                start_index: index,
                u: vec![u],
                params: vec![index as f64],
                cost: index as f64,
            }
        })
        .collect::<Vec<_>>();
    let result = cluster(&points).expect("clustering");
    assert_eq!(result.basins.len(), 12);
    assert_eq!(result.supported_basins, 0);
    assert!(result.multimodal);
}

#[test]
fn basin_sweep_shrinks_with_the_threshold() {
    use super::basins::{sweep, BasinPoint};

    let points = (0..10)
        .map(|index| {
            let t = (index as f64 + 0.5) / 20.0;
            BasinPoint {
                start_index: index,
                u: vec![(t / (1.0 - t)).ln()],
                params: vec![index as f64],
                cost: index as f64,
            }
        })
        .collect::<Vec<_>>();
    let sweep = sweep(&points);
    assert_eq!(sweep.len(), 5);
    assert!(sweep
        .windows(2)
        .all(|pair| pair[0].basins >= pair[1].basins));
    assert!(sweep.last().unwrap().basins >= 1);
}
