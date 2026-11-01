# Cover letter

Dear Editor,

Please consider the enclosed manuscript, **“Separating topological, predictive
and parametric uncertainty in automated equivalent-circuit analysis of
electrochemical impedance spectra”**, for publication in the *Journal of The
Electrochemical Society*.

Equivalent-circuit analysis of EIS requires a topology before any parameter can
be interpreted, and that topology is usually chosen by a human. The manuscript
presents an auditable, library-constrained framework that treats the candidate
set, the measurement quality, the training-subset sufficiency, the predictive
disagreement and the topology-conditioned identifiability as separate,
reportable objects rather than as a single number.

The evaluation reports seed dependence directly. On the 100 × 20 battery stress
test the selected Top-1 is stable on 35/100 spectra and the raw Top-5 on 14/100
(22/100 under the production parsimony policy). On the 300 × 11 multi-bank
design the canonical Top-1 is stable on 53.0 % and the raw Top-5 on 13.3 % of 300
spectra; the 100-spectrum, 11-seed hard-case panel gives 25/100 exact,
32/100 canonical and 34/100 class stability. The multimodel report, not a forced top-1, is the honest
output.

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
sufficiency; its first 150-spectrum set exposed an over-strict
points-per-parameter clause and was NO-GO. A second, disjoint 150-spectrum set,
with that clause demoted to a warning, answered 96.0 % (144/150). A final test,
sealed before the confirmation and opened once after the set-B GO, answered
96.0 % (96/100) and passed the same gates. The first set is never reused; the
failures remain in the record.

The code, the schemas, the registry, the exact evaluated inputs, the final
tables and figures, and the reproduction capsule are in the repository
`https://github.com/jigonzalez930209/eis-infer` (private during review;
public with the library release). The per-spectrum campaign reports are
regenerable from the public banks and are not committed.

The manuscript is not under consideration elsewhere. The claim is limited to
library-constrained selection and response adequacy inside the measured band.

Yours sincerely,

José Iván González  
Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina  
jigonzalez930209@gmail.com
