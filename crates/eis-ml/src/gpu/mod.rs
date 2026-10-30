//! GPU backend (Burn + LibTorch/tch, CUDA) for MLP training and inference.
//!
//! It reuses exactly the same data contract as the CPU backend: normalization
//! computed on the training split only, a `d -> hidden -> classes`
//! ReLU-softmax architecture, and serialization to the same [`Model`] JSON.

use crate::dataset::Dataset;
use crate::features::features;
use crate::model::{Dense, Model};
use crate::train::{normalize, sha256, validate_dataset, Train};
use burn::backend::Autodiff;
use burn::module::{AutodiffModule, Param};
use burn::nn::loss::CrossEntropyLossConfig;
use burn::nn::{Linear, LinearConfig};
use burn::optim::momentum::MomentumConfig;
use burn::optim::{GradientsParams, Optimizer, SgdConfig};
use burn::prelude::*;
use burn::tensor::activation::{relu, softmax};
use rand::{seq::SliceRandom, SeedableRng};
use rand_chacha::ChaCha8Rng;

/// LibTorch (tch) backend used for GPU training and inference.
pub type GpuBackend = burn::backend::LibTorch;

/// Default GPU device: the first CUDA device.
pub type GpuDevice = burn::backend::libtorch::LibTorchDevice;

#[cfg(test)]
mod tests;

type Gpu = Autodiff<GpuBackend>;

#[derive(Module, Debug)]
struct Net<B: Backend> {
    input: Linear<B>,
    output: Linear<B>,
}

impl<B: Backend> Net<B> {
    fn new(d_input: usize, hidden: usize, classes: usize, device: &B::Device) -> Self {
        Self {
            input: LinearConfig::new(d_input, hidden).init(device),
            output: LinearConfig::new(hidden, classes).init(device),
        }
    }

    fn forward(&self, x: Tensor<B, 2>) -> Tensor<B, 2> {
        self.output.forward(relu(self.input.forward(x)))
    }
}

/// Default GPU device (prefers the dedicated GPU).
pub fn default_device() -> GpuDevice {
    GpuDevice::Cuda(0)
}

fn to_vec<const D: usize>(tensor: Tensor<GpuBackend, D>) -> anyhow::Result<Vec<f32>> {
    tensor
        .into_data()
        .to_vec::<f32>()
        .map_err(|error| anyhow::anyhow!("could not read a GPU tensor: {error}"))
}

type Weights = (Vec<f32>, Vec<f32>, Vec<f32>, Vec<f32>);

fn snapshot(net: &Net<Gpu>) -> anyhow::Result<Weights> {
    let valid: Net<GpuBackend> = net.valid();
    let bias = |bias: &Option<Param<Tensor<GpuBackend, 1>>>| -> anyhow::Result<Vec<f32>> {
        to_vec(bias.as_ref().expect("bias present").val())
    };
    Ok((
        to_vec(valid.input.weight.val())?,
        bias(&valid.input.bias)?,
        to_vec(valid.output.weight.val())?,
        bias(&valid.output.bias)?,
    ))
}

/// `Dense` ([no, ni]) -> Burn ([ni, no]).
fn dense_to_burn(weights: &[f32], ni: usize, no: usize) -> Vec<f32> {
    let mut out = vec![0.0f32; ni * no];
    for o in 0..no {
        for i in 0..ni {
            out[i * no + o] = weights[o * ni + i];
        }
    }
    out
}

/// Burn ([ni, no]) -> `Dense` ([no, ni]).
fn burn_to_dense(weights: &[f32], ni: usize, no: usize) -> Vec<f32> {
    let mut out = vec![0.0f32; ni * no];
    for i in 0..ni {
        for o in 0..no {
            out[o * ni + i] = weights[i * no + o];
        }
    }
    out
}

fn encode(data: &[crate::Example], mean: &[f32], std: &[f32]) -> Vec<f32> {
    let d = mean.len();
    let mut out = Vec::with_capacity(data.len() * d);
    for example in data {
        out.extend(
            example
                .x
                .iter()
                .enumerate()
                .map(|(i, value)| (value - mean[i]) / std[i]),
        );
    }
    out
}

fn accuracy(net: &Net<Gpu>, x: Tensor<Gpu, 2>, labels: &[usize]) -> anyhow::Result<f32> {
    let predictions = net
        .forward(x)
        .argmax(1)
        .into_data()
        .to_vec::<i64>()
        .map_err(|error| anyhow::anyhow!("could not read the GPU output: {error}"))?;
    let ok = predictions
        .iter()
        .zip(labels)
        .filter(|(prediction, label)| **prediction as usize == **label)
        .count();
    Ok(ok as f32 / labels.len().max(1) as f32)
}

/// Trains on GPU with SGD + momentum and keeps the best validation checkpoint.
///
/// Weight initialization is seeded with `config.seed` through
/// `GpuBackend::seed` (LibTorch `tch::manual_seed`) immediately before the
/// network is created, so runs with the same configuration, data and device
/// reproduce the same initialization; index shuffling uses the same seed.
///
/// # Errors
///
/// Fails on empty or inconsistent train/validation datasets (feature version,
/// bins/dimension, labels, soft lengths), on soft labels (CPU only), on
/// requested checkpoints (CPU only), or if a GPU tensor cannot be read.
pub fn fit(
    config: &Train,
    train: &Dataset,
    validation: &Dataset,
    device: &GpuDevice,
) -> anyhow::Result<Model> {
    anyhow::ensure!(!train.data.is_empty(), "empty training dataset");
    anyhow::ensure!(config.hidden > 0, "hidden must be greater than zero");
    let d = train.data[0].x.len();
    let classes = train.taxonomy.classes.len();
    anyhow::ensure!(classes > 0, "empty taxonomy");
    anyhow::ensure!(
        train.data.iter().all(|e| e.soft.is_none()),
        "soft labels are only supported on the CPU backend"
    );
    validate_dataset("train", train, d, classes, false)?;
    validate_dataset("validation", validation, d, classes, false)?;
    // The GPU loop keeps the best validation snapshot in memory; resumable
    // checkpoints are a CPU-backend feature, so refuse the configuration
    // instead of silently dropping it.
    anyhow::ensure!(
        config.checkpoint.is_none() && config.checkpoint_every == 0,
        "checkpointing is not supported on the GPU backend; use the CPU backend"
    );

    let (mean, std) = normalize(&train.data, d);
    let n = train.data.len();
    let x = Tensor::<Gpu, 2>::from_data(
        TensorData::new(encode(&train.data, &mean, &std), [n, d]),
        device,
    );
    let labels = train.data.iter().map(|e| e.y as i32).collect::<Vec<_>>();
    let y = Tensor::<Gpu, 1, Int>::from_data(TensorData::new(labels, [n]), device);

    // LibTorch's `Backend::seed` only forwards to the CPU generator
    // (`at_manual_seed`); the CUDA generator needs `manual_seed_all`.
    // Seed both so `LinearConfig` initialization is reproducible on GPU.
    GpuBackend::seed(device, config.seed);
    tch::Cuda::manual_seed_all(config.seed);
    let mut net = Net::<Gpu>::new(d, config.hidden, classes, device);
    let mut optimizer = SgdConfig::new()
        .with_momentum(Some(MomentumConfig::new()))
        .init::<Gpu, Net<Gpu>>();
    let loss_fn = CrossEntropyLossConfig::new().init(device);

    let validation_set = if validation.data.is_empty() {
        None
    } else {
        let m = validation.data.len();
        let vx = Tensor::<Gpu, 2>::from_data(
            TensorData::new(encode(&validation.data, &mean, &std), [m, d]),
            device,
        );
        let labels = validation.data.iter().map(|e| e.y).collect::<Vec<_>>();
        Some((vx, labels))
    };

    let mut rng = ChaCha8Rng::seed_from_u64(config.seed);
    let mut order = (0..n).collect::<Vec<_>>();
    let batch = config.batch.clamp(1, n);
    let mut best_accuracy = 0.0f32;
    let mut best_weights: Option<Weights> = None;

    for epoch in 0..config.epochs {
        order.shuffle(&mut rng);
        for chunk in order.chunks(batch) {
            let indices = Tensor::<Gpu, 1, Int>::from_data(
                TensorData::new(
                    chunk.iter().map(|&i| i as i32).collect::<Vec<_>>(),
                    [chunk.len()],
                ),
                device,
            );
            let xb = x.clone().select(0, indices.clone());
            let yb = y.clone().select(0, indices);
            let loss = loss_fn.forward(net.forward(xb), yb);
            let grads = GradientsParams::from_grads(loss.backward(), &net);
            net = optimizer.step(f64::from(config.lr), net, grads);
        }
        if let Some((vx, labels)) = &validation_set {
            let current = accuracy(&net, vx.clone(), labels)?;
            if current >= best_accuracy {
                best_accuracy = current;
                best_weights = Some(snapshot(&net)?);
                println!(
                    "epoch {:>4}/{:<4} val={current:.4}",
                    epoch + 1,
                    config.epochs
                );
            }
        }
    }

    let (w_in, b_in, w_out, b_out) = match best_weights {
        Some(weights) => weights,
        None => snapshot(&net)?,
    };
    let mut model = Model {
        format_version: Model::VERSION,
        model_version: env!("CARGO_PKG_VERSION").to_string(),
        feature_version: crate::features::FEATURE_VERSION.to_string(),
        bins: train.bins,
        taxonomy: train.taxonomy.clone(),
        taxonomy_hash: sha256(&serde_json::to_vec(&train.taxonomy)?),
        dataset_hash: sha256(&serde_json::to_vec(train)?),
        training_commit: std::env::var("EIS_GIT_COMMIT").ok(),
        seed: config.seed,
        mean,
        std,
        a: Dense {
            ni: d,
            no: config.hidden,
            w: burn_to_dense(&w_in, d, config.hidden),
            b: b_in,
        },
        b: Dense {
            ni: config.hidden,
            no: classes,
            w: burn_to_dense(&w_out, config.hidden, classes),
            b: b_out,
        },
        validation_accuracy: best_accuracy,
        metrics: None,
        calibration: None,
        ood: None,
        backend: "libtorch".to_string(),
        created_at: eis_core::ingest::now_iso8601(),
    };
    if !validation.data.is_empty() {
        model.metrics = Some(model.evaluate(validation, 5));
        if config.calibrate {
            let logits = validation
                .data
                .iter()
                .map(|example| model.logits_features(&example.x))
                .collect::<Vec<_>>();
            let labels = validation
                .data
                .iter()
                .map(|example| example.y)
                .collect::<Vec<_>>();
            model.calibration = Some(crate::calibration::fit_temperature(&logits, &labels));
        }
    }
    let standardized = train
        .data
        .iter()
        .map(|example| model.standardized(&example.x))
        .collect::<Vec<_>>();
    model.ood = Some(crate::ood::fit_ood(&standardized));
    Ok(model)
}

/// Infers class probabilities for a spectrum on GPU.
///
/// # Errors
///
/// Fails if the model artifact is invalid, the features do not match the
/// model, or a GPU tensor cannot be read.
pub fn predict(
    model: &Model,
    spectrum: &eis_core::Spectrum,
    device: &GpuDevice,
) -> anyhow::Result<Vec<f32>> {
    model.validate()?;
    let raw = features(spectrum, model.bins);
    anyhow::ensure!(
        raw.len() == model.mean.len(),
        "features incompatible with the model"
    );
    let input = raw
        .iter()
        .enumerate()
        .map(|(i, value)| (value - model.mean[i]) / model.std[i])
        .collect::<Vec<_>>();
    // The initializer draw is irrelevant here: every parameter is replaced
    // with the artifact weights below, so no RNG seeding is required.
    let mut net = Net::<GpuBackend>::new(model.a.ni, model.a.no, model.b.no, device);
    net.input.weight = Param::from_tensor(Tensor::<GpuBackend, 2>::from_data(
        TensorData::new(
            dense_to_burn(&model.a.w, model.a.ni, model.a.no),
            [model.a.ni, model.a.no],
        ),
        device,
    ));
    net.input.bias = Some(Param::from_tensor(Tensor::<GpuBackend, 1>::from_data(
        TensorData::new(model.a.b.clone(), [model.a.no]),
        device,
    )));
    net.output.weight = Param::from_tensor(Tensor::<GpuBackend, 2>::from_data(
        TensorData::new(
            dense_to_burn(&model.b.w, model.b.ni, model.b.no),
            [model.b.ni, model.b.no],
        ),
        device,
    ));
    net.output.bias = Some(Param::from_tensor(Tensor::<GpuBackend, 1>::from_data(
        TensorData::new(model.b.b.clone(), [model.b.no]),
        device,
    )));
    let x = Tensor::<GpuBackend, 2>::from_data(TensorData::new(input, [1, model.a.ni]), device);
    let temperature = model
        .calibration
        .map_or(1.0, |calibration| calibration.temperature);
    softmax(net.forward(x).div_scalar(temperature), 1)
        .into_data()
        .to_vec::<f32>()
        .map_err(|error| anyhow::anyhow!("could not read the GPU output: {error}"))
}
