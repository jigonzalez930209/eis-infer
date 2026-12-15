#!/usr/bin/env python3
"""Build version 2 of the normalized EIS corpus: everything used to develop and test.

Starts from the extracted, published v1 archive (10.5281/zenodo.23835930) and adds
the banks of ``datasets/banks`` that v1 does not hold, the synthetic draws of the
sealed tests, the raw laboratory exports and a citation and licence for every bank.
Bibliographic records come from ``corpus/sources.json`` (doi.org / DataCite) and
``paper/references.json``. Nothing is uploaded.

    python3 scripts/corpus/build_corpus_v2.py
"""
from __future__ import annotations

import csv, hashlib, json, re, shutil, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RELEASE = ROOT.parent / "eis-infer-corpus-release"
V1 = next((RELEASE / "v1-extracted").iterdir())
NAME = "eis-corpus-normalized-v2"
OUT = RELEASE / "v2" / NAME
RECORD = RELEASE / "v2" / "record"

SECTOR = {"laboratory": ("dummy-lab-20260505", "dummy-lab-test7", "ferri-lab-test9"),
          "reference-circuits": ("dummy-beaunier-lentka", "dummy-diode-lentka",
                                 "dummy-randles-miranda", "test8-public"),
          "synthetic": ("eisbench-d", "m9-impedancepy-a", "m9-impedancepy-b")}
SYNTHETIC_DRAWS = {
    "test-3": "evidence/archive/paper-development/manifests/test-3/synthetic",
    "test-4": "evidence/archive/paper-development/manifests/test-4/synthetic",
    "test-4-dev-V1": "evidence/archive/paper-development/protocols/test-4/development/draws/V1",
    "test-4-dev-V2": "evidence/archive/paper-development/protocols/test-4/development/draws/V2",
    "s3-replicate": "paper/evidence/s3-replicate/draw",
}
RAW = ("datasets/20260505", "datasets/20261119", "datasets/20261210",
       "paper/protocols/test-7", "paper/protocols/test-9")
# Associated articles (keys of paper/references.json) and sources without a dataset DOI.
ARTICLES = {"batterydev": "schaeffer2023", "nasa-pcoe": "saha2007nasa",
            "nrel-capacity-eis": "gasper2022nrel", "mustafa-lfp": "mustafa2024",
            "galeotti-lipo": "galeotti2023", "buchicchio": "buchicchio2022",
            "m9-impedancepy": "murbach2020"}
OWN = ("dummy-lab-", "ferri-lab-", "frozen500", "eisbench-d", "m9-impedancepy", "synthetic-tests")
# Licences the DOI registries do not report, or report ambiguously.
LICENCE = {"cobalt-corrosion": "CC BY-NC 4.0", "dummy-diode-lentka": "CC BY-NC 4.0",
           "dummy-beaunier-lentka": "CC BY 4.0 and CC BY-NC 4.0 (per file; see manifest)",
           "bronze-conservation": "CC BY-NC 3.0", "graphene-epoxy-corrosion": "CC0 1.0",
           "neural-electrode-eis": "CC0 1.0",
           "nrel-capacity-eis": "no licence declared by the source repository",
           "nasa-pcoe": "no licence stated; the source requests acknowledgement",
           "batterydev-all": "CC BY 4.0", "batterydev-unlabeled": "CC BY 4.0",
           "batterydev500": "CC BY 4.0"}
REPOSITORY = {"batterydev": "autoecm", "nrel-capacity-eis": "nrel_repo", "nasa-pcoe": "nasa_repo",
              "frozen500": "eis_infer", "eisbench-d": "eis_infer", "synthetic-tests": "eis_infer"}


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def write_bank(sector: str, bank: str, groups: list[tuple[str, Path]]) -> tuple[int, int]:
    """Tidy ``spectra.csv`` and ``truth.csv`` from per-spectrum or tidy files."""
    d = OUT / "banks" / sector / bank
    d.mkdir(parents=True, exist_ok=True)
    ids, points, truths, fields = set(), 0, [], []
    with open(d / "spectra.csv", "w", newline="") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(["id", "label", "frequency_hz", "z_re", "z_im"])
        for prefix, src in groups:
            truth = {r["id"]: r for r in csv.DictReader(open(src / "truth.csv"))} \
                if (src / "truth.csv").exists() else {}
            files = sorted((src / "spectra").glob("*.csv")) if (src / "spectra").is_dir() \
                else [src / "spectra.csv"]
            for f in files:
                for r in csv.DictReader(open(f)):
                    key = r.get("id") or f.stem
                    t = truth.get(key, {})
                    w.writerow([prefix + key, t.get("label") or t.get("family", ""),
                                r["frequency_hz"], r["z_re"], r["z_im"]])
                    ids.add(prefix + key)
                    points += 1
            for key, t in truth.items():
                truths.append({**t, "id": prefix + key})
                fields += [k for k in t if k not in fields]
    if truths:
        with open(d / "truth.csv", "w", newline="") as out:
            w = csv.DictWriter(out, fields, lineterminator="\n")
            w.writeheader()
            w.writerows(truths)
    return len(ids), points


def bib_entry(key: str, csl: dict) -> str:
    authors = " and ".join(
        a.get("literal") or f"{a.get('family', '')}, {a.get('given', '')}".strip(", ")
        for a in csl.get("author", []))
    year = csl.get("issued", {}).get("date-parts", [[""]])[0][0]
    fields = {"author": authors, "title": "{%s}" % " ".join(re.sub(r"<[^>]+>", "", csl.get("title", "")).split()),
              "year": year, "publisher": csl.get("publisher", ""), "doi": csl.get("DOI", "")}
    body = ",\n".join(f"  {k} = {{{v}}}" for k, v in fields.items() if v)
    return f"@misc{{{key},\n{body}\n}}\n"


def paper_entry(r: dict) -> str:
    fields = {"author": "{%s}" % r["authors"], "title": "{%s}" % r["title"],
              "journal": r.get("venue"), "year": r.get("year"), "volume": r.get("volume"),
              "pages": r.get("pages"), "doi": r.get("doi"), "url": r.get("url")}
    body = ",\n".join(f"  {k} = {{{v}}}" for k, v in fields.items() if v)
    return f"@article{{{r['key']},\n{body}\n}}\n"


def main() -> None:
    sources = json.load(open(ROOT / "corpus" / "sources.json"))
    refs = {r["key"]: r for r in json.load(open(ROOT / "paper" / "references.json"))["entries"]}
    shutil.rmtree(RELEASE / "v2", ignore_errors=True)
    shutil.copytree(V1, OUT)
    manifest = json.load(open(V1 / "manifest.json"))
    banks = {b["bank"]: b for b in manifest["banks"]}

    for sector, names in SECTOR.items():
        for bank in names:
            src = ROOT / "datasets" / "banks" / bank
            n, p = write_bank(sector, bank, [("", src)])
            for extra in ("manifest.json", "excluded.csv", "components.json", "chain.csv"):
                if (src / extra).exists():
                    name = "source-manifest.json" if extra == "manifest.json" else extra
                    text = (src / extra).read_text().replace("/home/alukard/github/eis-infer-paper/", "")
                    (OUT / "banks" / sector / bank / name).write_text(text)
            banks[bank] = {"bank": bank, "sector": sector, "spectra": n, "points": p}
    n, p = write_bank("synthetic", "synthetic-tests",
                      [(k + "/", ROOT / v) for k, v in SYNTHETIC_DRAWS.items()])
    banks["synthetic-tests"] = {"bank": "synthetic-tests", "sector": "synthetic",
                                "spectra": n, "points": p}

    # Raw laboratory exports and protocols, tracked files only.
    tracked = subprocess.run(["git", "ls-files", "-z", "--", *RAW], cwd=ROOT, check=True,
                             capture_output=True, text=True).stdout.split("\0")
    for rel in filter(None, tracked):
        dest = OUT / "laboratory-raw" / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, dest)

    # Which spectra each development or test campaign used.
    with open(OUT / "usage.csv", "w", newline="") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(["set", "file"])
        for kind in ("banks", "campaigns"):
            for f in sorted((ROOT / "datasets" / kind).glob("*/spectra/*.csv")):
                w.writerow([f"{kind}/{f.parts[-3]}", f.stem])

    # Citations and licences.
    bib, rows = {}, []
    for bank, b in sorted(banks.items()):
        keys = []
        for doi in sources["banks"].get(bank, []):
            rec = sources["dois"].get(doi, {})
            key = "src_" + doi.split("/")[-1].replace(".", "_")
            if rec.get("csl"):
                bib[key] = bib_entry(key, rec["csl"])
                keys.append(key)
            else:
                match = [r for r in refs.values() if r.get("doi") == doi]
                if match:
                    bib[match[0]["key"]] = paper_entry(match[0])
                    keys.append(match[0]["key"])
        for prefix, ref in ARTICLES.items():
            if bank.startswith(prefix):
                bib[ref] = paper_entry(refs[ref])
                keys.append(ref)
        for prefix, repo in REPOSITORY.items():
            if bank.startswith(prefix):
                r = sources["repositories"][repo]
                body = ",\n".join(f"  {k} = {{{v}}}" for k, v in r.items())
                bib[repo] = f"@misc{{{repo},\n{body}\n}}\n"
                keys.append(repo)
        for doi in sources["related"].get(bank, []):
            key = "art_" + "".join(c if c.isalnum() else "_" for c in doi)
            bib[key] = bib_entry(key, sources["dois"][doi]["csl"])
            keys.append(key)
        own = bank.startswith(OWN)
        if own:
            keys.append("this_dataset")
        if not keys:
            raise SystemExit(f"{bank}: no citation")
        lic = LICENCE.get(bank)
        if not lic and own:
            lic = "CC BY 4.0"
        if not lic:
            found = [x for d in sources["banks"].get(bank, [])
                     for x in (sources["dois"][d].get("license") or []) if x]
            spdx = [x for x in found if x.lower().startswith(("cc", "mit", "public"))]
            names = {"cc-by-4.0": "CC BY 4.0", "cc-by-nc-4.0": "CC BY-NC 4.0", "cc0-1.0": "CC0 1.0",
                     "cc-by-nc-3.0": "CC BY-NC 3.0", "mit": "MIT"}
            lic = "; ".join(dict.fromkeys(names.get(x.lower(), x) for x in spdx)) or "see source record"
        b["citation_keys"], b["licence"] = keys, lic
        b["source_dois"] = sources["banks"].get(bank, [])
        if b["source_dois"]:
            b["source_doi"] = b["source_dois"][0]
            b["source_url"] = "https://doi.org/" + b["source_dois"][0]
        for old_doi, new_doi in sources.get("superseded_dois", {}).items():
            if new_doi in b["source_dois"]:
                b["source"] = b["source"].replace(
                    f"Zenodo {old_doi}", f"Dryad {new_doi} (formerly Zenodo {old_doi})")
        d = OUT / "banks" / b["sector"] / bank
        b["files"] = {f.name: {"bytes": f.stat().st_size, "sha256": sha(f)}
                      for f in sorted(d.iterdir()) if f.name != "manifest.json"}
        path = d / "manifest.json"
        old = json.loads(path.read_text()) if path.exists() else {}
        path.write_text(json.dumps({**old, **b}, indent=2, ensure_ascii=False) + "\n")
        rows.append(b)
    bib["this_dataset"] = ("@misc{this_dataset,\n  author = {González, José Iván and Carballo, Romina and "
                           "Bonetto, María Celina and Sobral, Santiago and Mayo Yanes, Eduardo},\n"
                           "  title = {{EIS corpus, normalized engine-ready spectra (v2)}},\n"
                           "  year = {2026},\n  publisher = {Zenodo}\n}\n")
    (OUT / "CITATIONS.bib").write_text("\n".join(bib[k] for k in sorted(bib)))
    table = ["# Sources, citations and licences", "",
             "Cite the source of every bank you use (keys of `CITATIONS.bib`).",
             "Each source keeps its own licence; NC banks exclude commercial use.", "",
             "| sector | bank | spectra | DOI | citation keys | licence |",
             "| --- | --- | ---: | --- | --- | --- |"]
    for b in sorted(rows, key=lambda x: (x["sector"], x["bank"])):
        table.append(f"| {b['sector']} | `{b['bank']}` | {b['spectra']} | "
                     f"{' '.join(b['source_dois']) or '—'} | {', '.join(b['citation_keys'])} | {b['licence']} |")
    table += ["", "## Acknowledgements and primary studies", "",
              "`nasa-pcoe`: data from the NASA Ames Prognostics Center of Excellence repository;",
              "donated by B. Saha and K. Goebel.", "",
              "`single-dispersion` compiles measurements of earlier studies, as listed by its record:", ""]
    table += [f"- {r}" for r in sources["single_dispersion_references"]]
    (OUT / "SOURCES.md").write_text("\n".join(table) + "\n")
    for stale in ("PROVENANCE.md", "LICENSE-NOTES.md", "CHECKSUMS.txt", "README.md"):
        (OUT / stale).unlink(missing_ok=True)

    totals = {"banks": len(rows), "spectra": sum(b["spectra"] for b in rows),
              "points": sum(b["points"] for b in rows)}
    manifest.update(dataset=NAME, version="2.0.1", totals=totals, banks=rows,
                    sectors=sorted({b["sector"] for b in rows}))
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    (OUT / "README.md").write_text(f"""# EIS corpus, normalized engine-ready spectra (v2)

{totals['spectra']:,} spectra, {totals['banks']} banks, {totals['points']:,} points: the spectra used
to develop and test EIS-Infer.

- `banks/<sector>/<bank>/spectra.csv`: `id,label,frequency_hz,z_re,z_im` (see `FORMAT.md`).
- `laboratory-raw/`: instrument exports, component values and protocols of this project.
- `usage.csv`: the spectra of each bank and campaign used in the paper.
- `SOURCES.md`, `CITATIONS.bib`: source, citation and licence of every bank.
- `CHECKSUMS.txt`: SHA-256 of every file.

The compilation and the laboratory data of this project are CC BY 4.0. Third-party
spectra keep the licence of their source, listed per bank in `SOURCES.md`.
""")
    sums = [f"{sha(f)}  {f.relative_to(OUT).as_posix()}" for f in sorted(OUT.rglob("*")) if f.is_file()]
    (OUT / "CHECKSUMS.txt").write_text("\n".join(sums) + "\n")

    RECORD.mkdir(parents=True)
    archive = RECORD / f"{NAME}.tar.zst"
    subprocess.run(["tar", "--zstd", "-cf", str(archive), "-C", str(OUT.parent), NAME], check=True)
    for name in ("README.md", "FORMAT.md", "SOURCES.md", "CITATIONS.bib", "manifest.json"):
        shutil.copy2(OUT / name, RECORD / name)
    (RECORD / "CHECKSUMS.txt").write_text(
        "".join(f"{sha(f)}  {f.name}\n" for f in sorted(RECORD.iterdir()) if f.name != "CHECKSUMS.txt"))
    print(totals, f"{archive.stat().st_size/1e6:.0f} MB", archive)


if __name__ == "__main__":
    main()
