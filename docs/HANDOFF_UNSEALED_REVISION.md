# Handover: revisión sin sellado (motor, evaluación y paper)

Fecha: 2026-11-19. Rama de trabajo actual: `engine-improvements`.
Nada de esto está pusheado. Commits sin `Co-Authored-By` de Claude.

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

Notas:
- Los resultados crudos de esta sesión estaban en el scratchpad temporal y
  **no son durables**; los números quedaron en el plan §5. Para regenerarlos,
  repetir los comandos de arriba con las mismas flags.
- No recompilar `target/release/eis` mientras corre un experimento largo:
  el binario se reemplaza a mitad de corrida.
- `make paper` falla en la carta (sin `xelatex`); construir manuscrito y
  suplemento directamente.
- `proposals.py check` falla porque `proposals/` quedó desincronizado con
  los encabezados nuevos (pendiente P4).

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
