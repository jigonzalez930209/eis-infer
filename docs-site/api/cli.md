# Command line

```text
eis <COMMAND> [OPTIONS]
```

| command | purpose |
| --- | --- |
| `analyze` | the full analysis of one spectrum |
| `multiseed` | the analysis over a frozen seed panel, with the consensus |
| `diagnose` | quality control, Lin-KK and DRT only |
| `aggregate-top5` | aggregate stored reports across seeds, offline |
| `topology-bootstrap` | residual bootstrap that lets the topology switch, from a stored report |
| `bench` | run and score a synthetic-truth bank |
| `bench-stability` | seed stability of scored banks |
| `watch` | analyse new files as they appear in a directory |

Every option of every command: [CLI reference](./cli-reference).

## Recipes

### Analyse a file

```bash
eis analyze --input cell.csv --output runs/cell
```

### A first look, fast

```bash
eis analyze --input cell.csv --output runs/cell --mode quick --artifacts report
```

### Compare with a published circuit

```bash
eis analyze --input cell.csv --output runs/cell \
  --reference-expression "R0-p(R1,CPE1)-p(R2,CPE2)-Wo1"
```

The reference is fitted with the same protocol, outside the ranking, and
reported with its ΔAICc and its impedance discrepancy against the selection.

### Fit only some circuits

```bash
eis analyze --input cell.csv --output runs/cell \
  --candidates "R0-p(R1,CPE1);R0-p(R1,CPE1)-Wo1;R0-p(R1,CPE1)-p(R2,CPE2)"
```

Codes are separated by `;` because they contain commas.

### Check prediction on held-out frequencies

```bash
eis analyze --input cell.csv --output runs/split --split-scheme low-tail
```

### Stability across seeds

```bash
eis multiseed --input cell.csv --output runs/seeds --panel standard
```

### Only check the data

```bash
eis diagnose --input cell.csv --output runs/diag
```

### Re-run and verify a previous run

```bash
eis analyze --input cell.csv --output runs/again --manifest runs/cell
```

### Watch an instrument folder

```bash
eis watch --input-dir /data/potentiostat --output-dir runs/live --mode quick
```

`--once` analyses the files present and exits; otherwise the folder is
scanned every `--interval-seconds` (10).

## Exit status

`0` when the analysis ran — including an abstention, which is a result. A
non-zero status means the command could not run: unreadable input, invalid
options, or a failed verification with `--manifest`.
