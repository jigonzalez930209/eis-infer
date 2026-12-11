# Debilidades conocidas del paper — análisis interno, 2026-11-25

Debilidades del paper identificadas por los autores, de la más grave a la menos grave: en qué consiste, por qué importa y cómo se mejora.

Estado (2026-11-25):
- P1 hecho: el 33/33 se mantiene para k entre 2 y 7 y dejando fuera cada red; las redes LC siguen con compromisos equivocados a k = 3 (Sección S10).
- P2 hecho: AutoEIS en los 40 circuitos que puede expresar (37 frente a 3) y línea base AICc con impedance.py (60/80 frente a 77/80).
- P3 hecho: S3R, semilla 348790058: 163/200, compromisos 83/89 correctos, falsa certeza fuera de biblioteca 9/78 (11.5 %, por encima del 10 %).
- P6 hecho: riesgo-cobertura en S3R (motor 98 compromisos con 15 equivocados; regla ingenua con ΔAICc ≥ 4: 56 con 23) y ventana de 2 a 10. Sensibilidad en S3R (2026-11-27): con el piso de ĉ en 0.1 y 0.4 y el factor de identificabilidad en 0.25 y 1.0, el top-1 queda en 163/200 y la precisión entre 0.930 y 0.940; la ventana de parsimonia 2/4/16 da 152/158/165; falsa certeza fuera de biblioteca 9/78 en todas las variantes (S10).
- Debilidad 12 hecha: el motor del paper repite los 33 espectros × 11 semillas del test 7; 726/726 informes idénticos salvo tiempos (`paper/evidence/equivalence/test7-diff.json`).
- Debilidad 13 hecha: los 32 062 espectros medidos se corrieron de nuevo en modo completo (1 024 arranques). Estados de selección 32.6 % frente a 32.8 % en modo rápido; validez y Lin-KK idénticos en todos; el circuito comprometido coincide en 66.8 % de los casos en que ambos modos se comprometen (`paper/evidence/equivalence/quick-vs-full.json`, S10).
- Debilidad 17 hecha: con umbrales de Lin-KK 5–20 %, F 7.5–60 y deriva 1.25–5 %, `DataInvalid` va de 12.7 % a 22.1 %; la proporción depende sobre todo de la regla de deriva. Los 163 restantes del 17.5 % son rechazos del control de calidad (`paper/evidence/engine/validity-sensitivity.json`).
- Test 8P (2026-11-28, ciego, datos públicos registrados antes de descargar): regla sin cambios, clase construida en 390/390 barridos RC, 0 compromisos equivocados; falla Q5 (Warburg 0/3 en ferri/ferrocianuro, exactitud declarada 18–43 %). Inductores y CPE no tienen datos públicos: quedan para el test 8 de laboratorio (S7, Tabla S12).
- P4/P5: protocolos en `paper/protocols/test-8/`; requieren laboratorio.
- Revisión final de texto (2026-12-04): 33/33 marcado post hoc en highlights y resumen gráfico y fuera del abstract; test 8P acotado (388 barridos de un solo equipo, 278/390 en el mínimo del 1 %, 19/393 compromisos); compromisos estables reportados aparte (1185 de 10 502 en el corpus medido) y dependencia del optimizador como límite; AutoEIS con CPE en lugar de C (6/80), ejemplos en la Tabla S5b y línea base AICc (60/80) en el texto principal; control de reservados por orden de archivo y desvío de BatteryDEV como incumplimiento del plan; regla de piso de ruido descrita como precisión, no exactitud; amplitud de 50 mV rms leída de las exportaciones TEQ4Z; 12 % de |Z| corregido a 6 % (estándares de 1 kΩ a 99.7 kΩ).

- Revisión interna JES (2026-12-11): debilidad 7 (class match generoso) acotada con conteos estrictos junto a cada resultado; debilidad 8 (calibración) con los tres suelos de fixture y la limitación de |Z| bajo; debilidad 4 con forma reducida y ablación; debilidad 19 contada en todas las corridas (67/1203, 2 compromisos, ambos sintéticos). M9 a través de la cadena medida: compromisos de clase equivocada (19/108 y 49/113 por defecto, 37/168 y 85/180 con la regla de suelo de ruido), casi todos difusión o CPE anidados; nueva debilidad declarada en la Discusión (noveno límite) y en S10. El arreglo del motor sigue en D5–D9 del ROADMAP y los experimentos en E1–E5.

## Debilidades mayores (las más graves)

### 1. El resultado de 33/33 es post hoc y está en el abstract y en los highlights
**La debilidad:** "El test prospectivo falló (8/15). Después ajustaron una regla, la exactitud declarada al suelo de cadena o 3 × ε_KK, sobre los mismos 33 espectros, y la presentan como resultado principal."

**Por qué importa:**
- El factor 3 se eligió después de ver que el cociente máximo en esos mismos espectros era 1.9.
- El suelo de cadena es 7.2 % y la ventana en la que todo coincide empieza justo en 7 %.
- Se puede leer como un parámetro ajustado sobre los datos de prueba, aunque el paper lo declare exploratorio. Que figure en el abstract y en el resumen gráfico agrava la impresión.

**Cómo mejorar:**
- **Lo mejor:** un test prospectivo nuevo antes de enviar. Redes nuevas, estándares medidos al inicio y al final de cada sesión, y la regla con su factor 3 fijada por escrito antes. Convierte la debilidad principal en la fortaleza principal.
- **Si no hay tiempo:**
  - Bajar el 33/33 del abstract a una frase subordinada ("an exploratory reanalysis suggests…") y sacarlo de los highlights.
  - Mostrar que el factor 3 no se ajustó para dar 33/33: una sensibilidad con factores de 2 a 5 y una validación dejando fuera una red por vez.
  - Darle más peso a los barridos independientes del ajuste: L1–L3 (8/10) y públicos (10/11).

### 2. La exactitud declarada es una perilla que decide el resultado
**La debilidad:** "Con a = 0 el motor acierta en M9 y falla en las celdas. Con a = 3·ε_KK acierta en las celdas y baja en M9 de 210 a 148. ¿Cómo sabe el usuario en qué régimen está?"

**Por qué importa:** la Tabla 1 depende de saber si un espectro es "model-generated" o "measured". En un espectro medido real con CPE o difusión genuinos, la regla esconde esa estructura, y el paper lo admite. Entonces la regla funciona en dummy cells, que es justo donde se conoce la respuesta, y es dañina justo donde está el interés electroquímico.

**Cómo mejorar:**
- Probar la regla en sistemas medidos con estructura conocida y no trivial, por ejemplo ferro/ferricianuro sobre Au (Randles con Warburg) o un recubrimiento conocido. Así se ve si borra difusión real.
- Que el informe muestre siempre las dos selecciones, con a = 0.3 % y con a de la regla, y diga si coinciden. Eso convierte la perilla en información.
- Formular explícitamente el compromiso: la regla elige la estructura mínima que el instrumento garantiza, no la verdadera.

### 3. En los datos medidos no hay verdad, y la partición reservada no mide exactitud
**La debilidad:** "Cobertura y tasa de selection states no dicen si el circuito es correcto. La partición reservada solo muestra que el motor se comporta igual en espectros vistos y no vistos."

**Por qué importa:**
- El abstract dice "behaved as on development spectra", que es cierto pero débil. Un lector puede tomarlo como validación.
- Además, el único desvío grande (BatteryDEV, −18.8 puntos) supera la regla de 10 puntos del plan y se explica a posteriori.

**Cómo mejorar:**
- Llamarlo explícitamente "test de sobreajuste, no de exactitud" en Métodos y en el abstract.
- Tratar el desvío de BatteryDEV como incumplimiento del plan y proponer la corrección en un test futuro, por ejemplo un control muestreado por hash igual que los reservados. Que no quede como algo explicado.

### 4. La comparación con AutoEIS es desigual
**La debilidad:**
- La mitad de la muestra (S3) se generó con la biblioteca y las ecuaciones del propio motor.
- AutoEIS no tiene elementos distribuidos, y sin embargo se cuenta "exact topology" sobre circuitos con W, Wo, Ws y G, que nunca puede acertar.
- Se usó una sola configuración por defecto.
- En 31 de 80 espectros AutoEIS no devolvió nada por su filtro.
- Los tiempos no son comparables: modo, hardware y presupuesto distintos.

**Por qué importa:** el 77 frente a 3 es llamativo y va en el resumen gráfico. Se puede leer como una comparación sesgada.

**Cómo mejorar:**
- Métrica principal a nivel de clase, o restringida a los espectros que AutoEIS puede expresar (R, C, CPE, L). Hay que reportar ese subconjunto.
- Una segunda configuración de AutoEIS con más iteraciones, o con el filtro desactivado.
- Agregar una línea base simple, por ejemplo impedance.py o pyimpspec ajustando los mismos candidatos y eligiendo por AICc, para separar el aporte del ranking del aporte de la búsqueda.
- Sacar el 77 frente a 3 del resumen gráfico o acompañarlo con la cifra por clase.

### 5. Los conjuntos de desarrollo se usan como evidencia
**La debilidad:** "La ventana de soporte se calibró en S3 y el 66/70 se reporta en S3. Es una estimación dentro de la muestra."

**Por qué importa:** el paper lo declara, pero los números de S3 son los que encabezan el abstract.

**Cómo mejorar:**
- Generar un S3 nuevo con otra semilla, sin volver a calibrar nada, y reportarlo. Es barato y elimina la debilidad.
- Como alternativa, validación cruzada de la ventana de soporte.

## Debilidades metodológicas

### 6. El criterio estadístico es ad hoc
**La debilidad:**
- El ĉ sale de los cambios de signo de los residuos Lin-KK, con fórmula AR(1) y piso de 0.2.
- Se mezcla QAICc con n nominal.
- El ruido proporcional se supone, no se mide.
- La identificabilidad "dentro de un factor 2" es arbitraria y el perfil usa 2N nominal, que es permisivo.
- La ventana de parsimonia de 8 es declarada, no justificada.

**Por qué importa:** en la línea de Orazem (modelo de medida, estructura del error) la pregunta natural es por qué no se estima la varianza con el modelo de medida.

**Cómo mejorar:**
- Un estudio de simulación de calibración: ¿con qué frecuencia el conjunto de soporte contiene el circuito verdadero, según el nivel de ruido y la correlación?
- Sensibilidad de los resultados principales al piso de ĉ, a la ventana de 8 y al factor 2.
- Citar y discutir el modelo de error de Orazem como alternativa.

### 7. La definición de "class match" es generosa
**La debilidad:** "Se acepta una L en serie y un CPE en lugar de C. La topología canónica en el test prospectivo fue 2/15."

**Por qué importa:** está prerregistrada, lo que ayuda, pero la diferencia entre 8/15 y 2/15 muestra que la tolerancia hace mucho trabajo.

**Cómo mejorar:** reportar la topología canónica con el mismo peso en tablas y figuras, y justificar las dos tolerancias con la medición de la cadena (Tabla S9).

### 8. La calibración tiene decisiones discutibles
**La debilidad:**
- Se descartan las resistencias de 11.4 Ω y 100.6 Ω "porque se desvían".
- El suelo de cadena lo fija el peor estándar (99.7 kΩ, por encima de 30 kHz) y se aplica a todas las redes, sea cual sea su rango de impedancia.
- Los estándares se midieron en una sola sesión, el día anterior a parte de las redes.

**Por qué importa:** descartar estándares que no encajan parece elegir datos a conveniencia, y una exactitud única para todos los rangos es físicamente tosca.

**Cómo mejorar:**
- Medir esas resistencias con un multímetro o LCR independiente. Si su valor real explica el 10 % y el 1.7 %, el descarte queda justificado con datos.
- Proponer una exactitud que dependa de |Z| y de la frecuencia.
- Repetir los estándares en cada sesión.

### 9. El tamaño y el alcance del test físico son chicos
**La debilidad:**
- 15 espectros con criterio de aceptación, 5 redes y un solo instrumento. El IC de Q1 va de 30 a 75 %.
- Solo redes RC; en las LC la regla hizo 3 de 7 compromisos equivocados.
- Faltan amplitud, cableado y temperatura, y los componentes no se verificaron con un medidor independiente.

**Por qué importa:** la afirmación de seguridad ("no se compromete con un circuito equivocado") se debilita con 3/7 en LC.

**Cómo mejorar:**
- Más redes, incluidas CPE físicos (por ejemplo, electrodos porosos de referencia) y difusión.
- Un segundo potenciostato.
- Registrar los metadatos completos.
- Poner el resultado de LC en el abstract como límite. Hoy está solo en Discusión.

### 10. La abstención no se evalúa como tal
**La debilidad:** "El paper se presenta como selective prediction pero no muestra la curva de riesgo frente a cobertura. En datos medidos el motor se compromete en solo el 16–33 % de los casos. ¿Qué gana el usuario en el resto?"

**Cómo mejorar:**
- Curva de riesgo-cobertura en S3 y M9, comparada con una abstención ingenua (por ejemplo, umbral de ΔAICc).
- Un ejemplo trabajado de un informe que se abstiene y lo que el analista hace con él.

## Debilidades de transparencia y reproducibilidad

### 11. El sellado no es verificable
**La debilidad:** "Los protocolos son commits del propio repositorio, no depositados en un tercero."

**Por qué importa:** si el repo de publicación es de un solo commit, los hashes `afeb446`, `0905fab` y `2fdd4a0` que cita S7 dejan de existir para el lector. La debilidad empeora.

**Cómo mejorar:**
- Publicar el repo con historial completo, o al menos un tag firmado de esos commits.
- Citar en S7 los SHA-256 de los manifiestos, que sí se pueden verificar.
- Para el próximo test prospectivo, depositar el protocolo en OSF o Zenodo antes de medir.

### 12. Un motor distinto del que corrió el test prospectivo
**La debilidad:** "Las evaluaciones prospectivas corrieron con 1dda2ea y el paper reporta be536a4."

**Por qué importa poco:** la equivalencia está documentada en las 141 893 corridas del corpus, pero conviene tener la prueba.

**Cómo mejorar:** mencionar en una línea que `corpus-diff.json` compara informe por informe e incluye los espectros del test 7. Si no los incluye, agregarlos.

### 13. El corpus completo se corrió en modo rápido
**La debilidad:** "Las cifras de cobertura del corpus completo vienen de 32 arranques, no de 1 024."

**Cómo mejorar:** comparar el modo rápido con el completo en una submuestra y reportar el acuerdo.

## Debilidades menores (de forma)

14. **Novedad poco delimitada.** AICc, inferencia multimodelo y Lin-KK ya existen. Conviene una lista explícita de contribuciones: abstención con motivo, ranking con ĉ común y exactitud declarada leída de la medición.
15. **Lenguaje valorativo.** Frases como "accurate and honest about its abstentions" en las conclusiones son subjetivas. Mejor una afirmación medible.
16. **Densidad.** Hay muchos conjuntos (S3, M9, M3, U3, ST3, PH, E1 y dummy cells) y muchas siglas. JES puede pedir acortar o mover material al suplemento. Un diagrama de qué conjunto responde qué pregunta ayudaría.
17. **DataInvalid.** El 17.5 % del corpus medido queda marcado como `DataInvalid`. Cabe preguntar si Lin-KK es demasiado estricto. Hace falta una sensibilidad del umbral.
18. **Tiempos.** 6.8 s frente a 2484 s se midieron con hilos y presupuestos distintos. Hay que reportar el hardware y el número de núcleos, o comparar con el mismo presupuesto.

19. **Exponente CPE mayor que 1.** El refit anidado ensancha las cajas por un factor 4 y deja que el exponente de un CPE pase de 1 (2.13 en N5_S1, figura 4; 13 de 33 selecciones del test 7). Ninguno de esos informes es un compromiso. S3 lo describe; el arreglo del motor es D5 del ROADMAP.

## Qué haría primero

| prioridad | acción | costo | debilidades que resuelve |
|---|---|---|---|
| 1 | Bajar el 33/33 en el abstract y los highlights y reformular la regla como hipótesis; sensibilidad del factor 2–5 | bajo, solo texto y una corrida | 1, 2 |
| 2 | Métrica de AutoEIS por clase y en el subconjunto que puede expresar, más una línea base AICc simple | medio | 4 |
| 3 | S3 nuevo con otra semilla y sin recalibrar | bajo | 5 |
| 4 | Medir las resistencias descartadas con LCR y registrar los metadatos del laboratorio | bajo, de laboratorio | 8, 9 |
| 5 | Test prospectivo nuevo con la regla fijada antes y el protocolo depositado en OSF | alto, pero es el cambio decisivo | 1, 2, 9, 11 |
| 6 | Curva de riesgo-cobertura y sensibilidad de ĉ y de las ventanas | medio | 6, 10 |

Las acciones 1 y 3 se pueden hacer ya y reducen mucho el riesgo de rechazo. La 5 es la que transforma el paper: el fallo prospectivo seguido de un éxito prospectivo con la regla fijada de antemano pasa a ser la historia central y deja de ser una debilidad.

