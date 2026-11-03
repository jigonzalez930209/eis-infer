# Native Top-5 envelope — design

**Sample:** 300 spectra; **fraction:** 0.2; **starts:** 1024; **mode:** full; **successful:** 1800/1800

| scheme | runs | median test RMSE | median rel. spread | median max rel. spread | median models |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.606e-03 | 1.083e-02 | 2.418e-01 | 5 |
| block | 300 | 4.450e-03 | 2.161e-02 | 8.977e-02 | 5 |
| high-tail | 300 | 2.330e-02 | 5.434e-02 | 1.583e+00 | 5 |
| low-tail | 300 | 1.746e-02 | 1.116e-01 | 1.317e+00 | 5 |
| random-log-frequency | 300 | 4.311e-03 | 9.795e-03 | 1.887e-01 | 5 |
| leave-one-decade-out | 300 | 6.141e-03 | 2.603e-02 | 1.434e-01 | 5 |

The envelope is a model-disagreement band, not a calibrated interval.
