# Top-5 per-model profile/bootstrap

**Campaign:** top5-per-model-uncertainty  
**Spectra:** 150; **models:** 750; **bootstrap:** 15000 requested; **profiles:** 6096 points.

| rank | models | with report | bootstrap success | profile finite |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 150 | 150 | 79.9 % | 98.3 % |
| 2 | 150 | 150 | 66.9 % | 99.1 % |
| 3 | 150 | 150 | 62.2 % | 96.0 % |
| 4 | 150 | 150 | 61.0 % | 98.4 % |
| 5 | 150 | 150 | 56.8 % | 97.7 % |

The per-model block is available behind `--top5-uncertainty` and is
not enabled by default. The production selector remains the AICc path.
