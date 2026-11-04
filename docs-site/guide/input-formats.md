# Input formats

## The canonical CSV

```text
frequency_hz,z_re,z_im
10,489.3966,-16.72006
12.9155,487.8833,-14.51436
```

Frequencies in hertz, impedance in ohms, capacitive arcs with **`z_im < 0`**.
Any point order is accepted; the engine sorts by frequency.

## Instrument exports

The reader is a generic table scanner, not a list of vendor formats. It:

- detects the delimiter (comma, semicolon, tab or whitespace) from the data;
- skips preamble lines until it finds a header followed by numeric rows,
  including a units line under the header;
- recognises the columns by name, case- and punctuation-insensitively:

| role           | recognised headers (examples)                 |
| -------------- | --------------------------------------------- |
| frequency      | `f`, `freq`, `Frequency (Hz)`, `freq/kHz`     |
| real part      | `Z'`, `Zre`, `Re(Z)`, `real`, `Z1`            |
| imaginary part | `Z''`, `Zim`, `Im(Z)`, `-Im(Z)`, `imag`, `Z2` |
| modulus        | `\|Z\|`, `Zmod`, `Zabs`, `magnitude`          |
| phase          | `phase`, `angle`, `theta` (degrees, or `rad`) |

- reads units in the header and scales them: `mHz` (exact case) is
  millihertz, `kHz`, `MHz`, `GHz`; `kΩ`, `MΩ`, `GΩ` (`Ω` is read as `ohm`);
- accepts modulus and phase instead of real and imaginary parts;
- takes the sign from the header (`-Im(Z)` is negated).

::: warning Milliohm headers
`mohm` (and `mΩ`, which normalises to it) is ambiguous between milli- and
mega-ohm, and the reader interprets it as **mega-ohm**. Battery testers often
export milliohms: convert such files to ohms, or rename the header, before
the analysis.
:::

## Sign convention

Files differ in how they store the imaginary part. The default convention is
detected from the data: a capacitive spectrum stored with `Z'' > 0` is flipped
on import, and the transformation is recorded in the report. The convention
can be forced with `SignConvention` (`Auto`, `CapacitiveNegative`,
`CapacitivePositive`) in the Rust `IngestConfig`.

<AnimFrame caption="Import: a positive-convention file is detected and flipped; an outlier is reported by index and kept; the quality checks run on the full spectrum.">
  <AnimQuality />
</AnimFrame>

## Duplicates and outliers

Repeated frequencies follow a `DuplicatePolicy`: `Average` (the default)
averages all occurrences, `KeepFirst` keeps the first and `Error` rejects the
file. Robust outliers are **reported by index and never removed**: the
fit sees the measurement as it is.

## Metadata sidecar

A JSON file next to the spectrum, `<input>.metadata.json`, is picked up
automatically (or passed with `--metadata`). Every field is optional:

```json
{
  "experiment_id": "cell-07",
  "sample_id": "NMC-A",
  "laboratory_id": "lab-1",
  "instrument_id": "potentiostat-2",
  "dc_bias_v": 3.7
}
```

Metadata does not change the analysis. It is carried into the trace and the
hints so that runs can be compared.

## Minimum data

| requirement |                 value |
| ----------- | --------------------: |
| points      |                  ≥ 10 |
| density     | ≥ 3 points per decade |
| span        |            ≥ 1 decade |

Spectra below these limits get `DataInvalid` (or `TrainSubsetInsufficient`
when a split leaves too little) with a reason code; see
[quality control](/algorithms/quality).
