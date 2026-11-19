# Introducción: propuesta para discutir

Rama `paper-unsealed-revision`. Todavía no se aplica a `paper/MANUSCRIPT.md`.

## 1. Las preguntas a resolver

| pregunta | respuesta propuesta |
| --- | --- |
| **¿Qué es lo novedoso?** | No es un ajuste mejor sino **otra forma de respuesta**. La unidad del resultado deja de ser "un circuito" y pasa a ser un **conjunto de modelos** acompañado de tres diagnósticos: estabilidad frente a la semilla, discrepancia predictiva e identificabilidad. Si no se puede justificar un único circuito, el motor **se abstiene y dice por qué**. Además separa la inestabilidad que viene de la búsqueda de la que viene del criterio de ranking. |
| **¿Qué hace hoy la práctica (software comercial y abierto)?** | El analista elige el circuito y se ajustan sus parámetros por CNLS, después de un test de Kramers–Kronig. La incertidumbre reportada es la de los parámetros *dado* ese circuito; la elección en sí no tiene incertidumbre. Las herramientas automáticas (criterios de información, AutoEIS, clasificadores) devuelven un circuito o una lista ordenada. |
| **¿Qué mejora o en qué se diferencia?** | Hace visibles tres fuentes de variación que una sola respuesta oculta (búsqueda, selección e identificabilidad), las reporta juntas y agrega "ningún circuito único" como resultado válido. No compite en calidad de ajuste. |
| **¿Por qué no usamos ML por ahora?** | (1) Las etiquetas públicas son circuitos que eligieron otros autores, no la verdad; un clasificador aprende esas elecciones. (2) La probabilidad que da mide acuerdo con las etiquetas, no soporte en los datos. (3) Agregaría otra fuente de variación justo cuando el estudio quiere aislarlas. (4) El motor ya acepta un proponente aprendido (`--model`); queda como trabajo futuro, cuando haya datos con verdad física. |
| **¿Cuál es el marco de fundamentación?** | Cuatro cuerpos metodológicos establecidos: (a) **inferencia multimodelo** basada en teoría de la información (Akaike; Burnham y Anderson), donde la biblioteca de candidatos funciona como un prior declarado; (b) **modelos de medición y validación Kramers–Kronig** (Agarwal et al.; Boukamp; Schönleber), que deciden si el espectro es interpretable; (c) **identificabilidad práctica por verosimilitud perfil** (Raue et al.); (d) **predicción selectiva con opción de rechazo** (Chow 1970), donde abstenerse con un motivo es un resultado legítimo. |
| **¿Qué diferencias hay con otros?** | Se describen en términos conceptuales, sin ranking: los demás devuelven un circuito o una lista; este motor devuelve un conjunto con diagnósticos y una abstención explícita. La comparación numérica con AutoEIS y pyimpspec va en Resultados (el benchmark E1 del plan), no en la Introducción. |

## 2. Tiempos verbales (los mismos del texto actual)

- **Presente simple** para el conocimiento establecido: "The circuit is not unique", "A better fit is not a better mechanism".
- **Pasado simple** para un trabajo previo concreto: "Fletcher tabulated…", "Zhang et al. generated… and evaluated…".
- **Presente perfecto** para el estado del campo: "Several approaches have automated…".
- **Presente** para lo que hace este trabajo y su objetivo: "We present…", "The objective of this work is…", "we separate…".
- **Sin futuro** ("we will show"). Los resultados, en la sección Resultados, van en pasado; en la Introducción solo se anticipan en presente.

## 3. Borrador (inglés, sin números: los resultados pueden cambiar con el motor revisado)

> Most analyses of electrochemical impedance spectra fit an equivalent circuit, a network of resistors, capacitors and related elements [@barsoukov2005; @wang2021eis; @orazem2008]. The circuit is not unique. Fletcher tabulated networks that have the same impedance at every frequency [@fletcher1994], and Berthier et al. showed that circuits containing constant-phase elements cannot be told apart when their exponents are equal [@berthier2001]. A circuit that fits better is therefore not, by itself, a better description of the mechanism.
>
> In the established workflow, implemented both in instrument software and in open-source packages [@murbach2020; @yrjana2022pyimpspec], the analyst chooses the circuit, the measurement is checked for Kramers–Kronig consistency [@boukamp1995; @schonleber2014; @agarwal1992], and the parameters are fitted by complex non-linear least squares [@boukamp1986]. The reported uncertainty is that of the parameters given the chosen circuit; the choice itself carries none. Several approaches have automated the choice. Information criteria rank competing circuits [@ingdal2019], AutoEIS generated candidates by evolutionary search and evaluated them by Bayesian inference [@zhang2023autoeis; @sadeghi2025autoeis], and classifiers trained on labelled spectra propose a circuit class [@schaeffer2023; @eisgpt2026]. In each case the answer is one circuit or a ranked list.
>
> Automation adds sources of variation that a single answer does not show. The search is non-convex and stochastic, so the selected circuit can depend on the random starting points of the optimiser. Several circuits can lie within a few units of the information criterion. And a circuit that is selected consistently can still have parameters that the data do not determine, a question of practical identifiability [@raue2009]. These three questions are rarely reported together, and an analysis always ends with a circuit, even when the data do not single one out.
>
> We address them within four established frameworks. Information-theoretic multimodel inference [@akaike1974; @hurvich1989; @burnham2002] treats model selection as an inference whose result is the set of models the data support, conditional on the candidate set; here the candidate library acts as a declared prior. Measurement models and Kramers–Kronig tests [@agarwal1992; @boukamp1995] decide whether a spectrum can be interpreted at all, before any circuit is compared. The profile likelihood [@raue2009] separates the parameters the data determine from those they do not. Selective prediction with a reject option [@chow1970] treats declining to answer, with a stated reason, as a legitimate outcome whose rate is part of the method's performance.
>
> Learned proposers are deliberately left out of this study, although the engine accepts one. Public labels are circuits that other authors chose and fitted, not ground truth: a classifier trained on them learns those choices, and its probability measures agreement with the labels rather than support from the data. A learned proposer would also add a source of variation that this study sets out to isolate. Every candidate therefore comes from declared, deterministic rules: a library of published circuits, the distribution of relaxation times and a structural enumeration.
>
> **The objective of this work is to develop and evaluate an automated equivalent-circuit analysis that reports, for each spectrum, the circuits the data support, together with their stability across optimiser seeds, their disagreement at frequencies not used in the fit and the identifiability of their parameters, and that states the reason whenever a single circuit cannot be justified.** To this end we present EIS-Infer, an open-source engine, and we (i) separate the instability caused by the search from that caused by the ranking rule, (ii) test whether a stable selection is also identifiable, (iii) measure whether the disagreement between circuits predicts the error at held-out frequencies, and (iv) assess the single-circuit verdict on synthetic spectra of known origin, on measured spectra and on dummy cells of known construction, using spectra that no engine had seen during development.
>
> What is new is the form of the answer rather than the quality of the fit: the result is a model set with its stability, disagreement and identifiability, or an explicit abstention with its reason. We do not claim a ranking of software, the identification of a mechanism or structural identifiability: the library is a declared prior, dataset labels are labels, and the only physical checks are the dummy cells.

## 4. Referencias nuevas (verificadas)

- `berthier2001`: F. Berthier, J.-P. Diard, R. Michel, "Distinguishability of equivalent circuits containing CPEs: Part I. Theoretical part", *J. Electroanal. Chem.* **510** (2001) 1–11, doi:10.1016/S0022-0728(01)00554-X.
- `chow1970`: C. K. Chow, "On optimum recognition error and reject tradeoff", *IEEE Trans. Inf. Theory* **16** (1970) 41–46, doi:10.1109/TIT.1970.1054406.
- Opcional: Poihipi, Scott y Dunn (2022, *J. Electroanal. Chem.*) actualizan el trabajo de Berthier para modelos de baterías. Falta verificar volumen y páginas antes de citarlo.

## 5. Para decidir

1. ¿Se mantiene la lista (i)–(iv) dentro del párrafo del objetivo o pasa a prosa?
2. ¿El párrafo sobre ML va en la Introducción o en Methodology (por ejemplo en *Candidate generation*)?
3. ¿Se nombra el software comercial (ZView, EC-Lab, Echem Analyst, NOVA) o se deja como "instrument software"?
