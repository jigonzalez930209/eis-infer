# Source and licence notes

This repository and the sector deposits redistribute a **normalized evaluation corpus**. The original instrument archives remain under their own licences. The compilation metadata (manifests, checksums, sector descriptions) are released under CC BY 4.0; the source data are not re-licensed.

Each bank manifest records the upstream identifier and file hashes. The table below is the source summary used to build the corpus.

| sector | bank | spectra | source | licence note |
| --- | --- | ---: | --- | --- |
| biosensors | `ammonia-gas-sensor` | 80 | Zenodo 10.5281/zenodo.20341379 (Fe3O4@MoS2/MoO3/rGO nanocomposite ammonia gas sensor; EIS at 100 C under N2/NH3/synthetic air) | source record |
| batteries | `batterydev-all` | 9327 | BatteryDEV/QuantumScape (data/real/batterydev, fetched by scripts/fetch-batterydev.sh) | source record |
| batteries | `batterydev-unlabeled` | 18568 | BatteryDEV/AutoECM unlabeled_data.csv (18 568 real spectra, no labels; the generator's semi-supervised complement) | source record |
| batteries | `batterydev500` | 504 | BatteryDEV/QuantumScape (data/real/batterydev, fetched by scripts/fetch-batterydev.sh) | source record |
| corrosion-coatings | `bronze-conservation` | 84 | Mendeley 10.17632/tkdg8wvw4h.1 (bronze conservation coatings, 3 years urban exposure; \|Z\|+phase table) | source record |
| batteries | `buchicchio` | 240 | Mendeley 10.17632/mbv3bx847g.3 (Buchicchio et al., ICR18650-26J multi-sine EIS, 4 cells x 10 SoC x 6 reps) | source record |
| batteries | `buchicchio-allsoc` | 130 | Mendeley 10.17632/ch3sydbbrg.2 (Buchicchio companion: 13 cells, EIS at all SoC; same instrument grid as mbv3bx847g) | source record |
| biosensors | `candida-aptasensor` | 945 | Figshare 10.6084/m9.figshare.30986587 (impedimetric aptasensor for Candida albicans; VersaStudio EIS exports) | source record |
| materials-devices | `carbon-microelectrode-eis` | 1 | Zenodo 10.5281/zenodo.16741479 (carbon microelectrode impedance; full EIS spectrum plus single-frequency tracking) | source record |
| biosensors | `cavallaro-pathogens` | 84 | Zenodo 10.5281/zenodo.10719208 (Listeria / E. coli electrochemical sensor calibration; VersaStudio exports) | source record |
| corrosion-coatings | `cobalt-corrosion` | 13 | Figshare 10.1021/acsomega.6c01299.s001 (cobalt corrosion/electrolysis in NaCl; VersaSTAT4 potentiostatic EIS) | source record |
| corrosion-coatings | `copper-inhibitors` | 4 | Mendeley 10.17632/mj6jd2cp75.4 (copper in 1 M acid with gum-arabic/alginate inhibitors; CHI604D A.C. impedance) | source record |
| corrosion-coatings | `corrosion-bayesian` | 3 | Zenodo 10.5281/zenodo.13351508 (three corrosion regimes, characteristic spectra; arXiv 2407.20297) | source record |
| corrosion-coatings | `corrosion-bayesian-sets` | 3000 | Zenodo 10.5281/zenodo.13351508 (three canonical corrosion ECMs, 1 000 generated spectra each, 2 % noise) | source record |
| synthetic | `eis-gpt` | 81000 | Zenodo 10.5281/zenodo.19994257 (EIS-GPT training corpus: 81 000 synthetic spectra, 50 points each, 1 Hz-100 kHz) | source record |
| fuel-cells | `flexum-soec` | 108 | Figshare 10.11583/DTU.32852171 (FLEXUM WP2 SOEC impedance, DTU; 700 degC tests at -0.75 and -1 A/cm2) | source record |
| synthetic | `frozen500` | 512 | see the bank manifest | source record |
| batteries | `galeotti-lipo` | 549 | Mendeley 10.17632/stcppt2r68.1 (Galeotti et al., LiPo LP-503562-IS-3, 5 cells x aging cycles x 11 SoC; EIS + ECM fits) | source record |
| corrosion-coatings | `gas-evolution-eis` | 4 | Zenodo 10.5281/zenodo.21890823 (physically motivated impedance expressions for EIS under gas evolution; experimental data) | source record |
| corrosion-coatings | `graphene-epoxy-corrosion` | 18 | Zenodo 10.5281/zenodo.4985780 (corrosion resistance of graphene/waterborne epoxy coatings; EIS per immersion time) | source record |
| materials-devices | `impedance-mixed` | 3 | Zenodo 10.5281/zenodo.10794584 (impedance of Li-ion, LiFePO4 and redox-flow systems in one record) | source record |
| biosensors | `jaric-mmp2` | 84 | Zenodo 10.5281/zenodo.13857064 (MMP-2 aptasensor on graphene IDE; Eurosensors 2023 / Talanta 2024 exports) | source record |
| biosensors | `kana-aptasensor` | 3 | Zenodo 10.5281/zenodo.15128334 (kanamycin aptasensor; impedance spectroscopy before/after immobilization and blocking) | source record |
| batteries | `leonardi-18650q` | 500 | Mendeley 10.17632/g7ncmhrcrz.2 (Leonardi et al., INR18650-30Q, 8 cells, EIS + 9-parameter fits + LAM/LLI/CL degradation modes) | source record |
| batteries | `lg3500-cathode-eis` | 72 | Zenodo 10.5281/zenodo.15536917 (INR18650-LG-3500-MJ1 cathode, raw EIS per condition) | source record |
| batteries | `liion-100kcycles` | 1197 | Figshare 10.6084/m9.figshare.32787192 (lithium-ion capacitor EIS: Capxx / Vinatech / Eaton x SOH x SOC, LIC_Dataset.mat v7.3) | source record |
| biosensors | `microneedle-eis` | 1 | Zenodo 10.5281/zenodo.13381456 (wearable microneedle graphene FET sensor; microneedle impedance spectrum) | source record |
| batteries | `multistage-aging` | 360 | Mendeley 10.17632/mn9fb7xdx6.3 (multi-stage aging of various commercial cells; EIS per SOH/temperature/SOC) | source record |
| batteries | `mustafa-lfp` | 440 | Mendeley 10.17632/cb887gkmxw.2 (Mustafa et al., LFP IFR14500, 11 cells x 10-90 % SoC, Hioki EIS) | source record |
| batteries | `nasa-pcoe` | 1956 | NASA PCoE Battery Data Set (BatteryAgingARC lots; EIS 0.1 Hz-5 kHz, 48 points per sweep) | source record |
| biointerfaces-tissue | `neural-electrode-eis` | 1133 | Zenodo 10.5281/zenodo.11624656 (in-vivo and in-vitro EIS of implantable neural electrodes) | source record |
| batteries | `nrel-capacity-eis` | 402 | GitHub NatLabRockies/battery_capacity_from_eis (NREL/DENSO: EIS at varying T and SoC; 402 Denso measurements with published fits) | source record |
| biosensors | `oect-il6` | 2 | Zenodo 10.5281/zenodo.10053241 (OECT aptasensor for interleukin-6; electrode interface impedance) | source record |
| biointerfaces-tissue | `organ-on-chip` | 90 | Zenodo 10.5281/zenodo.17085953 (organ-on-chip tissue-barrier CPE toolkit; ZView ASCII EIS) | source record |
| materials-devices | `porous-microelectrode-eis` | 9 | Zenodo 10.5281/zenodo.18184436 (3D porous microelectrode; EC-Lab PEIS characterization) | source record |
| fuel-cells | `realhyfc-pem` | 30 | Zenodo 10.5281/zenodo.19068126 (RealHyFC PEM stack: cell-level EIS per operating point) | source record |
| biosensors | `rgo-egt-immunosensor` | 3 | Zenodo 10.5281/zenodo.8138121 (reduced graphene oxide electrolyte-gated transistor immunosensor; EIS during functionalization) | source record |
| materials-devices | `single-dispersion` | 1457 | Zenodo 10.5281/zenodo.15795175 (single-dispersion bioimpedance measurements compilation, 1457 records) | source record |
| corrosion-coatings | `siox-pdms` | 13 | Zenodo 10.5281/zenodo.18494794 (SiOx-CVD + PDMS coatings on AlSi10Mg; Zahner potentiostatic EIS, 0.1 M NaCl) | source record |
| biosensors | `skin-contact-impedance` | 16 | Zenodo 10.5281/zenodo.17691766 (skin contact impedance of MXene-based Ecoflex dry electrodes for sEMG) | source record |
| biosensors | `textrode-mxene` | 7 | Zenodo 10.5281/zenodo.17691812 (MXene-based Ecoflex dry electrodes; textrode EIS with reference textile electrode) | source record |
| corrosion-coatings | `thermo-electrochemical-cell` | 1 | Zenodo 10.5281/zenodo.7467855 (impedance spectroscopy of a thermo-electrochemical cell; experimental + fit) | source record |
| biointerfaces-tissue | `tissue-bioimpedance` | 21 | Zenodo 10.5281/zenodo.20408128 (in-vivo tissue bioimpedance; nine spot frequencies per sweep) | source record |
| biosensors | `tullii-p3ht` | 2 | Zenodo 10.5281/zenodo.3837333 (P3HT on flat/pillar ITO; organic biointerface EIS) | source record |
| batteries | `wisconsin-panasonic` | 58 | Mendeley 10.17632/wykht8y7tg.1 (Panasonic NCR18650PF, EIS characterisation per aging test at -20..10 degC) | source record |
| batteries | `zenodo-21700-eis` | 54 | Zenodo 10.5281/zenodo.15422339 (54 x 21700 NMC811 cells, EIS at 30 % SoC, Keysight Scienlab, CC-BY) | source record |
| batteries | `zhu-zenodo` | 19597 | Zenodo 10.5281/zenodo.3633835 (aging EIS, 88 files x ~250-310 sweeps x 60 frequencies; unlabeled) | source record |
| corrosion-coatings | `zr-alloys-14981665` | 6 | Zenodo 10.5281/zenodo.14981665 (TiMo / TiMoZr passive films, OCP-EIS protocol; Autolab Nova .irf) | source record |

## Redistribution rules

- If a source licence forbids redistribution, use the adapter in `scripts/adapters/` and do not upload that bank.
- The `datasets/` tree in the paper repository contains only the exact spectra used in the paper; the sector archives contain the broader normalized corpus.
- The `frozen500` synthetic bank is generated by this project and is covered by the repository licence (MIT OR Apache-2.0).
- The EIS-GPT synthetic corpus is covered by its Zenodo record; see the bank manifest.

