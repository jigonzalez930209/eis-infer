# Circuit language

Every circuit is a code such as `R0-p(R1,CPE1)-Wo1`: `-` is series, `p(…,…)`
is parallel, and each element is a kind followed by an identifier.

<AnimFrame caption="Parsing: tokens become schematic elements, and the parameters come out in depth-first order.">
  <AnimCircuitDsl />
</AnimFrame>

## Grammar

```text
circuit  := series
series   := term ('-' term)*
term     := element | parallel
parallel := 'p' '(' series (',' series)+ ')'
element  := kind identifier
```

`identifier` is alphanumeric or `_`; whitespace around symbols is allowed.
The parser rejects empty codes, unknown elements, duplicate identifiers,
unbalanced parentheses, a parallel block with one branch, and circuits deeper
or larger than `MAX_DEPTH` / `MAX_ELEMENTS`.

## Elements

| token | element | impedance | parameters |
| --- | --- | --- | --- |
| `R` | resistor | R | `R` |
| `C` | capacitor | 1 / (jωC) | `C` |
| `L` | inductor | jωL | `L` |
| `CPE` | constant-phase element | 1 / (Q (jω)ⁿ) | `Q`, `n` |
| `W` | semi-infinite Warburg | σ (1 − j) / √ω | `σ` |
| `Wo` | finite Warburg, reflective | R coth(√(jωτ)) / √(jωτ) | `R`, `τ` |
| `Ws` | finite Warburg, transmissive | R tanh(√(jωτ)) / √(jωτ) | `R`, `τ` |
| `G` | Gerischer | R / √(1 + jωτ) | `R`, `τ` |

Opt-in with `extended_diffusion`:

| token | element | impedance | parameters |
| --- | --- | --- | --- |
| `Wog` | anomalous finite Warburg, reflective (blocking transmission line) | R coth(x)/x, x = (jωτ)^φ | `R`, `τ`, `φ` |
| `Wsg` | anomalous finite Warburg, transmissive | R tanh(x)/x, x = (jωτ)^φ | `R`, `τ`, `φ` |
| `Gf` | fractal Gerischer | R / (1 + jωτ)^α | `R`, `τ`, `α` |
| `Gs` | finite-length Gerischer | R / (√(1+jωτ) · tanh(φ √(1+jωτ))) | `R`, `τ`, `φ` |
| `Wsph` | bounded spherical diffusion | R tanh(x) / (x − tanh(x)), x = √(jωτ) | `R`, `τ` |

## Parameter order

Parameters are numbered depth-first, left to right, and named
`<element>.<parameter>` for multi-parameter elements:
`R0-p(R1,CPE1)-Wo1` → `[R0, R1, CPE1.Q, CPE1.n, Wo1.R, Wo1.tau]`. Every
interface (reports, Python, WebAssembly) uses this order.

## Canonical signatures

Two codes can describe the same model: `p(R1,C1)` and `p(C2,R2)` differ only
in names and branch order. The engine compares circuits by signature:

| signature | ignores | keeps | used for |
| --- | --- | --- | --- |
| `commutative_signature` | names, series and parallel order | the exact element kinds | deduplicating candidates (the report's `canonical`) |
| `equivalence_signature` | also the exact kind inside a class (C ≈ CPE, every diffusion element is `D`) | the structural class | grouping variants (the report's `class`) |
| `index_free_signature` | identifiers | kinds, per subtree | structural comparisons |

Two circuits with the same `commutative_signature` are the same model. Two
circuits with the same `equivalence_signature` are **variants** of one
structure (for example `…-W1`, `…-Wo1`, `…-Ws1`): the fit can separate them
only through their extra degrees of freedom, so the report shows the class
next to the winner.

`parse_circuit` in WebAssembly returns the equivalence signature, for
example `s(R-p(R,C)-D)` for `R0-p(R1,CPE1)-Wo1`.
