# Parsimony as a policy grid

> Reranking of stored candidates; no refit. The raw ranking is
> preserved in `raw_promoted`; the selected row is the post-policy
> winner. `predictive_tiebreak` is not evaluated in this campaign.

## Development, window 8

| config | changed | canonical | class | diffusion | inductance | identifiable |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| aicc-w8-d0-l0 | 4 | 60.6 % | 63.8 % | 42.1 % | 61.1 % | 58.8 % |
| aicc-w8-d0-l1 | 33 | 60.0 % | 63.8 % | 42.1 % | 62.1 % | 58.5 % |
| aicc-w8-d1-l0 | 269 | 58.5 % | 61.8 % | 40.2 % | 61.0 % | 55.5 % |
| aicc-w8-d1-l1 | 298 | 57.9 % | 61.8 % | 40.2 % | 62.1 % | 55.2 % |
| bic-w8-d0-l0 | 133 | 62.8 % | 65.7 % | 42.8 % | 60.8 % | 61.3 % |
| bic-w8-d0-l1 | 138 | 62.3 % | 65.6 % | 42.7 % | 61.5 % | 61.0 % |
| bic-w8-d1-l0 | 227 | 62.4 % | 65.4 % | 41.2 % | 60.9 % | 59.3 % |
| bic-w8-d1-l1 | 232 | 61.8 % | 65.3 % | 41.2 % | 61.5 % | 59.0 % |

## Reading

The grid separates the statistical ranking (AICc/BIC) from the
scientific policy (window, diffusion, inductance). No row is an
optimum: the table is a trade-off surface. A window of 8 is the
historical production policy and must be justified as such, not as a
consequence of AICc. Predictive tie-breaking and stability across
seeds require separate campaigns.
