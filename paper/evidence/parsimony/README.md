# Parsimony as a policy grid

> Reranking of stored candidates; no refit. The raw ranking is
> preserved in `raw_promoted`; the selected row is the post-policy
> winner. `predictive_tiebreak` is not evaluated in this campaign.

## Development, window 8

| config | changed | canonical | class | diffusion | inductance | identifiable |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| aicc-w8-d0-l0 | 377 | 59.6 % | 61.9 % | 39.1 % | 58.9 % | 53.6 % |
| aicc-w8-d0-l1 | 398 | 59.2 % | 62.0 % | 39.0 % | 59.8 % | 53.4 % |
| aicc-w8-d1-l0 | 0 | 58.4 % | 60.5 % | 35.3 % | 59.0 % | 49.5 % |
| aicc-w8-d1-l1 | 24 | 58.0 % | 60.6 % | 35.3 % | 59.8 % | 49.4 % |
| bic-w8-d0-l0 | 526 | 60.4 % | 62.6 % | 39.9 % | 58.9 % | 55.5 % |
| bic-w8-d0-l1 | 523 | 60.1 % | 62.7 % | 39.9 % | 59.2 % | 55.5 % |
| bic-w8-d1-l0 | 308 | 60.2 % | 62.5 % | 35.3 % | 58.9 % | 52.6 % |
| bic-w8-d1-l1 | 305 | 59.9 % | 62.5 % | 35.3 % | 59.2 % | 52.6 % |

## Reading

The grid separates the statistical ranking (AICc/BIC) from the
scientific policy (window, diffusion, inductance). No row is an
optimum: the table is a trade-off surface. A window of 8 is the
historical production policy and must be justified as such, not as a
consequence of AICc. Predictive tie-breaking and stability across
seeds require separate campaigns.
