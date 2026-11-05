# Sealed originals

Byte-exact copies of the three manifests as they were sealed, before the
copies in `paper/manifests/` were relabelled for the paper. The opening
records pin these bytes:

| opening record | pinned original |
| --- | --- |
| `confirmation-set-a-opened.json` | `confirmation-set-a-manifest.json` |
| `confirmation-set-b-opened.json` | `confirmation-set-b-manifest.json` |
| `sealed-final-test-opened.json` | `sealed-final-test-manifest.json` |

The relabelled copies differ only in the manifest name and in the names of
excluded sets; the sampled spectra are identical. `scripts/paper/seal_check.py`
checks both facts and runs with `make check`.
