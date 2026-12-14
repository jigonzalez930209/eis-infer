# Cover letter

Buenos Aires, [date of submission]

The Editor\
*Journal of The Electrochemical Society*

Dear Editor,

Please consider the enclosed manuscript, **“EIS-Infer: Automated
Equivalent-Circuit Selection That Abstains, Tested on Simulated Spectra and
Dummy Cells”**, for publication in the *Journal of The Electrochemical Society*,
technical interest area **Physical and Analytical Electrochemistry,
Electrocatalysis, and Photoelectrochemistry**.

Equivalent circuits are how most electrochemists read an impedance spectrum,
and automated tools now choose them, but whether the chosen circuit is right is
rarely tested on data the tool has not seen, or on cells whose construction is
known. We present an open-source method that selects a circuit, reports the
circuits that compete with it and states a reason when the data do not justify a
single one. On labeled synthetic spectra it named the generating circuit in
159 of 200 and its commitments were correct in 66 of 70; on spectra produced by
an independent simulator it named the generating circuit in 422 of 480, most
misses being circuits of the same or nearly the same impedance. On 80 of these
spectra, analyzed by both tools, it named the exact circuit in 77, against 3 for
AutoEIS and 60 for a plain information-criterion ranking of a fixed list that
contains every generating circuit. On measured spectra it commits to a single
circuit in one spectrum in six to one in three, depending on the dataset.

The manuscript reports a failure and what it teaches. On laboratory dummy cells a
test whose protocol was fixed before the analysis failed its accuracy criteria
(built class in 8 of 15 gated spectra), although the method never committed to a
wrong circuit class: it attributed
the response of the leads and the instrument to the cell. In a post hoc
reanalysis, declaring the impedance accuracy from the measurement itself, from
reference standards on the same chain or from three times the Kramers–Kronig
residual of the spectrum, made the built class the selected one in 27 to 33 of
the 33 sweeps, depending on which chain floor is declared. That rule was then tested blind on public measured networks,
under a protocol committed before any file was downloaded. It selected the built
class in all 390 resistor–capacitor sweeps, 388 of them of one commercial dummy
cell, but did not resolve the diffusion of three noisy ferri/ferrocyanide cells,
so the test failed on diffusion; at the default accuracy, the method committed to a wrong
circuit in 5 of the 393 sweeps. The rule returns the simplest structure the
measurement supports, which is the built network of a dummy cell but not
necessarily the true circuit of an electrode, and the manuscript says so. On 709
measured spectra set aside before the method was configured, coverage and
commitments differed from those of the development spectra of the same datasets
by less than one percentage point when pooled; single datasets differed more,
and on two model-generated datasets the difference exceeded the limit of the
evaluation plan. Code, spectra,
protocols and results are public
(`https://github.com/jigonzalez930209/eis-infer`; corpus
doi:10.5281/zenodo.25197195).

**Highlights**

- EIS-Infer selects an equivalent circuit, lists competitors and says why it abstains
- 80 synthetic spectra: exact circuit in 77; plain AICc ranking 60; AutoEIS 3
- Laboratory dummy cells failed a pre-specified test: the leads read as extra arcs
- Post hoc, declaring the chain's accuracy recovered the built class in 27–33 of 33
- Blind test: 390 RC sweeps of three networks matched; diffusion unresolved when noisy

**Suggested reviewers** (no conflict of interest with the authors):

- Mark E. Orazem, University of Florida, USA (measurement model, error structure of impedance data)
- Bernard A. Boukamp, University of Twente, The Netherlands (CNLS fitting, Kramers–Kronig validation)
- Francesco Ciucci, University of Bayreuth, Germany (distribution of relaxation times, Bayesian impedance analysis)
- Ville Yrjänä, Åbo Akademi University, Finland (pyimpspec, impedance analysis software)

[TBD: verify current affiliations and add institutional emails before submission.]

The manuscript is original, is not under consideration elsewhere, and has been
approved by all five authors, who declare no competing interests.

Yours sincerely,

José Iván González\
Corresponding author, on behalf of all authors\
Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires; IQUIFIB, CONICET–Universidad de Buenos Aires, Buenos Aires, Argentina\
jigonzalez930209@gmail.com
