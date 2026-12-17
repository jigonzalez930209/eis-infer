# Auditoría interna — 2026-11-25

Alcance: `paper/MANUSCRIPT.md`, `paper/SUPPLEMENT.md`, `paper/results_registry.json`,
la evidencia de `paper/evidence/`, las figuras de `paper/figures/jes/`, el resumen
gráfico y `paper/submission/`. Motor del paper `be536a4`; evaluaciones
prospectivas con el build `1dda2ea`. Esta auditoría sustituye a la revisión de
números del 2026-11-24, cuyos puntos están corregidos aquí.

## 1. Números

**Verificado sin cambios.**

- Las entradas del registro coinciden con sus fuentes (`registry_build.py --check`).
- Abstract, conclusiones, highlights, carta de presentación y resumen gráfico
  coinciden con el registro: 159/200, 66/70, 7/78 (S3R: 163/200, 83/89, 9/78, Sección S10), 422/480, 77 frente a 3 de 80,
  8/15, 13/15, 0/33, 33/33, 7.2 %, 798 y 6.8 s frente a 2484 s.
- Tabla S5: 80/77/80 y 49/3/17. Tabla S8: Q1 8/15, Q2 13/15 y canónica 2/15,
  recontados fila por fila. Tabla S10: suelo de cadena entre 5.44 y 7.20 %.
  Tabla S11: coincide con `accuracy-window/summary.json`. Tabla S4: columnas
  150 / 150 / 60 / 798.
- Tabla 3: 18 espectros de cadena (3 de circuito abierto + 5 resistencias × 3).
  E3: control 750 + 80 = 830.

**Corregido.**

| lugar | antes | ahora | comprobación |
| --- | --- | --- | --- |
| manuscrito, reanálisis calibrado | 29 barridos adicionales | 28 | 11 + 17 |
| S5 | 33 espectros sin circuito de AutoEIS | 31 | 80 − 49; 31 filas con `autoeis = None` en `e1_rows.json` |
| manuscrito, partición reservada | "709 reserved spectra of measured datasets" | "…of the measured datasets that have a development control" | 718 medidos; 9 en datasets sin control |
| pie de la Tabla S6 | sin cobertura declarada | 26 datasets con control, 789 espectros; los 9 restantes nombrados | suma de la tabla: 26 filas, 789 |
| manuscrito y S7 | "1.2" escrito a mano | token `R-AW-RATIO-MIN` (1.249) | `accuracy-window/summary.json` |
| checklist | figuras 1–4, "Table 2" | figuras 1–5, Table 3 | `paper/figures/jes/` |
| `code_availability.md` | `paper/tables/final/`, `paper/figures/final/` (no existen) | `paper/EIS-INFER-complete.pdf`, `paper/figures/jes/` | — |
| Tabla S10 | `∠` fuera de modo matemático (el suplemento no compilaba) | `$g\angle{\varphi}$` | `make paper` |
| `CHECKSUMS.json` | 297 entradas de archivos ya inexistentes | regenerado | `checksums.py --check` |
| abstract (2026-12-17) | "selected the generating circuit in 80 %" (159/200 es la coincidencia de clase, `R-S3-CLASS`) | "79 %" | `R-S3-TOP1` = 157/200 = 78.5 %, Figura 2a |
| pendiente de la Sección S11 y del manuscrito (2026-12-17) | "-0.99" con guion | "−0.99" con signo menos | `registry_build.py`: los escalares negativos llevan U+2212 |

## 2. Figuras

- **Figura 1**: rehecha para que siga la metodología. Incluye el de-embedding
  (ec. 3) y la exactitud declarada (ec. 4), y el último paso es "Report". Se
  quitaron las etiquetas "training/held-out points", porque la partición solo se
  aplica si se pide. Ahora la genera `scripts/paper/jes_figures.py`, igual que las
  figuras 2–5.
- **Figura 3**: los títulos de los paneles describen la condición ("prospective
  run, default accuracy 0.3 %" y "calibrated, accuracy at the chain floor").
  El carácter exploratorio se declara en la leyenda.
- **Figura 4**: la leyenda indica que L1–L5 incluye las redes RC y las LC.
- **Figura 5**: la leyenda explica las líneas punteadas (el límite de 10 puntos
  del plan).
- **Figura 2 y resumen gráfico**: sin cambios. Coinciden con el registro.

## 3. Redacción del estado final

Criterio: el paquete describe solo el método y los resultados finales. Se
mantienen, porque son parte del diseño y no historia, la prerregistración de las
dos evaluaciones prospectivas, el resultado FAIL del test 7 frente a sus
criterios y el carácter exploratorio (post hoc) del reanálisis.

- **Dos motores**: se reducen a una frase. El motor reportado es `be536a4`; las
  evaluaciones prospectivas corrieron en `1dda2ea`, con informes idénticos en
  todo el corpus. Se quitaron "frozen engine", "after the freeze" y la mención del
  último cambio a `eis calibrate-standard`.
- Se quitaron del texto "Before the freeze it was amended…" (S7) y "earlier
  laboratory networks" (ahora "further"). S2 presenta la ventana de soporte como
  regla con su sensibilidad, sin el relato de cómo se adoptó. La Tabla S2 pasa a
  llamarse "Engine configuration".
- **Rutas renombradas** (referencias actualizadas):
  - `paper/evidence/frozen-engine/` → `paper/evidence/engine/`
  - `paper/evidence/final-engine-tests/` → `paper/evidence/equivalence/`
  - `scripts/revision/` → `scripts/benchmark/`
  - `scripts/paper/frozen_evidence.py` → `evidence_summary.py`
  - `scripts/paper/frozen_figures.py` → `jes_figures.py`
- **Encabezados**: el de `results_registry.json` y el de `FINAL_NUMBERS.md`
  nombran el motor `be536a4`.
- **`paper/protocols/test-7/DEVIATIONS.md`**: el protocolo sellado lo nombra, así
  que se conserva. Declara que no hay desviaciones, porque el test se informa
  frente a sus criterios y los reanálisis son análisis separados.
- **`paper/protocols/test-7/README.md` y `paper/protocols/reserved/README.md`**:
  describen el contenido actual, no los pasos de preparación.
- **Carta de presentación**: la fecha queda pendiente ("[date of submission]") y
  dice "run once, with a fixed engine". `data_availability.md` dice "test
  protocol and its sealed records".

## 4. Pendiente para el equipo

1. **CRediT y ORCID** de los coautores, y revisores sugeridos confirmados.
2. **Fecha** de la carta de presentación, y regenerar `cover_letter.pdf` (`make paper` necesita `xelatex` o `tectonic`, que no están instalados en esta máquina; el PDF actual corresponde a la versión anterior de la carta).
3. **Contenido del repo `eis-infer-release`.** El paquete `paper/` está limpio,
   pero el repo conserva material de proceso que cuenta el camino recorrido:
   - `docs/HANDOFF_*.md`, `docs/PENDING_TASKS.md`, `docs/REVISION_PLAN_UNSEALED.md`,
     `docs/P1_OUTLINE.md`, `docs/ACCEPTANCE_CRITERIA.md`
   - `evidence/archive/` (35 MB) y `proposals/` (34 MB)
   - `TEST_REPORT.md` y `ALL_MARKDOWN_DOCS.md`
   - `scripts/test3`–`test6` y `scripts/campaigns_v03`

   Hay que decidir qué se publica. Si el repo se crea con el historial de git,
   los mensajes de commit también cuentan ese camino.
4. **Sellado del test 7 sin historial.** El sellado cita los commits `afeb446`,
   `0905fab` y `2fdd4a0` (S7) y la partición reservada cita `3d25011`. Si se
   publica sin historial, esos hashes no se pueden verificar en el repo. Lo
   verificable son los SHA-256 de `paper/manifests/test-7-manifest.json` y de
   `source-sha256.txt`. Hay que decidir si S7 cita los commits o los hashes.
5. `paper/protocols/reserved/EVALUATION.md` es el plan previo a la corrida. Su
   único cambio es la ruta renombrada `scripts/benchmark/`.
6. El historial de `RELEASE_AUDIT.md` remite a `evidence/archive/paper-development/`.
   Hay que ajustarlo según lo que se decida en el punto 3.
