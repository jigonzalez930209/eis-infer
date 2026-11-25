# Cover letter

Buenos Aires, [date of submission]

The Editor\
*Journal of The Electrochemical Society*

Dear Editor,

Please consider the enclosed manuscript, **“Automated equivalent-circuit
selection that abstains: tests on an independent simulator, against AutoEIS and
on laboratory dummy cells”**, for publication in the *Journal of The
Electrochemical Society*, technical interest area **Physical and Analytical
Electrochemistry, Electrocatalysis, and Photoelectrochemistry**.

Equivalent circuits are how most electrochemists read an impedance spectrum,
and automated tools now choose them, but whether the chosen circuit is right is
rarely tested on data the tool has not seen. We present an open-source engine
that selects a circuit, reports the circuits that compete with it and states a
reason when the data do not justify a single one, and we test it four ways. On
labelled synthetic spectra it named the generating circuit in 79.5 % of cases
and its single-circuit commitments were correct in 66 of 70. On spectra produced
by an independent simulator, whose element equations are not the engine's, it
named the generating circuit in 422 of 480, most misses being circuits with the
same or nearly the same impedance. On the same 80 spectra it named the exact
topology in 77 against 3 for AutoEIS, in seconds rather than tens of minutes.

Two evaluations were run once, with a fixed engine. On laboratory dummy
cells it never committed to a wrong network but did not meet its pre-registered
accuracy criteria (built class in 8 of 15 gated spectra); the manuscript reports
this failure and traces it to the declared instrument accuracy: in a
post-hoc, exploratory reanalysis of the same spectra, with the accuracy declared from the measurement itself,
at what reference standards leave unexplained after de-embedding or at three
times the Lin-KK noise floor of each spectrum, the selected circuit was the
built one in all 33 spectra. Because the rule was chosen after the spectra were seen, the
manuscript presents it as a hypothesis for a prospective test, not as a result. On 798 measured
spectra that no engine had
analysed, its behaviour matched that on the development spectra of the same
datasets. Code, spectra, protocols and results are public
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
