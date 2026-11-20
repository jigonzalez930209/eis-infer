# Test 7 — guía de laboratorio: dummy cells con la cadena de medida caracterizada

**Estado:** plan de medición. El protocolo sellado (`PROTOCOL.md`) se congela
**después** de recibir los archivos y **antes** de correr cualquier motor.

## Objetivo

Comprobar si el motor nombra la red efectiva que mide el potenciostato
(componentes construidos + cables + instrumento) y si los valores ajustados
coinciden con los medidos de forma independiente. El test 6 no pudo
responderlo: no había valores nominales y el arco de `p(r1,c1)` quedaba fuera
de la banda medida.

## 1. Componentes

* Resistencias de película metálica, 1 % (mejor 0,1 %).
* Capacitores de film (polipropileno o poliéster). **No** electrolíticos ni
  cerámicos X7R: tienen pérdidas y dependencia de tensión y el motor los ve
  como CPE.
* Medir **cada componente antes de montar**: con LCR a 100 Hz y 1 kHz (R, C y
  factor de pérdidas D); si no hay LCR, multímetro (R y modo capacitancia),
  anotando en `notes` la exactitud del multímetro en ese rango (del manual:
  ±(x % + n dígitos), no solo el último dígito) y dejando D vacío.
* Medir además **cada componente solo con el potenciostato** (§3), con la misma
  configuración: da R, C y las pérdidas con el mismo instrumento que las redes.
* Etiquetar cada pieza (R1a, C2b, …) y no cambiarla de red.

## 2. Redes

Frecuencias características entre 10 Hz y 20 kHz, al menos una década dentro
de la banda por cada lado.

| red | circuito | valores | arco(s) | gate |
| --- | --- | --- | --- | --- |
| N1 RC serie | `R0-C1` | 10 kΩ, 1 µF (no hubo 10 µF; misma constante de tiempo que 1 kΩ, 10 µF) | 16 Hz | sí |
| N2 RC paralelo | `p(R1,C1)` | 10 kΩ, 100 nF | 159 Hz | sí |
| N3 Randles | `R0-p(R1,C1)` | 100 Ω; 1 kΩ, 1 µF | 159 Hz (= D1 de la literatura) | sí |
| N4 dos arcos separados | `R0-p(R1,C1)-p(R2,C2)` | 100 Ω; 1 kΩ, 100 nF; 10 kΩ, 1 µF | 1,6 kHz y 16 Hz | sí |
| N5 Beaunier | `p(C1,R1-p(R2,C2))` | 10 nF; 1 kΩ; 10 kΩ, 1 µF | ~16 kHz y ~16 Hz | sí |
| N6 Randles alto | `R0-p(R1,C1)` | 100 Ω; 1 kΩ, 100 nF (el primer arco de N4) | 1,6 kHz | no (secundario) |
| N7 caso difícil | `R0-p(R1,C1)-p(R2,C2)` | 100 Ω; 10 kΩ, 1 µF; 10 kΩ, 100 nF | 16 Hz y 159 Hz (una década, arcos iguales) | no (secundario) |

## 3. Caracterización de la cadena de medida

* **Cortocircuito:** cables unidos en la pinza, donde va la celda → R e
  inductancia de los cables.
* **Abierto:** cables sin carga → capacitancia parásita.
* **Resistencias de precisión** 100 Ω, 1 kΩ, 10 kΩ y 100 kΩ (0,1 %) → error del
  instrumento en |Z| y fase según frecuencia y rango. Si no hay de 0,1 %, usar
  las de film metálico medidas y anotarlo.
* **Componentes solos** (`comp`): un barrido de cada R y cada C de las redes,
  solo, con la configuración de §4 → valor de referencia con el mismo
  instrumento (C y D a 1 kHz), mejor que el multímetro para el gate T4.
* **Repetición sin desconectar** (`repeat`): en cada red, un segundo barrido
  inmediatamente después de la réplica 1, sin tocar nada → ruido aleatorio
  real del equipo en cada frecuencia (se compara con el perfil de error que
  estima el motor, sin ajustar nada).

## 4. Configuración (fija para todas las mediciones)

* 100 kHz → 0,1 Hz, 10 puntos por década.
* 10 mV rms, 0 V DC.
* Misma conexión (2 o 4 hilos, anotarla), mismos cables, lo más cortos
  posible; jaula de Faraday si hay.
* Rango de corriente fijo o automático, anotado.

**Réplicas:** 3 por red (N1–N7), desconectando y reconectando entre réplicas,
más 1 repetición sin desconectar por red; 1 por cada medición de la cadena y
por cada componente solo. Total ≈ 45 barridos.

## 5. Registro

* Nombre de archivo: `N3_rep1.teq4Z`, `N3_rep1_repeat.teq4Z` (red `repeat`),
  `short_rep1.teq4Z`, `open_rep1.teq4Z`, `Rprec_1k_rep1.teq4Z`,
  `comp_C1a.teq4Z` (red `comp`, `components` = `C1a`), …
* Completar `metadata.csv` (plantilla en esta carpeta), una fila por archivo.
* Copiar los archivos exportados sin editar a `datasets/<fecha>/` junto con
  `metadata.csv`.

## 6. Reglas del sellado

1. **Ningún archivo pasa por el motor antes del sellado**, ni para mirar el
   Nyquist con nuestro software.
2. Se registran los SHA-256 de los archivos, se escribe `PROTOCOL.md` con los
   gates, se commitea y se hace push; después se fijan los binarios (segundo
   commit) y se abre una sola vez.
3. Gates propuestos (motor del paper, 11 semillas, modo full, sin split):
   * **T1:** Top-1 = red efectiva en ≥ 75 % de los espectros de N1–N5;
   * **T2:** red construida en el raw Top-5 en ≥ 90 %;
   * **T3:** ningún `Resolved` sobre una red equivocada;
   * **T4:** donde el Top-1 acierta, cada R dentro del 2 % y cada C dentro del
     5 % del valor medido con LCR, y la inductancia en serie del mismo orden que
     la del cortocircuito.
   La "red efectiva" es la red construida aceptando una forma
   respuesta-equivalente, la inductancia de los cables y un capacitor con
   pérdidas (definición de `scripts/fastsuite/physical_set.py`, la de los tests 5
   y 6). Las mediciones de la cadena no entran en ningún gate: dan los valores
   de referencia de los cables y el error del instrumento.
