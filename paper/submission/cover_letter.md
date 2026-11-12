# Cover letter

Buenos Aires, 11 November 2026

The Editor\
*Journal of The Electrochemical Society*

Dear Editor,

Please consider the enclosed manuscript, **“Topological instability and
parameter identifiability in an automated equivalent-circuit analysis engine”**,
for publication in the *Journal of The Electrochemical Society*, technical
interest area **Physical and Analytical Electrochemistry, Electrocatalysis, and
Photoelectrochemistry**.

Equivalent circuits are how most electrochemists read an impedance spectrum, and
the circuit is usually reported as if it were unique. Using one automated engine,
we measure how much of that answer depends on the search. In 100 battery spectra
fitted with 20 sets of starting points, the best-ranked circuit was the same in
every run for 79, its competing set for far fewer, and giving every run the same
candidate pool reduced the spectra with an unstable best circuit from 21 to 6.
Stable selections often had parameters the data do not determine, and measured
spectra rarely supported a single circuit. We therefore propose a multimodel
report: the competing circuits, their stability across starts, their disagreement
on held-out frequencies, parameter identifiability, and a reason for every
abstention.

The verdicts were judged in a sealed test whose protocol was committed before the
engine was built. It passed at the fourth attempt, after three earlier versions
failed, and missed its original coverage target on unseen measured spectra. Two
further sealed tests on dummy cells, public and from our laboratory, failed their
topology gates: the engine named the built elements with lead and instrument
structure, and certified no wrong network. The manuscript reports these outcomes
in full. Code, evaluated spectra and protocols are public
(`https://github.com/jigonzalez930209/eis-infer`; corpus doi:10.5281/zenodo.23835930).

**Suggested reviewers** (no conflict of interest with the authors):

- Mark E. Orazem, University of Florida, USA (measurement model, error structure of impedance data)
- Bernard A. Boukamp, University of Twente, The Netherlands (CNLS fitting, Kramers–Kronig validation)
- Francesco Ciucci, University of Bayreuth, Germany (distribution of relaxation times, Bayesian impedance analysis)
- Ville Yrjänä, Åbo Akademi University, Finland (`pyimpspec`, impedance analysis software)

[TBD: verify current affiliations and add institutional emails before submission.]

The manuscript is original, is not under consideration elsewhere, and has been
approved by all five authors, who declare no competing interests.

Yours sincerely,

José Iván González\
Corresponding author, on behalf of all authors\
Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires; IQUIFIB, CONICET–Universidad de Buenos Aires, Buenos Aires, Argentina\
jigonzalez930209@gmail.com
