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

Every equivalent circuit reported from impedance data is a claim about
mechanism. Yet circuits that the data cannot tell apart are routinely reported
as unique, and automated selection tools are validated against labels that are
themselves fitted circuits. We asked a simpler question: when the circuit is
known, because it was built, does automated selection recover it? The manuscript
makes three contributions.

1. **A method that says when it cannot choose.** EIS-Infer reports the selected
   circuit, its competitors and, when the data do not justify one, a stated
   reason to abstain, and it was tested on spectra from an independent simulator.
2. **A test on physical ground truth, fixed in advance and reported in full.**
   It failed its accuracy criteria on laboratory dummy cells, yet the method
   never committed to a wrong class: the leads and the instrument appeared as
   additional arcs.
3. **A rule the experimentalist can apply.** Declaring the impedance accuracy
   of the measurement chain, from reference standards or as three times the
   Kramers–Kronig residual, recovered the built class post hoc and in a blind
   test; it did not resolve the diffusion of three noisy ferri/ferrocyanide
   cells.

The conclusion concerns anyone who fits impedance data: the accuracy of the
measurement chain is part of the choice of a circuit. It carries into model
selection the measurement-model and error-structure analysis that this journal
has long published. Code, spectra and protocols are public (software
doi:10.5281/zenodo.25250501; corpus doi:10.5281/zenodo.25241406).

**Highlights**

- The method picks an equivalent circuit, lists rivals and says why it abstains
- Exact circuit in 77 of 80 simulated spectra; a plain ranking found 60, AutoEIS 3
- A test fixed in advance on built cells failed: the leads looked like extra arcs
- Declaring the measurement's accuracy recovered the built circuit class in 27–33 of 33
- Blind test: all 390 resistor–capacitor sweeps matched; noisy diffusion unresolved

**Suggested reviewers** (no conflict of interest with the authors): Mark E.
Orazem, University of Florida, USA (measurement model, error structure); Bernard
A. Boukamp, University of Twente, The Netherlands (CNLS fitting, Kramers–Kronig
validation); Francesco Ciucci, University of Bayreuth, Germany (distribution of
relaxation times); Ville Yrjänä, Åbo Akademi University, Finland (impedance
analysis software).

The manuscript is original, is not under consideration elsewhere, and has been
approved by all five authors, who declare no competing interests.

Yours sincerely,

José Iván González Jorge\
Corresponding author, on behalf of all authors\
Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires; IQUIFIB, CONICET–Universidad de Buenos Aires, Buenos Aires, Argentina\
jigonzalez@docente.ffyb.uba.ar
