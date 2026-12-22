# Cover letter

José Iván González Jorge\
Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires\
IQUIFIB, CONICET–Universidad de Buenos Aires\
Junín 956, Buenos Aires, Argentina\
jigonzalez@docente.ffyb.uba.ar

Buenos Aires, 22 December 2026

Dear Editor,

I am sending the manuscript entitled **“EIS-Infer: Automated Equivalent-Circuit
Selection That Abstains, Tested on Simulated Spectra and Dummy Cells”** for your
consideration in the *Journal of The Electrochemical Society* (Physical and
Analytical Electrochemistry, Electrocatalysis, and Photoelectrochemistry). We
consider that this work is a contribution to the analysis of electrochemical
impedance spectra, where every reported equivalent circuit is a claim about
mechanism.

This work proposes EIS-Infer, an open-source method that checks the
measurement, selects a circuit, lists its competitors and, when the data do not
justify one circuit, abstains with a stated reason. Automated selection tools
have been validated against labels that are themselves fitted circuits; we asked
instead whether selection recovers a circuit that is known because it was built.

The originality of this work lies in that test on physical ground truth:
laboratory dummy cells and ferricyanide spectra, under criteria fixed in advance
and reported in full, including the tests that failed. On the laboratory dummy cells the method
never committed to a wrong class, and declaring the impedance accuracy of the
measurement chain recovered the built class in a blind test. The accuracy of
the measurement chain is therefore part of the choice of a circuit. Code,
spectra and protocols are public on Zenodo: the software at
doi:10.5281/zenodo.25250501 and the corpus at doi:10.5281/zenodo.25241406.

**Highlights**

- The method picks an equivalent circuit, lists rivals and says why it abstains
- Exact circuit in 77 of 80 simulated spectra; a plain ranking found 60, AutoEIS 3
- A test fixed in advance on built cells failed: the leads looked like extra arcs
- Declaring the measurement's accuracy recovered the built circuit class in 27–33 of 33
- Blind test: all 390 resistor–capacitor sweeps matched; noisy diffusion unresolved

The manuscript is original, is not under consideration elsewhere, and has been
approved by all authors, who declare no competing interests.

Thanks in advance for considering this manuscript.

Best regards,

José Iván González Jorge\
on behalf of all authors
