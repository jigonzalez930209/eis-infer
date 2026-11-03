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
test the selected Top-1 is stable on 46/100 spectra and the raw Top-5 on 17/100
(17/100 under the production parsimony policy). On the 300 × 11 multi-bank
design the canonical Top-1 is stable on 53.0 % and the raw Top-5 on 24.7 % of 300
spectra; the 100-spectrum, 11-seed hard-case panel gives 39/100 exact,
49/100 canonical and 50/100 structural-class stability. The multimodel report, not a forced top-1, is the honest
output.

The contribution is a decision contract, not a leaderboard. The framework
returns a preferred topology, a qualified answer or an abstention, with a
reason code and a reproduction record. The reference fit is outside the ranking,
so it audits the answer without changing it. The manuscript reports the
negative results as well: calibrated probabilistic intervals, a universal
abstention threshold, a calibrated topology probability, alternative optimizers
and alternative DRT solvers were tested and not adopted.

Four frozen confirmation sets were kept out of method development. With the final
engine, confirmation sets B and C answered 96.0 % (144/150) and 96.0 % (96/100),
within the pre-registered gates, also without the 23 spectra used for tuning. These
sets were opened while the engine was developed, so their values are re-evaluations.
We therefore added a prospective sealed test: 100 spectra from 23 measurement banks
that no partition used, frozen and committed to the public repository before the
run. It answered 70 % of the spectra, below the 90 % gate; the framework abstained on
spectra that fail the Lin-KK test or that no library circuit fits. We report this
failure in the main text as the limit of the coverage claim.

The code, the schemas, the registry, the exact evaluated inputs, the final
tables and figures, and the reproduction capsule are in the repository
`https://github.com/jigonzalez930209/eis-infer`, which is public. The per-spectrum campaign reports are
regenerable from the public banks and are not committed.

The manuscript is not under consideration elsewhere. The claim is limited to
library-constrained selection and response adequacy inside the measured band.

Yours sincerely,

José Iván González  
Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina  
jigonzalez930209@gmail.com
