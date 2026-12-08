//! Profile-likelihood identifiability: a determined parameter makes the
//! profile leave the 95 % region within a factor of two on both sides; a
//! parameter that another one can compensate does not.

use eis_core::{Circuit, Point, Spectrum};
use eis_fit::uncertainty::profile_identifiability;
use eis_fit::{fit_circuit, FitConfig};

fn noisy_spectrum(code: &str, params: &[f64]) -> Spectrum {
    let circuit: Circuit = code.parse().unwrap();
    let points = (0..50)
        .map(|k| {
            let f = 10f64.powf(-2.0 + 6.0 * f64::from(k) / 49.0);
            let z = circuit.impedance(f, params);
            let phase = f64::from(k);
            Point {
                frequency_hz: f,
                z_re: z.re * (1.0 + 0.01 * (0.7 * phase).sin()),
                z_im: z.im * (1.0 - 0.01 * (1.3 * phase + 0.5).cos()),
            }
        })
        .collect();
    Spectrum::new(points).unwrap()
}

fn profile(code: &str, params: &[f64], ranges: &[(f64, f64)]) -> Vec<bool> {
    let spectrum = noisy_spectrum(code, params);
    let circuit: Circuit = code.parse().unwrap();
    let config = FitConfig {
        multistarts: 8,
        seed: 7,
        ..FitConfig::default()
    };
    let fit = fit_circuit(&spectrum, &circuit, ranges, &config).unwrap();
    profile_identifiability(&spectrum, &circuit, ranges, &fit, &config)
}

#[test]
fn a_well_determined_rc_is_identifiable() {
    let flags = profile(
        "R0-p(R1,C1)",
        &[10.0, 200.0, 1e-3],
        &[(1.0, 1e3), (1.0, 1e5), (1e-9, 1.0)],
    );
    assert_eq!(flags, vec![true, true, true]);
}

#[test]
fn two_resistors_in_series_are_not_identifiable() {
    // Only R0 + R1 is determined: halving or doubling one is compensated by
    // the other.
    let flags = profile(
        "R0-R1-p(R2,C1)",
        &[10.0, 20.0, 200.0, 1e-3],
        &[(1.0, 1e3), (1.0, 1e3), (1.0, 1e5), (1e-9, 1.0)],
    );
    assert!(!flags[0] && !flags[1], "{flags:?}");
    assert!(flags[2] && flags[3], "{flags:?}");
}

#[test]
fn a_determined_cpe_exponent_near_its_box_edge_is_identifiable() {
    // n = 0.45 in the [0.4, 1] box: n / 2 lies outside it. The admissible
    // values below n lie within the factor of two, so that side does not
    // have to show a likelihood rise at 0.4 (0.05 away).
    let flags = profile(
        "R0-p(R1,CPE1)",
        &[10.0, 200.0, 1e-3, 0.45],
        &[(1.0, 1e3), (1.0, 1e5), (1e-9, 1.0), (0.4, 1.0)],
    );
    assert!(flags[3], "{flags:?}");
}

#[test]
fn an_undetermined_cpe_exponent_stays_non_identifiable() {
    // A negligible arc (R1 = 1 mOhm beside R0 = 10 Ohm) leaves n free. Only
    // the side the box clamps is granted; 2 n lies inside the box and must
    // still show a likelihood rise, which it does not.
    let flags = profile(
        "R0-p(R1,CPE1)",
        &[10.0, 1e-3, 1e-3, 0.45],
        &[(1.0, 1e3), (1e-4, 1e5), (1e-9, 1.0), (0.4, 1.0)],
    );
    assert!(!flags[3], "{flags:?}");
}

#[test]
fn the_overdispersion_factor_never_adds_identifiable_parameters() {
    // With `profile_overdispersion` the threshold is scaled by
    // ĉ = 1 / effective_fraction: at fraction 1 nothing changes, and a wider
    // threshold can only turn identifiable parameters into undetermined ones.
    let code = "R0-p(R1,CPE1)";
    let params = [10.0, 200.0, 1e-3, 0.8];
    let ranges = [(1.0, 1e3), (1.0, 1e5), (1e-9, 1.0), (0.4, 1.0)];
    let spectrum = noisy_spectrum(code, &params);
    let circuit: Circuit = code.parse().unwrap();
    let base = FitConfig {
        multistarts: 8,
        seed: 7,
        ..FitConfig::default()
    };
    let fit = fit_circuit(&spectrum, &circuit, &ranges, &base).unwrap();
    let plain = profile_identifiability(&spectrum, &circuit, &ranges, &fit, &base);
    let scaled_config = FitConfig {
        profile_overdispersion: true,
        ..base.clone()
    };
    assert_eq!(
        profile_identifiability(&spectrum, &circuit, &ranges, &fit, &scaled_config),
        plain
    );
    let mut correlated = fit.clone();
    correlated.effective_fraction = 0.05;
    let scaled = profile_identifiability(&spectrum, &circuit, &ranges, &correlated, &scaled_config);
    for (with_c_hat, without) in scaled.iter().zip(&plain) {
        assert!(!with_c_hat || *without, "{scaled:?} vs {plain:?}");
    }
}
