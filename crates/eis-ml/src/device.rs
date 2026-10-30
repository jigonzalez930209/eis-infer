//! Device dispatch for training and inference: CPU, GPU and `auto` fallback.

use crate::Device;
use eis_core::Spectrum;
use eis_ml::{Dataset, Model, Train};

/// Trains on the selected device, falling back to CPU in `auto` mode.
pub(crate) fn fit(
    config: &Train,
    train: &Dataset,
    validation: &Dataset,
    device: Device,
) -> anyhow::Result<Model> {
    // Soft labels use a soft-target SGD that the GPU backend does not support.
    if train.data.iter().any(|example| example.soft.is_some()) {
        anyhow::ensure!(device != Device::Gpu, "soft labels require the CPU backend");
        if device == Device::Auto {
            eprintln!("warning: soft labels; using the CPU backend");
        }
        return config.fit(train, validation);
    }
    match device {
        Device::Cpu => config.fit(train, validation),
        Device::Gpu | Device::Auto => {
            #[cfg(feature = "gpu")]
            {
                match eis_ml::gpu::fit(config, train, validation, &eis_ml::gpu::default_device()) {
                    Ok(model) => Ok(model),
                    Err(error) if device == Device::Auto => {
                        eprintln!("warning: GPU unavailable ({error:#}); using CPU");
                        config.fit(train, validation)
                    }
                    Err(error) => Err(error),
                }
            }
            #[cfg(not(feature = "gpu"))]
            {
                anyhow::ensure!(
                    device != Device::Gpu,
                    "this binary does not include GPU support; rebuild with `--features gpu`"
                );
                config.fit(train, validation)
            }
        }
    }
}

/// Runs inference on the selected device, falling back to CPU in `auto` mode.
pub(crate) fn predict(
    model: &Model,
    spectrum: &Spectrum,
    device: Device,
) -> anyhow::Result<eis_ml::DetailedPrediction> {
    match device {
        Device::Cpu => Ok(model.predict_detailed(spectrum)),
        Device::Gpu | Device::Auto => {
            #[cfg(feature = "gpu")]
            {
                match eis_ml::gpu::predict(model, spectrum, &eis_ml::gpu::default_device()) {
                    Ok(probabilities) => {
                        // `gpu::predict` returns probabilities only; the OOD
                        // score is a closed form over the standardized
                        // features, so it is computed here on the host.
                        let features = eis_ml::features::features(spectrum, model.bins);
                        let standardized = model.standardized(&features);
                        let (ood_score, ood_state) =
                            model.ood.as_ref().map_or((None, None), |config| {
                                let score = eis_ml::ood::ood_score(config, &standardized);
                                (Some(score), Some(eis_ml::ood::ood_state(config, score)))
                            });
                        Ok(eis_ml::DetailedPrediction {
                            entropy: eis_ml::metrics::entropy(&probabilities),
                            probabilities,
                            ood_score,
                            ood_state,
                        })
                    }
                    Err(error) if device == Device::Auto => {
                        eprintln!("warning: GPU unavailable ({error:#}); using CPU");
                        Ok(model.predict_detailed(spectrum))
                    }
                    Err(error) => Err(error),
                }
            }
            #[cfg(not(feature = "gpu"))]
            {
                anyhow::ensure!(
                    device != Device::Gpu,
                    "this binary does not include GPU support; rebuild with `--features gpu`"
                );
                Ok(model.predict_detailed(spectrum))
            }
        }
    }
}
