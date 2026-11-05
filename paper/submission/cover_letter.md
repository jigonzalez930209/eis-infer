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
more than a thousand starts per candidate, AICc ranking and DRT-derived and
neighbouring candidates, the top-ranked circuit was the same in every one of 20
seeds for 47 of 100 battery spectra and the five-model set for 17, and stable
selections often had parameters that the data did not determine. Almost every
change between seeds came from candidates that one seed found and another did
not, so the instability belongs to the search of the engine as much as to the
data; we measured it with one engine and say so. The
same stored fits recover the generating circuit of 34, 115 or 126 of 147
synthetic spectra depending only on the ranking rule. We therefore propose that
automated EIS analysis report the competing circuits, their stability across
starts, their disagreement on held-out frequencies and the identifiability of
their parameters, with a reason for every abstention.

We report the limits as results. Two frozen re-evaluation sets were answered at
96.7 % and 96.0 %, but they were opened during development and used to choose
the final configuration, and the manuscript says so. We therefore added a
prospective sealed test, frozen and pushed to the public repository before it
was run: 100 new spectra from 19 measurement banks that no evaluation partition
used, although an earlier sample from the same banks had informed one rule of
the engine. It answered 72 % of them, below the 90 % gate. We present this
as a falsification of the transfer of the coverage threshold to new domains, not
as a success; most failures were abstentions with a stated reason, a Lin-KK
inconsistency or no acceptable fit within the library, rather than forced
selections. The manuscript also states that about two fifths of the development
spectra are synthetic or noise-free, and that the decision states have not yet
been checked against spectra of known circuit. Calibrated
intervals, a universal abstention threshold and a calibrated topology
probability were tested and not adopted.

The code, the exact evaluated spectra, the results registry and the reproduction
capsule are in the public repository `https://github.com/jigonzalez930209/eis-infer`,
and every spectrum is archived in a normalised Zenodo corpus
(doi:10.5281/zenodo.23835930).

The manuscript is not under consideration elsewhere.

Yours sincerely,

José Iván González
Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina
jigonzalez930209@gmail.com
