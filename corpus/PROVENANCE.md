# Provenance and transformation

This dataset contains the **normalized output** used by the engine, not the
raw source archives. Every bank was read with the adapter recorded below;
the adapter maps the source columns to `id,label,frequency_hz,z_re,z_im`,
applies the documented sign convention, sorts frequencies within each
spectrum and drops non-finite points. The exact bank-specific notes are in
each `manifest.json`.

| sector | bank | spectra | source | DOI / URL | adapter |
| --- | --- | ---: | --- | --- | --- |
| batteries | `batterydev-all` | 9,327 | BatteryDEV/QuantumScape (data/real/batterydev, fetched by scripts/fetch-batterydev.sh) |  | `scripts/fetch-batterydev.sh` |
| batteries | `batterydev-unlabeled` | 18,568 | BatteryDEV/AutoECM unlabeled_data.csv (18 568 real spectra, no labels; the generator's semi-supervised complement) |  | `scripts/adapters/batterydev_unlabeled.py` |
| batteries | `batterydev500` | 504 | BatteryDEV/QuantumScape (data/real/batterydev, fetched by scripts/fetch-batterydev.sh) |  | `scripts/batterydev_bank.py` |
| batteries | `buchicchio` | 240 | Mendeley 10.17632/mbv3bx847g.3 (Buchicchio et al., ICR18650-26J multi-sine EIS, 4 cells x 10 SoC x 6 reps) | [10.17632/mbv3bx847g.3](https://doi.org/10.17632/mbv3bx847g.3) | `scripts/adapters/buchicchio.py` |
| batteries | `buchicchio-allsoc` | 130 | Mendeley 10.17632/ch3sydbbrg.2 (Buchicchio companion: 13 cells, EIS at all SoC; same instrument grid as mbv3bx847g) | [10.17632/ch3sydbbrg.2](https://doi.org/10.17632/ch3sydbbrg.2) | `scripts/adapters/buchicchio_allsoc.py` |
| batteries | `galeotti-lipo` | 549 | Mendeley 10.17632/stcppt2r68.1 (Galeotti et al., LiPo LP-503562-IS-3, 5 cells x aging cycles x 11 SoC; EIS + ECM fits) | [10.17632/stcppt2r68.1](https://doi.org/10.17632/stcppt2r68.1) | `scripts/adapters/galeotti_lipo.py` |
| batteries | `leonardi-18650q` | 500 | Mendeley 10.17632/g7ncmhrcrz.2 (Leonardi et al., INR18650-30Q, 8 cells, EIS + 9-parameter fits + LAM/LLI/CL degradation modes) | [10.17632/g7ncmhrcrz.2](https://doi.org/10.17632/g7ncmhrcrz.2) | `scripts/adapters/leonardi_18650q.py` |
| batteries | `lg3500-cathode-eis` | 72 | Zenodo 10.5281/zenodo.15536917 (INR18650-LG-3500-MJ1 cathode, raw EIS per condition) | [10.5281/zenodo.15536917](https://doi.org/10.5281/zenodo.15536917) | `scripts/adapters/lg3500_cathode.py` |
| batteries | `liion-100kcycles` | 1,197 | Figshare 10.6084/m9.figshare.32787192 (lithium-ion capacitor EIS: Capxx / Vinatech / Eaton x SOH x SOC, LIC_Dataset.mat v7.3) | [10.6084/m9.figshare.32787192](https://doi.org/10.6084/m9.figshare.32787192) | `scripts/adapters/liion_100kcycles.py` |
| batteries | `multistage-aging` | 360 | Mendeley 10.17632/mn9fb7xdx6.3 (multi-stage aging of various commercial cells; EIS per SOH/temperature/SOC) | [10.17632/mn9fb7xdx6.3](https://doi.org/10.17632/mn9fb7xdx6.3) | `scripts/adapters/multistage_aging.py` |
| batteries | `mustafa-lfp` | 440 | Mendeley 10.17632/cb887gkmxw.2 (Mustafa et al., LFP IFR14500, 11 cells x 10-90 % SoC, Hioki EIS) | [10.17632/cb887gkmxw.2](https://doi.org/10.17632/cb887gkmxw.2) | `scripts/adapters/mustafa_lfp.py` |
| batteries | `nasa-pcoe` | 1,956 | NASA PCoE Battery Data Set (BatteryAgingARC lots; EIS 0.1 Hz-5 kHz, 48 points per sweep) |  | `scripts/adapters/nasa_pcoe.py` |
| batteries | `nrel-capacity-eis` | 402 | GitHub NatLabRockies/battery_capacity_from_eis (NREL/DENSO: EIS at varying T and SoC; 402 Denso measurements with published fits) |  | `scripts/adapters/nrel_capacity_eis.py` |
| batteries | `wisconsin-panasonic` | 58 | Mendeley 10.17632/wykht8y7tg.1 (Panasonic NCR18650PF, EIS characterisation per aging test at -20..10 degC) | [10.17632/wykht8y7tg.1](https://doi.org/10.17632/wykht8y7tg.1) | `scripts/adapters/wisconsin_eis.py` |
| batteries | `zenodo-21700-eis` | 54 | Zenodo 10.5281/zenodo.15422339 (54 x 21700 NMC811 cells, EIS at 30 % SoC, Keysight Scienlab, CC-BY) | [10.5281/zenodo.15422339](https://doi.org/10.5281/zenodo.15422339) | `scripts/adapters/zenodo_21700_eis.py` |
| batteries | `zhu-zenodo` | 19,597 | Zenodo 10.5281/zenodo.3633835 (aging EIS, 88 files x ~250-310 sweeps x 60 frequencies; unlabeled) | [10.5281/zenodo.3633835](https://doi.org/10.5281/zenodo.3633835) | `scripts/adapters/zhu_zenodo.py` |
| biointerfaces-tissue | `neural-electrode-eis` | 1,133 | Zenodo 10.5281/zenodo.11624656 (in-vivo and in-vitro EIS of implantable neural electrodes) | [10.5281/zenodo.11624656](https://doi.org/10.5281/zenodo.11624656) | `scripts/adapters/neural_electrode_eis.py` |
| biointerfaces-tissue | `organ-on-chip` | 90 | Zenodo 10.5281/zenodo.17085953 (organ-on-chip tissue-barrier CPE toolkit; ZView ASCII EIS) | [10.5281/zenodo.17085953](https://doi.org/10.5281/zenodo.17085953) | `scripts/adapters/organ_on_chip.py` |
| biointerfaces-tissue | `tissue-bioimpedance` | 21 | Zenodo 10.5281/zenodo.20408128 (in-vivo tissue bioimpedance; nine spot frequencies per sweep) | [10.5281/zenodo.20408128](https://doi.org/10.5281/zenodo.20408128) | `scripts/adapters/tissue_bioimpedance.py` |
| biosensors | `ammonia-gas-sensor` | 80 | Zenodo 10.5281/zenodo.20341379 (Fe3O4@MoS2/MoO3/rGO nanocomposite ammonia gas sensor; EIS at 100 C under N2/NH3/synthetic air) | [10.5281/zenodo.20341379](https://doi.org/10.5281/zenodo.20341379) | `scripts/adapters/ammonia_gas_sensor.py` |
| biosensors | `candida-aptasensor` | 945 | Figshare 10.6084/m9.figshare.30986587 (impedimetric aptasensor for Candida albicans; VersaStudio EIS exports) | [10.6084/m9.figshare.30986587](https://doi.org/10.6084/m9.figshare.30986587) | `scripts/adapters/candida_aptasensor.py` |
| biosensors | `cavallaro-pathogens` | 84 | Zenodo 10.5281/zenodo.10719208 (Listeria / E. coli electrochemical sensor calibration; VersaStudio exports) | [10.5281/zenodo.10719208](https://doi.org/10.5281/zenodo.10719208) | `scripts/adapters/cavallaro_pathogens.py` |
| biosensors | `jaric-mmp2` | 84 | Zenodo 10.5281/zenodo.13857064 (MMP-2 aptasensor on graphene IDE; Eurosensors 2023 / Talanta 2024 exports) | [10.5281/zenodo.13857064](https://doi.org/10.5281/zenodo.13857064) | `scripts/adapters/jaric_mmp2.py` |
| biosensors | `kana-aptasensor` | 3 | Zenodo 10.5281/zenodo.15128334 (kanamycin aptasensor; impedance spectroscopy before/after immobilization and blocking) | [10.5281/zenodo.15128334](https://doi.org/10.5281/zenodo.15128334) | `scripts/adapters/kana_aptasensor.py` |
| biosensors | `microneedle-eis` | 1 | Zenodo 10.5281/zenodo.13381456 (wearable microneedle graphene FET sensor; microneedle impedance spectrum) | [10.5281/zenodo.13381456](https://doi.org/10.5281/zenodo.13381456) | `scripts/adapters/microneedle_eis.py` |
| biosensors | `oect-il6` | 2 | Zenodo 10.5281/zenodo.10053241 (OECT aptasensor for interleukin-6; electrode interface impedance) | [10.5281/zenodo.10053241](https://doi.org/10.5281/zenodo.10053241) | `scripts/adapters/oect_il6.py` |
| biosensors | `rgo-egt-immunosensor` | 3 | Zenodo 10.5281/zenodo.8138121 (reduced graphene oxide electrolyte-gated transistor immunosensor; EIS during functionalization) | [10.5281/zenodo.8138121](https://doi.org/10.5281/zenodo.8138121) | `scripts/adapters/rgo_egt_immunosensor.py` |
| biosensors | `skin-contact-impedance` | 16 | Zenodo 10.5281/zenodo.17691766 (skin contact impedance of MXene-based Ecoflex dry electrodes for sEMG) | [10.5281/zenodo.17691766](https://doi.org/10.5281/zenodo.17691766) | `scripts/adapters/skin_contact_impedance.py` |
| biosensors | `textrode-mxene` | 7 | Zenodo 10.5281/zenodo.17691812 (MXene-based Ecoflex dry electrodes; textrode EIS with reference textile electrode) | [10.5281/zenodo.17691812](https://doi.org/10.5281/zenodo.17691812) | `scripts/adapters/textrode_mxene.py` |
| biosensors | `tullii-p3ht` | 2 | Zenodo 10.5281/zenodo.3837333 (P3HT on flat/pillar ITO; organic biointerface EIS) | [10.5281/zenodo.3837333](https://doi.org/10.5281/zenodo.3837333) | `scripts/adapters/tullii_p3ht.py` |
| corrosion-coatings | `bronze-conservation` | 84 | Mendeley 10.17632/tkdg8wvw4h.1 (bronze conservation coatings, 3 years urban exposure; \|Z\|+phase table) | [10.17632/tkdg8wvw4h.1](https://doi.org/10.17632/tkdg8wvw4h.1) | `scripts/adapters/bronze_conservation.py` |
| corrosion-coatings | `cobalt-corrosion` | 13 | Figshare 10.1021/acsomega.6c01299.s001 (cobalt corrosion/electrolysis in NaCl; VersaSTAT4 potentiostatic EIS) | [10.1021/acsomega.6c01299.s001](https://doi.org/10.1021/acsomega.6c01299.s001) | `scripts/adapters/cobalt_corrosion.py` |
| corrosion-coatings | `copper-inhibitors` | 4 | Mendeley 10.17632/mj6jd2cp75.4 (copper in 1 M acid with gum-arabic/alginate inhibitors; CHI604D A.C. impedance) | [10.17632/mj6jd2cp75.4](https://doi.org/10.17632/mj6jd2cp75.4) | `scripts/adapters/copper_inhibitors.py` |
| corrosion-coatings | `corrosion-bayesian` | 3 | Zenodo 10.5281/zenodo.13351508 (three corrosion regimes, characteristic spectra; arXiv 2407.20297) | [10.5281/zenodo.13351508](https://doi.org/10.5281/zenodo.13351508) | `scripts/adapters/corrosion_bayesian.py` |
| corrosion-coatings | `corrosion-bayesian-sets` | 3,000 | Zenodo 10.5281/zenodo.13351508 (three canonical corrosion ECMs, 1 000 generated spectra each, 2 % noise) | [10.5281/zenodo.13351508](https://doi.org/10.5281/zenodo.13351508) | `scripts/adapters/corrosion_bayesian_sets.py` |
| corrosion-coatings | `gas-evolution-eis` | 4 | Zenodo 10.5281/zenodo.21890823 (physically motivated impedance expressions for EIS under gas evolution; experimental data) | [10.5281/zenodo.21890823](https://doi.org/10.5281/zenodo.21890823) | `scripts/adapters/gas_evolution_eis.py` |
| corrosion-coatings | `graphene-epoxy-corrosion` | 18 | Zenodo 10.5281/zenodo.4985780 (corrosion resistance of graphene/waterborne epoxy coatings; EIS per immersion time) | [10.5281/zenodo.4985780](https://doi.org/10.5281/zenodo.4985780) | `scripts/adapters/graphene_epoxy_corrosion.py` |
| corrosion-coatings | `siox-pdms` | 13 | Zenodo 10.5281/zenodo.18494794 (SiOx-CVD + PDMS coatings on AlSi10Mg; Zahner potentiostatic EIS, 0.1 M NaCl) | [10.5281/zenodo.18494794](https://doi.org/10.5281/zenodo.18494794) | `scripts/adapters/siox_pdms.py` |
| corrosion-coatings | `thermo-electrochemical-cell` | 1 | Zenodo 10.5281/zenodo.7467855 (impedance spectroscopy of a thermo-electrochemical cell; experimental + fit) | [10.5281/zenodo.7467855](https://doi.org/10.5281/zenodo.7467855) | `scripts/adapters/thermo_electrochemical_cell.py` |
| corrosion-coatings | `zr-alloys-14981665` | 6 | Zenodo 10.5281/zenodo.14981665 (TiMo / TiMoZr passive films, OCP-EIS protocol; Autolab Nova .irf) | [10.5281/zenodo.14981665](https://doi.org/10.5281/zenodo.14981665) | `scripts/adapters/zr_alloys_eis.py` |
| fuel-cells | `flexum-soec` | 108 | Figshare 10.11583/DTU.32852171 (FLEXUM WP2 SOEC impedance, DTU; 700 degC tests at -0.75 and -1 A/cm2) | [10.11583/DTU.32852171](https://doi.org/10.11583/DTU.32852171) | `scripts/adapters/flexum_soec.py` |
| fuel-cells | `realhyfc-pem` | 30 | Zenodo 10.5281/zenodo.19068126 (RealHyFC PEM stack: cell-level EIS per operating point) | [10.5281/zenodo.19068126](https://doi.org/10.5281/zenodo.19068126) | `scripts/adapters/realhyfc_pem.py` |
| materials-devices | `carbon-microelectrode-eis` | 1 | Zenodo 10.5281/zenodo.16741479 (carbon microelectrode impedance; full EIS spectrum plus single-frequency tracking) | [10.5281/zenodo.16741479](https://doi.org/10.5281/zenodo.16741479) | `scripts/adapters/carbon_microelectrode_eis.py` |
| materials-devices | `impedance-mixed` | 3 | Zenodo 10.5281/zenodo.10794584 (impedance of Li-ion, LiFePO4 and redox-flow systems in one record) | [10.5281/zenodo.10794584](https://doi.org/10.5281/zenodo.10794584) | `scripts/adapters/impedance_mixed.py` |
| materials-devices | `porous-microelectrode-eis` | 9 | Zenodo 10.5281/zenodo.18184436 (3D porous microelectrode; EC-Lab PEIS characterization) | [10.5281/zenodo.18184436](https://doi.org/10.5281/zenodo.18184436) | `scripts/adapters/porous_microelectrode_eis.py` |
| materials-devices | `single-dispersion` | 1,457 | Zenodo 10.5281/zenodo.15795175 (single-dispersion bioimpedance measurements compilation, 1457 records) | [10.5281/zenodo.15795175](https://doi.org/10.5281/zenodo.15795175) | `scripts/adapters/single_dispersion.py` |
| synthetic | `eis-gpt` | 81,000 | Zenodo 10.5281/zenodo.19994257 (EIS-GPT training corpus: 81 000 synthetic spectra, 50 points each, 1 Hz-100 kHz) | [10.5281/zenodo.19994257](https://doi.org/10.5281/zenodo.19994257) | `scripts/adapters/eis_gpt.py` |
| synthetic | `frozen500` | 512 | eis-pipeline examples/frozen_benchmark.rs |  | `crates/eis-pipeline/examples/frozen_benchmark.rs` |

## Reproducing a bank

The adapters live in the engine repository. The command shape is:

```bash
python3 -m scripts.adapters <bank-slug> --out benchmarks/<bank-slug>
```

`batterydev500` is built by `scripts/batterydev_bank.py`; `frozen500` is
generated by `crates/eis-pipeline/examples/frozen_benchmark.rs`.

The source identifiers and upstream file hashes are in each bank
`manifest.json` (`source`, `source_sha256`). The normalized files carry
their own SHA-256 values in `manifest.json` and in `CHECKSUMS.txt`.
