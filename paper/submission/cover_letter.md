# Cover letter

Dear Editor,

Please consider the enclosed manuscript, **“A multimodel, stability-aware
framework for auditable equivalent-circuit analysis of electrochemical
impedance spectra”**, for publication.

Equivalent-circuit analysis of EIS requires a topology before any parameter can
be interpreted, and that topology is usually chosen by a human. The manuscript
presents an auditable, library-constrained framework that treats the candidate
set, the measurement quality, the training-subset sufficiency, the predictive
disagreement and the topology-conditioned identifiability as separate,
reportable objects rather than as a single number.

The contribution is a decision contract, not a leaderboard. The framework
returns a preferred topology, a qualified answer or an abstention, with a
reason code and a reproduction record. The reference fit is outside the ranking,
so it audits the answer without changing it. The manuscript reports the
negative results as well: calibrated probabilistic intervals, a universal
abstention threshold, a calibrated topology probability, alternative optimizers
and alternative DRT solvers were tested and not adopted.

The confirmation sequence is reported in full. The first confirmation failed
its coverage gate because the quality report was computed on the split training
subset. The diagnostic replay recovered the spectra but was not used for
promotion. The corrected protocol separated measurement quality from train
sufficiency; its first run exposed an over-strict points-per-parameter clause,
and its second run, with that clause demoted to a warning, answered 96.0 %
(144/150). A final test, sealed before the confirmation and opened once after
it, answered 96.0 % (96/100) and passed the same gates. The failures remain in
the record and the opened sets are not reused.

The code, the schemas, the registry, the final tables and figures, and the
reproduction capsule are in the repository. The per-spectrum campaign trees are
regenerable from the public banks and are not committed.

The manuscript is not under consideration elsewhere. The claim is limited to
library-constrained selection and response adequacy inside the measured band.

Yours sincerely,

José Iván González
