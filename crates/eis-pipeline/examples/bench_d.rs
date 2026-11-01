//! EIS-Bench-D: a sealed synthetic bank with every distributed element.
//!
//! The `frozen500` bank is the development bank of the candidate library;
//! the v0.3 improvements were measured on it, so it cannot also confirm
//! them. Bench-D is the held-out check: the sixteen `frozen500` families
//! with new seeds plus ten families of distributed elements (`G`, `Wo`,
//! `Wsph`, the anomalous `Wog`/`Wsg`, the finite and fractal Gerischer), on
//! **varying** acquisition conditions: each spectrum draws its band
//! (`1e-3`–`1e-1` Hz to `1e4`–`1e6` Hz), its density (5–10 points per
//! decade) and its noise (0.5, 1 or 2 % multiplicative).
//!
//! ```bash
//! scripts/mem-guard.sh cargo run --release -p eis-pipeline \
//!     --example bench_d -- benchmarks/bench-d
//! ```
//!
//! It writes `spectra/<id>.csv`, `truth.csv` (generating circuit, exact
//! parameters, noise, seed and band) and `manifest.json` (families, seed and
//! the SHA-256 of `truth.csv` and of every spectrum).

use eis_core::Circuit;
use std::fmt::Write as _;
use std::path::Path;

#[path = "bench_d/families.rs"]
mod families;
use families::FAMILIES;

const PER_FAMILY: usize = 12;
const SEED: u64 = 90_210;
const LOW_HZ: [f64; 3] = [1e-3, 1e-2, 1e-1];
const HIGH_HZ: [f64; 3] = [1e4, 1e5, 1e6];
const NOISE: [f64; 3] = [0.005, 0.01, 0.02];

/// SplitMix64: explicit-seed deterministic PRNG (no external dependency).
pub(crate) struct SplitMix64(u64);

impl SplitMix64 {
    pub(crate) fn new(seed: u64) -> Self {
        Self(seed)
    }

    pub(crate) fn next_u64(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9E37_79B9_7F4A_7C15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
        z ^ (z >> 31)
    }

    /// Uniform in `[0, 1)`.
    pub(crate) fn uniform(&mut self) -> f64 {
        (self.next_u64() >> 11) as f64 / (1u64 << 53) as f64
    }

    /// Uniform in `[low, high)`.
    pub(crate) fn range(&mut self, low: f64, high: f64) -> f64 {
        low + (high - low) * self.uniform()
    }

    /// Log-uniform in `[low, high]`.
    pub(crate) fn log_uniform(&mut self, low: f64, high: f64) -> f64 {
        low * (high / low).powf(self.uniform())
    }

    fn pick<T: Copy>(&mut self, values: &[T]) -> T {
        values[(self.uniform() * values.len() as f64) as usize % values.len()]
    }
}

fn main() -> anyhow::Result<()> {
    let out = std::env::args()
        .nth(1)
        .unwrap_or_else(|| "benchmarks/bench-d".to_string());
    let out = Path::new(&out);
    std::fs::create_dir_all(out.join("spectra"))?;
    let mut truth =
        String::from("id,family,expression,parameters,noise,seed,points,low_hz,high_hz\n");
    let mut hashes = serde_json::Map::new();
    for (family_index, family) in FAMILIES.iter().enumerate() {
        let circuit = family.expression.parse::<Circuit>()?;
        for index in 0..PER_FAMILY {
            let id = format!("{}-{:02}", family.name, index);
            let seed = SEED + family_index as u64 * 1_000 + index as u64;
            let mut rng = SplitMix64::new(seed);
            let parameters = (family.sampler)(&mut rng);
            anyhow::ensure!(
                parameters.len() == circuit.param_count(),
                "{}: {} parameters for {}",
                family.name,
                parameters.len(),
                family.expression
            );
            let low = rng.pick(&LOW_HZ);
            let high = rng.pick(&HIGH_HZ);
            let per_decade = 5 + (rng.uniform() * 6.0) as usize;
            let noise = rng.pick(&NOISE);
            let decades = (high / low).log10();
            let points = (decades * per_decade as f64).round() as usize + 1;
            let mut csv = String::from("frequency_hz,z_re,z_im\n");
            for step in 0..points {
                let frequency = low * (high / low).powf(step as f64 / (points - 1) as f64);
                let z = circuit.impedance(frequency, &parameters);
                let mut jitter = || 1.0 + noise * (2.0 * rng.uniform() - 1.0);
                let _ = writeln!(csv, "{frequency},{},{}", z.re * jitter(), z.im * jitter());
            }
            hashes.insert(id.clone(), sha256_hex(csv.as_bytes()).into());
            std::fs::write(out.join("spectra").join(format!("{id}.csv")), &csv)?;
            let _ = writeln!(
                truth,
                "{id},{},\"{}\",\"{}\",{noise},{seed},{points},{low},{high}",
                family.name,
                family.expression,
                serde_json::to_string(&parameters)?.replace('"', "\"\"")
            );
        }
    }
    std::fs::write(out.join("truth.csv"), &truth)?;
    let manifest = serde_json::json!({
        "name": "EIS-Bench-D",
        "version": 1,
        "spectra": FAMILIES.len() * PER_FAMILY,
        "per_family": PER_FAMILY,
        "seed": SEED,
        "families": FAMILIES.iter().map(|family| serde_json::json!({
            "name": family.name,
            "expression": family.expression,
        })).collect::<Vec<_>>(),
        "acquisition": {
            "low_hz": LOW_HZ, "high_hz": HIGH_HZ, "points_per_decade": [5, 10],
            "noise": NOISE, "noise_model": "multiplicative uniform on Re and Im",
        },
        "truth_sha256": sha256_hex(truth.as_bytes()),
        "spectra_sha256": hashes,
        "generator": "eis-pipeline examples/bench_d.rs",
    });
    std::fs::write(
        out.join("manifest.json"),
        serde_json::to_string_pretty(&manifest)? + "\n",
    )?;
    println!(
        "bench-d: {} spectra written to {}",
        FAMILIES.len() * PER_FAMILY,
        out.display()
    );
    Ok(())
}

/// SHA-256 of the given bytes, lowercase hex.
fn sha256_hex(bytes: &[u8]) -> String {
    use sha2::{Digest, Sha256};
    let mut hasher = Sha256::new();
    hasher.update(bytes);
    hasher
        .finalize()
        .iter()
        .map(|byte| format!("{byte:02x}"))
        .collect()
}
