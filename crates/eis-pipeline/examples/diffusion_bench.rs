//! EIS-Bench-D: a diffusion-complete synthetic bank with exact ground truth.
//!
//! Generates `datasets/banks/eisbench-d/` deterministically: every
//! distributed element of the engine (`W`, `Wo`, `Ws`, `G` and the
//! generalised `Wog`, `Wsg`, `Gf`, `Gs`, `Wsph`) in the circuit families
//! where it appears in practice, plus non-diffusive controls, over a
//! battery-like band (10 mHz – 100 kHz, 8 points per decade) with 1 %
//! relative noise. The seeds are disjoint from `frozen500`, so the bank is a
//! held-out check for the families the two share.
//!
//! The finite elements are drawn with their corner **inside** the band
//! (half a decade from either edge), so the generating circuit is the
//! in-band identifiable model; `scripts/evaluation/bench.py` still applies
//! the documented limits when it scores.
//!
//! - `spectra/<id>.csv`: `frequency_hz,z_re,z_im`;
//! - `truth.csv`: `id,family,expression,parameters,noise,seed,points`;
//! - `manifest.json`: families, grid, noise, seed and SHA-256 of the files.
//!
//! ```bash
//! scripts/mem-guard.sh cargo run --release -p eis-pipeline \
//!     --example diffusion_bench -- datasets/banks/eisbench-d
//! ```

use eis_core::Circuit;
use std::fmt::Write as _;
use std::path::Path;

const LOW_HZ: f64 = 1e-2;
const HIGH_HZ: f64 = 1e5;
const PER_DECADE: usize = 8;
const NOISE: f64 = 0.01;
const PER_FAMILY: usize = 24;
const SEED: u64 = 90_210;
const TAU: f64 = std::f64::consts::TAU;

/// SplitMix64: explicit-seed deterministic PRNG (no external dependency).
struct SplitMix64(u64);

impl SplitMix64 {
    fn next_u64(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9E37_79B9_7F4A_7C15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
        z ^ (z >> 31)
    }

    fn uniform(&mut self) -> f64 {
        (self.next_u64() >> 11) as f64 / (1u64 << 53) as f64
    }

    fn range(&mut self, low: f64, high: f64) -> f64 {
        low + (high - low) * self.uniform()
    }

    fn log_uniform(&mut self, low: f64, high: f64) -> f64 {
        low * (high / low).powf(self.uniform())
    }

    /// A time constant whose corner `1/(2π τ)` lies inside the band, half a
    /// decade from either edge.
    fn in_band_tau(&mut self) -> f64 {
        let corner = self.log_uniform(LOW_HZ * 10f64.sqrt(), HIGH_HZ / 10f64.sqrt());
        1.0 / (TAU * corner)
    }
}

/// One family: its expression and its parameter draw.
struct Family {
    name: &'static str,
    expression: &'static str,
    sampler: fn(&mut SplitMix64) -> Vec<f64>,
}

/// `R0`, then an arc `R1 || CPE1` with its corner in the upper band.
fn arc(rng: &mut SplitMix64) -> Vec<f64> {
    let r0 = rng.log_uniform(1.0, 50.0);
    let r1 = rng.log_uniform(10.0, 1e3);
    let n = rng.range(0.75, 0.97);
    let corner = rng.log_uniform(10.0, 1e4);
    vec![r0, r1, 1.0 / (r1 * (TAU * corner).powf(n)), n]
}

/// An arc, then a finite element `(R, τ)` with `R` comparable to the arc.
fn arc_finite(rng: &mut SplitMix64) -> Vec<f64> {
    let mut p = arc(rng);
    let r = p[1] * rng.log_uniform(0.5, 5.0);
    p.extend([r, rng.in_band_tau()]);
    p
}

fn randles_w(rng: &mut SplitMix64) -> Vec<f64> {
    let mut p = arc(rng);
    // σ such that the Warburg equals R1 at a frequency inside the band.
    let crossing = rng.log_uniform(1e-1, 1e2);
    p.push(p[1] * (TAU * crossing).sqrt() / std::f64::consts::SQRT_2);
    p
}

fn randles_finite(rng: &mut SplitMix64) -> Vec<f64> {
    arc_finite(rng)
}

fn randles_anomalous(rng: &mut SplitMix64) -> Vec<f64> {
    let mut p = arc_finite(rng);
    p.push(rng.range(0.3, 0.44));
    p
}

fn randles_gerischer_fractal(rng: &mut SplitMix64) -> Vec<f64> {
    let mut p = arc_finite(rng);
    p.push(rng.range(0.3, 0.8));
    p
}

fn randles_gerischer_finite(rng: &mut SplitMix64) -> Vec<f64> {
    let mut p = arc_finite(rng);
    p.push(rng.range(0.3, 1.5));
    p
}

fn series_finite(rng: &mut SplitMix64) -> Vec<f64> {
    let r0 = rng.log_uniform(1.0, 50.0);
    vec![r0, rng.log_uniform(10.0, 1e3), rng.in_band_tau()]
}

fn series_anomalous(rng: &mut SplitMix64) -> Vec<f64> {
    let mut p = series_finite(rng);
    p.push(rng.range(0.3, 0.44));
    p
}

fn transmission_line(rng: &mut SplitMix64) -> Vec<f64> {
    // A blocking porous electrode: R0 then a reflective line with a CPE
    // interface (φ = n/2).
    let mut p = series_finite(rng);
    p.push(rng.range(0.4, 0.49));
    p
}

fn inductive_randles(rng: &mut SplitMix64) -> Vec<f64> {
    let mut p = arc_finite(rng);
    let inductance = p[0] / (TAU * rng.log_uniform(2e4, 1e5));
    p.insert(0, inductance);
    p
}

fn zarc2_tail(rng: &mut SplitMix64) -> Vec<f64> {
    let r0 = rng.log_uniform(1.0, 50.0);
    let r1 = rng.log_uniform(10.0, 1e3);
    let n1 = rng.range(0.75, 0.97);
    let f1 = rng.log_uniform(1e3, 3e4);
    let r2 = rng.log_uniform(10.0, 1e3);
    let n2 = rng.range(0.75, 0.97);
    let f2 = rng.log_uniform(1.0, 1e2);
    let r = r2 * rng.log_uniform(0.5, 5.0);
    let tau = 1.0 / (TAU * rng.log_uniform(LOW_HZ * 10f64.sqrt(), 0.3));
    vec![
        r0,
        r1,
        1.0 / (r1 * (TAU * f1).powf(n1)),
        n1,
        r2,
        1.0 / (r2 * (TAU * f2).powf(n2)),
        n2,
        r,
        tau,
    ]
}

fn controls_zarc(rng: &mut SplitMix64) -> Vec<f64> {
    arc(rng)
}

fn controls_debye(rng: &mut SplitMix64) -> Vec<f64> {
    let p = arc(rng);
    // The same corner with an ideal capacitor.
    let corner = 1.0 / (TAU * (p[1] * p[2]).powf(1.0 / p[3]));
    vec![p[0], p[1], 1.0 / (TAU * corner * p[1])]
}

const FAMILIES: [Family; 16] = [
    Family {
        name: "randles_w",
        expression: "R0-p(R1,CPE1)-W1",
        sampler: randles_w,
    },
    Family {
        name: "randles_wo",
        expression: "R0-p(R1,CPE1)-Wo1",
        sampler: randles_finite,
    },
    Family {
        name: "randles_ws",
        expression: "R0-p(R1,CPE1)-Ws1",
        sampler: randles_finite,
    },
    Family {
        name: "randles_g",
        expression: "R0-p(R1,CPE1)-G1",
        sampler: randles_finite,
    },
    Family {
        name: "randles_wog",
        expression: "R0-p(R1,CPE1)-Wog1",
        sampler: randles_anomalous,
    },
    Family {
        name: "randles_wsg",
        expression: "R0-p(R1,CPE1)-Wsg1",
        sampler: randles_anomalous,
    },
    Family {
        name: "randles_gf",
        expression: "R0-p(R1,CPE1)-Gf1",
        sampler: randles_gerischer_fractal,
    },
    Family {
        name: "randles_gs",
        expression: "R0-p(R1,CPE1)-Gs1",
        sampler: randles_gerischer_finite,
    },
    Family {
        name: "randles_wsph",
        expression: "R0-p(R1,CPE1)-Wsph1",
        sampler: randles_finite,
    },
    Family {
        name: "ws_series",
        expression: "R0-Ws1",
        sampler: series_finite,
    },
    Family {
        name: "wsg_series",
        expression: "R0-Wsg1",
        sampler: series_anomalous,
    },
    Family {
        name: "tline_blocking",
        expression: "R0-Wog1",
        sampler: transmission_line,
    },
    Family {
        name: "inductive_wo",
        expression: "L0-R0-p(R1,CPE1)-Wo1",
        sampler: inductive_randles,
    },
    Family {
        name: "zarc2_wo",
        expression: "R0-p(R1,CPE1)-p(R2,CPE2)-Wo1",
        sampler: zarc2_tail,
    },
    Family {
        name: "zarc",
        expression: "R0-p(R1,CPE1)",
        sampler: controls_zarc,
    },
    Family {
        name: "debye",
        expression: "R0-p(R1,C1)",
        sampler: controls_debye,
    },
];

fn main() -> anyhow::Result<()> {
    let out = std::env::args()
        .nth(1)
        .unwrap_or_else(|| "datasets/banks/eisbench-d".to_string());
    let out = Path::new(&out);
    std::fs::create_dir_all(out.join("spectra"))?;
    let decades = (HIGH_HZ / LOW_HZ).log10();
    let points = (decades * PER_DECADE as f64).round() as usize + 1;
    let frequencies = (0..points)
        .map(|index| LOW_HZ * (HIGH_HZ / LOW_HZ).powf(index as f64 / (points - 1) as f64))
        .collect::<Vec<_>>();
    let mut truth = String::from("id,family,expression,parameters,noise,seed,points\n");
    let mut digest_input = String::new();
    for (family_index, family) in FAMILIES.iter().enumerate() {
        let circuit = family.expression.parse::<Circuit>()?;
        for index in 0..PER_FAMILY {
            let id = format!("{}-{index:02}", family.name);
            let seed = SEED + family_index as u64 * 1_000 + index as u64;
            let mut rng = SplitMix64(seed);
            let parameters = (family.sampler)(&mut rng);
            anyhow::ensure!(
                parameters.len() == circuit.param_count(),
                "{}: {} parameters for {}",
                family.name,
                parameters.len(),
                circuit.param_count()
            );
            let mut csv = String::from("frequency_hz,z_re,z_im\n");
            for &frequency in frequencies.iter().rev() {
                let z = circuit.impedance(frequency, &parameters);
                let jitter = |rng: &mut SplitMix64| 1.0 + NOISE * (2.0 * rng.uniform() - 1.0);
                let (re, im) = (z.re * jitter(&mut rng), z.im * jitter(&mut rng));
                anyhow::ensure!(
                    re.is_finite() && im.is_finite(),
                    "{id}: non-finite impedance"
                );
                let _ = writeln!(csv, "{frequency},{re},{im}");
            }
            std::fs::write(out.join("spectra").join(format!("{id}.csv")), &csv)?;
            digest_input.push_str(&csv);
            let _ = writeln!(
                truth,
                "{id},{},\"{}\",\"{}\",{NOISE},{seed},{points}",
                family.name,
                family.expression,
                serde_json::to_string(&parameters)?
            );
        }
    }
    std::fs::write(out.join("truth.csv"), &truth)?;
    let manifest = serde_json::json!({
        "name": "eisbench-d",
        "version": 1,
        "spectra": FAMILIES.len() * PER_FAMILY,
        "per_family": PER_FAMILY,
        "families": FAMILIES.iter().map(|family| serde_json::json!({
            "name": family.name,
            "expression": family.expression,
        })).collect::<Vec<_>>(),
        "grid": { "points": points, "low_hz": LOW_HZ, "high_hz": HIGH_HZ },
        "noise": NOISE,
        "seed": SEED,
        "spectra_sha256": sha256_hex(digest_input.as_bytes()),
        "truth_sha256": sha256_hex(truth.as_bytes()),
        "generator": "eis-pipeline examples/diffusion_bench.rs",
    });
    std::fs::write(
        out.join("manifest.json"),
        serde_json::to_string_pretty(&manifest)?,
    )?;
    println!(
        "{} spectra written to {}",
        FAMILIES.len() * PER_FAMILY,
        out.display()
    );
    Ok(())
}

fn sha256_hex(bytes: &[u8]) -> String {
    use sha2::{Digest, Sha256};
    Sha256::digest(bytes)
        .iter()
        .map(|byte| format!("{byte:02x}"))
        .collect()
}
