#!/usr/bin/env python3
"""Archive the repository at HEAD and create a Zenodo software draft. It never publishes.

    ZENODO_TOKEN=... python3 scripts/corpus/zenodo_software_draft.py

The archive is ``git archive HEAD``: tracked files only, so nothing ignored
(credentials, environments, build output) can enter it.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from zenodo_common import API, md5, request_with_retries, token_from_environment  # noqa: E402

OUT = ROOT.parent / "eis-infer-corpus-release" / "software"
UBA = "Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires"
IQUIFIB = "IQUIFIB, CONICET–Universidad de Buenos Aires"
DATASET_CONCEPT = "10.5281/zenodo.23835929"


def call(method, url, headers, **kw):
    if hasattr(kw.get("data"), "read"):
        r = requests.request(method, url, headers=headers, timeout=3600, **kw)
    else:
        r = request_with_retries(method, url, headers=headers, **kw)
    if r.status_code >= 400:
        raise SystemExit(f"{method} {url}: HTTP {r.status_code} {r.text[:500]}")
    return r.json() if r.content else {}


def main() -> None:
    token = token_from_environment()
    if not token:
        raise SystemExit("ZENODO_TOKEN is required")
    if subprocess.run(["git", "status", "--porcelain", "--untracked-files=no"], cwd=ROOT,
                      capture_output=True, text=True).stdout.strip():
        raise SystemExit("uncommitted changes: commit first, the record must match a commit")
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                            text=True, check=True).stdout.strip()
    OUT.mkdir(parents=True, exist_ok=True)
    name = f"eis-infer-{commit[:7]}.zip"
    archive = OUT / name
    subprocess.run(["git", "archive", "--format=zip", "--prefix=eis-infer/", "-o", str(archive),
                    "HEAD"], cwd=ROOT, check=True)
    (OUT / "SHA256SUMS").write_text(f"{hashlib.sha256(archive.read_bytes()).hexdigest()}  {name}\n")
    both = f"{UBA}; {IQUIFIB}"
    meta = {
        "title": "EIS-Infer: auditable, library-constrained equivalent-circuit analysis of impedance spectra",
        "upload_type": "software", "version": f"commit {commit[:7]}", "language": "eng",
        "access_right": "restricted",
        "access_conditions": "Private until the manuscript is submitted; request access from the authors.",
        "license": "mit", "prereserve_doi": True,
        "creators": [{"name": "González, José Iván", "affiliation": both,
                      "orcid": "0009-0008-0561-3451"},
                     {"name": "Carballo, Romina", "affiliation": both},
                     {"name": "Bonetto, María Celina", "affiliation": both},
                     {"name": "Sobral, Santiago", "affiliation": IQUIFIB},
                     {"name": "Mayo Yanes, Eduardo"}],
        "description": (
            "<p>Rust engine, result and decision schemas, Python interface, manuscript, "
            "supplementary material, final tables and figures, protocols, sealed-test records, "
            "evaluated spectra and a reproduction capsule for EIS-Infer. It is the repository "
            f"at commit {commit}, as tracked by git.</p><p>The code is dual-licensed "
            "<b>MIT OR Apache-2.0</b> (files LICENSE-MIT and LICENSE-APACHE). The normalized "
            "spectra of the full corpus are in the dataset record "
            "<a href=\"https://doi.org/10.5281/zenodo.25241406\">10.5281/zenodo.25241406</a>; "
            "spectra of third parties under <code>datasets/</code> keep the licence of their "
            "source (see that record's SOURCES.md).</p>"),
        "keywords": ["electrochemical impedance spectroscopy", "equivalent circuit",
                     "model selection", "Rust", "reproducibility"],
        "related_identifiers": [
            {"identifier": "https://github.com/jigonzalez930209/eis-infer",
             "relation": "isSupplementTo", "resource_type": "software"},
            {"identifier": DATASET_CONCEPT, "relation": "isSupplementedBy",
             "resource_type": "dataset"}],
    }
    auth = {"Authorization": f"Bearer {token}"}
    base = f"{API}/deposit/depositions"
    state = OUT / "draft.json"
    if state.is_file():
        dep = call("GET", f"{base}/{json.loads(state.read_text())['record_id']}", auth)
    else:
        dep = call("POST", base, {**auth, "Content-Type": "application/json"}, data="{}")
    for f in dep.get("files", []):
        if f["filename"] != name or f["checksum"].removeprefix("md5:") != md5(archive):
            call("DELETE", f"{base}/{dep['id']}/files/{f['id']}", auth)
    if not any(f["filename"] == name and f["checksum"].removeprefix("md5:") == md5(archive)
               for f in dep.get("files", [])):
        with archive.open("rb") as handle:
            up = call("PUT", f"{dep['links']['bucket']}/{name}", auth, data=handle)
        if up["checksum"].removeprefix("md5:") != md5(archive):
            raise SystemExit("checksum mismatch")
    done = call("PUT", f"{base}/{dep['id']}", {**auth, "Content-Type": "application/json"},
                data=json.dumps({"metadata": meta}))
    info = {"record_id": done["id"], "published": done["submitted"], "commit": commit,
            "reserved_doi": done["metadata"]["prereserve_doi"]["doi"],
            "review": f"https://zenodo.org/uploads/{done['id']}", "file": name,
            "bytes": archive.stat().st_size}
    state.write_text(json.dumps(info, indent=2) + "\n")
    print(json.dumps(info, indent=2))


if __name__ == "__main__":
    main()
