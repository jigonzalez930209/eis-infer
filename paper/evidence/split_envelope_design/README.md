# Native Top-5 envelope — design

**Sample:** 300 spectra; **fraction:** 0.2; **starts:** 1024; **mode:** full; **successful:** 1800/1800

| scheme | runs | median test RMSE | median rel. spread | median max rel. spread | median models |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.691e-03 | 1.023e-02 | 2.349e-01 | 5 |
| block | 300 | 4.473e-03 | 2.161e-02 | 9.012e-02 | 5 |
| high-tail | 300 | 2.330e-02 | 5.338e-02 | 1.397e+00 | 5 |
| low-tail | 300 | 1.750e-02 | 1.081e-01 | 1.287e+00 | 5 |
| random-log-frequency | 300 | 4.371e-03 | 9.678e-03 | 1.881e-01 | 5 |
| leave-one-decade-out | 300 | 6.141e-03 | 2.603e-02 | 1.424e-01 | 5 |

The envelope is a model-disagreement band, not a calibrated interval.
