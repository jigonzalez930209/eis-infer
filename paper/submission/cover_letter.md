# Cover letter

Dear Editor,

Please consider the enclosed manuscript, **“Topological instability, predictive
disagreement and parameter identifiability in automated equivalent-circuit
analysis of impedance spectra”**, for publication in the *Journal of The
Electrochemical Society*.

Equivalent circuits are how most electrochemists turn an impedance spectrum into
a physical interpretation, and the circuit is usually reported as if it were
unique. This manuscript asks whether that report is justified. Its subject is
electrochemical inference from EIS data, not a software release: the software is
the instrument used to measure how stable, predictive and identifiable a
circuit-based interpretation really is.

The answer is that a single circuit is often not an auditable inference. With
more than a thousand starts per candidate, an effective AICc ranking adjusted
for correlated residuals, and DRT-derived and neighbouring candidates, the selected
circuit was the same in every one of 20 seeds for 79 of 100 battery spectra but
the five-model set only for 53, and stable selections often had parameters that
the data did not determine. Almost every remaining change between seeds came
from candidates that one seed found and another did not, so candidate discovery
dominated the observed instability; we measured it with one engine and
say so. The same stored fits recover the generating circuit of 28, 117 or 129 of 147
synthetic spectra depending only on the ranking rule. We therefore propose
that automated EIS analysis report the competing circuits, their stability across
starts, their disagreement on held-out frequencies and the identifiability of
their parameters, with a reason for every abstention.

We report the limits as results. The engine was judged in a sealed test whose
protocol, sample, gates and analysis code were committed to the public repository
before the engine was built, and which was opened once. Its measured parts come
from banks already known in development, so it is a within-domain test. All decision
gates passed, with one gate amended before the opening; under the original absolute
coverage gate for the unseen spectra of those banks, the test fails, and we say so. On labelled synthetic spectra the single-circuit verdict recovered the generating
topology in 59 of the 65 cases where it was issued and was given to only 2 of 78
out-of-library spectra. On measured spectra the verdict was rare, and the engine
issued a model-set report for 76 % of the unseen spectra of the banks used in development, below a
90 % target; most of the rest were abstentions with a stated reason, such as a
Kramers–Kronig inconsistency, drift or a training subset too short to test,
rather than forced selections. A second sealed test ran the released engine on 12 public
measurements of dummy cells built from discrete parts, and it failed: the engine never
selected the built network alone, because it added the structure of the leads and the
instrument, although it reproduced the built elements and certified none of these
selections. The manuscript also states that about two fifths of
the development spectra are synthetic or noise-free, that every partition other
than the sealed test was available during development, and that the report offers
no calibrated interval, universal abstention threshold or calibrated topology
probability.

The code, the exact evaluated spectra, the results registry and the reproduction
capsule are in the public repository `https://github.com/jigonzalez930209/eis-infer`,
and every spectrum is archived in a normalised Zenodo corpus
(doi:10.5281/zenodo.23835930).

The manuscript is not under consideration elsewhere.

Yours sincerely,

José Iván González
Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina
jigonzalez930209@gmail.com
