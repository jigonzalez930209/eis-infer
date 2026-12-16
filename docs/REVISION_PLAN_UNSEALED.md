# Revisión sin sellado: qué mejorar del motor, la evaluación y el paper

Rama: `paper-unsealed-revision` (desde `paper-autoeis-structure`).
Fecha: 2026-11-19.

## 0. Regla de integridad que cambia al reabrir

Los tests 3–6 ya se abrieron. En cuanto el motor se modifique mirando esos
espectros, sus resultados pasan a ser **desarrollo**, no prospectivos. Entonces:

- el paper deja de decir "sealed test passed" para el motor nuevo; la historia
  de los tests sellados (incluidos los tres fallidos y el test 6) pasa al
  suplemento como historia de validación del motor anterior;
- hace falta **un conjunto que nadie haya visto** para la versión final. El único
  que existe es el **test 7** (dummy cells de laboratorio): no está congelado y
  ningún motor corrió sobre él, salvo el piloto ya excluido. Recomendación:
  **no tocarlo** hasta que el motor esté final y usarlo como la única evaluación
  prospectiva del paper. Esto no obliga a sostener toda la maquinaria de
  auditoría: basta con que el commit del motor sea anterior a la primera corrida.
- se puede reservar además una partición nueva del corpus (espectros de datasets
  públicos que no se usaron), elegida por hash antes de tocar el motor.

## 1. Motor: lo que el propio paper muestra que falla

Ordenado por impacto esperado sobre los resultados principales.

| # | problema (evidencia en el paper) | qué probar |
| --- | --- | --- |
| M1 | La inestabilidad viene de la **búsqueda**: cada semilla genera y certifica candidatos distintos (79 → 94 con pool común). | Que la generación de candidatos no dependa de la semilla, o hacer por defecto la unión de candidatos entre semillas; más arranques solo en los candidatos de la región de soporte. Es la mejora de mayor impacto y convierte el hallazgo en una solución. |
| M2 | La muestra de 20 semillas usó un **presupuesto reducido** (4 candidatos base en vez de 16, sin enumeración). | Volver a correrla con el presupuesto completo; si el costo es el problema, primero perfilar. |
| M3 | El modelo de error no tiene **término de exactitud**: en D1 el circuito construido pierde contra uno con L y un arco extra. El modo de exactitud instrumental falló el test 6 (Q1 y Q3). | Diagnosticar por qué falló sin la presión del sellado; probar un piso de exactitud que dependa de la frecuencia (contorno de exactitud real del potenciostato) en vez de 0.3 % constante. |
| M4 | **Hueco en la biblioteca**: L en paralelo con C no se puede expresar (7 de 17 espectros de laboratorio). | Agregar el elemento o la familia, con un test unitario. |
| M5 | En D2 la red ideal de dos arcos entra al pool **solo en forma de CPE**; la DRT no resuelve picos. | Para cada candidato con CPE, generar la variante con C ideal (CPE con n = 1, anidada) y dejar que el ranking decida. |
| M6 | **Cobertura de U: 76 %** (objetivo 90 %); 23 de los 36 sin reporte son `DataInvalid`, incluidos los 14 espectros NASA con residuo Lin-KK ≥ 2 %. | Revisar el umbral de Lin-KK y la detección de deriva; emitir el reporte como `Qualified` en vez de rechazarlo cuando el modelo se puede ajustar igual. |
| M7 | `Resolved` es raro en espectros medidos (2.7 %) y depende sobre todo de la ventana de soporte (ΔAICc 8). | Calibrar la ventana en datos sintéticos con ruido realista en vez de fijarla. |
| M8 | La identificabilidad usa un criterio crudo (factor 2 con LR al 95 %) y "screens no calibrados". | Intervalos de verosimilitud perfil (profile likelihood), calibrados en sintéticos. |
| M9 | Los sintéticos salen de las **ecuaciones de elementos del propio motor**. | Generar sintéticos con un simulador independiente (por ejemplo impedance.py) para cortar la circularidad. |

## 2. Evaluación: subir la apuesta

| # | qué | por qué |
| --- | --- | --- |
| E1 | **Comparación directa con AutoEIS y pyimpspec** sobre el mismo corpus y los mismos sintéticos: circuito correcto, estabilidad entre semillas, tiempo. | Hoy el paper dice "no ranking of software". Un revisor de JES o Electrochim. Acta lo va a pedir; es lo que más sube el nivel del paper. |
| E2 | **Experimentos con mecanismo controlado**: sistema redox conocido (por ejemplo ferri/ferrocianuro sobre Au; hay datos EAu en el laboratorio) y dummy cells con elementos distribuidos. | Hoy los únicos chequeos físicos son dummy cells RC. |
| E3 | Evaluación final única sobre el test 7 + la partición reservada, con el motor congelado. | Mantiene un resultado prospectivo honesto sin la carga del sellado completo. |

## 3. Paper

| # | qué |
| --- | --- |
| P1 | Pasar de "auditoría" a "método + benchmark": la maquinaria de sellado (commits, SHA, enmiendas, E1–E8) va al suplemento; la Tabla 2 se reemplaza por la comparación E1. |
| P2 | Largo: hoy son unas 12 200 palabras de texto principal; apuntar a 6 000–7 000 para JES. |
| P3 | Si el motor cambia, rehacer todos los números del registry con el motor nuevo; los números del motor anterior quedan solo en la historia de validación. |
| P4 | `proposals/` quedó desincronizado con la reestructuración (`proposals.py check`: "no heading 'One spectrum, several plausible circuits'"). Decidir si se mantienen o se archivan. **Resuelto 2026-12-09:** eliminados (`proposals/` y `scripts/paper/proposals.py`); queda solo `paper/`. |
| P5 | Pendientes que no dependen de nada de esto: roles CRediT y DOI de Zenodo (la consulta sobre D1 no se envía). |

## 4. Orden propuesto

1. Fijar la partición reservada y dejar el test 7 sin tocar (sección 0).
2. M1 + M2 (búsqueda) → volver a medir la estabilidad.
3. M4 + M5 (biblioteca y variantes ideales) → volver a correr las dummy cells públicas.
4. M3 (exactitud) y M6 (cobertura).
5. M7–M9 (calibración y sintéticos independientes).
6. E1 (comparación con AutoEIS y pyimpspec).
7. Congelar el motor → E3 (test 7 + partición reservada).
8. Reescribir el paper (P1–P3).

## 5. Registro de resultados (rama `engine-improvements`)

Datos de desarrollo: `frozen500` (512 sintéticos, 1 % de ruido) y la campaña
`stability_100x20` (baterías LG 3500). Ninguno es prospectivo.

### Piso de exactitud (M3)

| frozen500 | piso 0 | piso 0.003 |
| --- | --- | --- |
| top-1 | 444 | 451 |
| top-5 | 465 | 485 |
| verdad en la ventana ΔAICc 8 | 495 | 504 |

9 ganados y 2 perdidos en top-1; las dos pérdidas (debye2-04, zarc2_w-21) son
un arco chico o un Warburg absorbido, con la verdad aún dentro de la ventana.
Arregla las 8 celdas D1. Falta medir el costo en baterías medidas con
frecuencias retenidas antes de fijarlo por defecto.

### Regla de selección (negativo)

Re-ranking fuera de línea de los ajustes guardados: ventana de parsimonia
0/1/2/4/6/8/10 → top-1 406/428/435/445/452/451/445; variante por parámetro
(c = 1…6) 442–452. La regla está en meseta; los errores restantes son
ambigüedad real con 1 % de ruido. No se cambia.

### Candidatos (M5) — commit 6b64b01

`L0-R0-p(R1,C1)` y el par `R0-C1`/`R0-CPE1` propuestos siempre. frozen500:
verdad en el pool 505 → 512, en la ventana 504 → 511, top-1 451 → 457,
top-5 485 → 492; una pérdida (randles_no_c-07 → `R0-CPE1`). Tiempo +6 %.

### Estabilidad entre semillas (M1, M2)

30 espectros × 5 semillas (`scripts/revision/stability_eval.py`), piso 0.003:

| configuración | elegido igual | soporte igual | top-5 igual | s/corrida |
| --- | --- | --- | --- | --- |
| actual (log-uniforme) | 27 | 24 | 23 | 15.9 |
| Sobol con desplazamiento por semilla | 26 | 21 | 20 | 17.1 |
| semillas derivadas por arranque | 28 | 22 | 21 | 16.5 |

Sin diferencia fuera del ruido. La inestabilidad se concentra en los mismos
espectros (08i …0004, …0007, …0009) y está en variantes de 10–13 parámetros:
la cola (`-G1`/`-Ws1`/`-Wo1`) o un CPE → C del vecindario.

Presupuesto de evaluaciones: con 50 000, un modelo de 13 parámetros llega a
618 de 1024 arranques (1024 con 400 000) y su AICc varía 1 unidad entre
semillas; con más presupuesto `-G1` converge igual en dos semillas, pero
`-Wo1` sigue variando 6 unidades. En los 5 espectros inestables, 200 000
evaluaciones no cambiaron ninguna cuenta de estabilidad (negativo).

### Deriva (M6) — commit 7535022

La heurística de pendiente marcaba deriva en 122/512 sintéticos sin deriva;
Lin-KK en 0. Ahora solo corre en espectros de 8–19 puntos: 0/512. No afecta
la decisión (puntaje de calidad, avisos y elegibilidad para entrenamiento).

Consenso de 3 pasadas (`--consensus-passes 3`) en los 5 espectros inestables:
elegido igual 2/5 (actual 2/5: gana …0009, pierde …0029), soporte 1/5,
top-5 0/5, 54 s por corrida (3.4×). Negativo: votar entre pasadas no
estabiliza; la variación está en qué variantes llegan al pool.

Unión de pools (`--search-passes 3`, `pipeline/pool_union.rs`): 3 búsquedas
(biblioteca, reparación, vecindario) con semillas distintas; cada topología
compite con su mejor ajuste entre pasadas y el filtro de evidencia sobre la
biblioteca se aplica una vez, sobre el pool unido. Con 1 pasada (default) el
resultado es idéntico al anterior.

| configuración | elegido igual | soporte igual | top-5 igual | s/corrida |
| --- | --- | --- | --- | --- |
| actual, 6 inestables | 3 | 3 | 2 | 18.2 |
| unión ×3, 6 inestables | 4 | 4 | 3 | 30.9 |
| actual, 30 | 27 | 24 | 23 | 15.9 |
| unión ×3, 30 | 28 | 26 | 25 | 27.3 |

Positivo, a 1.7× (el consenso costaba 3.4× sin mejora). Arregla 08i …0007 y
colapsa el AICc del elegido en …0004 (−228.6…−239.3 → −239.3…−239.5). Quedan
dos: …0004 es un empate real `-G1`/`-Ws1` (0.2 AICc); en …0009 la variante
CPE→C queda a 1.8 del modelo de biblioteca (umbral 2) y gana solo cuando
ninguna pasada lleva el modelo de biblioteca a su mejor óptimo. Sin
espectros nuevos inestables.

frozen500 (piso 0, motor actual vs unión ×3): top-1 450 → 450, en el pool
512 → 512, en la ventana 502 → 502, top-5 471 → 467, tiempo 3163 s → 7531 s
(2.4×). Las 4 bajas de top-5 (debye, inductive, randles_w, zarc2) son modelos
más grandes que, con el mejor ajuste de 3 pasadas, bajan su AICc y empujan a
la verdad al puesto 6; el elegido no cambia. Veredicto: queda como opción
(`--search-passes`, default 1); la ganancia de estabilidad (+1/+2/+2 de 30)
no paga 1.7–2.4× ni la baja de top-5 como default.

### Resolved en bancos medidos (M7) — 2026-11-20

Objetivo pedido: ≥ 50 % `Resolved` en 2–3 bancos medidos. Muestra
determinista de 30 espectros por banco (100 en mustafa), una semilla.
batterydev500 **no es medido**: Lin-KK `noise_free`, ajustes a RMSE ~1e-8
(simulado; el manifest dice "real").

Dos cambios adoptados:
1. Perfil de verosimilitud, exponentes CPE (`profile_identifiability`): la
   caja de n es [0.4, 1]; n/2 o 2n caen fuera y el lado se probaba en el
   borde (pedía ±0.04 en vez del factor 2). Un lado de un exponente que la
   caja recorta cuenta como determinado.
2. Soluciones de borde (`decision.rs::support_set`): un competidor no
   identificable solo por parámetros en el borde de su caja, que ajusta
   peor que un primario identificable, no compite (es el modelo con un
   elemento degenerado).

| banco | actual | con 1+2 |
| --- | --- | --- |
| mustafa-lfp (100) | 25 | 37 |
| mustafa-lfp (30) | 10 | 17 |
| galeotti-lipo (30) | 2 | 5 |
| nrel-capacity-eis (30) | 0 | 4 |
| bronze-conservation (30) | 2 | 3 |
| leonardi-18650q, buchicchio (30) | 0 | 0 |

Ningún banco medido llega a 50 % con una muestra suficiente (mustafa: 57 %
en 30, 37 % en 100). Test 4 replay (S, U): E3 54/56 correctos (c7r 59/65),
E4 2/78 (igual), U 9 (c7r 8). El cambio 1 cuesta 5 Resolved correctos en S.

Negativos (no repetir sin idea nueva):
- Guarda "primario determinado" de la extensión no soportada (0.10): a 0.25
  E4 sube 2 → 7/78; sin guarda 9/78 (falla el gate). Queda en 0.10.
- Recorte del perfil para todos los parámetros: igual que solo exponentes.
- Primario solución de borde tratado como determinado: +1 en galeotti.
- Lo que queda es no identificabilidad real: el mejor modelo tiene
  parámetros que los datos no fijan y no hay un submodelo identificable a
  ΔAICc ≤ 2 (0/10 galeotti, 1/20 nrel).

Modo de exactitud del instrumento (`--instrument-accuracy`, 0.003, opt-in)
con los dos cambios de arriba y uno más:
3. Un espectro que Lin-KK llama `noise_free` solo porque su residuo pequeño
   sigue bajando con la escalera (no por estar bajo 1e-5, que ningún
   instrumento alcanza) se trata como medido cuando se declara la exactitud
   del instrumento (`accuracy::measured_at_declared_accuracy`). Antes se le
   pedía ajuste exacto (1e-8) y caía en `LibraryInsufficient`: 9 de 100
   espectros de mustafa (Hioki, residuo Lin-KK 0.02–0.03 %).

| banco (100 espectros) | motor actual | 1+2 | 1+2 + modo | 1+2+3 + modo |
| --- | --- | --- | --- | --- |
| mustafa-lfp | 25 | 37 | 46 | **54** |
| galeotti-lipo | — | — | 13/30 | **53** |

`--accuracy-floor 0.003` solo o junto al modo empeora (mustafa 33 y 27/100).
nrel, bronze, leonardi no cambian con el modo (4, 3, 0 de 30).

Falsa certeza en modo instrumento (1+2+3): test 4 replay E3 50/52
correctos (paper, modo: 59/65), E4 3/78 (gate pasa), U 13 (paper: 13/150).
Dummy cells: los mismos veredictos Resolved que el modo con el motor
publicado (incluido el falso conocido de test 6, `p_r1_c1` → `R0-L0`).

### Modo instrumento por banco y elemento `La` — 2026-11-20 (tarde)

Comparación pareada normal vs `--instrument-accuracy` en 14 bancos (30 por
banco) y prueba del inductor de fase constante `La` en los bancos
estancados. Tablas, diagnóstico y próximos pasos: handover §8; datos por
espectro: `docs/run-results/2026-11-20/runs.csv`. Resumen: el modo sube buchicchio
0 → 15/30, galeotti 5 → 13, single-dispersion 2 → 8, mustafa 17 → 19;
batterydev-all +7/−5 con peor coincidencia con etiquetas; el resto no cambia.
`La` baja el error de ajuste de nrel 3.85 → 1.36 % y de leonardi 0.63 → 0.22 %
pero los Resolved casi no cambian (nrel 4 → 5): el bloqueo pasa a
`noise_correlated` (runs test de Lin-KK, propiedad de los datos) y a R de
arco no determinadas.

### Arranques explícitos de vecinos (M1) — 2026-11-20

`--neighbour-starts 1` (solo las conjeturas explícitas del padre), mismos
30 × 5, frente a una reimplementación independiente de la unión de pools
(`--pool-passes 3`, descartada al integrar `--search-passes`; da la misma
cuenta 28/26/25):

| configuración | elegido igual | soporte igual | top-5 igual | s/corrida |
| --- | --- | --- | --- | --- |
| actual | 27 | 24 | 23 | 16.2 |
| `--neighbour-starts 1` | 28 | 27 | 24 | 16.0 |
| `--pool-passes 3` | 28 | 26 | 25 | 48.8 |

`--neighbour-starts 1` iguala la estabilidad de la unión sin costo extra.
frozen500 (piso 0.003): top-1 457 → 457, top-5 492 → 492, en el pool
512 → 512, en la ventana 511 → 511, ningún espectro gana ni pierde top-1;
tiempo 3076 s → 2745 s (−11 %). Adoptado como default (`neighbour_starts = 1`).

### Perfil de error de Lin-KK — commit 5fa49cc

σ estocástica por punto a partir de las primeras diferencias de los
residuos de Lin-KK con la escalera completa (MAD/√2, corregida por grados
de libertad); σ estructurada = exceso del RMS. En frozen500 la mediana de
σ estimada / σ real es 1.11 (p10 0.89, p90 1.35); en eisbench-d, 1.12.

frozen500, piso 0.003 (top-1 / top-5 / en ventana; ganados/perdidos en top-1
frente a proporcional):

| `--error-model` | top-1 | top-5 | en ventana | gana / pierde | s |
| --- | --- | --- | --- | --- | --- |
| `proportional` (actual) | 457 | 492 | 511 | — | 3076 |
| `kk-shape` (pesos σ(f)/σ, varianza libre) | 440 | 470 | 490 | 6 / 23 | 2917 |
| `kk-known` (pesos σ(f), AICc con varianza conocida) | 421 | 455 | 472 | 5 / 41 | 2835 |
| `kk-known-global` (σ global, varianza conocida) | 452 | 487 | 510 | 2 / 7 | 2795 |

Negativo en sintéticos. El generador usa ruido proporcional homocedástico,
que es exactamente el modelo actual: estimar σ(f) solo añade ruido de
estimación a los pesos, y la varianza conocida hereda el sesgo de +11 % del
estimador. Este banco no puede mostrar el beneficio esperado (ruido
heterocedástico real); eso solo se puede medir en datos reales con
frecuencias retenidas o en las celdas dummy. El modo por defecto sigue
siendo `proportional`.

Con la escalera corta de Schönleber el estimador no sirve: el residuo es
error de modelo, no ruido (σ estimada / σ real hasta 9.5 en el p90). Por
eso el perfil usa siempre la escalera completa (términos = puntos).

### Estado de Lin-KK en la rama (2026-11-20)

El test Lin-KK no cambió respecto de `main`: la escalera, la elección de
M, los residuos y los veredictos de `crates/eis-fit/src/kk` son los mismos.
Lo que cambió está encima de Lin-KK o en cómo se usa su resultado:

1. Perfil de error (commit 5fa49cc): separa σ estocástica y σ estructurada.
   Mide bien el ruido (mediana 1.11 en frozen500, 1.12 en eisbench-d), con
   ~11 % de sobreestimación, en parte porque el generador usa ruido
   uniforme y la constante de la MAD supone ruido normal.
2. Usar el perfil para elegir el circuito (`--error-model`) es negativo en
   sintéticos (tabla de arriba), sin desmentir la idea: el ruido de
   frozen500 ya es el que supone el modelo proporcional. Queda opt-in.
3. Deriva (M6, commit 7535022): la heurística de pendiente solo corre en
   espectros de 8–19 puntos; falsas derivas 122/512 → 0/512.
4. `noise_free` con `--instrument-accuracy` (commit 94f4b5f): un espectro
   que Lin-KK llama `noise_free` solo porque el residuo sigue bajando con
   la escalera se trata como medido (9/100 espectros de mustafa).

Pendiente del perfil de error:
- Capa de calidad: comparar σ estructurada con la exactitud declarada del
  instrumento, en lugar del RMS total, en deriva (M6) y `noise_correlated`.
- Agregar el perfil al reporte de Lin-KK (`KkReport`, `final_report.json`).
- Medir el beneficio en datos reales con frecuencias retenidas (fuera de la
  partición reservada). Las celdas dummy solo después de sellar.
- Verosimilitud de perfil con σ conocida (no implementado).

### Criba única antes del corpus (2026-11-20, noche)

Un binario con flags (`--no-anomalous-inductor` para `La`) y la opción (a)
de `noise_correlated` medida reclasificando los reportes guardados (la
reclasificación con el binario anterior reproduce el estado guardado en
330/330). Motor base `f9f6eef`, 30 espectros por banco, una semilla
(corridas en `~/eis-dev-work/screen/`).

| banco | Resolved normal → modo | (a) | `La` | rmse mediano sin → con `La` |
| --- | --- | --- | --- | --- |
| buchicchio | 0 → 15 | 0 | 0 | 0.12 → 0.12 % |
| galeotti-lipo | 5 → 13 | +7 (sin etiqueta) | 0 | igual |
| single-dispersion | 3 → 8 | +1 | −5 (primario `La0-R0-p(R1,CPE0)` no identificable) | igual |
| mustafa-lfp | 18 → 19 | +1 | 0 | igual |
| batterydev-all | 7 → 9 (correctos 3 → 1) | +13, 12 incorrectos | 0 | — |
| nrel-capacity-eis | 2 → 2 | 0 | +2/−3 | 3.85 → 1.42 % |
| leonardi, wisconsin | 0 → 0 | 0 | 0 | 0.63 → 0.20 %, 0.74 → 0.64 % |
| bronze, eisbench-d, corrosion-bayesian | sin cambio | 0 | 0 | igual |

Replay del test 4 (S, U) en modo, con `La`: E3 50/52 correctos sin (a)
(52/55 con (a)); E4 3/78 sin (a) (7/78 con (a): +2 de-levie, +1
havriliak-negami, +1 Warburg anómalo); dos de los tres de E4 son
`modified-inductor`, que con `La` está en la biblioteca (uno sale
`R0-La1-p(R1,CPE1)`); fuera de biblioteca real queda 1/65. U 18 Resolved.

Decisiones del autor:
- **(a) revertida**: `batterydev-all` es generado por modelo con la etiqueta
  del circuito generador (suplemento S2), así que sus etiquetas son verdad;
  12 de las 13 ganancias son incorrectas y E4 sube 3 → 7.
- **Modo instrumento por defecto (0.003) solo para datos medidos**: en
  `batterydev-all` el modo da 8 de 9 Resolved incorrectos (Lin-KK 0.005 %,
  60× por debajo de la exactitud declarada: recorta arcos reales). El motor
  no distingue sintético de medido; el runner del corpus pasa
  `--instrument-accuracy=0` al sector `synthetic` y a los bancos BatteryDEV.
  Un `run_config` guardado sin el campo se lee como 0 (los manifests viejos
  reproducen).
- **`La` adoptado**: sin daño en E3/E4; mejora el ajuste donde falta física
  de alta frecuencia; cuesta 5/30 Resolved en single-dispersion.
- **`p_r1_c1 → R0-L0`**: equivalente en respuesta, no falsa certeza. Por
  `r1-c1` el capacitor es ≈ 3 nF; con R1 ≈ 23 Ω el arco está en ≈ 2.3 MHz,
  23× sobre el máximo medido. En banda, `p(R,C)` + L del cable ≡ R + L_eff
  con L_eff = L − R²C (ajuste L0 = 0.81 µH, R²C = 1.63 µH); la parte real
  sube con la frecuencia, al revés de un RC. Igual con y sin `La`.

Runner del corpus: `scripts/revision/corpus_run.py` sobre el corpus
normalizado; excluye `RESERVED.csv` antes de escribir o correr nada y
verifica al final que ningún reservado quedó en los resultados (prueba en
bronze: 47 corridos, 37 reservados excluidos). El runner del mirror
(`evaluate_corpus.py`) no excluía la partición.

### Validez graduada desde el perfil de Lin-KK (2026-11-20, noche)

El perfil de error (σ estocástica por diferencias, σ estructurada = exceso,
por banda) se calcula siempre, sale en el reporte de Lin-KK
(`lin_kk.error_profile`) y gradúa la medición (`lin_kk.validity`):
`inconsistent` (fail o deriva de barrido), `noise_free`, `independent`,
`sub_instrument_bias` (residuos correlacionados con la parte estructurada
≤ exactitud declarada en todas las bandas) y `correlated`. Solo
`sub_instrument_bias` cambia una decisión: los residuos correlacionados ya
no retienen la selección (`noise_correlated`). Con el modo apagado
(exactitud 0, datos generados por modelo) nunca se aplica.

Efecto (solo pueden cambiar los espectros que terminaban en
`noise_correlated`; 41 de la criba, modo instrumento): leonardi 16/17 pasan
a Resolved (σ estructurada HF 0.11–0.21 %), galeotti 7/7, mustafa 3/3,
single-dispersion 4/4, wisconsin 2/4; nrel 0/5 (HF 0.41–1.09 %, sobre la
exactitud) y bronze 0/1 (mid 0.82 %) siguen bloqueados.

La regla 3 de M7 (`noise_free` por decaimiento tratado como medido cuando se
declara la exactitud) ahora exige σ estocástica ≥ 7e-5
(`MEASURED_STOCHASTIC_FLOOR`): los 23 espectros exactos de S3 que la regla
convertía en medidos tienen σ ≤ 3.7e-5; los medidos limpios (mustafa Hioki,
galeotti, buchicchio; 268) ≥ 1.3e-4. Sin esto, con el modo por defecto, E8
(detección de espectros sin ruido) caía de 51/52 a 28/52 en la fast suite.

Fast suite de cand2 (modo por defecto + `La`, antes de estos dos cambios) vs
`final1`: M3, U3 (Resolved 16 vs 13) y ST3 (40 vs 42, p = 0.34) ok; S3 E3
45/50 (gate falla; los 4 errores `-Ws1/-G1 → R0-p(R1,CPE1)` ya estaban en
`final1`, el quinto era la regla 3) y E8 28/52; PH un falso de clase más
(`ps-037`: el construido `R0-p(R1,C1)-C2` ≡ `R0-p(C0,R1-C1)` ajusta 0.309 %,
justo sobre la exactitud por los artefactos simulados; la regla elige un
modelo de 5 parámetros a 0.290 %).

### M9: simulador independiente y Randles clásico con difusión finita (2026-11-21)

Banco de verdad conocida generado con impedance.py 1.7.1, no con el motor
(`scripts/revision/m9_impedancepy.py`, semilla 20261121): 10 familias × 12
× ruido proporcional 0.1 % y 1 %, 240 espectros, constantes de tiempo dentro
de la ventana 100 kHz–0.1 Hz. Las convenciones de R, C, L, CPE, W, Wo, Ws y
G coinciden con las del motor (La de impedance.py es `(L·jω)^α`, una
reparametrización).

- `0b8483e`: top-1 189/240. Dos familias 0/24: `R0-p(C1,R1-p(R2,C2))` elige
  siempre `R0-p(R1,C1)-p(R2,C2)`, equivalente en respuesta (Foster/Cauer; lo
  cuenta mal el puntaje de `bench`, no es un fallo); `R0-p(CPE1,R1-Wo1)`
  nunca llega al pool: la biblioteca traía el Randles clásico con W y G pero
  no con Wo/Ws.
- Cambio: `randles_classic_wo` y `randles_classic_ws` en `DIFFUSION_TIER`
  (cupos reservados). M9: top-1 213/240 (+24, sin pérdidas), tiempo +4 %.
- Fast suite contra `cand4` (idéntico a `0b8483e`, 86/86): PH, M3, U3 sin
  cambios; S3 E1 163 vs 167 (4 perdidos, 0 ganados, p = 0.0625, gate ok),
  E3 58/62, E4 4/78, E8 0. Los 4 perdidos son Randles en serie con Wo/Ws
  donde ahora gana la forma clásica, en estados no resueltos. ST3: 40/60
  estables en ambos (0 ganados, 0 perdidos; `cand4` 40 vs `final1` 42, p_worse
  0.34). Veredicto completo de la fast suite: promote.

#### M9b: panel b, Warburg semi-infinito en serie y recubrimiento de dos constantes

Panel b (`--panel b`, otras 10 familias × 24, misma generación). Con `48fa9e4`:
top-1 168/240. Huecos: `R0-W1` 0/24 (no estaba en la biblioteca; gana
`R0-CPE1` o `R0-Ws1`), `R0-p(CPE1,R1-p(R2,CPE2))` 2/24 (gana la serie de dos
ZARC), `R0-p(R1,C1)-CPE2` 14/24 (gana `R0-p(R1,CPE1)-p(R2,C2)`).

- Cambio: `warburg_series` (`R0-W1`) en `DIFFUSION_TIER` y
  `coating_two_time_constants` (`R0-p(CPE1,R1-p(R2,CPE2))`) protegido, con
  presupuesto +3.
- M9 panel b: 168 → 204 (`R0-W1` 0 → 24, anidado 2 → 15, 2ZARC-W1 20 → 19).
  Panel a: 213 → 210 (2ZARC en serie 23 → 20, pierde contra la forma anidada).
- Fast suite contra `m9wo`: PH, M3, U3 sin cambios; S3 E1 160 vs 163 (0
  ganados, 3 perdidos, p_worse 0.125, gate ok), E3 52/56 (Wilson 0.83–0.97),
  E4 5/78, E5 38/52, E8 0. De las 9 discrepancias S3, 8 son 2ZARC en serie
  frente a la forma anidada (Valid → Qualified, equivalencia casi exacta con
  CPE) y una `R0-CPE1` donde gana un candidato no identificable, marcado
  Qualified. Sin certeza falsa nueva. ST3: 41 vs 40 (2 ganados, 1 perdido).
  Veredicto: promote.
- Pendiente: E1 en S3 acumula 167 → 160 en dos cambios, todos en estados no
  resueltos; el puntaje de `bench` no reconoce equivalencias de respuesta
  (Foster/Cauer, Voigt/anidado con CPE).

#### M9c: celda de electrodos bloqueantes y parsimonia hasta punto fijo

- Hueco `R0-p(R1,C1)-CPE2` (14/24 en panel b): la verdad solo entraba al pool
  como submodelo de un ajuste más rico. Cambio: `zarc_blocking`
  (`R0-p(R1,CPE1)-CPE2`) y, con variantes ideales, `rc_blocking`
  (`R0-p(R1,C1)-CPE2`) en la biblioteca, protegidos (+2 de presupuesto).
  M9 panel b 204 → 212 (la familia 14 → 22), panel a 210 sin cambios; ninguna
  otra familia cambia.
- La fast suite de ese cambio solo (`m9c` contra `m9b`) dio promote pero
  perdió `s3-sea-0004` (verdad `R0-C1`, Valid → Qualified con
  `R0-p(R1,C1)-W1`). Causa: el ganador AICc bruto pasó a ser
  `R0-p(R1,CPE1)-p(R2,CPE2)-Wo1`; la parsimonia no puede quitarle la difusión,
  promueve `R0-p(R1,C1)-W1` (cuyo W1 no ajusta nada, misma RSS que
  `R0-p(R1,C1)`) y no vuelve a comprobar desde el promovido.
- Cambio en `rank_candidates`: la promoción se repite desde el candidato
  promovido hasta que ninguno más simple califica, con la ventana anclada al
  AICc del ocupante original (sin deriva). Test
  `the_promotion_continues_from_a_submodel_whose_diffusion_term_fits_nothing`
  (falla con la regla anterior).
- Fast suite `m9d` (ambos cambios) contra `m9b`: PH sin cambios; S3 E1 159 vs
  160 (0 ganados, 1 perdido: `s3-sea-0124`, empate ΔAICc 0.05 entre
  `R0-p(R1,CPE1)-Wo1` y `R0-p(R1,CPE1)-CPE2`), E3 50/54, E4 4/78, E8 0, top-5
  186 vs 185; M3, U3 sin motivos de empeoramiento; ST3 41 vs 41. Frente a
  `m9c` solo cambian 3 espectros S3 (0004 recuperado Valid, 0069 correcto
  Qualified → Valid, 0254 fuera de biblioteca sigue Qualified). M9 sin
  cambios frente a `m9c` (212 y 210). Veredicto: promote.

#### M9: qué queda (motor `b32ff53`)

Clasificación de los fallos top-1: "ambiguo" = la verdad está en el pool y
no gana al elegido por más de ΔAICc 2; el resto es error real.

| panel | top-1 | ambiguos | errores reales |
| --- | --- | --- | --- |
| a | 210/240 | 5 | 25: 24 Foster/Cauer `R0-p(C1,R1-p(R2,C2))` (misma impedancia para todo conjunto de parámetros; no se propone a propósito, ver `candidates.rs`) y 1 |
| b | 212/240 | 20 | 8: 5 de tres ZARC con el tercer arco fuera de la ventana, 3 por la ventana de parsimonia (ΔAICc 4.5–7.5) |

- El generador de tres ZARC divide `f1` (10 Hz–5 kHz) dos veces por 30–300:
  el tercer arco cae hasta ~1e-4 Hz, fuera de la ventana medida (0.1 Hz). Esos
  espectros no tienen la verdad identificable en ningún motor. Se deja el
  banco como está (cambiarlo movería las semillas de las familias siguientes).
- Los ambiguos son serie frente a anidado con CPE y CPE de n ≈ 0.9 frente a C
  ideal en el arco intermedio (RMSE igual a 4 cifras; la verdad suele ser no
  identificable). No son fallos del motor que se puedan corregir sin datos.
- M9 queda cerrado: no hay más huecos de biblioteca en los 20 circuitos.

### M7: calibración de la ventana de soporte (2026-11-21)

La ventana de soporte (`SUPPORT_WINDOW`, `report/model/analysis/decision.rs`)
fija qué modelos certificados compiten con el primario en los estados de
selección; estaba atada a la ventana de parsimonia (8). Calibración con la
fast suite contra `m9d`:

| ventana | S3 resueltos (correctos) | E4 | M3 resueltos | U3 resueltos |
| --- | --- | --- | --- | --- |
| 8 (antes) | 54 (50) | 4/78 | 21/150 | 23/150 |
| 6 | 60 (56) | 6/78 | 22/150 | — |
| 4 | 70 (66) | 7/78 | 25/150 | 27/150 |

Con 4, los 16 resueltos nuevos dentro de biblioteca son todos correctos; los
3 nuevos de E4 son procesos fuera de biblioteca (Gerischer fractal, Warburg
anómalo finito, inductor modificado) aproximados por circuitos de la
biblioteca. E1, cobertura, PH (47 vs 47, certeza falsa 13 vs 13) y ST3 (41 vs
41) sin cambios. Gate E4 (≤ 10 %) cumplido con 9.0 %. Decisión del usuario:
ventana 4. Adoptado; nueva referencia de la fast suite `sw4`.

Bancos medidos (`scripts/revision/resolved_eval.py`, 30 espectros por banco,
modo por defecto con exactitud instrumental para datos medidos):

| banco | ventana 8 | ventana 4 |
| --- | --- | --- |
| mustafa-lfp | 23/30 | 25/30 |
| galeotti-lipo | 20/30 | 23/30 |
| leonardi-18650q | 16/30 | 17/30 |
| nrel-capacity-eis | 2/30 | 2/30 |

El objetivo de M7 (≥ 50 % de estados de selección en 2–3 bancos medidos) se
cumple en tres bancos. En nrel lo que bloquea es la no identificabilidad del
primario (20/30), no la ventana.

### E1: comparación con AutoEIS (2026-11-22)

Muestra de 80 espectros (`~/eis-dev-work/e1/sample.csv`): 40 de S3 (dentro de
biblioteca, Lin-KK consistentes, 2 por familia en orden), 20 del panel a y 20
del panel b de M9 (una por familia y nivel de ruido). AutoEIS 0.0.44 con el
flujo documentado paso a paso (`scripts/revision/e1_autoeis.py`): generación
evolutiva (36 iteraciones, complejidad 12, terminales RLCP, semilla 42), filtro
de plausibilidad, inferencia bayesiana (2500 + 1000), y se elige el WAIC más
bajo entre los ajustes convergidos. Entorno: EquivalentCircuits.jl 0.3.1 y
Optim 1.7.0 (`scripts/evaluation/setup_autoeis.py`), arviz 0.23.4 (arviz 1.x
quitó `waic`). Motor: `sw4` en S3 y `m9d` en M9 (misma decisión en esos
espectros). Puntaje `scripts/revision/e1_score.py`: exacta = topología
canónica; clase = número de constantes de tiempo (y L), que no penaliza a
AutoEIS por no tener Warburg ni Gerischer.

| conjunto | n | AutoEIS responde | exacta | clase | motor responde | exacta | clase |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S3 | 40 | 21 | 1 | 8 | 40 | 40 | 40 |
| M9 a | 20 | 17 | 2 | 6 | 20 | 18 | 20 |
| M9 b | 20 | 11 | 0 | 3 | 20 | 19 | 20 |
| total | 80 | 49 | 3 | 17 | 80 | 77 | 80 |

Tiempo de pared por espectro: AutoEIS mediana 2484 s (un proceso, generación
en serie); motor mediana 4.7 s en M9. En 33 espectros AutoEIS no deja ningún
circuito tras su propio filtro de plausibilidad (incluidos `R0-C1`,
`R0-p(R1,C1)`, `R0-W1`). Sus elecciones suelen añadir elementos (por ejemplo
`R1-CPE2-p(L3-CPE4,p(R5,CPE6))` para una verdad de dos arcos).
Salvedad: una configuración de AutoEIS (36 iteraciones, la del ejemplo de su
documentación); con más iteraciones el costo crece en proporción.
