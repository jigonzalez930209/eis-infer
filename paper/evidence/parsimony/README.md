# Parsimony as a policy grid

> Reranking of stored candidates; no refit. The raw ranking is
> preserved in `raw_promoted`; the selected row is the post-policy
> winner. `predictive_tiebreak` is not evaluated in this campaign.

## Development, window 8

| config | changed | canonical | class | diffusion | inductance | identifiable |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| aicc-w8-d0-l0 | 27 | 49.9 % | 51.8 % | 41.8 % | 61.4 % | 66.7 % |
| aicc-w8-d0-l1 | 72 | 48.9 % | 51.5 % | 41.7 % | 62.5 % | 66.2 % |
| aicc-w8-d1-l0 | 277 | 48.4 % | 50.3 % | 38.3 % | 61.6 % | 62.5 % |
| aicc-w8-d1-l1 | 315 | 47.3 % | 49.8 % | 38.3 % | 62.5 % | 62.0 % |
| bic-w8-d0-l0 | 189 | 52.1 % | 54.4 % | 41.5 % | 60.8 % | 69.7 % |
| bic-w8-d0-l1 | 192 | 51.2 % | 54.0 % | 41.5 % | 61.7 % | 69.1 % |
| bic-w8-d1-l0 | 284 | 52.2 % | 54.4 % | 39.9 % | 60.8 % | 66.5 % |
| bic-w8-d1-l1 | 288 | 51.3 % | 54.0 % | 39.9 % | 61.7 % | 65.9 % |

## Reading

The grid separates the statistical ranking (AICc/BIC) from the
scientific policy (window, diffusion, inductance). No row is an
optimum: the table is a trade-off surface. A window of 8 is the
historical production policy and must be justified as such, not as a
consequence of AICc. Predictive tie-breaking and stability across
seeds require separate campaigns.
