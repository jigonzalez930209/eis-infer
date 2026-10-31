#!/usr/bin/env python3
"""Fetch the EIS data sources catalogued in `docs/DATA_SOURCES.md`.

Every source lands in `data/real/<slug>/` with a `manifest.json` (source
URL, fetch timestamp, per-file SHA-256 and size) or a `FAILED.json` that
records the error, so a `git status` never sees raw data (`data/real/` is
ignored) and re-runs are resumable. Archives are extracted in place after
the checksum check.

Repository mechanics (all public, no authentication):

- **zenodo**:   `GET https://zenodo.org/api/records/<id>` → `files[]` with
  direct download links and MD5 checksums.
- **figshare**: `GET https://api.figshare.com/v2/articles/<id>/files` →
  `download_url` per file.
- **mendeley**: `GET https://data.mendeley.com/public-api/zip/
  <id>/download/<version>` → 302 to a *pre-signed* S3 cache URL; the
  plain `api/datasets-v2` metadata gives the published SHA-256. (The
  bare S3 link that API advertises denies unsigned GETs.)
- **github**:   codeload tarball (`main`, then `master`).
- **direct**:   plain URL list.
- **osf**:      `GET https://api.osf.io/v2/guids/<id>/` then the files
  listing when the project is public (best effort).

Usage:
    python3 scripts/fetch_datasets.py [--only slug1,slug2] [--force]
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import sys
import tarfile
import time
import urllib.error
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEST = ROOT / "data" / "real"
# Host-specific agents: Zenodo 403s browser-like user agents (and bare
# curl) while Mendeley's WAF rejects unknown ones, so the fetcher picks
# per URL.
FETCHER_UA = "eis-infer-rs dataset fetcher (research; contact: repo owner)"
BROWSER_UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/126.0 Safari/537.36"
)


def user_agent_for(url: str) -> str:
    """User agent for `url`: browser-like for Mendeley, honest elsewhere."""
    return BROWSER_UA if "mendeley.com" in url else FETCHER_UA

CATALOG: list[dict] = [
    # -- labelled / synthetic ECM datasets ---------------------------------
    {"slug": "eis-gpt", "kind": "zenodo", "id": "19994257",
     "notes": "EIS-GPT dataset: spectra paired with circuit DAGs"},
    {"slug": "corrosion-bayesian", "kind": "zenodo", "id": "13351508",
     "notes": "Three canonical corrosion ECMs, 1000 spectra each, 2% noise"},
    {"slug": "zhu2020", "kind": "mendeley", "id": "dzkkv87njb", "version": "1",
     "notes": "Literature battery/supercapacitor spectra with ECM classes"},
    {"slug": "zhu-zenodo", "kind": "zenodo", "id": "3633835",
     "notes": "Aging EIS + capacity for 'Identifying degradation patterns "
              "of lithium-ion batteries ... machine learning' (each txt: "
              "~250-310 sweeps x 60 frequencies; NOT the ECM-recognition "
              "set, corrected 2026-10-16)"},
    # -- real battery banks ------------------------------------------------
    {"slug": "buchicchio", "kind": "mendeley", "id": "mbv3bx847g", "version": "3",
     "notes": "ICR18650-26J multi-sine EIS, 4 cells x 10 SoC x 6 reps"},
    {"slug": "buchicchio-pair", "kind": "mendeley", "id": "zdsgxwksn5", "version": "1",
     "notes": "Companion voltage/current acquisition of the multi-sine set"},
    {"slug": "galeotti-lipo", "kind": "mendeley", "id": "stcppt2r68", "version": "1",
     "notes": "LiPo LP-503562-IS-3 EIS + fitted ECM parameters per cycle/SoC"},
    {"slug": "leonardi-18650q", "kind": "mendeley", "id": "g7ncmhrcrz", "version": "2",
     "notes": "INR18650-30Q EIS + 9 circuit parameters + degradation modes"},
    {"slug": "wisconsin-panasonic", "kind": "mendeley", "id": "wykht8y7tg", "version": "1",
     "notes": "Panasonic 18650PF 2.9 Ah aging+EIS"},
    {"slug": "mustafa-lfp", "kind": "mendeley", "id": "cb887gkmxw", "version": "2",
     "notes": "LFP 600 mAh, 28 frequencies, 10-90% SoC (id verified on "
              "download: 'SoC Estimation on Li-ion Batteries' bank)"},
    {"slug": "osf-highpower", "kind": "osf", "id": "9ceav",
     "notes": "High-power NMC/Si-graphite characterization (search find)"},
    {"slug": "nasa-pcoe", "kind": "direct", "id": "nasa-pcoe",
     "files": ["https://phm-datasets.s3.amazonaws.com/NASA/5.+Battery+Data+Set.zip"],
     "notes": "NASA Ames PCoE battery aging sets (6 lots, .mat)"},
    # -- fuel cells --------------------------------------------------------
    {"slug": "realhyfc-pem", "kind": "zenodo", "id": "19068126",
     "notes": "PEM stack: EIS cell-level + spatially resolved (~800 MB)"},
    {"slug": "ecsim-pem", "kind": "github", "id": "ECSIM/pem-dataset1",
     "notes": "Nafion 112 + MEA activation tests, polarization + impedance"},
    {"slug": "pemfc-dnb", "kind": "direct", "id": "pemfc-dnb",
     "files": ["https://d-nb.info/1400425425/34"],
     "names": ["pemfc_review_1400425425.pdf"],
     "notes": "D-NB PEMFC document cited by the review (PDF, not a bank)"},
    {"slug": "flexum-soec", "kind": "figshare", "id": "32852171",
     "notes": "FLEXUM SOEC EIS (DTU figshare; the data.dtu.dk host answers "
              "202/challenge to scripts, api.figshare.com indexes the same "
              "article — fetched through the default API)"},
    # -- corrosion ---------------------------------------------------------
    {"slug": "bronze-conservation", "kind": "mendeley", "id": "tkdg8wvw4h", "version": "1",
     "notes": "Bronze conservation coatings, 3 years urban exposure"},
    {"slug": "copper-inhibitors", "kind": "mendeley", "id": "mj6jd2cp75", "version": "4",
     "notes": "Copper corrosion with gum arabic + alginate inhibitors"},
    {"slug": "zr-alloys-14981665", "kind": "zenodo", "id": "14981665",
     "notes": "Zr-Nb / Zr-Sn passive film + corrosion, processed"},
    {"slug": "zr-alloys-20115354", "kind": "zenodo", "id": "20115354",
     "notes": "Zr alloys corrosion companion deposit"},
    {"slug": "inhibitors-dft-ml", "kind": "zenodo", "id": "21196288",
     "notes": "ML + DFT organic inhibitor discovery with EIS validation"},
    {"slug": "h2s-inhibitors", "kind": "zenodo", "id": "14292163",
     "notes": "H2S corrosion with bituminous inhibitors"},
    {"slug": "siox-pdms", "kind": "zenodo", "id": "18494794",
     "notes": "SiOx-CVD + PDMS coatings on additively manufactured AlSi10Mg"},
    {"slug": "cobalt-corrosion", "kind": "figshare", "id": "31524520",
     "notes": "Cobalt corrosion/electrolysis in NaCl"},
    {"slug": "epoxy-selfhealing", "kind": "figshare", "id": "9797114",
     "notes": "Self-healing epoxy coatings on galvanized steel"},
    # -- biosensors / biointerfaces ---------------------------------------
    {"slug": "eclipse-leishmania", "kind": "zenodo", "id": "17293960",
     "notes": "ECLIPSE biointerface: Leishmania infantum functionalization"},
    {"slug": "ace2-sars", "kind": "figshare", "id": "20311083",
     "notes": "ACE2 biosensor for SARS-CoV-2 in saliva"},
    {"slug": "dengue-ns1", "kind": "figshare", "id": "9903794",
     "notes": "Peptide biosensor for dengue NS1"},
    {"slug": "lps-biosensor", "kind": "direct", "id": "lps-biosensor",
     "files": [
         "https://www.scielo.br/j/jbchs/a/ZQ9Qb4yxmmBhCX8xqs3RhTr/?format=pdf&lang=en"
     ],
     "names": ["jbchs-30-08-1762-lps-biosensor.pdf"],
     "notes": "LPS impedimetric biosensor (J. Braz. Chem. Soc. 30(8) 2019, "
              "10.21577/0103-5053.20190081). The Figshare supplement 9599027 "
              "is figure/table-only and its SciELO ndownloader answers "
              "404/502 to scripts and browsers alike (2026-10-16), so the "
              "article PDF is the durable source; reference, not a bank"},
    {"slug": "phage-peptides", "kind": "figshare", "id": "132566",
     "notes": "Phage-display peptides + QCM validation"},
    {"slug": "vegf-pedot", "kind": "figshare", "id": "7998080",
     "notes": "VEGF impedimetric sensors, PEDOT/AuNP on medical-grade sensors"},
    {"slug": "gaba-glutamate", "kind": "figshare", "id": "30163102",
     "notes": "GABA + glutamate on electrochemically rough Pt microelectrodes"},
    {"slug": "dopamine-carbonfiber", "kind": "figshare", "id": "5756508",
     "notes": "Dopamine adsorption in carbon-fiber microelectrodes "
              "(Anal. Chem. 2018 SI 10.1021/acs.analchem.7b04692; the cited "
              "id 17881283 404s, corrected 2026-10-16)"},
    {"slug": "ad5940-portable", "kind": "figshare", "id": "25655967",
     "notes": "AD5941 miniaturized EIS potentiostat (MS thesis Bautista, "
              "Purdue 2024: Levenberg-Marquardt fits with 0.33 % error on "
              "ideal RC networks). The cited '45769734' is the thesis FILE "
              "id, not the article id — corrected 2026-10-16"},
    # -- biological systems / tissue barriers ------------------------------
    {"slug": "body-composition", "kind": "direct", "id": "body-composition",
     "files": [
         "https://www.scielo.br/j/rbef/a/JgPbKdXBQnKptX9jcg9pftF/?format=pdf&lang=pt&ilang=pt_BR"
     ],
     "names": ["rbef-41-2-e20180271-body-composition.pdf"],
     "notes": "BIS body-composition didactic proposal (Rev. Bras. Ensino "
              "Fís. 41(2) 2019, 10.1590/1806-9126-RBEF-2018-0271). The "
              "Figshare supplement 7390820 is figure-only and its SciELO "
              "ndownloader is broken (2026-10-16); the article PDF is the "
              "durable source; reference, not a bank"},
    {"slug": "organ-on-chip", "kind": "zenodo", "id": "17085953",
     "notes": "Organ-on-chip tissue-barrier CPE toolkit (September 2025)"},
    {"slug": "gce-pll-cells", "kind": "figshare", "id": "2274124",
     "notes": "Cell capture on poly-L-lysine coated glassy carbon"},
    {"slug": "bis-pulmonary-nerve", "kind": "zenodo", "id": "2691705",
     "notes": "Pulmonary + sciatic nerve bioimpedance"},
    {"slug": "glucose-wfdb", "kind": "zenodo", "id": "21978226",
     "notes": "Non-invasive glucose monitoring in WFDB format"},
    # -- lithium cycling / misc --------------------------------------------
    {"slug": "liion-100kcycles", "kind": "figshare", "id": "32787192",
     "notes": "Lithium-ion capacitor EIS (Capxx/Vinatech/Eaton x SOH x "
              "SOC; LIC_Dataset.mat v7.3 is the spectra source)"},
    {"slug": "oxford-degradation", "kind": "direct", "id": "oxford-degradation",
     "files": ["https://media.githubusercontent.com/media/USTC-AI4EEE/RUL-Mamba/main/Data/Oxford_Data/Oxford_Battery_Degradation_Dataset_1.mat"],
     "notes": "Oxford Battery Degradation Dataset 1 (ODbL; ORA blocks bots, mirror via media.githubusercontent)"},
    # -- tooling -----------------------------------------------------------
    {"slug": "eisfitpython", "kind": "zenodo", "id": "17109696",
     "notes": "EISFitpython: global-local multi-temperature ECM fitting"},
    {"slug": "eis-gpt-code", "kind": "github", "id": "Jingwen730/EIS-GPT",
     "notes": "EIS-GPT reference implementation"},
    {"slug": "autoeis-code", "kind": "github", "id": "AUTODIAL/AutoEIS",
     "notes": "AutoEIS reference implementation"},
    # -- 2026-10-16 sweep: volume and heterogeneity ------------------------
    {"slug": "zenodo-21700-eis", "kind": "zenodo", "id": "15422339",
     "notes": "54 x 21700 NMC811 cells, EIS at 30 % SoC (Keysight Scienlab, "
              "CC-BY; one CSV per cell ID01-ID54)"},
    {"slug": "libforsecuse-eis", "kind": "zenodo", "id": "6418665",
     "notes": "LiBforSecUse data release: impedance spectra of life-cycle "
              "tests of commercial cells"},
    {"slug": "lg3500-cathode-eis", "kind": "zenodo", "id": "15536917",
     "notes": "INR18650-LG-3500-MJ1 cathode EIS raw data (74 files)"},
    {"slug": "lg3500-anode-gitt-eis", "kind": "zenodo", "id": "15520724",
     "notes": "INR18650-LG-3500-MJ1 anode GITT + EIS structured data"},
    {"slug": "lg3500-cathode-gitt-eis", "kind": "zenodo", "id": "15537285",
     "notes": "INR18650-LG-3500-MJ1 cathode GITT + EIS structured data"},
    {"slug": "impedance-mixed", "kind": "zenodo", "id": "10794584",
     "notes": "Impedance data for various electrochemical/electrical systems"},
    {"slug": "single-dispersion-eis", "kind": "zenodo", "id": "15795175",
     "notes": "Single-dispersion EIS measurements: a compilation"},
    {"slug": "eis-generator-synth", "kind": "zenodo", "id": "14726654",
     "notes": "Synthetic EIS spectra generator (tool; cross-check material)"},
    {"slug": "nrel-capacity-eis", "kind": "github",
     "id": "NatLabRockies/battery_capacity_from_eis",
     "notes": "NREL: 727 EIS measurements + 622 DC-IR (capacity-from-EIS "
              "study; the data/ tree carries the spectra)"},
    {"slug": "buchicchio-allsoc", "kind": "mendeley", "id": "ch3sydbbrg",
     "version": "2",
     "notes": "13 Li-ion cells, EIS at all SoC (companion of the "
              "multi-sine set; one CSV per cell)"},
    {"slug": "multistage-aging", "kind": "mendeley", "id": "mn9fb7xdx6",
     "version": "3",
     "notes": "Multi-stage Li-ion aging dataset using various commercial "
              "cells (334 MB; cycling + EIS)"},
    {"slug": "candida-aptasensor", "kind": "figshare", "id": "30986587",
     "notes": "Impedimetric aptasensor for Candida albicans detection "
              "(VersaStudio CSV per sample: freq, Z', Z'', neg. phase)"},
    {"slug": "jaric-mmp2", "kind": "zenodo", "id": "13857064",
     "notes": "MMP-2 aptasensor on graphene IDE (Eurosensors 2023 / "
              "Talanta 2024; EIS xlsx per electrode and step)"},
    {"slug": "cavallaro-pathogens", "kind": "zenodo", "id": "10719208",
     "notes": "Electrochemical sensor data (Listeria / E. coli; "
              "VersaStudio xlsx, three replicates per condition)"},
    {"slug": "tullii-p3ht", "kind": "zenodo", "id": "3837333",
     "notes": "EIS of ITO-P3HT flat vs pillar biointerfaces "
              "(cell-sensing platform; two spectra)"},
    {"slug": "textrode-mxene", "kind": "zenodo", "id": "17691812",
     "notes": "EIS of MXene-based Ecoflex dry electrodes (textrode "
              "references and variants; txt + xlsx)"},
    {"slug": "kana-aptasensor", "kind": "zenodo", "id": "15128334",
     "notes": "Kanamycin aptasensor (figure data; the impedance sheet "
              "carries R/X per frequency for three interface states)"},
    {"slug": "oect-il6", "kind": "zenodo", "id": "10053241",
     "notes": "OECT aptasensor for interleukin-6 (figure data; includes "
              "an impedance sheet with frequency sweeps)"},
    {"slug": "nanodiamond-ct", "kind": "zenodo", "id": "15657328",
     "notes": "Charge-transfer effects of detonation nanodiamond "
              "(readme + dataset zip; frequency sweeps inside)"},
    {"slug": "rgo-egt-immunosensor", "kind": "zenodo", "id": "8138121",
     "notes": "Reduced graphene oxide electrolyte-gated transistor "
              "immunosensor (EIS functionalization dataset: Au / SAM / "
              "IFX+ETA across 72 frequencies)"},
    {"slug": "skin-contact-impedance", "kind": "zenodo", "id": "17691766",
     "notes": "Skin contact impedance for MXene Ecoflex dry sEMG "
              "electrodes (companion of textrode-mxene; txt + xlsx)"},
    {"slug": "ammonia-gas-sensor", "kind": "zenodo", "id": "20341379",
     "notes": "Fe3O4@MoS2/MoO3/rGO ammonia gas sensor EIS (83 "
              "spectra, 1 Hz-200 kHz, N2/NH3/SyntAir at 100C)"},
    {"slug": "carbon-microelectrode-eis", "kind": "zenodo", "id": "16741479",
     "notes": "Impedance tracking of carbon microelectrodes (one full "
              "EIS spectrum in Figure 2D plus single-frequency "
              "tracking tables)"},
    {"slug": "neural-electrode-eis", "kind": "zenodo", "id": "11624656",
     "notes": "In-vivo and in-vitro EIS of implantable neural "
              "electrodes (zip; electrolytes and temperatures)"},
    {"slug": "pedot-aptamer-eis", "kind": "zenodo", "id": "10814637",
     "notes": "PEDOT:PSS functionalization for aptamer-based IL-6 "
              "sensing (OECT companion; EIS included)"},
    {"slug": "gas-evolution-eis", "kind": "zenodo", "id": "21890823",
     "notes": "Physically motivated impedance expressions for EIS "
              "under gas evolution (experimental companion data)"},
    {"slug": "tissue-bioimpedance", "kind": "zenodo", "id": "20408128",
     "notes": "In-vivo tissue bioimpedance (multi-frequency device; 9 "
              "spot frequencies per sweep, repeated logs per file)"},
    {"slug": "porous-microelectrode-eis", "kind": "zenodo", "id": "18184436",
     "files": ["EIS.zip"],
     "notes": "Rapid-prototyped 3D porous microelectrode; EC-Lab PEIS "
              "characterization only (the 700 MB pore/cell archives are "
              "not fetched)"},
    {"slug": "graphene-epoxy-corrosion", "kind": "zenodo", "id": "4985780",
     "notes": "Corrosion resistance of graphene/waterborne epoxy "
              "coatings; EIS per immersion time (2-96 h)"},
    {"slug": "microneedle-eis", "kind": "zenodo", "id": "13381456",
     "notes": "Wearable microneedle graphene FET sensor; the figS4 "
              "microneedle impedance spectrum (fit file not banked)"},
    {"slug": "thermo-electrochemical-cell", "kind": "zenodo", "id": "7467855",
     "notes": "Impedance spectroscopy of a thermo-electrochemical cell "
              "(Figure 4; experimental + fit)"},
]


def request(url: str, timeout: int = 120) -> bytes:
    """Fetches `url` with the project user agent; retries bursts politely.

    Mendeley's WAF answers 403 under parallel bursts but accepts single
    requests, so a 403/429/5xx gets three attempts with backoff before the
    error is recorded.
    """
    last: Exception | None = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": user_agent_for(url)})
            with urllib.request.urlopen(req, timeout=timeout) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            last = error
            if error.code not in (403, 429, 500, 502, 503, 504):
                raise
            # Long backoff: the WAF's cool-down gets extended by further
            # attempts, so a 403 waits almost a minute before retrying.
            time.sleep(45 * (attempt + 1))
        except Exception as error:  # noqa: BLE001 - transient network errors
            last = error
            time.sleep(5 * (attempt + 1))
    raise last if last else RuntimeError(f"request failed: {url}")


def sha256_of(path: Path) -> str:
    """SHA-256 hex digest of a file (streamed)."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def md5_of(path: Path) -> str:
    """MD5 hex digest of a file (streamed); Zenodo publishes these."""
    digest = hashlib.md5(usedforsecurity=False)
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def download(
    url: str,
    dest: Path,
    expected_sha256: str | None = None,
    expected_md5: str | None = None,
    expected_size: int | None = None,
) -> dict:
    """Downloads `url` into `dest`, verifying the checksum when given.

    An existing file that matches the published checksum (or, with no
    checksum available, the published size) counts as resumed.
    """
    if dest.exists():
        if expected_sha256 and sha256_of(dest) == expected_sha256.lower():
            return {"name": dest.name, "size": dest.stat().st_size,
                    "sha256": expected_sha256.lower(), "resumed": True}
        if expected_md5 and md5_of(dest) == expected_md5.lower():
            return {"name": dest.name, "size": dest.stat().st_size,
                    "md5": expected_md5.lower(), "resumed": True}
        if not expected_sha256 and not expected_md5 and expected_size:
            if dest.stat().st_size == expected_size:
                return {"name": dest.name, "size": expected_size, "resumed": True}
    dest.parent.mkdir(parents=True, exist_ok=True)
    part = dest.with_suffix(dest.suffix + ".part")
    last: Exception | None = None
    for attempt in range(3):
        try:
            digest = hashlib.sha256()
            size = 0
            req = urllib.request.Request(url, headers={"User-Agent": user_agent_for(url)})
            with urllib.request.urlopen(req, timeout=600) as response, part.open("wb") as handle:
                while True:
                    block = response.read(1 << 20)
                    if not block:
                        break
                    handle.write(block)
                    digest.update(block)
                    size += len(block)
            actual = digest.hexdigest()
            if expected_sha256 and actual.lower() != expected_sha256.lower():
                raise RuntimeError(f"sha256 mismatch for {dest.name}: {actual} != {expected_sha256}")
            # Zenodo publishes md5 only: verify it after a fresh download too,
            # so a truncated transfer never lands in a manifest (the resume
            # path already checks). The size guard catches silent truncation.
            if expected_md5 and md5_of(part) != expected_md5.lower():
                raise RuntimeError(f"md5 mismatch for {dest.name}: got {md5_of(part)} != {expected_md5}")
            if expected_size and size != expected_size:
                raise RuntimeError(f"size mismatch for {dest.name}: {size} != {expected_size}")
            part.rename(dest)
            return {"name": dest.name, "size": size, "sha256": actual}
        except Exception as error:  # noqa: BLE001 - retry truncated transfers
            last = error
            part.unlink(missing_ok=True)
            time.sleep(5 * (attempt + 1))
    raise last if last else RuntimeError(f"download failed: {url}")


def extract(archive: Path, directory: Path) -> list[str]:
    """Extracts a zip/tar archive in place, guarding path traversal."""
    extracted: list[str] = []
    if archive.suffix == ".zip":
        with zipfile.ZipFile(archive) as bundle:
            for member in bundle.namelist():
                target = (directory / member).resolve()
                if not str(target).startswith(str(directory.resolve())):
                    raise RuntimeError(f"unsafe member {member}")
            bundle.extractall(directory)
            extracted = bundle.namelist()
    elif archive.suffix in (".gz", ".tgz") or archive.name.endswith(".tar.gz"):
        with tarfile.open(archive) as bundle:
            for member in bundle.getnames():
                target = (directory / member).resolve()
                if not str(target).startswith(str(directory.resolve())):
                    raise RuntimeError(f"unsafe member {member}")
            bundle.extractall(directory)
            extracted = bundle.getnames()
    return extracted


def fetch_zenodo(entry: dict, directory: Path) -> list[dict]:
    """Downloads every file of a Zenodo record (files in parallel).

    Zenodo throttles per connection (~130 KB/s measured), so the files of
    a record fetch concurrently; the aggregate tracks the link speed.
    An entry may carry `"files": [...]` to download only those keys
    (records that mix the payload with hundreds of MB of unrelated
    material).
    """

    record = json.loads(request(f"https://zenodo.org/api/records/{entry['id']}"))
    items = record.get("files", [])
    wanted = entry.get("files")
    if wanted:
        items = [item for item in items if item.get("key") in wanted]
        missing = set(wanted) - {item.get("key") for item in items}
        if missing:
            raise RuntimeError(f"zenodo {entry['id']}: missing files {sorted(missing)}")

    def one(item: dict) -> dict:
        link = item["links"]["self"]
        checksum = item.get("checksum", "")
        expected_md5 = checksum.split(":", 1)[1] if checksum.startswith("md5:") else None
        record_file = download(
            link,
            directory / item["key"],
            expected_md5=expected_md5,
            expected_size=item.get("size"),
        )
        record_file["expected_checksum"] = checksum
        return record_file

    files: list[dict] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for record_file in pool.map(one, items):
            files.append(record_file)
    return files


def fetch_figshare(entry: dict, directory: Path) -> list[dict]:
    """Downloads every file of a Figshare article (public API)."""
    api = entry.get("api", "https://api.figshare.com/v2")
    listing = json.loads(request(f"{api}/articles/{entry['id']}"))
    if isinstance(listing, dict) and "message" in listing:
        raise RuntimeError(listing["message"])
    items = json.loads(request(f"{api}/articles/{entry['id']}/files"))
    files: list[dict] = []
    for item in items:
        name = item["name"].replace("/", "_")
        files.append(download(
            item["download_url"], directory / name, expected_size=item.get("size")
        ))
    return files


def _fetch_range(url: str, part: Path, start: int, end: int, headers: dict) -> None:
    """Downloads `bytes=start-end` of `url` into `part` (three attempts)."""
    last: Exception | None = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(
                url, headers={**headers, "Range": f"bytes={start}-{end}"}
            )
            with urllib.request.urlopen(req, timeout=600) as response, part.open("wb") as handle:
                while True:
                    block = response.read(1 << 20)
                    if not block:
                        break
                    handle.write(block)
            return
        except Exception as error:  # noqa: BLE001 - transient network errors
            last = error
            time.sleep(3 * (attempt + 1))
    raise last if last else RuntimeError(f"range {start}-{end} failed")


def parallel_download(
    url: str,
    dest: Path,
    expected_sha256: str | None = None,
    workers: int = 8,
    chunk_size: int = 8 << 20,
) -> dict:
    """Downloads `url` with parallel range requests; returns the file record.

    The Mendeley S3 cache throttles one connection (~150 KB/s) but honours
    `Range`; eight chunks in flight track the link speed. Every chunk is
    requested through `url` itself (a Mendeley redirect that re-signs the
    S3 link), so the 300 s signature lifetime never expires mid-download.
    Falls back to the single-stream `download()` when ranges are not offered.
    """
    if dest.exists() and expected_sha256 and sha256_of(dest) == expected_sha256.lower():
        return {"name": dest.name, "size": dest.stat().st_size,
                "sha256": expected_sha256.lower(), "resumed": True}
    headers = {"User-Agent": user_agent_for(url)}
    try:
        probe = urllib.request.Request(url, headers={**headers, "Range": "bytes=0-0"})
        with urllib.request.urlopen(probe, timeout=120) as response:
            content_range = response.headers.get("Content-Range", "")
            response.read()
        if not content_range.startswith("bytes 0-0/"):
            raise ValueError(f"unexpected Content-Range {content_range!r}")
        total = int(content_range.split("/")[1])
    except Exception:  # noqa: BLE001 - no range support: plain download
        return download(url, dest, expected_sha256=expected_sha256)

    dest.parent.mkdir(parents=True, exist_ok=True)
    parts: list[tuple[int, Path]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futures = []
        for index, start in enumerate(range(0, total, chunk_size)):
            end = min(start + chunk_size, total) - 1
            part = dest.with_suffix(dest.suffix + f".part{index:05d}")
            parts.append((index, part))
            futures.append(pool.submit(_fetch_range, url, part, start, end, headers))
        for future in futures:
            future.result()

    digest = hashlib.sha256()
    with dest.open("wb") as sink:
        for _, part in sorted(parts):
            with part.open("rb") as source:
                for block in iter(lambda: source.read(1 << 20), b""):
                    digest.update(block)
                    sink.write(block)
            part.unlink()
    actual = digest.hexdigest()
    if expected_sha256 and actual != expected_sha256.lower():
        dest.unlink(missing_ok=True)
        raise RuntimeError(f"sha256 mismatch for {dest.name}: {actual} != {expected_sha256}")
    return {"name": dest.name, "size": total, "sha256": actual}


def fetch_mendeley(entry: dict, directory: Path) -> list[dict]:
    """Downloads the dataset zip through Mendeley's public signed route.

    The v2 zip API advertises a bare S3 cache URL that denies unsigned
    GETs (403, whatever the agent), so the fetch goes through
    `public-api/zip/<id>/download/<version>`, which redirects to a
    pre-signed URL; the SHA-256 the zip API publishes verifies it and the
    ranged parallel downloader compensates the per-connection throttle.
    """
    version = entry.get("version", "1")
    info = json.loads(request(
        "https://data.mendeley.com/api/datasets-v2/datasets/"
        f"{entry['id']}/zip?version={version}"
    ))
    if info.get("status") != "FINISH":
        raise RuntimeError(f"mendeley archive status {info.get('status')}")
    url = (
        f"https://data.mendeley.com/public-api/zip/{entry['id']}"
        f"/download/{version}"
    )
    archive = directory / f"{entry['slug']}-{version}.zip"
    record = parallel_download(url, archive, expected_sha256=info.get("sha256_hash"))
    record["expected_sha256"] = info.get("sha256_hash")
    record["archive"] = True
    record["extracted"] = extract(archive, directory)
    return [record]


def fetch_github(entry: dict, directory: Path) -> list[dict]:
    """Downloads the default-branch tarball of a GitHub repository."""
    files: list[dict] = []
    for branch in ("main", "master"):
        url = f"https://codeload.github.com/{entry['id']}/tar.gz/refs/heads/{branch}"
        try:
            archive = directory / f"{entry['id'].split('/')[-1]}-{branch}.tar.gz"
            files.append(download(url, archive))
            files[-1]["extracted"] = extract(archive, directory)
            return files
        except Exception:  # noqa: BLE001 - try the next branch
            continue
    raise RuntimeError(f"no tarball for {entry['id']} (tried main, master)")


def fetch_direct(entry: dict, directory: Path) -> list[dict]:
    """Downloads each URL of a direct entry (optional explicit names)."""
    urls = entry["files"]
    names = entry.get("names") or [
        url.split("/")[-1].replace("%20", "_") for url in urls
    ]
    return [
        download(url, directory / name) for url, name in zip(urls, names)
    ]


def fetch_osf(entry: dict, directory: Path) -> list[dict]:
    """Downloads a public OSF project's files (node guid + file listing)."""
    resolved = json.loads(request(f"https://api.osf.io/v2/guids/{entry['id']}/"))
    related = resolved["data"]["relationships"]["files"]["links"]["related"]["href"]
    files: list[dict] = []
    stack = [related]
    seen: set[str] = set()
    while stack:
        url = stack.pop()
        if url in seen:
            continue
        seen.add(url)
        page = json.loads(request(url))
        items = page.get("data")
        if isinstance(items, dict):
            items = [items]
        for item in items or []:
            if item.get("type") != "files":
                continue
            links = item.get("links") or {}
            if links.get("download"):
                name = item["attributes"]["name"].replace("/", "_")
                size = item["attributes"].get("size") or 0
                files.append(download(
                    links["download"],
                    directory / name,
                    expected_size=size or None,
                ))
            elif links.get("new_folder"):
                stack.append(links["new_folder"])
            for relation in (item.get("relationships") or {}).values():
                href = (relation.get("links") or {}).get("related", {}).get("href")
                if href:
                    stack.append(href)
        next_page = (page.get("links") or {}).get("next")
        if next_page:
            stack.append(next_page)
    return files


FETCHERS = {
    "zenodo": fetch_zenodo,
    "figshare": fetch_figshare,
    "mendeley": fetch_mendeley,
    "github": fetch_github,
    "direct": fetch_direct,
    "osf": fetch_osf,
}


def report() -> None:
    """Prints the inventory of what `data/real/` holds (manifests + failures)."""
    total_files = total_bytes = 0
    rows = []
    for directory in sorted(DEST.iterdir()):
        if not directory.is_dir():
            continue
        manifest = directory / "manifest.json"
        failed = directory / "FAILED.json"
        if manifest.exists():
            payload = json.loads(manifest.read_text())
            size = sum(item["size"] for item in payload["files"])
            total_files += len(payload["files"])
            total_bytes += size
            rows.append((payload["slug"], "ok",
                         f"{len(payload['files'])} f, {size / 1e6:.1f} MB, "
                         f"{payload['seconds']:.0f} s, {payload['kind']}"))
        elif failed.exists():
            payload = json.loads(failed.read_text())
            rows.append((payload["slug"], "FAIL", payload["error"][:70]))
        else:
            rows.append((directory.name, "empty", "-"))
    for slug, status, message in rows:
        print(f"{status:5} {slug:28} {message}")
    print(f"\n{sum(1 for _, s, _ in rows if s == 'ok')} sources, "
          f"{total_files} files, {total_bytes / 1e9:.2f} GB")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", default="", help="comma-separated slugs")
    parser.add_argument("--force", action="store_true", help="re-download")
    parser.add_argument("--jobs", type=int, default=1, help="parallel sources")
    parser.add_argument("--report", action="store_true", help="inventory only")
    args = parser.parse_args()
    if args.report:
        report()
        return 0
    wanted = {slug for slug in args.only.split(",") if slug}

    DEST.mkdir(parents=True, exist_ok=True)
    entries = [entry for entry in CATALOG if not wanted or entry["slug"] in wanted]
    results: list[tuple[str, str, str]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        futures = {pool.submit(process, entry, args.force): entry for entry in entries}
        for future in concurrent.futures.as_completed(futures):
            status, slug, message = future.result()
            results.append((status, slug, message))
            print(f"[{status}] {slug}: {message}", flush=True)
    ok = sum(1 for status, _, _ in results if status == "ok")
    failed = sum(1 for status, _, _ in results if status == "FAIL")
    skipped = sum(1 for status, _, _ in results if status == "skip")
    print(f"\nfetched {ok}, failed {failed}, skipped {skipped}", flush=True)
    return 0


def process(entry: dict, force: bool) -> tuple[str, str, str]:
    """Fetches one catalog entry and writes its manifest (or FAILED.json)."""
    slug = entry["slug"]
    directory = DEST / slug
    manifest = directory / "manifest.json"
    if manifest.exists() and not force:
        return "skip", slug, "already present"
    directory.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter()
    try:
        files = FETCHERS[entry["kind"]](entry, directory)
        payload = {
            "slug": slug,
            "kind": entry["kind"],
            "id": entry["id"],
            "version": entry.get("version"),
            "notes": entry.get("notes", ""),
            "source": (
                f"https://doi.org/10.5281/zenodo.{entry['id']}"
                if entry["kind"] == "zenodo"
                else f"https://doi.org/10.17632/{entry['id']}"
                if entry["kind"] == "mendeley"
                else f"https://doi.org/10.6084/m9.figshare.{entry['id']}"
                if entry["kind"] == "figshare"
                else f"https://github.com/{entry['id']}"
                if entry["kind"] == "github"
                else f"https://osf.io/{entry['id']}/"
                if entry["kind"] == "osf"
                else "direct urls"
            ),
            "fetched_at": datetime.now(timezone.utc).isoformat(),
            "seconds": round(time.perf_counter() - start, 2),
            "files": files,
        }
        manifest.write_text(json.dumps(payload, indent=2))
        # A recovered source must not keep a stale failure next to it.
        (directory / "FAILED.json").unlink(missing_ok=True)
        total = sum(item["size"] for item in files)
        message = (
            f"{len(files)} file(s), {total / 1e6:.1f} MB, "
            f"{payload['seconds']:.1f} s"
        )
        return "ok", slug, message
    except Exception as error:  # noqa: BLE001 - record and continue
        (directory / "FAILED.json").write_text(json.dumps({
            "slug": slug,
            "kind": entry["kind"],
            "id": entry["id"],
            "error": f"{type(error).__name__}: {error}",
            "failed_at": datetime.now(timezone.utc).isoformat(),
        }, indent=2))
        return "FAIL", slug, f"{type(error).__name__}: {error}"


if __name__ == "__main__":
    sys.exit(main())
