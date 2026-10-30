# Trained models

Model artifacts in format v2 (`eis-features-v2`). They are loaded with
`Model::load`, which validates the format, feature version, dimensions,
normalization and calibration before use.

## `eis-model.json` (reference, GPU)

| Field | Value |
| --- | --- |
| Backend | `wgpu` (pre-migration artifact; NVIDIA RTX 5050 8 GB) |
| Bins | 48 |
| Hidden width | 192 |
| Classes | 7 circuits + `artifact` |
| Dataset | 14 000 taxonomy spectra + 800 artifact negatives, seed 42 |
| Training | 80 epochs, `lr = 3e-3`, batch 128 |
| Validation / test accuracy | 0.4122 / 0.4034 |
| Test top-5 accuracy | 0.8885 |
| Test macro F1 | 0.4277 |
| Test ECE (calibrated) | 0.0316 |
| Temperature | 1.177 |
| `taxonomy_hash` | `122da3bde7520032...` |
| `dataset_hash` | `43c118f829c30bb0...` |

Reproduce it with:

```bash
cargo run --release -p eis-ml --features gpu -- generate \
    --output train.json --per-class 2000 --negatives 800 --bins 48 --seed 42
cargo run --release -p eis-ml --features gpu -- train \
    --dataset train.json --model models/eis-model.json \
    --epochs 80 --hidden 192 --lr 3e-3 --batch-size 128 --device gpu
```

Use it in inference and in the analysis pipeline:

```bash
cargo run --release -p eis-ml -- predict --input spectrum.csv --model models/eis-model.json --top-k 5
cargo run --release -p eis-pipeline --bin eis -- analyze \
    --input spectrum.csv --output results --mode full --model models/eis-model.json
```

## `eis-model-cpu.json` (lightweight)

Same pipeline on CPU with 32 bins, hidden 128 and 60 epochs (validation
0.4119, temperature 2.118). It is smaller and useful for quick checks and
tests; the reference artifact above is the one used for validation.

## Notes

- The classifier proposes candidates; it never decides. Fit quality,
  identifiability and AICc determine the final answer (see
  `docs/DATA.md`).
- The artifacts are deterministic given the documented seeds; `dataset_hash`
  and `taxonomy_hash` are recorded in the pipeline run manifest.
- The committed reference artifact was trained **before** the tch/CUDA
  migration, so its `"backend"` string is `wgpu` (provenance only). Retraining
  with the current backend records `"libtorch"` and leaves every other field
  unchanged.
- `artifact` is a negative class with no equivalent circuit; the pipeline
  ignores it as a candidate.
