# Ingestion and quality control

<AnimFrame caption="A positive-convention file is detected and flipped; an outlier is reported and kept; the checks run on the full spectrum.">
  <AnimQuality />
</AnimFrame>

## Ingestion

`eis_core::ingest` reads the table (delimiter and header detection, units,
modulus/phase), applies the `SignConvention` (detected by default), resolves
duplicated frequencies (`DuplicatePolicy::Average` by default), and records
every transformation in the report's provenance. The result is an
`ImportedSpectrum`: the `Spectrum`, its provenance and its metadata.

## Measurement quality

`eis_fit::quality::assess_imported` judges the **full** ingested spectrum,
before any split. Its score is a descriptive penalty sum, not a probability:

| check | threshold |
| --- | ---: |
| points | ≥ 10 |
| density | ≥ 3 points per decade |
| span | ≥ 1 decade |
| robust outliers | reported by index, never removed |
| usability score | ≥ 0.50 |

The report (`quality_report.json`, `QualityReport`) carries
`usable_for_fitting`, the score, the outlier indices and the warnings.

## Why before the split

A frequency split removes points by design. Assessed on the training subset,
the removed frequencies looked like acquisition gaps and the decimation like
outliers, so valid measurements were rejected. Quality therefore describes the
measurement, and the training subset gets a separate report.

## Training sufficiency

With a split, `assess_train_sufficiency` checks the training indices:

| check | threshold |
| --- | ---: |
| training points | ≥ 10 |
| training density | ≥ 3 per decade (5 recommended) |
| training span | ≥ 1 decade (< 2 is marginal) |
| training fraction | ≥ 0.5 |
| points per fitted parameter | ≥ 4 (a warning only) |

States: `sufficient`, `marginal` (warnings, the analysis continues) and
`insufficient` (`TrainSubsetInsufficient`, no selection).
