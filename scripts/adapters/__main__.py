"""CLI for the dataset adapters (`docs/ADAPTERS.md`).

    python3 -m scripts.adapters --list
    python3 -m scripts.adapters buchicchio [--out DIR]

The default output is `benchmarks/<slug>/`; small banks are tracked,
large ones stay git-ignored (see `docs/ADAPTERS.md` §1).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import (
    ammonia_gas_sensor,
    batterydev_unlabeled,
    bronze_conservation,
    buchicchio,
    buchicchio_allsoc,
    candida_aptasensor,
    carbon_microelectrode_eis,
    cavallaro_pathogens,
    cobalt_corrosion,
    copper_inhibitors,
    corrosion_bayesian,
    corrosion_bayesian_sets,
    eis_gpt,
    flexum_soec,
    galeotti_lipo,
    gas_evolution_eis,
    graphene_epoxy_corrosion,
    impedance_mixed,
    jaric_mmp2,
    kana_aptasensor,
    leonardi_18650q,
    metsupercap_edlc,
    lg3500_cathode,
    liion_100kcycles,
    microneedle_eis,
    multistage_aging,
    mustafa_lfp,
    nasa_pcoe,
    neural_electrode_eis,
    nrel_capacity_eis,
    oect_il6,
    organ_on_chip,
    perovskite_urjc,
    porous_microelectrode_eis,
    pouch_wind_64ah,
    realhyfc_pem,
    rgo_egt_immunosensor,
    single_dispersion,
    siox_pdms,
    skin_contact_impedance,
    soec_graz_stack,
    textrode_mxene,
    thermo_electrochemical_cell,
    tissue_bioimpedance,
    tullii_p3ht,
    wisconsin_eis,
    zenodo_21700_eis,
    zhu_zenodo,
    zr_alloys_eis,
)
from .common import ROOT

ADAPTERS = {
    "ammonia-gas-sensor": ammonia_gas_sensor.build,
    "batterydev-unlabeled": batterydev_unlabeled.build,
    "bronze-conservation": bronze_conservation.build,
    "buchicchio": buchicchio.build,
    "buchicchio-allsoc": buchicchio_allsoc.build,
    "candida-aptasensor": candida_aptasensor.build,
    "carbon-microelectrode-eis": carbon_microelectrode_eis.build,
    "cavallaro-pathogens": cavallaro_pathogens.build,
    "cobalt-corrosion": cobalt_corrosion.build,
    "copper-inhibitors": copper_inhibitors.build,
    "corrosion-bayesian": corrosion_bayesian.build,
    "corrosion-bayesian-sets": corrosion_bayesian_sets.build,
    "eis-gpt": eis_gpt.build,
    "flexum-soec": flexum_soec.build,
    "galeotti-lipo": galeotti_lipo.build,
    "gas-evolution-eis": gas_evolution_eis.build,
    "graphene-epoxy-corrosion": graphene_epoxy_corrosion.build,
    "impedance-mixed": impedance_mixed.build,
    "jaric-mmp2": jaric_mmp2.build,
    "kana-aptasensor": kana_aptasensor.build,
    "leonardi-18650q": leonardi_18650q.build,
    "metsupercap-edlc": metsupercap_edlc.build,
    "lg3500-cathode-eis": lg3500_cathode.build,
    "liion-100kcycles": liion_100kcycles.build,
    "microneedle-eis": microneedle_eis.build,
    "multistage-aging": multistage_aging.build,
    "mustafa-lfp": mustafa_lfp.build,
    "nasa-pcoe": nasa_pcoe.build,
    "neural-electrode-eis": neural_electrode_eis.build,
    "nrel-capacity-eis": nrel_capacity_eis.build,
    "oect-il6": oect_il6.build,
    "organ-on-chip": organ_on_chip.build,
    "perovskite-urjc": perovskite_urjc.build,
    "porous-microelectrode-eis": porous_microelectrode_eis.build,
    "pouch-wind-64ah": pouch_wind_64ah.build,
    "realhyfc-pem": realhyfc_pem.build,
    "rgo-egt-immunosensor": rgo_egt_immunosensor.build,
    "single-dispersion": single_dispersion.build,
    "siox-pdms": siox_pdms.build,
    "skin-contact-impedance": skin_contact_impedance.build,
    "soec-graz-stack": soec_graz_stack.build,
    "textrode-mxene": textrode_mxene.build,
    "thermo-electrochemical-cell": thermo_electrochemical_cell.build,
    "tissue-bioimpedance": tissue_bioimpedance.build,
    "tullii-p3ht": tullii_p3ht.build,
    "wisconsin-panasonic": wisconsin_eis.build,
    "zenodo-21700-eis": zenodo_21700_eis.build,
    "zhu-zenodo": zhu_zenodo.build,
    "zr-alloys-14981665": zr_alloys_eis.build,
}


def main(argv: list[str] | None = None) -> int:
    """Dispatches one adapter by slug."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug", nargs="?", help="adapter to run")
    parser.add_argument("--out", type=Path, default=None, help="output directory")
    parser.add_argument("--list", action="store_true", help="list the adapters")
    args = parser.parse_args(argv)

    if args.list or not args.slug:
        for slug in sorted(ADAPTERS):
            print(slug)
        return 0
    if args.slug not in ADAPTERS:
        parser.error(f"unknown adapter {args.slug!r}; try --list")

    out = args.out or ROOT / "benchmarks" / args.slug
    directory = ADAPTERS[args.slug](out)
    import json

    manifest = json.loads((directory / "manifest.json").read_text())
    print(
        f"{args.slug}: {manifest['spectra']} spectra, "
        f"{manifest['points']} points -> {directory}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
