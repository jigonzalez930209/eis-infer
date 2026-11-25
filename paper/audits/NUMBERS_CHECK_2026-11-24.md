# Revisión de números — 2026-11-24

Motor congelado `1dda2ea`. Revisión de `MANUSCRIPT.md`, `SUPPLEMENT.md`, `results_registry.json`, la evidencia de `paper/evidence/frozen-engine/` y `paper/submission/`.

## Verificado (sin cambios)

- Las 62 entradas del registro coinciden con sus fuentes en la evidencia (punteros JSON). También coinciden las tasas k/n, los IC de Wilson del 95 % y las diferencias reservado − control.
- S3: estratos 52+122+52+52+52 = 330; los consistentes son 278 (todos menos drift); in-library 200 y out-of-library 78.
- M9: 210+212 = 422; fallos del panel a 30 = 24+5+1; panel b 28 = 20+8.
- E1: la Tabla S5 suma 80/77/80 y 49/3/17; 2484 s ≈ 41 min.
- Test 7: 33 = 11×3, 15 = 5×3, 18 = 6×3. La Tabla S7 da clase 8/15 y top-5 13/15; N4, N7 y N9 coinciden en las tres corridas.
- Tabla S4: columnas 150 / 150 / 60 / 798; 4 / 22 / 21 / 31 datasets.
- Tabla S6, sin BatteryDEV: 709 / 616 / 120 / 750 / 658 / 121, igual que el registro. BatteryDEV: 18/80 = 22.5 % y 33/80 = 41.2 %.
- Tabla S8: rangos 0.71–11.96 % y fase máxima 11.73°, lo que coincide con "0.7–12 %" y "12°".
- S9: 32 062 + 28 319 + 81 512 = 141 893, y 141 893 + 798 = 142 691 (`data_availability.md`). DataInvalid 5612/32 062 = 17.5 %; BatteryDEV 99.9 % y 23.8 %.
- Highlights, carta de presentación y resumen gráfico: coherentes con el registro.

## Pendiente

1. **[Error] `SUPPLEMENT.md:121`** — cambiar "On 33 spectra the plausibility filter…" por **"On 31 spectra…"**. Comprobación: 80 − 49 = 31; en `e1_rows.json` hay 31 filas con `autoeis = None` (S3 19, M9a 3, M9b 9).
2. **[Redacción] `MANUSCRIPT.md:139`** — "On the 709 reserved spectra of measured datasets" debe decir algo como "On the 709 reserved spectra of the measured datasets present in the development control". Los reservados medidos son 718 (798 − 80 de BatteryDEV); 9 pertenecen a datasets sin control.
3. **[Pie de tabla] Tabla S6 (`SUPPLEMENT.md:138`)** — agregar que la tabla cubre los 26 datasets con control (789 espectros reservados). Quedan fuera 9 espectros de 5 datasets sin control: `carbon-microelectrode-eis` (1), `corrosion-bayesian` (3), `impedance-mixed` (3), `microneedle-eis` (1) y `thermo-electrochemical-cell` (1).
4. **[Cosmético] `SUPPLEMENT.md`** — la sección S9 (línea 238) aparece antes que S8 (línea 242). Reordenar o renumerar, y revisar las referencias cruzadas a "S9" en el manuscrito.
5. Después de 1–4: regenerar `MANUSCRIPT.pdf`, `SUPPLEMENT.pdf` y `EIS-INFER-complete.pdf`.

## Nota

`paper/audits/CLAIM_MATRIX.md`, `DENOMINATORS.md`, `PENDING_RECOMPUTE.md` y los demás archivos de auditoría son del 2026-11-11, anteriores al motor congelado. No reflejan los números actuales y no forman parte del envío. Conviene marcarlos como históricos o actualizarlos.
