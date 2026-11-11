# Cover letter

Buenos Aires, 10 November 2026

The Editor\
*Journal of The Electrochemical Society*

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

The answer is that a single circuit reported without its competing models and
validity evidence is not an auditable inference. Measured with one engine (more
than a thousand starts per candidate, an effective AICc ranking adjusted for
correlated residuals, DRT-derived and neighbouring candidates), the evidence
supports five propositions:

1. The selected circuit is far more stable than the competing set: it was the same
   in all 20 seeds for 79 of 100 battery spectra, the five-model set only for 53,
   and the contrast holds in every sample evaluated.
2. Candidate discovery dominates the observed instability: almost every change
   between seeds came from candidates that one seed found and another did not.
3. A stable topology is not an identifiable one: stable selections often had
   parameters that the data did not determine.
4. Predictive disagreement between competing circuits is a divergence between
   hypotheses, related to but not a measure of predictive error.
5. Abstention is part of the inference: on labelled synthetic spectra the
   single-circuit verdict recovered the generating topology in 59 of the 65 cases
   where it was issued, but measured spectra rarely support one circuit.

We therefore propose that automated EIS analysis report the competing circuits,
their stability across starts, their disagreement on held-out frequencies and the
identifiability of their parameters, with a reason for every abstention.

We report the limits as results. The engine was judged in a sealed test whose
protocol, sample, gates and analysis code were committed to the public repository
before the engine was built, and which was opened once. Its measured parts come
from banks already known in development, so it is a within-domain test. Seven of its eight
endpoints passed their gates as frozen; the eighth, report coverage on unseen
measured spectra, failed its absolute gate, and we say so: a model-set report was issued for
76 % of the unseen spectra of the banks used in development, below a 90 % target,
and most of the rest were abstentions with a stated reason. A second sealed test,
a prospective negative stress test rather than a performance validation, ran the
released engine on 12 public measurements of dummy cells built from discrete parts,
and it failed: the engine preferred larger circuits that contain the built elements
plus small high-frequency structure, consistent with the leads and the instrument,
and certified none of them. An exploratory re-evaluation, reported as a hypothesis
for a future prospective test, indicates that the error model and, on two spectra,
candidate availability contribute to that departure. The manuscript also states that
about two fifths of the development spectra are synthetic or noise-free, that every
partition other than the sealed test was available during development, and that the
report offers no calibrated interval, universal abstention threshold or calibrated
topology probability.

The code, the exact evaluated spectra, the results registry and the reproduction
capsule are in the public repository `https://github.com/jigonzalez930209/eis-infer`,
and every spectrum is archived in a normalised Zenodo corpus
(doi:10.5281/zenodo.23835930).

In submitting this manuscript we confirm that:

- it is original, has not been published and is not under consideration
  elsewhere;
- all five authors have read and approved it and agree with its submission
  and with the order of authors;
- the authors declare no competing financial interest or personal
  relationship that could have influenced the work;
- the data, the code and the protocols needed to check every reported number
  are openly available, as stated in the manuscript.

Thank you for considering our work.

Yours sincerely,

José Iván González\
Corresponding author, on behalf of José Iván González, Romina Carballo,
María Celina Bonetto, Santiago Sobral and Eduardo Mayo Yanes\
Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina\
Instituto de Química y Fisicoquímica Biológicas (IQUIFIB), CONICET–Universidad de Buenos Aires, Buenos Aires, Argentina\
jigonzalez930209@gmail.com
