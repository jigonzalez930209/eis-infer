//! Integration tests of `ParameterOrder`, data scales and τ canonicalization.

use eis_core::{
    canonicalize_series_time_constants, equivalence_signature, index_free_signature, series_spine,
    Circuit, DataScale, ParameterOrder, Point, Spectrum,
};

fn parse(code: &str) -> Circuit {
    code.parse()
        .unwrap_or_else(|error| panic!("{code}: {error}"))
}

fn spectrum_from(code: &str, params: &[f64]) -> Spectrum {
    let circuit = parse(code);
    let points = (0..20)
        .map(|k| {
            let f = 10f64.powf(-2.0 + 6.0 * k as f64 / 19.0);
            let z = circuit.impedance(f, params);
            Point {
                frequency_hz: f,
                z_re: z.re,
                z_im: z.im,
            }
        })
        .collect();
    Spectrum::new(points).unwrap()
}

#[test]
fn equivalence_signature_groups_physical_classes() {
    // C/CPE are capacitive and W/Wo/Ws/Gerischer are diffusion: the class
    // signature groups the interchangeable variants (docs/DATA.md
    // §4.10) while different structures stay apart.
    let w1 = parse("L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1");
    let wo = parse("L0-R0-p(R1,CPE1)-p(R2,CPE2)-Wo1");
    let ws = parse("L0-R0-p(R1,CPE1)-p(R2,CPE2)-Ws1");
    assert_eq!(equivalence_signature(&w1.root), "s(L-R-p(R,C)-p(R,C)-D)");
    assert_eq!(
        equivalence_signature(&w1.root),
        equivalence_signature(&wo.root)
    );
    assert_eq!(
        equivalence_signature(&w1.root),
        equivalence_signature(&ws.root)
    );
    let cpe = parse("R0-p(R1,CPE1)");
    let c = parse("R0-p(R1,C1)");
    assert_eq!(
        equivalence_signature(&cpe.root),
        equivalence_signature(&c.root)
    );
    let other = parse("R0-p(R1,CPE1)-p(R2,CPE2)");
    assert_ne!(
        equivalence_signature(&w1.root),
        equivalence_signature(&other.root)
    );
}

#[test]
fn bind_rejects_the_wrong_length() {
    let circuit = parse("R0-p(R1,C1)");
    assert!(ParameterOrder::bind(&circuit, vec![1.0]).is_err());
    let bound = ParameterOrder::bind(&circuit, vec![1.0, 2.0, 3.0]).unwrap();
    assert_eq!(bound.as_slice(), &[1.0, 2.0, 3.0]);
}

#[test]
fn debye2_swapped_arcs_sort_by_tau() {
    let circuit = parse("R0-p(R1,C1)-p(R2,C2)");
    assert_eq!(index_free_signature(&circuit.root), "s(R-p(R,C)-p(R,C))");
    // Faster arc is currently in the second block: swap into canonical order.
    let mut params = [5.0, 200.0, 1e-2, 50.0, 1e-4];
    let z_before = circuit.impedance(10.0, &params);
    canonicalize_series_time_constants(&circuit, &mut params);
    assert!(
        params[1] * params[2] <= params[3] * params[4] + 1e-18,
        "{params:?}"
    );
    let z_after = circuit.impedance(10.0, &params);
    assert!((z_before - z_after).norm() < 1e-12);
    assert!((params[1] - 50.0).abs() < 1e-12);
    assert!((params[3] - 200.0).abs() < 1e-12);
}

#[test]
fn data_scale_seed_matches_param_count() {
    let params = [10.0, 100.0, 1e-3, 0.8];
    let spectrum = spectrum_from("R0-p(R1,CPE1)", &params);
    let circuit = parse("R0-p(R1,CPE1)");
    let seed = DataScale::from_spectrum(&spectrum).seed_parameters(&circuit);
    assert_eq!(seed.len(), circuit.param_count());
    assert!(seed.iter().all(|value| value.is_finite() && *value > 0.0));
}

#[test]
fn parallel_first_does_not_use_series_r0_bounds() {
    let params = [80.0, 1e-3, 0.9, 40.0, 1e-2, 0.8];
    let spectrum = spectrum_from("p(R1,CPE1)-p(R2,CPE2)", &params);
    let circuit = parse("p(R1,CPE1)-p(R2,CPE2)");
    let ranges = DataScale::from_spectrum(&spectrum).parameter_ranges(&circuit, &[]);
    assert_eq!(ranges.len(), 6);
    // First R is a bulk arc resistance, not the HF intercept box.
    let series = DataScale::from_spectrum(&spectrum);
    let series_hi = series.r0 * 10.0;
    assert!(
        ranges[0].1 > series_hi * 2.0 || ranges[0].0 > series.r0_min,
        "parallel-first R1 ranges {:?}",
        ranges[0]
    );
}

#[test]
fn series_spine_flags_series_elements_only() {
    // Depth-first flags: elements reachable from the root through series
    // nodes only are spine elements; anything inside a parallel block is not.
    let circuit = parse("p(CPE1,CPE2-R0)-R1");
    assert_eq!(series_spine(&circuit), vec![false, false, false, true]);
    let circuit = parse("L0-R0-p(R1,CPE1)");
    assert_eq!(series_spine(&circuit), vec![true, true, false, false]);
    let circuit = parse("p(R1,CPE1)-p(R2,CPE2)");
    assert_eq!(series_spine(&circuit), vec![false, false, false, false]);
    let circuit = parse("R0-Ws1");
    assert_eq!(series_spine(&circuit), vec![true, true]);
}

#[test]
fn small_series_resistor_stays_inside_its_range() {
    // The passivating `p(CPE1,CPE2-R0)-R1` pairs a 141 Ω series resistor
    // with a 9.28 MΩ arc resistor; the old arc-only range (≥ 2.5e4 Ω)
    // excluded the series value and the fit floored at RMSE 47.7
    // (docs/DATA.md).
    let params = [1e-6, 0.78, 5.3e-7, 0.5, 9.28e6, 141.0];
    let spectrum = spectrum_from("p(CPE1,CPE2-R0)-R1", &params);
    let circuit = parse("p(CPE1,CPE2-R0)-R1");
    let ranges = DataScale::from_spectrum(&spectrum).parameter_ranges(&circuit, &[]);
    let (lo, hi) = ranges[5];
    assert!(lo <= 141.0 && 141.0 <= hi, "R1 range {lo}..{hi}");
    // The arc resistor keeps the contribution-based range.
    let (arc_lo, arc_hi) = ranges[4];
    assert!(
        arc_lo <= 9.28e6 && 9.28e6 <= arc_hi,
        "R0 range {arc_lo}..{arc_hi}"
    );
}

#[test]
fn blocking_cpe_uses_the_low_frequency_estimate() {
    // Coating canonical ECM (docs/DATA.md): the innermost CPE
    // (q = 1e-4, n = 0.5) sits below the resolved band, and the mid-band
    // fallback box (6e-8) missed it by six decades — the truth fit floored
    // at 0.18. The low-frequency estimate must contain the true value.
    let params = [
        150.0,
        9.908220180182997e-09,
        0.9,
        309325.2729362051,
        1.2627290185309383e-07,
        0.95,
        100000.0,
        1e-4,
        0.5,
    ];
    let circuit = parse("R0-p(CPE1,R1-p(CPE2,R2-CPE3))");
    let spectrum = spectrum_from("R0-p(CPE1,R1-p(CPE2,R2-CPE3))", &params);
    let ranges = DataScale::from_spectrum(&spectrum).parameter_ranges(&circuit, &[]);
    // CPE3 is the eighth parameter (its `q`) in depth-first order.
    let (lo, hi) = ranges[7];
    assert!(lo <= 1e-4 && 1e-4 <= hi, "CPE3 q range {lo}..{hi}");
}

#[test]
fn series_blocking_capacitor_uses_the_low_frequency_estimate() {
    // A series `C` at the end of the chain is the blocking capacitor, not a
    // DRT arc: its box comes from `1/(ω_min·|Z''(f_min)|)`.
    let params = [0.01, 0.02, 1e-3, 100.0];
    let circuit = parse("R0-p(R1,C1)-C2");
    let spectrum = spectrum_from("R0-p(R1,C1)-C2", &params);
    let ranges = DataScale::from_spectrum(&spectrum).parameter_ranges(&circuit, &[]);
    let (lo, hi) = ranges[3];
    assert!(lo <= 100.0 && 100.0 <= hi, "C2 range {lo}..{hi}");
}
