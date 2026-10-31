# Source and licence notes

The **selection, arrangement, normalization, manifests and checksums** in
this dataset are released under CC BY 4.0. The normalized spectra are
derived from the sources below; each source retains its own licence. This
dataset does not re-license the original archives. Check the source record
before commercial redistribution of a bank.

| sector | bank | source | DOI / URL | source terms |
| --- | --- | --- | --- | --- |
| batteries | `batterydev-all` | BatteryDEV/QuantumScape (data/real/batterydev, fetched by scripts/fetch-batterydev.sh) |  | source record |
| batteries | `batterydev-unlabeled` | BatteryDEV/AutoECM unlabeled_data.csv (18 568 real spectra, no labels; the generator's semi-supervised complement) |  | source record |
| batteries | `batterydev500` | BatteryDEV/QuantumScape (data/real/batterydev, fetched by scripts/fetch-batterydev.sh) |  | source record |
| batteries | `buchicchio` | Mendeley 10.17632/mbv3bx847g.3 (Buchicchio et al., ICR18650-26J multi-sine EIS, 4 cells x 10 SoC x 6 reps) | [10.17632/mbv3bx847g.3](https://doi.org/10.17632/mbv3bx847g.3) | source record |
| batteries | `buchicchio-allsoc` | Mendeley 10.17632/ch3sydbbrg.2 (Buchicchio companion: 13 cells, EIS at all SoC; same instrument grid as mbv3bx847g) | [10.17632/ch3sydbbrg.2](https://doi.org/10.17632/ch3sydbbrg.2) | source record |
| batteries | `galeotti-lipo` | Mendeley 10.17632/stcppt2r68.1 (Galeotti et al., LiPo LP-503562-IS-3, 5 cells x aging cycles x 11 SoC; EIS + ECM fits) | [10.17632/stcppt2r68.1](https://doi.org/10.17632/stcppt2r68.1) | source record |
| batteries | `leonardi-18650q` | Mendeley 10.17632/g7ncmhrcrz.2 (Leonardi et al., INR18650-30Q, 8 cells, EIS + 9-parameter fits + LAM/LLI/CL degradation modes) | [10.17632/g7ncmhrcrz.2](https://doi.org/10.17632/g7ncmhrcrz.2) | source record |
| batteries | `lg3500-cathode-eis` | Zenodo 10.5281/zenodo.15536917 (INR18650-LG-3500-MJ1 cathode, raw EIS per condition) | [10.5281/zenodo.15536917](https://doi.org/10.5281/zenodo.15536917) | source record |
| batteries | `liion-100kcycles` | Figshare 10.6084/m9.figshare.32787192 (lithium-ion capacitor EIS: Capxx / Vinatech / Eaton x SOH x SOC, LIC_Dataset.mat v7.3) | [10.6084/m9.figshare.32787192](https://doi.org/10.6084/m9.figshare.32787192) | source record |
| batteries | `multistage-aging` | Mendeley 10.17632/mn9fb7xdx6.3 (multi-stage aging of various commercial cells; EIS per SOH/temperature/SOC) | [10.17632/mn9fb7xdx6.3](https://doi.org/10.17632/mn9fb7xdx6.3) | source record |
| batteries | `mustafa-lfp` | Mendeley 10.17632/cb887gkmxw.2 (Mustafa et al., LFP IFR14500, 11 cells x 10-90 % SoC, Hioki EIS) | [10.17632/cb887gkmxw.2](https://doi.org/10.17632/cb887gkmxw.2) | source record |
| batteries | `nasa-pcoe` | NASA PCoE Battery Data Set (BatteryAgingARC lots; EIS 0.1 Hz-5 kHz, 48 points per sweep) |  | source record |
| batteries | `nrel-capacity-eis` | GitHub NatLabRockies/battery_capacity_from_eis (NREL/DENSO: EIS at varying T and SoC; 402 Denso measurements with published fits) |  | source record |
| batteries | `wisconsin-panasonic` | Mendeley 10.17632/wykht8y7tg.1 (Panasonic NCR18650PF, EIS characterisation per aging test at -20..10 degC) | [10.17632/wykht8y7tg.1](https://doi.org/10.17632/wykht8y7tg.1) | source record |
| batteries | `zenodo-21700-eis` | Zenodo 10.5281/zenodo.15422339 (54 x 21700 NMC811 cells, EIS at 30 % SoC, Keysight Scienlab, CC-BY) | [10.5281/zenodo.15422339](https://doi.org/10.5281/zenodo.15422339) | source record |
| batteries | `zhu-zenodo` | Zenodo 10.5281/zenodo.3633835 (aging EIS, 88 files x ~250-310 sweeps x 60 frequencies; unlabeled) | [10.5281/zenodo.3633835](https://doi.org/10.5281/zenodo.3633835) | source record |
| biointerfaces-tissue | `neural-electrode-eis` | Zenodo 10.5281/zenodo.11624656 (in-vivo and in-vitro EIS of implantable neural electrodes) | [10.5281/zenodo.11624656](https://doi.org/10.5281/zenodo.11624656) | source record |
| biointerfaces-tissue | `organ-on-chip` | Zenodo 10.5281/zenodo.17085953 (organ-on-chip tissue-barrier CPE toolkit; ZView ASCII EIS) | [10.5281/zenodo.17085953](https://doi.org/10.5281/zenodo.17085953) | source record |
| biointerfaces-tissue | `tissue-bioimpedance` | Zenodo 10.5281/zenodo.20408128 (in-vivo tissue bioimpedance; nine spot frequencies per sweep) | [10.5281/zenodo.20408128](https://doi.org/10.5281/zenodo.20408128) | source record |
| biosensors | `ammonia-gas-sensor` | Zenodo 10.5281/zenodo.20341379 (Fe3O4@MoS2/MoO3/rGO nanocomposite ammonia gas sensor; EIS at 100 C under N2/NH3/synthetic air) | [10.5281/zenodo.20341379](https://doi.org/10.5281/zenodo.20341379) | source record |
| biosensors | `candida-aptasensor` | Figshare 10.6084/m9.figshare.30986587 (impedimetric aptasensor for Candida albicans; VersaStudio EIS exports) | [10.6084/m9.figshare.30986587](https://doi.org/10.6084/m9.figshare.30986587) | source record |
| biosensors | `cavallaro-pathogens` | Zenodo 10.5281/zenodo.10719208 (Listeria / E. coli electrochemical sensor calibration; VersaStudio exports) | [10.5281/zenodo.10719208](https://doi.org/10.5281/zenodo.10719208) | source record |
| biosensors | `jaric-mmp2` | Zenodo 10.5281/zenodo.13857064 (MMP-2 aptasensor on graphene IDE; Eurosensors 2023 / Talanta 2024 exports) | [10.5281/zenodo.13857064](https://doi.org/10.5281/zenodo.13857064) | source record |
| biosensors | `kana-aptasensor` | Zenodo 10.5281/zenodo.15128334 (kanamycin aptasensor; impedance spectroscopy before/after immobilization and blocking) | [10.5281/zenodo.15128334](https://doi.org/10.5281/zenodo.15128334) | source record |
| biosensors | `microneedle-eis` | Zenodo 10.5281/zenodo.13381456 (wearable microneedle graphene FET sensor; microneedle impedance spectrum) | [10.5281/zenodo.13381456](https://doi.org/10.5281/zenodo.13381456) | source record |
| biosensors | `oect-il6` | Zenodo 10.5281/zenodo.10053241 (OECT aptasensor for interleukin-6; electrode interface impedance) | [10.5281/zenodo.10053241](https://doi.org/10.5281/zenodo.10053241) | source record |
| biosensors | `rgo-egt-immunosensor` | Zenodo 10.5281/zenodo.8138121 (reduced graphene oxide electrolyte-gated transistor immunosensor; EIS during functionalization) | [10.5281/zenodo.8138121](https://doi.org/10.5281/zenodo.8138121) | source record |
| biosensors | `skin-contact-impedance` | Zenodo 10.5281/zenodo.17691766 (skin contact impedance of MXene-based Ecoflex dry electrodes for sEMG) | [10.5281/zenodo.17691766](https://doi.org/10.5281/zenodo.17691766) | source record |
| biosensors | `textrode-mxene` | Zenodo 10.5281/zenodo.17691812 (MXene-based Ecoflex dry electrodes; textrode EIS with reference textile electrode) | [10.5281/zenodo.17691812](https://doi.org/10.5281/zenodo.17691812) | source record |
| biosensors | `tullii-p3ht` | Zenodo 10.5281/zenodo.3837333 (P3HT on flat/pillar ITO; organic biointerface EIS) | [10.5281/zenodo.3837333](https://doi.org/10.5281/zenodo.3837333) | source record |
| corrosion-coatings | `bronze-conservation` | Mendeley 10.17632/tkdg8wvw4h.1 (bronze conservation coatings, 3 years urban exposure; \|Z\|+phase table) | [10.17632/tkdg8wvw4h.1](https://doi.org/10.17632/tkdg8wvw4h.1) | source record |
| corrosion-coatings | `cobalt-corrosion` | Figshare 10.1021/acsomega.6c01299.s001 (cobalt corrosion/electrolysis in NaCl; VersaSTAT4 potentiostatic EIS) | [10.1021/acsomega.6c01299.s001](https://doi.org/10.1021/acsomega.6c01299.s001) | source record |
| corrosion-coatings | `copper-inhibitors` | Mendeley 10.17632/mj6jd2cp75.4 (copper in 1 M acid with gum-arabic/alginate inhibitors; CHI604D A.C. impedance) | [10.17632/mj6jd2cp75.4](https://doi.org/10.17632/mj6jd2cp75.4) | source record |
| corrosion-coatings | `corrosion-bayesian` | Zenodo 10.5281/zenodo.13351508 (three corrosion regimes, characteristic spectra; arXiv 2407.20297) | [10.5281/zenodo.13351508](https://doi.org/10.5281/zenodo.13351508) | source record |
| corrosion-coatings | `corrosion-bayesian-sets` | Zenodo 10.5281/zenodo.13351508 (three canonical corrosion ECMs, 1 000 generated spectra each, 2 % noise) | [10.5281/zenodo.13351508](https://doi.org/10.5281/zenodo.13351508) | source record |
| corrosion-coatings | `gas-evolution-eis` | Zenodo 10.5281/zenodo.21890823 (physically motivated impedance expressions for EIS under gas evolution; experimental data) | [10.5281/zenodo.21890823](https://doi.org/10.5281/zenodo.21890823) | source record |
| corrosion-coatings | `graphene-epoxy-corrosion` | Zenodo 10.5281/zenodo.4985780 (corrosion resistance of graphene/waterborne epoxy coatings; EIS per immersion time) | [10.5281/zenodo.4985780](https://doi.org/10.5281/zenodo.4985780) | source record |
| corrosion-coatings | `siox-pdms` | Zenodo 10.5281/zenodo.18494794 (SiOx-CVD + PDMS coatings on AlSi10Mg; Zahner potentiostatic EIS, 0.1 M NaCl) | [10.5281/zenodo.18494794](https://doi.org/10.5281/zenodo.18494794) | source record |
| corrosion-coatings | `thermo-electrochemical-cell` | Zenodo 10.5281/zenodo.7467855 (impedance spectroscopy of a thermo-electrochemical cell; experimental + fit) | [10.5281/zenodo.7467855](https://doi.org/10.5281/zenodo.7467855) | source record |
| corrosion-coatings | `zr-alloys-14981665` | Zenodo 10.5281/zenodo.14981665 (TiMo / TiMoZr passive films, OCP-EIS protocol; Autolab Nova .irf) | [10.5281/zenodo.14981665](https://doi.org/10.5281/zenodo.14981665) | source record |
| fuel-cells | `flexum-soec` | Figshare 10.11583/DTU.32852171 (FLEXUM WP2 SOEC impedance, DTU; 700 degC tests at -0.75 and -1 A/cm2) | [10.11583/DTU.32852171](https://doi.org/10.11583/DTU.32852171) | source record |
| fuel-cells | `realhyfc-pem` | Zenodo 10.5281/zenodo.19068126 (RealHyFC PEM stack: cell-level EIS per operating point) | [10.5281/zenodo.19068126](https://doi.org/10.5281/zenodo.19068126) | source record |
| materials-devices | `carbon-microelectrode-eis` | Zenodo 10.5281/zenodo.16741479 (carbon microelectrode impedance; full EIS spectrum plus single-frequency tracking) | [10.5281/zenodo.16741479](https://doi.org/10.5281/zenodo.16741479) | source record |
| materials-devices | `impedance-mixed` | Zenodo 10.5281/zenodo.10794584 (impedance of Li-ion, LiFePO4 and redox-flow systems in one record) | [10.5281/zenodo.10794584](https://doi.org/10.5281/zenodo.10794584) | source record |
| materials-devices | `porous-microelectrode-eis` | Zenodo 10.5281/zenodo.18184436 (3D porous microelectrode; EC-Lab PEIS characterization) | [10.5281/zenodo.18184436](https://doi.org/10.5281/zenodo.18184436) | source record |
| materials-devices | `single-dispersion` | Zenodo 10.5281/zenodo.15795175 (single-dispersion bioimpedance measurements compilation, 1457 records) | [10.5281/zenodo.15795175](https://doi.org/10.5281/zenodo.15795175) | source record |
| synthetic | `eis-gpt` | Zenodo 10.5281/zenodo.19994257 (EIS-GPT training corpus: 81 000 synthetic spectra, 50 points each, 1 Hz-100 kHz) | [10.5281/zenodo.19994257](https://doi.org/10.5281/zenodo.19994257) | source record |
| synthetic | `frozen500` | eis-pipeline examples/frozen_benchmark.rs |  | source record |

The compilation metadata (manifests, provenance, checksums, README and
format guide) are CC BY 4.0. The `frozen500` bank is generated by this
project and is covered by the repository licence (MIT OR Apache-2.0).
