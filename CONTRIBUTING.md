# Contributing

This is the paper release repository (private during review). Changes should preserve the frozen results
and the reproducibility record.

## Rules

- Rust files stay below 500 lines. Split by responsibility when a file grows.
- Tests live in `crates/<crate>/tests/` or in a dedicated `src/<module>/tests.rs`;
  do not inline `#[cfg(test)] mod tests` blocks.
- Every public function has a `///` doc comment with units, errors and panics.
- Documentation, comments and error messages are in English.
- No `unsafe`; every crate forbids it.
- Frequencies are in Hz, angular frequency in rad/s, impedances in ohms,
  capacitances in farads and capacitive arcs have `Z'' < 0`.
- Every numerical function is deterministic for the same input and
  configuration. Seeds are explicit; no global randomness.
- External data paths return errors, not panics.
- Heavy commands run through `scripts/mem-guard.sh`.

## Before committing

```bash
cargo fmt --all -- --check
scripts/check-file-size.sh
scripts/mem-guard.sh cargo clippy --workspace --all-targets -- -D warnings
scripts/mem-guard.sh cargo test --workspace
make check
```

If a paper artefact changes, regenerate it from the evidence and update
`paper/CHECKSUMS.json`:

```bash
make tables
make figures
make paper
python3 scripts/paper/checksums.py --write
```

Do not hand-edit a generated table or figure. Do not change a published number
without a new evidence record and a new release note.

## Commits

Conventional Commits in English, with the crate or area prefix when applicable:
`feat(eis-fit): ...`, `fix(eis-core): ...`, `docs: ...`, `chore: ...`.
Every commit must leave the workspace green.
