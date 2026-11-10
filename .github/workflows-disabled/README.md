# Disabled workflows

GitHub runs only the files in `.github/workflows/`. These workflows are kept
here, outside it, so that nothing runs on GitHub until they are enabled.

| workflow | trigger | what it does |
| --- | --- | --- |
| `build.yml` | push to `main`, pull requests | formatting check and compilation of the workspace, the WebAssembly module and the Python extension; no tests |
| `release.yml` | tag `v*` | `eis` CLI for Linux (x86_64, aarch64), macOS (Apple silicon, Intel) and Windows; `.deb`, `.rpm`, `.AppImage`; Python wheels and sdist; WebAssembly packages (web, bundler, Node); a draft GitHub release with `SHA256SUMS`; then crates.io and PyPI |
| `docs.yml` | push to `main` touching the site or the engine | builds `docs-site/` and deploys it to GitHub Pages |

No workflow runs the test suites; the tests run locally (`make check`,
`make smoke`, `cargo test --workspace`, `make fast-suite`).

## Enabling them

1. Settings → Pages → Source: **GitHub Actions** (for `docs.yml`).
2. Settings → Environments → `release`, with required reviewers: every
   crates.io and PyPI upload then waits for an approval.
3. Secret `CARGO_REGISTRY_TOKEN` (crates.io API token, scope `publish-new`
   and `publish-update`).
4. PyPI: a trusted publisher for project `eis-infer`, workflow `release.yml`,
   environment `release`.
5. Move the files: `git mv .github/workflows-disabled .github/workflows`
   (this README can stay), or move only the workflows you want.

A release is then `git tag v0.2.0 && git push origin v0.2.0`; the tag must
equal the version in `Cargo.toml`, `crates/eis-py/Cargo.toml` and
`python/pyproject.toml`.
