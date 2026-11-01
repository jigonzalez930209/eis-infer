//! Bench-D families: expressions and their deterministic parameter draws.
//!
//! The first sixteen are the `frozen500` families (same expressions and
//! parameter laws, new seeds); the rest exercise the distributed elements:
//! the Gerischer and finite Warburg variants, the anomalous (generalised)
//! finite Warburg elements, the finite-length and fractal Gerischer and
//! bounded spherical diffusion.

use super::SplitMix64;

/// One benchmark family.
pub struct Family {
    pub name: &'static str,
    pub expression: &'static str,
    pub sampler: fn(&mut SplitMix64) -> Vec<f64>,
}

const TAU: f64 = std::f64::consts::TAU;

/// CPE `Q` that places the arc corner at `corner_hz` with resistance `r`.
fn cpe_for(r: f64, n: f64, corner_hz: f64) -> f64 {
    1.0 / (r * (TAU * corner_hz).powf(n))
}

fn series_r(rng: &mut SplitMix64) -> f64 {
    rng.log_uniform(1.0, 100.0)
}

/// `R1`, `Q1`, `n1` of a charge-transfer arc.
fn arc(rng: &mut SplitMix64, low_hz: f64, high_hz: f64) -> [f64; 3] {
    let r = rng.log_uniform(10.0, 1e4);
    let n = rng.range(0.7, 0.98);
    let corner = rng.log_uniform(low_hz, high_hz);
    [r, cpe_for(r, n, corner), n]
}

/// `R`, `τ` of a finite diffusion element.
fn finite(rng: &mut SplitMix64) -> [f64; 2] {
    [rng.log_uniform(10.0, 1e4), rng.log_uniform(1e-3, 1e2)]
}

/// An anomalous exponent away from the classical ½.
fn anomalous(rng: &mut SplitMix64) -> f64 {
    rng.range(0.3, 0.44)
}

fn debye(rng: &mut SplitMix64) -> Vec<f64> {
    let r0 = series_r(rng);
    let r1 = rng.log_uniform(10.0, 1e4);
    let corner = rng.log_uniform(1e-2, 1e3);
    vec![r0, r1, 1.0 / (TAU * corner * r1)]
}

fn zarc(rng: &mut SplitMix64) -> Vec<f64> {
    let r0 = series_r(rng);
    let [r1, q1, n1] = arc(rng, 1e-2, 1e3);
    vec![r0, r1, q1, n1]
}

fn two_arcs(rng: &mut SplitMix64, first_cpe: bool, second_cpe: bool) -> Vec<f64> {
    let r0 = series_r(rng);
    let [r1, q1, n1] = arc(rng, 1e-2, 1e0);
    let [r2, q2, n2] = arc(rng, 1e2, 1e4);
    let mut out = vec![r0, r1];
    if first_cpe {
        out.extend([q1, n1]);
    } else {
        out.push(q1.powf(1.0 / n1) * r1.powf(1.0 / n1 - 1.0));
    }
    out.push(r2);
    if second_cpe {
        out.extend([q2, n2]);
    } else {
        out.push(q2.powf(1.0 / n2) * r2.powf(1.0 / n2 - 1.0));
    }
    out
}

fn debye2(rng: &mut SplitMix64) -> Vec<f64> {
    two_arcs(rng, false, false)
}

fn zarc2(rng: &mut SplitMix64) -> Vec<f64> {
    two_arcs(rng, true, true)
}

fn mixed(rng: &mut SplitMix64) -> Vec<f64> {
    two_arcs(rng, true, false)
}

fn inductive(rng: &mut SplitMix64, cpe: bool) -> Vec<f64> {
    let r0 = series_r(rng);
    let inductance = r0 / (TAU * rng.log_uniform(1e4, 1e5));
    let [r1, q1, n1] = arc(rng, 1e-2, 1e3);
    if cpe {
        vec![r0, inductance, r1, q1, n1]
    } else {
        let c1 = q1.powf(1.0 / n1) * r1.powf(1.0 / n1 - 1.0);
        vec![r0, inductance, r1, c1]
    }
}

fn inductive_cpe(rng: &mut SplitMix64) -> Vec<f64> {
    inductive(rng, true)
}

fn inductive_rc(rng: &mut SplitMix64) -> Vec<f64> {
    inductive(rng, false)
}

/// `R0`, the charge-transfer arc and a diffusion tail with `extra` values.
fn randles(rng: &mut SplitMix64, tail: fn(&mut SplitMix64) -> Vec<f64>) -> Vec<f64> {
    let r0 = series_r(rng);
    let [r1, q1, n1] = arc(rng, 1e-1, 1e3);
    let mut out = vec![r0, r1, q1, n1];
    out.extend(tail(rng));
    out
}

fn tail_w(rng: &mut SplitMix64) -> Vec<f64> {
    vec![rng.log_uniform(1.0, 1e4)]
}

fn tail_finite(rng: &mut SplitMix64) -> Vec<f64> {
    finite(rng).to_vec()
}

fn tail_anomalous(rng: &mut SplitMix64) -> Vec<f64> {
    let [r, tau] = finite(rng);
    vec![r, tau, anomalous(rng)]
}

fn tail_finite_gerischer(rng: &mut SplitMix64) -> Vec<f64> {
    let [r, tau] = finite(rng);
    vec![r, tau, rng.log_uniform(0.2, 1.5)]
}

fn randles_w(rng: &mut SplitMix64) -> Vec<f64> {
    randles(rng, tail_w)
}

fn randles_finite(rng: &mut SplitMix64) -> Vec<f64> {
    randles(rng, tail_finite)
}

fn randles_anomalous(rng: &mut SplitMix64) -> Vec<f64> {
    randles(rng, tail_anomalous)
}

fn randles_finite_gerischer(rng: &mut SplitMix64) -> Vec<f64> {
    randles(rng, tail_finite_gerischer)
}

fn zarc2_w(rng: &mut SplitMix64) -> Vec<f64> {
    let mut out = zarc2(rng);
    out.extend(tail_w(rng));
    out
}

fn zarc2_wo(rng: &mut SplitMix64) -> Vec<f64> {
    let mut out = zarc2(rng);
    out.extend(tail_finite(rng));
    out
}

fn inductive_w(rng: &mut SplitMix64) -> Vec<f64> {
    let mut out = inductive(rng, true);
    out.extend(tail_w(rng));
    out
}

fn blocking_c(rng: &mut SplitMix64) -> Vec<f64> {
    let r0 = series_r(rng);
    let corner = rng.log_uniform(1e-2, 1e3);
    vec![r0, 1.0 / (TAU * corner * r0)]
}

fn blocking_cpe(rng: &mut SplitMix64) -> Vec<f64> {
    let r0 = series_r(rng);
    let n = rng.range(0.7, 0.98);
    let corner = rng.log_uniform(1e-2, 1e3);
    vec![r0, cpe_for(r0, n, corner), n]
}

fn series_finite(rng: &mut SplitMix64) -> Vec<f64> {
    let r0 = series_r(rng);
    let [r, tau] = finite(rng);
    vec![r0, r, tau]
}

fn series_anomalous(rng: &mut SplitMix64) -> Vec<f64> {
    let mut out = series_finite(rng);
    out.push(anomalous(rng));
    out
}

fn series_fractal(rng: &mut SplitMix64) -> Vec<f64> {
    let mut out = series_finite(rng);
    // Away from ½ (the Gerischer) and from 1 (a parallel RC).
    let alpha = if rng.uniform() < 0.5 {
        rng.range(0.25, 0.42)
    } else {
        rng.range(0.6, 0.85)
    };
    out.push(alpha);
    out
}

fn randles_no_c(rng: &mut SplitMix64) -> Vec<f64> {
    let r0 = series_r(rng);
    let r1 = rng.log_uniform(10.0, 1e4);
    vec![r0, r1, rng.log_uniform(1.0, 1e4)]
}

macro_rules! family {
    ($name:expr, $expression:expr, $sampler:expr) => {
        Family {
            name: $name,
            expression: $expression,
            sampler: $sampler,
        }
    };
}

pub const FAMILIES: [Family; 26] = [
    family!("debye", "R0-p(R1,C1)", debye),
    family!("zarc", "R0-p(R1,CPE1)", zarc),
    family!("debye2", "R0-p(R1,C1)-p(R2,C2)", debye2),
    family!("zarc2", "R0-p(R1,CPE1)-p(R2,CPE2)", zarc2),
    family!("mixed", "R0-p(R1,CPE1)-p(R2,C2)", mixed),
    family!("inductive", "R0-L0-p(R1,CPE1)", inductive_cpe),
    family!("inductive_rc", "R0-L0-p(R1,C1)", inductive_rc),
    family!("randles_w", "R0-p(R1,CPE1)-W1", randles_w),
    family!("randles_wo", "R0-p(R1,CPE1)-Wo1", randles_finite),
    family!("randles_ws", "R0-p(R1,CPE1)-Ws1", randles_finite),
    family!("zarc2_w", "R0-p(R1,CPE1)-p(R2,CPE2)-W1", zarc2_w),
    family!("blocking_c", "R0-C1", blocking_c),
    family!("blocking_cpe", "R0-CPE1", blocking_cpe),
    family!("gerischer", "R0-G1", series_finite),
    family!("ws_series", "R0-Ws1", series_finite),
    family!("randles_no_c", "R0-p(R1,W1)", randles_no_c),
    // The distributed-element families.
    family!("randles_g", "R0-p(R1,CPE1)-G1", randles_finite),
    family!("randles_wsph", "R0-p(R1,CPE1)-Wsph1", randles_finite),
    family!("randles_wog", "R0-p(R1,CPE1)-Wog1", randles_anomalous),
    family!("randles_wsg", "R0-p(R1,CPE1)-Wsg1", randles_anomalous),
    family!("randles_gs", "R0-p(R1,CPE1)-Gs1", randles_finite_gerischer),
    family!("porous_blocking", "R0-Wog1", series_anomalous),
    family!("gerischer_fractal", "R0-Gf1", series_fractal),
    family!("wo_series", "R0-Wo1", series_finite),
    family!("zarc2_wo", "R0-p(R1,CPE1)-p(R2,CPE2)-Wo1", zarc2_wo),
    family!("inductive_w", "R0-L0-p(R1,CPE1)-W1", inductive_w),
];
