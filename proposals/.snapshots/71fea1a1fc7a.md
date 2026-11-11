### Terms used throughout

A **seed** is one run of the optimiser from a different random set of starting points. The **Top-1** and **Top-5** are the best-ranked circuit and the five best-ranked circuits after duplicates are removed. A **certified** fit passes explicit numerical acceptance conditions; it is an internal check, not a physical validation. On synthetic spectra, **generating-topology recovery** (Top-1 or Top-5 recovery) means that the selected circuit, or one of the Top-5, has the canonical topology of the generating circuit, that is, the syntax that produced the data; it is not the identification of a mechanism, and a circuit with the same response but another topology counts as a miss. On measured spectra with a published circuit, the same comparison is called **label agreement**.

A report carries three separate objects, never mixed here (Table 3, Figure 1B): the **operational status** (`Valid`, `Qualified` or `Rejected`), which decides whether a report is issued; the **validity state**, the first of nine checks that gives a reason not to trust a single circuit, where a run that passes all nine is **`Resolved`**: one topology survives the computational cascade under the declared library and error model, which does not mean that a mechanism has been identified; and the **consensus state** across seeds (`StableSelection`, `AmbiguousSelection` or `NoConsensus`), which describes agreement between seeds, not validity.

[[FIG01]]

---
