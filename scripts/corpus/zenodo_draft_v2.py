#!/usr/bin/env python3
"""Create or refresh the Zenodo draft of corpus v2. It never publishes.

A new version of the record keeps the concept DOI. Review the draft on the
web and press Publish there.

    ZENODO_TOKEN=... python3 scripts/corpus/zenodo_draft_v2.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from zenodo_common import API, md5, request_with_retries, token_from_environment  # noqa: E402

RECORD = ROOT.parent / "eis-infer-corpus-release" / "v2" / "record"
PUBLISHED = 25197195  # any published version of the concept record
UBA = "Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires"
IQUIFIB = "IQUIFIB, CONICET–Universidad de Buenos Aires"


def call(method: str, url: str, headers: dict, **kwargs) -> dict:
    if hasattr(kwargs.get("data"), "read"):
        r = requests.request(method, url, headers=headers, timeout=3600, **kwargs)
    else:
        r = request_with_retries(method, url, headers=headers, **kwargs)
    if r.status_code >= 400:
        raise SystemExit(f"{method} {url}: HTTP {r.status_code} {r.text[:600]}")
    return r.json() if r.content else {}


def metadata() -> dict:
    sources = json.loads((ROOT / "corpus" / "sources.json").read_text())
    manifest = json.loads((RECORD / "manifest.json").read_text())
    t = manifest["totals"]
    data = sorted({d for v in sources["banks"].values() for d in v})
    papers = sorted({d for v in sources["related"].values() for d in v})
    related = [{"identifier": d, "relation": "isDerivedFrom"} for d in data]
    related += [{"identifier": d, "relation": "references"} for d in papers]
    related += [{"identifier": "https://github.com/jigonzalez930209/eis-infer",
                 "relation": "isSupplementTo", "resource_type": "software"},
                {"identifier": "https://github.com/BatteryDEV/AutoECM", "relation": "isDerivedFrom"},
                {"identifier": "https://github.com/NatLabRockies/battery_capacity_from_eis",
                 "relation": "isDerivedFrom"}]
    both = f"{UBA}; {IQUIFIB}"
    return {
        "title": "EIS corpus — normalized engine-ready spectra (v2)",
        "upload_type": "dataset", "version": "2.0.1", "language": "eng",
        "access_right": "open", "license": "cc-by-4.0", "prereserve_doi": True,
        "creators": [{"name": "González, José Iván", "affiliation": both},
                     {"name": "Carballo, Romina", "affiliation": both},
                     {"name": "Bonetto, María Celina", "affiliation": both},
                     {"name": "Sobral, Santiago", "affiliation": IQUIFIB},
                     {"name": "Mayo Yanes, Eduardo"}],
        "description": (
            f"<p>{t['spectra']:,} electrochemical impedance spectra in {t['banks']} banks "
            f"({t['points']:,} points): the spectra used to develop and test EIS-Infer, "
            "normalized to id, label, frequency_hz, z_re, z_im. It includes public banks, "
            "synthetic sets and the laboratory measurements of this project with their "
            "instrument exports.</p><p>The compilation and the data measured or generated "
            "by this project are CC BY 4.0. Third-party spectra are not relicensed: each "
            "bank keeps the licence of its source, some are non-commercial (CC BY-NC) and "
            "some sources declare no licence. SOURCES.md lists the source, citation and "
            "licence of every bank; CITATIONS.bib gives the references. Cite the sources "
            "of the banks you use.</p><p>Version 2.0.1 corrects two source DOIs that had moved from "
            "Zenodo to Dryad (neural-electrode-eis, graphene-epoxy-corrosion) and normalizes "
            "the licence names.</p>"),
        "keywords": ["electrochemical impedance spectroscopy", "EIS", "equivalent circuit",
                     "normalized dataset", "batteries", "corrosion", "fuel cells", "biosensors"],
        "related_identifiers": related,
    }


def main() -> None:
    token = token_from_environment()
    if not token:
        raise SystemExit("ZENODO_TOKEN is required")
    auth = {"Authorization": f"Bearer {token}"}
    base = f"{API}/deposit/depositions"
    old = call("GET", f"{base}/{PUBLISHED}", auth)
    mine = call("GET", f"{base}?all_versions=true&size=100", auth)
    open_draft = [d for d in mine
                  if d.get("conceptrecid") == old["conceptrecid"] and not d["submitted"]]
    if open_draft:
        url = f"{base}/{open_draft[0]['id']}"
    else:
        url = call("POST", f"{base}/{PUBLISHED}/actions/newversion", auth)["links"]["latest_draft"]
    draft = call("GET", url, auth)
    if draft.get("submitted") or draft["id"] == PUBLISHED:
        raise SystemExit("the latest version is not a draft; nothing changed")
    files = sorted(RECORD.iterdir())
    # Files already in the draft with the right checksum are kept; the rest
    # (inherited from v1, or stale) are removed.
    wanted = {p.name: md5(p) for p in files}
    have = set()
    for f in draft.get("files", []):
        if wanted.get(f["filename"]) == f["checksum"].removeprefix("md5:"):
            have.add(f["filename"])
        else:
            call("DELETE", f"{base}/{draft['id']}/files/{f['id']}", auth)
    for path in files:
        if path.name in have:
            continue
        with path.open("rb") as handle:  # streamed, not read into memory
            up = call("PUT", f"{draft['links']['bucket']}/{path.name}", auth, data=handle)
        if up["checksum"].removeprefix("md5:") != wanted[path.name]:
            raise SystemExit(f"checksum mismatch: {path.name}")
        print("uploaded", path.name, flush=True)
    done = call("PUT", f"{base}/{draft['id']}", {**auth, "Content-Type": "application/json"},
                data=json.dumps({"metadata": metadata()}))
    info = {"record_id": done["id"], "published": done["submitted"],
            "reserved_doi": done["metadata"]["prereserve_doi"]["doi"],
            "review": f"https://zenodo.org/uploads/{done['id']}", "files": len(files)}
    (ROOT / "corpus" / "zenodo" / "v2-draft.json").write_text(json.dumps(info, indent=2) + "\n")
    print(json.dumps(info, indent=2))


if __name__ == "__main__":
    main()
