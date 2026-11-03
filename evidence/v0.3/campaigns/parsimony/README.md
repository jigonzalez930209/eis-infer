# Parsimony as a policy grid

> Reranking of stored candidates; no refit. The raw ranking is
> preserved in `raw_promoted`; the selected row is the post-policy
> winner. `predictive_tiebreak` is not evaluated in this campaign.

## Development, window 8

| config | changed | canonical | class | diffusion | inductance | identifiable |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| aicc-w8-d0-l0 | 3 | 60.8 % | 63.9 % | 42.0 % | 61.1 % | 73.0 % |
| aicc-w8-d0-l1 | 32 | 60.1 % | 64.0 % | 41.9 % | 62.1 % | 72.7 % |
| aicc-w8-d1-l0 | 268 | 58.8 % | 62.0 % | 40.0 % | 61.1 % | 69.5 % |
| aicc-w8-d1-l1 | 296 | 58.1 % | 62.0 % | 40.0 % | 62.1 % | 69.2 % |
| bic-w8-d0-l0 | 134 | 62.9 % | 65.9 % | 42.7 % | 60.9 % | 74.1 % |
| bic-w8-d0-l1 | 138 | 62.4 % | 65.8 % | 42.6 % | 61.5 % | 74.0 % |
| bic-w8-d1-l0 | 228 | 62.5 % | 65.5 % | 41.1 % | 60.9 % | 72.4 % |
| bic-w8-d1-l1 | 232 | 62.0 % | 65.5 % | 41.1 % | 61.5 % | 72.4 % |

## Reading

The grid separates the statistical ranking (AICc/BIC) from the
scientific policy (window, diffusion, inductance). No row is an
optimum: the table is a trade-off surface. A window of 8 is the
historical production policy and must be justified as such, not as a
consequence of AICc. Predictive tie-breaking and stability across
seeds require separate campaigns.
