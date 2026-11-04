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
