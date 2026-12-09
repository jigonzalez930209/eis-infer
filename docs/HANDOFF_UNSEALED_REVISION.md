# Handover: revisión sin sellado (motor, evaluación y paper)

Fecha: 2026-11-19, actualizado 2026-11-20. Rama de trabajo actual:
`engine-improvements` (pusheada a `origin` el 2026-11-20 para seguir en
otra PC). Commits sin `Co-Authored-By` de Claude.

**Para retomar: empezar por §8 (estado al 2026-11-20 y próximos pasos).**

Leer primero, en este orden:
1. este archivo;
2. `docs/REVISION_PLAN_UNSEALED.md`: plan (§0–§4) y **registro de
   resultados** (§5, con los números de cada experimento, incluidos los
   negativos);
3. `docs/INTRO_PROPOSAL.md`: las decisiones de la Introducción nueva;
4. `paper/protocols/reserved/README.md`: reglas de la partición reservada.

## 1. Ramas

```
main ── paper-autoeis-structure ── paper-unsealed-revision ── engine-improvements
         (estructura JES)          (plan, reserva, motor M3–M5,  (mejoras del motor
                                    intro nueva, PDFs)            con medición)
```

| rama | último commit | qué tiene |
| --- | --- | --- |
| `paper-autoeis-structure` | `a7af33b` | Manuscrito reestructurado como paper de método JES (Introduction, Methodology con encabezados inline, Results and Discussion, Conclusions) y auditoría de escritura. |
| `paper-unsealed-revision` | `6eb025e` | Plan de revisión, partición reservada (798 espectros), motor: redes con bobina, variantes con C ideal, piso de exactitud declarado; Introducción nueva; PDFs regenerados. |
| `engine-improvements` | ver `git log` | Candidatos nuevos, corrección de la deriva, harness de estabilidad, registro de experimentos y este handover. |

`jes-submission` y `main` quedan como estaban (versión sellada enviable).

## 2. Regla de integridad (no romper)

- Los tests 3–6 están abiertos: todo lo que se mida sobre ellos, sobre
  `frozen500` o sobre las campañas es **desarrollo**, no prospectivo.
- **Test 7** (dummy cells de laboratorio) no se toca hasta congelar el motor.
- **Partición reservada** (`paper/protocols/reserved/RESERVED.csv`, 798
  espectros del corpus nunca vistos): ningún motor corre sobre ella hasta el
  congelamiento. Antes de cualquier corrida de desarrollo sobre una carpeta
  nueva: `python3 scripts/revision/reserved.py check <carpeta>`.
- La evaluación final (E3) es una sola corrida: motor congelado (commit
  anterior a la primera corrida) sobre test 7 + reservada.

## 3. Qué está hecho

### Paper (`paper-unsealed-revision`)
- Introducción nueva: contexto (Fletcher, Berthier), práctica establecida
  ("instrument software"), hueco (tres fuentes de variación, siempre se
  termina en un circuito), cuatro marcos (inferencia multimodelo, modelos de
  medición/KK, verosimilitud perfil, opción de rechazo de Chow), objetivo en
  prosa y "qué es nuevo". Tiempos verbales según `INTRO_PROPOSAL.md` §2.
- El párrafo de por qué no hay ML está en Methodology (*Candidate generation*).
- Referencias nuevas `berthier2001` y `chow1970`; `references.json` reordenado.
- PDFs: `paper/MANUSCRIPT.pdf` (10 p.), `paper/SUPPLEMENT.pdf` (16 p.),
  `paper/EIS-INFER-complete.pdf` (28 p.). La carta de presentación no se
  regeneró (falta `xelatex`; el texto no cambió).
- **Los números del paper siguen siendo los del motor publicado.**

### Motor
| ítem | dónde | resultado (detalle en el plan §5) |
| --- | --- | --- |
| M4 redes con bobina (`R0-p(C1,R1-L1)` y familia), gate `resonance_suspected` | `7cb9d56` | tests unitarios nuevos |
| M5 variantes con C ideal (`ideal_variants`, por defecto sí; `--no-ideal-variants`) | `7cb9d56`, `6b64b01` | frozen500: verdad en el pool 505 → 512, top-1 451 → 457 |
| M3 piso de exactitud (`--accuracy-floor`, por defecto 0) | `7cb9d56` | 0.003: top-1 444 → 451, arregla las 8 celdas D1; **no es default todavía** |
| Deriva: heurística de pendiente solo con 8–19 puntos | `7535022` | falsos positivos 122/512 → 0/512 |

### Experimentos negativos (no repetir sin una idea nueva)
- Ventana de parsimonia y variantes por parámetro: meseta en ~451/512.
- Arranques Sobol o semillas derivadas: no mejoran la estabilidad.
- Presupuesto de evaluaciones 200 000 (vs 50 000): no cambia la estabilidad
  en los espectros inestables.
- Consenso de 3 pasadas: no cambia la estabilidad y cuesta 3.4×.

## 4. Herramientas

| script | uso |
| --- | --- |
| `eis bench --bank datasets/banks/frozen500 --runs <dir> --out <json> [flags]` | banco sintético con verdad; ~45 min; `--compare <json>` contra otro. |
| `scripts/revision/stability_eval.py --binary target/release/eis --out <dir> --spectra 30 --seeds 1,2,3,4,5 [--only a,b] -- <flags eis>` | estabilidad entre semillas sobre `stability_100x20`; ~18 min por configuración con 2 jobs. Reusa corridas existentes. |
| `scripts/revision/dummy_eval.py --binary target/release/eis --out <dir> [-- flags]` | dummy cells públicas (D1, D2, lab 2026-05-05) con la red construida como referencia. |
| `scripts/revision/reserved.py build/check` | partición reservada. |
| `python3 scripts/paper/verify.py` | chequeos del paper; hoy falla **solo** en checksums (esperado hasta regenerar). |
| `scripts/revision/mode_compare.py --binary B --out <dir> --banks a,b --n 30 --jobs 4` | modo normal vs `--instrument-accuracy`, pareado por espectro; muestra determinista (equiespaciada en orden alfabético); con `truth.csv` mide aciertos. ~11 corridas/min con 4 jobs. |
| `scripts/revision/ab_compare.py --binary B --base <runs A> --out <runs B> --banks a,b [--extra "<flags>"]` | A/B de dos binarios sobre la misma muestra (reusa A). |
| `scripts/revision/blockers.py <runs>/<modo> bancos` | anatomía de los bloqueos: estados, parámetros no determinados del primario, modelo identificable más cercano. |
| `scripts/revision/kk_gap.py <runs>/<modo> bancos` | residuo Lin-KK vs mejor circuito por banco (sonda de física faltante). |
| `scripts/revision/resolved_eval.py --binary B --out <dir> --banks a,b --n 100 [-- flags]` | tasa de Resolved por banco (sesión M7). |
| `scripts/revision/replay_test4_s.py <binary> <out> [S,U]` (+ `REPLAY_EXTRA="--instrument-accuracy"`) | replay del test 4: E3 (precisión de Resolved en biblioteca), E4 (Resolved fuera de biblioteca), U. Necesita `~/github/eis-infer-final-eval/paper-evaluation/test-4/inputs`. `reclass_stored.py`/`rescore_replay.py`: recomputar la decisión sin reajustar. |

Notas:
- Los reportes crudos viven en directorios temporales; los resultados por
  espectro de las sesiones del 2026-11-20 están en `docs/run-results/2026-11-20/`
  (ver §8.5). Para regenerar reportes completos, repetir los comandos con las
  mismas flags (las muestras son deterministas).
- No recompilar `target/release/eis` mientras corre un experimento largo:
  el binario se reemplaza a mitad de corrida.
- `make paper` falla en la carta (sin `xelatex`); construir manuscrito y
  suplemento directamente.
- `proposals.py check` falla porque `proposals/` quedó desincronizado con
  los encabezados nuevos (pendiente P4; resuelto 2026-12-09: `proposals/`
  eliminado).

## 5. Diagnóstico abierto: estabilidad entre semillas (M1)

Con la configuración actual, 30 espectros × 5 semillas: elegido igual 27/30,
soporte 24/30, top-5 23/30. La inestabilidad está en pocos espectros
(`08i_nmc_charge …0004`, `…0007`, `…0009`) y en modelos de 10–13
parámetros. Entre semillas cambia:
- qué variante del vecindario entra al pool (la cola `-G1`/`-Ws1`/`-Wo1`,
  o un CPE → C), porque un vecino solo queda si supera a la mejor entrada de
  la biblioteca por ΔAICc ≥ 2 y eso depende del ajuste del líder;
- el óptimo alcanzado por el mismo modelo de 13 parámetros (por ejemplo
  `-Wo1` varía 6 unidades de AICc entre semillas incluso con 1024 arranques).

El consenso de 3 pasadas tampoco estabiliza (2/5 igual que la configuración
actual, 3.4× más lento; plan §5).

## 6. Qué sigue (en orden)

1. **M1 hecho (2026-11-20)**: unión de pools (`--search-passes N`,
   `pipeline/pool_union.rs`) estabiliza algo (+1/+2/+2 de 30) a 1.7–2.4× y
   baja top-5 en frozen500 (471 → 467): queda opcional, default 1. **M7
   hecho (2026-11-20)**: exponentes CPE en el perfil, soluciones de borde
   fuera del soporte y `noise_free` por decaimiento tratado como medido con
   `--instrument-accuracy`. Resolved: mustafa 25 → 37/100 (default), 54/100
   y galeotti 53/100 en modo instrumento; E4 3/78. El modo sigue opcional
   (falso `p_r1_c1 → R0-L0` del test 6 sin resolver). Detalle en el plan §5.
   **Pendiente**: corrida del corpus completo con el motor actual (no hecha).
2. **M3, decidir el piso por defecto**: correr baterías medidas con
   frecuencias retenidas (`--split-scheme`) con piso 0 y 0.003 y ver si el
   piso borra arcos reales chicos; si no, 0.003 por defecto (configurable por
   instrumento).
3. **M6 cobertura de U** (76 %, objetivo 90 %): 23 de 36 sin reporte son
   `DataInvalid`, 14 de ellos NASA con residuo Lin-KK ≥ 2 %. Revisar umbral y
   emitir `Qualified` cuando el modelo igual se puede ajustar.
4. **Dummy cells pendientes**: redes L5, `r1-c2`, `r1-c3`
   (`dummy_eval.py`).
5. **M7–M9**: calibrar la ventana `Resolved`, intervalos de verosimilitud
   perfil, sintéticos de un simulador independiente (impedance.py).
6. **E1**: benchmark contra AutoEIS y pyimpspec (mismo corpus y sintéticos:
   circuito correcto, estabilidad, tiempo).
7. **Congelar el motor** → E3 (test 7 + reservada) en una sola corrida.
8. **Paper P1–P3**: rehacer los números del registry con el motor nuevo,
   pasar la historia de sellado al suplemento, reemplazar la Tabla 2 por E1,
   bajar a 6 000–7 000 palabras; actualizar la frase del objetivo ("sealed
   tests" → reservada + test 7). P4 `proposals/`; P5 CRediT, DOI de Zenodo,
   consulta D1.

## 7. Decisiones ya tomadas por el autor

- Test 7 reservado; hacer todos los ítems de motor M1–M6; sí al benchmark E1.
- Introducción: (i)–(iv) en prosa; ML en Methodology; software comercial como
  "instrument software"; novedad sin comparar con otros.
- **Los valores de consenso se toman con pinzas** (2026-11-19). Cada
  investigador ajusta el circuito que más le conviene, así que el acuerdo con
  el circuito publicado, las etiquetas de los datasets o el consenso entre
  autores no es verdad física. No se usa para calibrar ni para elegir
  cambios del motor, y en el paper se reporta como acuerdo con una elección,
  no como acierto. Las referencias con verdad conocida son los sintéticos
  (idealmente de un simulador independiente, M9) y las dummy cells de
  construcción conocida; para datos medidos, la discrepancia en frecuencias
  retenidas. Esto vale también para E1: comparar contra AutoEIS y pyimpspec
  en sintéticos y dummy cells, no contra etiquetas.

## 8. Estado al 2026-11-20 y cómo seguir

### 8.1 Commits de la sesión

- `94f4b5f` motor: `--search-passes` (unión de pools, opcional, default 1);
  exponentes CPE en el perfil; soluciones de borde fuera del soporte;
  `noise_free` por decaimiento tratado como medido con
  `--instrument-accuracy` (M1 + M7, plan §5).
- `2d7efa9` docs del plan y handover.
- `57296f8` `La` (inductor de fase constante, §8.4): **experimental**, en
  validación; nivel 1 y parte del 2 hechos, faltan los controles (§8.6).
- Commit "docs: handover section 8…": `docs/run-results/2026-11-20/`, `scripts/revision/`.
- Fuera de los commits: `candidates/shape.rs` y `tests/candidates.rs`
  tienen solo cambios de formato ajenos (rustfmt); no son de estas sesiones.

### 8.2 Decisión del autor: el modo instrumento pasa a ser el default

Decidido el 2026-11-20; **aplicado el 2026-11-21** (ver §8.6b). Antes de cambiarlo:
- el falso Resolved conocido del test 6 (`p_r1_c1 → R0-L0`) sigue presente;
- al cambiar el default cambian los números del paper (tests 3/4, M3, U3):
  hay que repetir las campañas (P1).

Comparación pareada normal vs modo, motor `94f4b5f`, 30 espectros por banco
(todos si hay menos), una semilla (`docs/run-results/2026-11-20/runs.csv`,
`run_set` = `A-base` / `A-inst`):

| banco | Resolved normal → modo | ganados / perdidos | primarios que cambian |
| --- | --- | --- | --- |
| buchicchio | 0 → **15** | +15 / −0 | 15, todos más simples (saca colas `-Wo1/-W1/-G1` y arcos no fijados) |
| galeotti-lipo | 5 → **13** | +9 / −1 | 22, todos más simples |
| single-dispersion | 2 → **8** | +6 / −0 | 15, todos más simples |
| mustafa-lfp | 17 → 19 | +4 / −2 | 10 (8 más simples) |
| batterydev-all | 7 → 9 | +7 / −5 | 20 (10 más simples, 10 más complejos); coincidencia con la etiqueta 5 → 2 (Resolved y correcto 3 → 1) ⚠ |
| nrel, bronze, leonardi, wisconsin, realhyfc, cobalt, siox | sin cambio | 0 / 0 | 0 |
| eisbench-d (sintético, ruido 1 %) | 5 → 5 (5 correctos) | 0 | 0 |
| corrosion-bayesian (sintético, ruido 2 %) | 3 → 3 (3 correctos) | 0 | 0 |

Lectura:
- Mejor: buchicchio pasa a 50 % (antes nunca se había corrido en modo);
  con mustafa (54/100) y galeotti (53/100) serían tres bancos ≥ 50 %
  (confirmar buchicchio con 100 espectros).
- Dudoso: batterydev-all es el único banco con pérdidas reales y peor
  coincidencia con las etiquetas (las etiquetas son de consenso: con
  pinzas). La regla 3 (`noise_free` → medido) no actuó ahí; el cambio viene
  de la reducción por exactitud (CPE → C, `C0` en serie).
- Los sintéticos no prueban el riesgo: con 1–2 % de ruido el modo no se
  activa. El control de falsa certeza sigue siendo el replay del test 4
  (E3 50/52, E4 3/78, U 13) y las dummy cells (único falso: `p_r1_c1`).
- Aparte: en esos sintéticos el elegido es el verdadero solo 10/30
  (eisbench-d) y 6/30 (corrosion-bayesian); todos sus Resolved son correctos.

### 8.3 Por qué no resuelven los demás bancos (diagnóstico)

`kk_gap.py` sobre las corridas en modo (medianas por banco):

| banco | Lin-KK rms (HF / mid / LF) | mejor circuito | brecha | puntos inductivos |
| --- | --- | --- | --- | --- |
| nrel-capacity-eis | 0.54 % (0.85 / 0.07 / 0.38) | 3.85 % | 7.0× | 33 % |
| leonardi-18650q | 0.10 % (0.15 / 0.06 / 0.07) | 0.63 % | 6.0× | 18 % |
| wisconsin-panasonic | 0.14 % (0.03 / 0.14 / 0.15) | 0.74 % | 4.7× | 13 % |
| realhyfc-pem | 0.52 % (0.75 / 0.15 / 0.27) | 1.11 % | 3.0× | 6 % |
| bronze-conservation | 1.04 % (0.17 / 0.92 / 1.50) | 1.62 % | 1.5× | 0 % |
| buchicchio / galeotti / mustafa (referencia) | 0.05–0.07 % | 0.07–0.15 % | 1.4–3.2× | 0–7 % |

- En nrel, leonardi y wisconsin falta física en alta frecuencia: la parte
  real **sube** con la frecuencia en la zona inductiva (nrel `denso-0026`:
  Re 0.68 → 1.66 mΩ de 1 a 32 kHz) y ΔRe/Im ≈ 0.12–0.15, que es
  `cot(nπ/2)` con n ≈ 0.9. Un L ideal no puede hacer eso → elemento `La`.
- En la mediana del bloqueo con el motor actual, el primario de nrel ajusta
  al 4 %; los parámetros no determinados son R de arco (13), C (7), CPE.Q (3);
  en 6/6 `topology_dependent` el primario tiene error relativo > 0.10, así
  que la regla de extensión no soportada no actúa.
- bronze: el propio Lin-KK da 1 % (datos con poca información); realhyfc:
  residuo HF no inductivo. Ninguna palanca honesta a la vista.

### 8.4 Elemento `La` (inductor de fase constante) — experimental

`Z = L (jω)^n`, `n ∈ [0.5, 1]`, token `La`, parámetros `L`, `n`
(`ElementKind::InductorAnomalous`). Clase canónica "L" (como CPE → "C").
Caja de `L`: `[L_ideal/1e4, L_ideal·1e4·√ω_max]`. Entra solo por el
vecindario: reemplazo `L ↔ La` (arranque `n = 0.98`), extracción y "+L"
lo reconocen como inductancia. Tests: impedancia, gradiente vs diferencia
central, `n = 1` es `L`. `cargo test -p eis-core` verde; **la suite del
workspace no se corrió con `La`**.

Nivel 1 (bancos estancados, modo instrumento, A = `94f4b5f`, B = con `La`;
`run_set` = `B-La-inst`):

| banco | rmse mejor ajuste | primario con `La` | Resolved |
| --- | --- | --- | --- |
| nrel | 3.85 % → **1.36 %** | 30/30 | 4 → 5 (+5 / −4) |
| leonardi | 0.63 % → **0.22 %** | 30/30 | 0 → 0 |
| wisconsin | 0.74 % → 0.63 % | 14/20 | 0 → 0 |
| realhyfc | 1.11 % → 1.11 % | 0/30 | 3 → 3 |

Nivel 2 (parcial, cortado a pedido): mustafa 30/30 idéntico (19 → 19, `La`
0/30), galeotti 13/30 idéntico (8 → 8). Faltan buchicchio,
single-dispersion, batterydev-all, bronze y el resto de galeotti.

`La` es la física que faltaba (el ajuste cae a un tercio), pero los Resolved
casi no se mueven: el bloqueo pasa a ser otro (§8.5).

### 8.5 Lo que queda bloqueando después de `La`

Con `La` en modo: leonardi `noise_correlated` 13, `not_identifiable` 11;
nrel `not_identifiable` 13, `noise_correlated` 6; wisconsin 6 y 6.

- `noise_correlated` sale del runs test sobre los residuos de **Lin-KK**
  (`report/model/mod.rs`: `residual_runs_z < STRUCTURED_RUNS_Z = −1.96`), es
  decir de los datos, no del circuito. En leonardi da "correlacionado" en
  30/30. Ningún circuito lo destraba. Opciones de política (no probadas):
  - **(a) conservadora, recomendada**: no bloquear cuando la elección la hizo
    la regla de exactitud del instrumento (`decision.accuracy_primary`
    presente), que elige el más simple dentro del 0.3 % y no usa el AICc.
    Hoy afecta sobre todo a galeotti (7) y batterydev (13); casi nada a
    leonardi, cuyo Lin-KK (0.10 %) está sobre el umbral de la regla
    (`RESOLUTION_FRACTION 0.25 × 0.003 = 0.075 %`).
  - **(b) amplia**: lo mismo para todo espectro con Lin-KK por debajo de la
    exactitud declarada (correlación = error sistemático del instrumento).
    Destraba leonardi pero afloja la garantía donde la decisión sigue
    siendo por AICc. Medir E4 y dummy cells antes.
- `parameters_not_identifiable`: casi siempre una R de arco sin determinar
  o en el borde de la caja (leonardi `R@bound` 7, `R` 5; nrel `R` 11). En
  nrel el circuito sigue 2.5× peor que Lin-KK (1.36 % vs 0.54 %): falta más
  física; en leonardi los datos no fijan un arco.

### 8.6 Próximos pasos (en orden)

1. Terminar el nivel 2 de `La` (buchicchio, single-dispersion,
   batterydev-all, bronze, galeotti completo):
   `ab_compare.py --binary target/release/eis --base <runs A-inst> ...`.
   Ojo: los reportes de A no están en el repo; regenerar A con
   `mode_compare.py` sobre `94f4b5f` (o comparar contra `runs.csv`).
2. Controles de `La`: replay del test 4 con `REPLAY_EXTRA=--instrument-accuracy`
   (gates E3 ≥ precisión del paper, E4 ≤ gate) y `dummy_eval.py`. **El
   inductor modificado (`La`) era una familia fuera de biblioteca del test 4**
   (`scripts/test3/synthetic.py::fam_modified_inductor`): con `La` en la
   biblioteca sale de E4 y pasa a E3; re-separar la población antes de leer
   los gates. Suite completa del workspace (`scripts/mem-guard.sh cargo
   test --release --workspace`). Si pasa: adoptar; si no, revertir el commit
   de `La`.
3. Probar la opción (a) de `noise_correlated` (§8.5) con el mismo flujo por
   niveles; (b) solo si (a) no alcanza y con E4/dummy cells.
4. Hacer el modo instrumento default (§8.2): resolver antes `p_r1_c1`;
   confirmar buchicchio con 100 espectros; luego repetir las campañas del
   paper.
5. Corrida del corpus completo: diferida por decisión del autor.

### 8.6b Estado al 2026-11-21 (madrugada)

Hecho y validado (detalle en el plan §5, "Criba única" y "Validez
graduada"):
- **Modo instrumento por defecto (0.003)**, declarado para datos medidos:
  `--instrument-accuracy=0` para datos generados por modelo (el runner del
  corpus lo pasa al sector `synthetic` y a los bancos BatteryDEV).
- **`La` adoptado**, con `--no-anomalous-inductor` para apagarlo.
- **Validez graduada** desde el perfil de Lin-KK (`lin_kk.validity`,
  `lin_kk.error_profile`): residuos correlacionados con parte estructurada
  bajo la exactitud declarada ya no bloquean (`sub_instrument_bias`).
- **Regla 3 con piso estocástico** (σ ≥ 7e-5): E8 vuelve a 51/52.
- Opción (a) de §8.5 revertida (falsa certeza en batterydev).
- `p_r1_c1 → R0-L0`: equivalente en respuesta (capacitor fuera de banda).
- Fast suite (cand4 vs `final1`): S3 E1 167 vs 162 (p = 0.031), E3 58/62,
  E4 4/78, E8 51/52; M3 Resolved 21 vs 1; U3 22 vs 13; PH un falso de
  clase más (`ps-037`, caso límite 0.309 % vs 0.3 %). Replay test 4: E3
  56/58, E4 5/78 (4 inductor modificado, ahora en biblioteca; 1 de-levie),
  U 24.
- Runner del corpus: `scripts/revision/corpus_run.py` (excluye
  `RESERVED.csv`; el del mirror no lo hacía).

Corpus completo con `e5f4965` (modo `quick`, 2026-11-21, ~2.6 h a 12×2
hilos; salida en `~/eis-dev-work/corpus/e5f4965/`): 141 893 espectros, 798
reservados excluidos, 0 errores, Lin-KK fail 2 662 (antes 2 702).
- Medidos (sin BatteryDEV ni `corrosion-bayesian-sets`): 29 102; resueltos
  9 263 (31.8 %); `data_invalid` 5 612; `library_insufficient` 499.
  Por banco: galeotti 73.0 %, mustafa 66.1 %, leonardi 56.6 % (desbloqueado
  por `sub_instrument_bias`), single-dispersion 48.8 %, buchicchio 42.5 %,
  zhu 36.3 %; nasa-pcoe y liion-100kcycles casi todo `data_invalid`.
- Generados por modelo (eis-gpt, frozen500, BatteryDEV): casi todo
  `library_insufficient / best_fit_above_absolute_limit`. No es regresión
  (igual con `f9f6eef`): sin ruido, el estado exige ajuste exacto (1e-8) y
  sus elementos no están exactamente en la biblioteca (p. ej. `Rs_Ws`:
  `R0-Ws1` propio ajusta a 3e-4, otra parametrización de Ws; eis-gpt viene
  en float32, piso de redondeo ~6e-8 > 1e-8).

Sonda del umbral exacto (`0b8483e`, quick, muestra aleatoria no reservada;
mejor `relative_rmse` del top-5 en espectros `noise_free`):

| banco | n | ≤1e-8 | ≤1e-7 | ≤1e-6 | ≤1e-5 | ≤1e-4 |
| --- | --- | --- | --- | --- | --- | --- |
| batterydev-all | 232 | 74 | 97 | 124 | 144 | 181 |
| eis-gpt (float32) | 158 | 0 | 6 | 32 | 48 | 90 |

La distribución es continua, sin un salto en el piso de redondeo: subir el
umbral a ~1e-7 (piso float32) movería ~10 % de BatteryDEV y casi nada de
eis-gpt. Decisión pendiente del autor.

Velocidad: `91d31ee` + `0b8483e`, −22 % CPU con reportes idénticos bit a
bit (`scripts/revision/ident_check.py`).

Siguiente: P1 (rehacer las campañas del paper con el default nuevo), tras
congelar el motor y E3.

### 8.7 Datos de las corridas (`docs/run-results/2026-11-20/`)

- `runs.csv`: una fila por espectro y corrida (905 filas). Columnas:
  `run_set` (`A-base` motor `94f4b5f` default, `A-inst` mismo con
  `--instrument-accuracy`, `B-La-inst` con `La`), banco, espectro, estado,
  códigos, primario, alternativas, rmse del mejor y del primario, error
  relativo peor del primario, parámetros no determinados del primario,
  Lin-KK (total/HF/mid/LF), independencia de residuos, fracción inductiva,
  ruido estimado, primario por exactitud.
- `A-base-vs-inst.log`, `B-La-tier1.log`: salidas de los harness.
- `previous-session/`: sesión M7 (mañana del 2026-11-20). `runs.csv` (1 498
  filas: `run_dir`, flags, banco, espectro, estado, códigos, primario) de
  las corridas `res-*` (incluye `res-inst-nf` = 54/100 mustafa, 53/100
  galeotti); `*.summary.json` de cada corrida, del replay del test 4
  (`rep-inst` = modo, `rep-full-0.10` = normal) y de las dummy cells;
  `f500-*.json` frozen500 (base vs unión ×3); logs.
