# Native Top-5 envelope — design

**Sample:** 300 spectra; **fraction:** 0.2; **starts:** 1024; **mode:** full; **successful:** 1800/1800

| scheme | runs | median test RMSE | median rel. spread | median max rel. spread | median models |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.737e-03 | 5.480e-03 | 1.192e-01 | 5 |
| block | 300 | 4.682e-03 | 8.103e-03 | 3.972e-02 | 5 |
| high-tail | 300 | 2.749e-02 | 3.196e-02 | 7.816e-01 | 5 |
| low-tail | 300 | 1.704e-02 | 5.691e-02 | 8.452e-01 | 5 |
| random-log-frequency | 300 | 4.603e-03 | 5.282e-03 | 1.031e-01 | 5 |
| leave-one-decade-out | 300 | 6.232e-03 | 1.183e-02 | 7.831e-02 | 5 |

The envelope is a model-disagreement band, not a calibrated interval.
