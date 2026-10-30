//! GPU tests that need a working CUDA device.
//!
//! The reproducibility tests assert exact RNG reconstruction, and LibTorch's
//! generator is process-global: run those with `--test-threads=1` (the
//! command in their `#[ignore]` message) or concurrent draws interleave.

use super::*;
use crate::{Dataset, Taxonomy, Train};
use eis_core::{Circuit, Point, Spectrum};

#[test]
#[ignore = "requires a CUDA GPU; run with `cargo test -p eis-ml --features gpu -- --ignored`"]
fn gpu_fit_predict_matches_cpu() {
    let taxonomy = Taxonomy::default();
    let dataset = Dataset::generate(&taxonomy, 4, 8, 1).unwrap();
    let (train, validation, _) = dataset.split();
    let config = Train {
        hidden: 8,
        epochs: 2,
        batch: 4,
        ..Default::default()
    };
    let model = fit(&config, &train, &validation, &default_device()).unwrap();
    assert_eq!(model.backend, "libtorch");

    let circuit: Circuit = taxonomy.classes[0].circuit.parse().unwrap();
    let points = (0..8)
        .map(|k| {
            let f = 10f64.powf(-3. + 9. * k as f64 / 7.);
            let z = circuit.impedance(f, &[5., 100., 1e-3, 0.8]);
            Point {
                frequency_hz: f,
                z_re: z.re,
                z_im: z.im,
            }
        })
        .collect();
    let spectrum = Spectrum::new(points).unwrap();
    let gpu = predict(&model, &spectrum, &default_device()).unwrap();
    let cpu = model.predict(&spectrum);
    assert!((gpu.iter().sum::<f32>() - 1.0).abs() < 1e-4);
    for (gpu_p, cpu_p) in gpu.iter().zip(&cpu) {
        assert!((gpu_p - cpu_p).abs() < 1e-3, "GPU {gpu:?} != CPU {cpu:?}");
    }
}

#[test]
#[ignore = "requires a CUDA GPU and serial execution; run with `cargo test -p eis-ml --features gpu -- --ignored --test-threads=1`"]
fn gpu_seed_reproduces_initialization() {
    use burn::tensor::Distribution;
    let device = default_device();
    let seed = || {
        GpuBackend::seed(&device, 7);
        tch::Cuda::manual_seed_all(7);
    };
    let flatten = |net: &Net<GpuBackend>| {
        let mut values = to_vec(net.input.weight.val()).unwrap();
        values.extend(to_vec(net.input.bias.as_ref().expect("input bias").val()).unwrap());
        values.extend(to_vec(net.output.weight.val()).unwrap());
        values.extend(to_vec(net.output.bias.as_ref().expect("output bias").val()).unwrap());
        values
    };
    // Burn parameters initialize lazily, so each net is materialized inside
    // its own seeded window.
    seed();
    let first = Net::<GpuBackend>::new(8, 8, 7, &device);
    let first_values = flatten(&first);
    seed();
    let second = Net::<GpuBackend>::new(8, 8, 7, &device);
    let second_values = flatten(&second);
    assert_eq!(first_values, second_values);

    // Raw backend draws with the same reseeding protocol.
    let draw = || {
        seed();
        to_vec(Tensor::<GpuBackend, 2>::random(
            [8, 8],
            Distribution::Uniform(-1.0, 1.0),
            &device,
        ))
        .unwrap()
    };
    assert_eq!(draw(), draw(), "raw backend draw differs");
}

#[test]
#[ignore = "requires a CUDA GPU and serial execution; run with `cargo test -p eis-ml --features gpu -- --ignored --test-threads=1`"]
fn gpu_same_seed_reproduces_weights() {
    let taxonomy = Taxonomy::default();
    let dataset = Dataset::generate(&taxonomy, 4, 8, 1).unwrap();
    let (train, validation, _) = dataset.split();
    let config = Train {
        hidden: 8,
        epochs: 2,
        batch: 4,
        calibrate: false,
        ..Default::default()
    };
    let device = default_device();
    let first = fit(&config, &train, &validation, &device).unwrap();
    let second = fit(&config, &train, &validation, &device).unwrap();
    assert_eq!(first.validation_accuracy, second.validation_accuracy);
    assert_eq!(first.mean, second.mean);
    assert_eq!(first.std, second.std);
    assert_eq!(first.a, second.a);
    assert_eq!(first.b, second.b);
}
