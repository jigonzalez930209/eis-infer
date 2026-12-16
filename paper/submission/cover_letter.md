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

Every impedance study that reports an equivalent circuit makes a claim about
mechanism. Yet circuits that the data cannot tell apart are routinely reported
as unique, and the automated tools now used to choose them are validated against
labels that are themselves fitted circuits. We asked a simpler question: when the
circuit is known, because it was built, does automated selection recover it?

The manuscript makes three contributions.

**A method that says when it cannot choose.** EIS-Infer reports the selected
circuit, the circuits that compete with it and, when the data do not justify
one, a stated reason to abstain. On 80 synthetic spectra analyzed by both tools
it named the exact circuit in 77, against 60 for a plain AICc ranking and 3 for
AutoEIS. On spectra from an independent simulator it named the generating
circuit in 422 of 480. On measured spectra it commits in one spectrum in six to
one in three and abstains otherwise.

**A test on physical ground truth, fixed in advance and reported in full.** On
laboratory dummy cells, a test whose protocol was fixed before the analysis
failed its accuracy criteria (built class in 8 of 15 gated spectra). The method
never committed to a wrong circuit class: the leads and the instrument appeared
as additional arcs. We report this result as it came out rather than adjust the
criteria after seeing the data.

**A rule the experimentalist can apply.** Declaring the impedance accuracy of
the measurement chain, either from reference standards or as three times the
Kramers–Kronig residual of the spectrum, recovered the built class in 27 to 33
of 33 sweeps in a post hoc reanalysis. In a blind test under a protocol
committed before any file was downloaded, it recovered the built class in all
390 resistor–capacitor sweeps of three public networks. It did not resolve the
diffusion of three noisy ferri/ferrocyanide cells, and the manuscript states
this limit.

The conclusion concerns anyone who fits impedance data, not only those who
automate the fit: the accuracy of the measurement chain is part of the choice of
a circuit. It carries into model selection the measurement-model and
error-structure analysis that this journal has long published. Every number is
reproducible from public code, spectra and protocols (software
doi:10.5281/zenodo.25250501; corpus doi:10.5281/zenodo.25241406).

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
