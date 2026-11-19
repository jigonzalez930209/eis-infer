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
| P4 | `proposals/` quedó desincronizado con la reestructuración (`proposals.py check`: "no heading 'One spectrum, several plausible circuits'"). Decidir si se mantienen o se archivan. |
| P5 | Pendientes que no dependen de nada de esto: roles CRediT, DOI de Zenodo y la consulta sobre D1. |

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
