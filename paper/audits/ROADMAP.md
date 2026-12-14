# Hoja de ruta: lo más difícil de resolver

Escrita el 2026-12-04, después de la revisión final del texto. El manuscrito ya
declara todos estos puntos como límites, así que **ninguno impide enviar el
paper**. Cada tarea está en una de cuatro categorías:

- **A, recomendado antes de enviar:** si no se hace, es probable que un revisor
  lo pida. Es barato.
- **B, mejora fuerte:** cambia la historia del paper, pero se puede hacer
  después de enviar, por ejemplo en la revisión.
- **C, análisis opcional:** solo cómputo y sin laboratorio; va a S10 declarado
  como post hoc.
- **D, futuro del motor:** cambia el motor y obliga a recalcular todo. Queda
  para la próxima versión, no para este paper.

Al final van los roles CRediT, la afiliación, los ORCID, el DOI y los revisores
sugeridos.

## Estado (2026-12-09)

| tarea | estado |
| --- | --- |
| A1 | Hecho: sin filtro 74/80 responde, 4/80 exacto; 100 iteraciones 69/80, 3/80. S5 con tres configuraciones y tiempos (mediana 2 484 / 2 994 / 8 138 s contra 7.3 s del motor). AutoEIS sobre los 33 espectros del test 7 (post hoc, S5): responde 21/33, exacto 0/33, clase 11/33, mediana 1 995 s; el motor (semilla 42) exacto 5/33, clase 12/33, 55 s por semilla; ninguno recupera bien las redes sin corregir la cadena. Falta escribir a los autores. |
| C1 | Hecho: control por hash, BatteryDEV +5.0 puntos (IC −7.5 a +17.3), dentro del límite; S6. |
| C2 | Hecho: `--profile-overdispersion`; con ĉ, 80/86 compromisos correctos contra 83/89, mismos 6 equivocados; S10. |
| A2, B1 | Pendientes (laboratorio). |
| Revisión interna JES (2026-12-11), sin cambios de motor | Aplicada: a_inst y a_err separados (ec. 4, tabla 1); conteos estrictos que exigen el número construido de resistencias en serie (test 7: Q1 5/15, Q2 7/15, 1 compromiso equivocado; calibrado 24/33); cada fixture en su propio suelo (28, 27 y 27 de 33, 0 compromisos equivocados); conteo por red (5/11 por defecto, 11/11 calibrado; 8P 3/3 equipos); exponente CPE > 1 en 67/1203 selecciones, 2 compromisos; reservados estratificados (Mantel–Haenszel y bootstrap por conjunto); E1 en forma reducida (79 contra 4) y ablación (lista 70/78/78, biblioteca sin parsimonia 63); métrica de clase en S3 y M9; consenso de semillas (11/12); división extrapolante de S3; M9 con la estructura de error de Orazem (204/240 en ambos paneles, casi igual) y a través de la cadena medida (19/108 y 49/113 compromisos de clase equivocada por defecto, 37/168 y 85/180 con la regla de suelo de ruido, casi todos difusión o CPE anidados; ver D9); figura S1 solo Nyquist; titulares, carta y resumen gráfico con "pre-specified" y 27–33/33. |
| Revisión previa al envío, sin cambios de motor | Hecho: exponente CPE > 1 por la caja ensanchada del refit anidado (13/33 selecciones del test 7, ninguna compromiso; S3 y figura 4); `NoConsensus` contado como abstención (nunca ocurrió); estabilidad de compromisos entre semillas (ST3 286/335 pares, 7/13 espectros; test 7 110/110); tablas de biblioteca (48 circuitos), cajas y DRT en S3; k sin σ² y derivación de la ec. 4; las 31 respuestas vacías de AutoEIS explicadas por su filtro; hipótesis de dos hilos para 11.4/100.6 Ω y circuito abierto no usado en S7; desglose 388 + 2 del test 8P; CPU en el texto; frase final del resumen; hashes a la tabla S13; márgenes de las figuras 1 y 6; encabezados repetidos en tablas largas; diacríticos de la bibliografía. Segunda pasada: biblioteca por nivel tomada de `candidates.rs` y contada por circuito (48: 32 siempre, 16 condicionados); `NoConsensus` en la tabla S3; causas de `ParametersNotIdentifiable` (un exponente CPE ≥ 0.95 es el único parámetro indeterminado en 2 de 127 informes y uno de varios en 6); figura S1 (Nyquist y fase de N7_S2 con dos competidores indistinguibles y de la celda ferri 10 mm); títulos de tabla con sufijo de letra y espacio reservado para las primeras filas. Quedan para los autores: CRediT, DOI de Zenodo, revista. |

## Calendario

| semana | tareas | tipo de trabajo |
| --- | --- | --- |
| 2026-12-07 | A1 (lanzar), C1, C2 | cómputo, sin laboratorio |
| 2026-12-14 | A2; depositar el protocolo de B1 y medir la primera sesión | laboratorio |
| 2026-12-21 | B1, segunda sesión; apertura | laboratorio y cómputo |
| después | D1–D3; roles, afiliación, ORCID y DOI | motor y administración |

## A1. Comparación con AutoEIS: segunda configuración (A)

**Problema.** 3 de 80 en circuito exacto (6 de 80 si un CPE cuenta como C) para
una herramienta publicada. Su filtro de plausibilidad elimina incluso el
circuito generador de `R0-p(R1,C1)`. Un revisor, sobre todo si es autor de
AutoEIS, va a sospechar de la configuración.

**Cómo se resuelve.**
1. Agregar a `scripts/benchmark/e1_autoeis.py` una opción `--no-filter` que
   saltee `filter_implausible_circuits`. Correr además con `--iters 100` (hoy
   es 36). Son dos configuraciones nuevas sobre los mismos 80 espectros.
2. Costo: unos 2 500 s por espectro, es decir unas 55 h por configuración en
   serie. Se puede paralelizar por espectro, un proceso por espectro como hoy.
3. Puntuar con `scripts/benchmark/e1_score.py`, agregar los resultados al
   registro y reportar las tres configuraciones en S5. En el texto principal
   va la mejor de AutoEIS.
4. En paralelo, escribirles a los autores de AutoEIS con los ejemplos de la
   Tabla S5b y preguntar si la configuración documentada es la recomendada.

**Criterio de cierre.** S5 con tres configuraciones de AutoEIS. Si alguna mejora
mucho, el texto principal usa esa.

## A2. Medir con un LCR los componentes y estándares del test 7 (A)

**Problema.** Los estándares de 11.4 Ω y 100.6 Ω quedaron fuera de la
calibración por un "offset de su valor" que no se verificó. Los componentes de
N1–N9 tampoco se midieron con un instrumento independiente.

**Cómo se resuelve.** Es el `LAB_PLAN.md` del test 8, ítems 1 y 2. Calcular 1–2 h
de laboratorio.
- LCR a 100 Hz, 1 kHz y 10 kHz, y DMM de cuatro hilos en DC, sobre los dos
  estándares y sobre cada R y C de N1–N9.
- Registrar en `paper/evidence/calibration/standards-lcr.csv` y agregar una
  columna nueva en `components.csv` sin tocar los valores registrados.
  `components.csv` es parte del banco sellado, así que los valores LCR van en
  un archivo aparte que lo referencia.
- Si los valores medidos explican el 10 % y el 1.7 % residuales, la exclusión
  queda justificada con datos. Si no, queda como límite, como ya dice el texto.

**Criterio de cierre.** Una frase en S7 con el resultado y el tercer límite del
manuscrito actualizado.

## B1. Test 8 de laboratorio, prospectivo y depositado (B)

**Problema.** Es el central. Toda validación positiva de la regla (33/33,
390/390) es sobre redes cuya verdad es el circuito más simple, donde una regla
parsimoniosa gana por construcción. Donde la verdad es más compleja la regla
falla:
- redes LC: 0/7, con 3 compromisos equivocados;
- simulador M9: 210 baja a 148;
- ferricianuro en 8P: Warburg en 0/3.

Además, la regla mide precisión, no exactitud, y ningún protocolo se depositó
en un tercero.

**Cómo se resuelve.** El protocolo ya existe (`paper/protocols/test-8/PROTOCOL.md`)
y cubre RC, L, CPE físico y difusión, con estándares en cada sesión y depósito
en OSF antes de medir. Antes de depositarlo propongo estos ajustes, aprendidos
del test 8P:

1. **Banda del grupo D (difusión).** Fijar 100 kHz → 10 mHz, o al menos 0.1 Hz.
   En 8P la banda terminaba en 10 Hz y ni siquiera el modo por defecto
   encontraba Warburg (1/3).
2. **Ruido del grupo D.** En 8P, ε_KK fue de 6–14 % y la regla declaró 18–43 %.
   La regla solo puede conservar el Warburg si ε_KK queda por debajo de ~0.5 %.
   Para eso:
   - 10 mV rms, que ya está en el plan;
   - integración larga en baja frecuencia;
   - jaula de Faraday;
   - registrar ε_KK de un barrido de prueba **antes** del depósito, sin
     analizarlo con el motor, para saber si Q5 es alcanzable.
3. **Amplitud.** El test 7 usó 50 mV rms. Para las redes pasivas da igual; para
   la celda de difusión hay que usar 10 mV rms. Hay que dejarlo escrito en el
   protocolo por grupo.
4. **Exactitud por |Z| y frecuencia (secundario, sin compuerta).** Con los
   estándares de 10 Ω a 100 kΩ de cada sesión, calcular el suelo de cadena por
   rango de |Z| y por década. Esto prepara D2 sin cambiar la regla que se prueba.
5. **Expectativa realista.** El grupo B (inductores) y el grupo D son los que
   más probablemente fallen. Un fallo de Q4 o Q5 no hunde el paper si se
   reporta: delimita la regla. Lo que no se puede es cambiar compuertas después
   del depósito.

**Secuencia.** Ajustar el protocolo → depositar en OSF y registrar el DOI y los
hashes en `paper/manifests/test-8-manifest.json` → dos sesiones en días
distintos → congelar → vincular el binario → abrir una vez → reportar en S7 y
en el manuscrito.

**Decisión pendiente.** Si el test 8 puede cerrarse en unas tres semanas, conviene
esperar y enviar con él: el paper pasa de "fallo prospectivo + rescate post hoc"
a "fallo prospectivo + éxito prospectivo de la regla fijada antes", que es mucho
más fuerte. Si no, se envía ahora y el test 8 entra en la revisión.

## C1. Control de los reservados por hash (C)

**Problema.** El control de la partición reservada son los primeros 40
espectros de cada dataset en orden de archivo, no un sorteo por hash como los
reservados. Hay diferencias por dataset de hasta 48 puntos, y BatteryDEV superó
el límite del plan.

**Cómo se resuelve.** Sacar un control nuevo con el mismo hash salado de
`scripts/benchmark/reserved.py`, sobre espectros no reservados, y correrlo con el
mismo motor y los mismos flags. Lleva unas horas de cómputo. Va a S10 como
análisis posterior al plan: no reemplaza el resultado del plan, lo acompaña.

**Criterio de cierre.** Tabla con las diferencias por dataset con ambos controles;
una frase en S6.

## C2. Umbral de identificabilidad con ĉ (C)

**Problema.** La comprobación de perfil usa 3.84·RSS/(2N−k) sin el factor ĉ del
ranking. Con residuos correlacionados declara determinados más parámetros de
los que corresponde. El texto ya lo declara como límite.

**Cómo se resuelve.** Correr S3R con el umbral multiplicado por ĉ. Si el motor no
tiene esa opción, hay que agregarla como flag que por defecto no cambia nada,
para que los resultados publicados se reproduzcan igual. Reportar top-1,
compromisos correctos y falsa certeza fuera de biblioteca, como en la
sensibilidad de constantes de S10. Lleva unas horas de cómputo.

**Criterio de cierre.** Una línea en S10 con el rango de resultados.

## D. Futuro del motor (no para este paper)

Cada uno de estos cambia el motor, y por lo tanto todos los números: corpus,
reservados, test 7 y la cadena de equivalencias. No conviene hacerlos antes de
enviar.

- **D1. Compromiso que exige acuerdo entre semillas o presupuestos.** Hoy, en
  espectros medidos, un compromiso de una sola corrida cambia con el
  presupuesto del optimizador en un tercio de los casos (66.8 % de acuerdo), y
  ST3 es estable entre semillas solo en el 68 %. Mejora: comprometerse solo si
  dos o más semillas, o el modo rápido y el completo, eligen el mismo circuito;
  si no, emitir un estado propio, por ejemplo `OptimizationDependent`. Costo:
  el doble de cómputo por espectro.
- **D2. Exactitud declarada que dependa de |Z| y de la frecuencia,** tomada de
  los estándares de la sesión, en lugar de un solo suelo de cadena para todas
  las redes. Requiere los datos de B1, punto 4.
- **D3. Modelo de error a partir de un modelo de medida** con réplicas, en la
  línea de Agarwal y Orazem, para estimar la estructura estocástica del error
  en vez de suponer ruido proporcional y leer la precisión de ε_KK.
- **D5. Exponente CPE fuera de rango tras el refit anidado.** `embeddings()`
  en `crates/eis-pipeline/src/candidates/nesting.rs` ensancha la caja de un
  elemento emparejado hasta `valor × BOX_MARGIN` (4), sin respetar el límite
  físico n ≤ 1 que sí respeta `null_values`. En el test 7, 13 de 33
  selecciones tienen n > 1 (N5_S1: 2.13; N6_S3: 4.0, en el borde). Ninguna
  es un compromiso, pero el ajuste queda certificado. Arreglo: recortar las
  cajas de exponentes a (0.05, 1] también en el camino emparejado.
- **D6. Escalera de recubrimiento con capacitores ideales.** La biblioteca
  tiene `R0-p(C1,R1-p(R2,C2))` solo con CPE, así que en M9 panel a no se ajusta
  y gana su forma equivalente de dos arcos. Agregarla al nivel de capacitor
  ideal.
- **D7. Consenso de semillas como opción** (`--seed-consensus`): comprometerse
  solo con el circuito elegido por más de la mitad de las corridas. En ST3
  habría conservado 11 de 12 compromisos de la semilla 42. Variante de D1.
- **D8. Reequivalencia tras D5–D7:** cada cambio obliga a recorrer de nuevo la
  cadena de equivalencias (corpus, reservados, test 7) antes de usarlo en un
  artículo.
- **D4. Informar siempre las dos selecciones,** con la exactitud por defecto y
  con la de la regla, e indicar si coinciden. El test 8 mide como objetivo
  secundario si ese acuerdo predice el acierto; si lo predice, pasa al informe.

### D9. Artefactos de cadena sobre elementos distribuidos

En M9 pasado por la cadena medida (fixture S1), el motor por defecto se compromete con una escalera de CPE en lugar de difusión o de redes CPE anidadas (19/108 y 49/113), y la regla de suelo de ruido lo empeora (37/168 y 85/180). Opciones: precisión dependiente de f y |Z| (D-limitación a(f,|Z|)), o exigir que el arco agregado explique más que el error de cadena declarado antes de comprometerse. Evidencia: `paper/evidence/engine/m9_noise.json`.

## E. Experimentos de laboratorio (revisión 2026-12-11)

- **E1. Resistencias y componentes con LCR a cuatro hilos** (amplía A2):
  confirma o descarta la hipótesis de dos hilos para los desvíos de 0.4–1.7 Ω
  y fija el valor de referencia de la resistencia en serie que hoy acepta la
  regla de clase.
- **E2. Sesiones con estándares al inicio y al final,** incluidos estándares de
  pocos ohms, para que el suelo de cadena cubra |Z| bajo (N5 y N1_1 a 0.9 Ω en
  100 kHz) y para D2.
- **E3. Ferri/ferrocianuro hasta 10 mHz,** con réplicas, para que la cola de
  difusión entre en la banda y probar Q5 de nuevo.
- **E4. Registro en OSF** del protocolo de B1 antes de medir, en lugar de un
  commit del repositorio propio.
- **E5. Especificación de exactitud del TEQ4Z** (contorno |Z|–frecuencia),
  pedida al fabricante, para citarla junto al 0.3 % por defecto.

## Al final: administración

Roles CRediT confirmados por cada autor, ORCID de todos, DOI de Zenodo del
software (release de GitHub al final) y revisores sugeridos con sus
afiliaciones actuales. Eduardo Mayo Yanes figura como "Independent
researcher". El potenciostato se nombra solo como TEQ4Z, sin fabricante ni
conflicto de interés declarado (decisión del 2026-12-14).
