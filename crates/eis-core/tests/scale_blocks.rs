//! Integration tests of the parameter ranges of a multi-block circuit.
//!
//! The ranges are the seed of every fit: they decide where the optimizer
//! starts and which solutions it can reach. A block the DRT did not resolve
//! used to fall back to the blocking-capacitor estimate — a scale that has
//! nothing to do with a relaxation block — and the fit of the circuit then
//! ran to the bounds and did not converge.

use eis_core::{Circuit, DataScale, Point, Spectrum};

fn parse(code: &str) -> Circuit {
    code.parse()
        .unwrap_or_else(|error| panic!("{code}: {error}"))
}

fn spectrum_from(code: &str, params: &[f64]) -> Spectrum {
    let circuit = parse(code);
    let points = (0..48)
        .map(|k| {
            let f = 10f64.powf(-1.0 + 6.0 * k as f64 / 47.0);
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

/// The three-block chain of the BatteryDEV `RCPE-RCPE-RCPE` family.
const THREE_BLOCKS: &str = "p(R0,CPE0)-p(R1,CPE1)-p(R2,CPE2)";

fn three_block_spectrum() -> Spectrum {
    spectrum_from(
        THREE_BLOCKS,
        &[1.0e-2, 1.5e-5, 0.9, 9.95, 2.5e-6, 0.9, 1.3e-2, 2.7e-2, 0.9],
    )
}

#[test]
fn an_unresolved_block_gets_a_block_seed_and_not_the_blocking_fallback() {
    // With no DRT peak the three blocks would all take the blocking
    // estimate — the same scale for every block. The block seed spreads the
    // time constants instead, so the three blocks are told apart.
    let scale = DataScale::from_spectrum(&three_block_spectrum());
    let circuit = parse(THREE_BLOCKS);
    let ranges = scale.parameter_ranges(&circuit, &[]);
    // R, Q, n per block.
    assert_eq!(ranges.len(), 9);
    let q_of = |block: usize| ranges[block * 3 + 1].0;
    assert!(
        q_of(0) < q_of(1) && q_of(1) < q_of(2),
        "the blocks must not share one seed: {:?}",
        ranges
    );
    // The blocking fallback is the same for every block; the seed must not
    // be it.
    let single = parse("R0-p(R1,CPE1)");
    let fallback = scale.parameter_ranges(&single, &[]);
    assert_ne!(q_of(0), fallback[1].0, "the blocking fallback leaked in");
}

#[test]
fn a_block_may_be_negligible() {
    // The published circuits of a real cell carry blocks of a few
    // milliohms next to one dominant arc (0.015 Ω, 9.95 Ω, 0.013 Ω). The
    // lower bound of an arc resistor is therefore the instrument's
    // resolution, not a fraction of the DRT contribution: a box that
    // forbids the collapse settles on a distinguishable solution.
    let scale = DataScale::from_spectrum(&three_block_spectrum());
    let circuit = parse(THREE_BLOCKS);
    let ranges = scale.parameter_ranges(&circuit, &[]);
    let resolution = scale.r0_min * 0.01;
    for block in 0..3 {
        let (lower, _) = ranges[block * 3];
        assert!(
            lower <= resolution,
            "block {block} cannot be negligible: {lower} > {resolution}"
        );
    }
}

#[test]
fn the_resolved_blocks_keep_their_drt_ranges() {
    // A block with a DRT peak keeps the contribution the DRT reported: the
    // upper bound is 200 times it, and the lower bound is the smaller of
    // half a percent of it and the instrument's resolution.
    let scale = DataScale::from_spectrum(&three_block_spectrum());
    let circuit = parse(THREE_BLOCKS);
    let peaks = vec![(1.0e-1, 3.0), (1.0e-1, 3.0), (1.0e-1, 3.0)];
    let ranges = scale.parameter_ranges(&circuit, &peaks);
    let lower = (3.0_f64 * 0.005).min(scale.r0_min * 0.01);
    for block in 0..3 {
        let (low, upper) = ranges[block * 3];
        assert!((low - lower).abs() < 1e-12, "lower {low} != {lower}");
        assert!((upper - 3.0 * 200.0).abs() < 1e-9, "upper {upper}");
    }
}
