# DRT method comparison — TR-NNLS vs TR-RBF

**Sample:** 100 design spectra; **successful:** 200/200

| metric | value |
| --- | ---: |
| median peaks, TR-NNLS / TR-RBF | 1.0 / 1.0 |
| median peak-set Jaccard | 0.500 |
| dominant peak within 0.5 decades | 51/75 |
| median dominant distance (decades) | 0.137 |
| median relative polarization-resistance difference | 0.143 |
| median DRT residual, TR-NNLS / TR-RBF | 7.444e-03 / 9.979e-03 |

The comparison is descriptive: neither solver is treated as the
physical truth, and the DRT remains auxiliary/audit evidence.
