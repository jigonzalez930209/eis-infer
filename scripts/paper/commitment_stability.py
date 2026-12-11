#!/usr/bin/env python3
"""Stability of single-run commitments across optimizer seeds, full mode.

For every stored multi-seed set (ST3: 60 measured spectra x 6 seeds; test 7:
33 dummy-cell sweeps x 11 seeds), each run that ends in a selection state (a
commitment) is compared with the other seeds of the same spectrum: the share
of those runs that commit to the same circuit (canonical form), and the share
that select it whatever their state. It also applies a majority consensus
after the fact: a spectrum is committed when more than half of its seeds
commit to the same circuit, and the seed-42 commitments are counted against
it. Nothing is rerun.

    python3 scripts/paper/commitment_stability.py --set ST3=~/eis-dev-work/score/sw4/ST3 \
        --set T7=~/eis-dev-work/test7-open --out paper/evidence/engine/commitment-stability.json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from evaluation.reports import canonical  # noqa: E402

RESOLVED = {"stable_selection", "ambiguous_selection", "no_consensus"}


def runs(spectrum: Path) -> list[tuple[str, str | None]]:
    out = []
    for seed in sorted(spectrum.glob("seed-*")):
        final, v2 = seed / "final_report.json", seed / "report.json"
        if not (final.exists() and v2.exists()):
            continue
        selected = json.loads(final.read_text(encoding="utf-8"))["decision"].get("selected_circuit")
        state = json.loads(v2.read_text(encoding="utf-8"))["model_set_decision"]["state"]
        out.append((state, canonical(selected) if selected else None))
    return out


def runs_by_seed(spectrum: Path) -> dict[str, tuple[str, str | None]]:
    out = {}
    for seed in spectrum.glob("seed-*"):
        final, v2 = seed / "final_report.json", seed / "report.json"
        if final.exists() and v2.exists():
            selected = json.loads(final.read_text(encoding="utf-8"))["decision"].get("selected_circuit")
            state = json.loads(v2.read_text(encoding="utf-8"))["model_set_decision"]["state"]
            out[seed.name] = (state, canonical(selected) if selected else None)
    return out


def summarise(folder: Path) -> dict:
    commitments = pairs = same_commit = same_selected = 0
    spectra = with_commit = all_agree = consensus = seed42 = seed42_kept = 0
    # Identifiers may contain "/", so a spectrum is any folder holding seed-* runs.
    for spectrum in sorted({p.parent for p in folder.rglob("seed-*") if p.is_dir()}):
        seeds = runs(spectrum)
        if len(seeds) < 2:
            continue
        spectra += 1
        committed = [i for i, (state, _) in enumerate(seeds) if state in RESOLVED]
        if committed:
            with_commit += 1
        agree_here = True
        for i in committed:
            commitments += 1
            circuit = seeds[i][1]
            for j, (state, other) in enumerate(seeds):
                if j == i:
                    continue
                pairs += 1
                same_selected += other == circuit
                hit = state in RESOLVED and other == circuit
                same_commit += hit
                agree_here &= hit
        all_agree += bool(committed) and agree_here
        votes: dict = {}
        for i in committed:
            votes[seeds[i][1]] = votes.get(seeds[i][1], 0) + 1
        modal = max(votes, key=votes.get) if votes else None
        agreed = bool(votes) and 2 * votes[modal] > len(seeds)
        consensus += agreed
        first = runs_by_seed(spectrum).get("seed-42")
        if first and first[0] in RESOLVED:
            seed42 += 1
            seed42_kept += agreed and first[1] == modal
    return {"spectra": spectra, "seeds_per_spectrum": len(seeds) if spectra else 0,
            "committing_runs": commitments, "spectra_with_a_commitment": with_commit,
            "other_seed_pairs": pairs,
            "same_commitment": {"numerator": same_commit, "denominator": pairs},
            "same_selected": {"numerator": same_selected, "denominator": pairs},
            "every_seed_same_commitment": {"numerator": all_agree, "denominator": with_commit},
            "majority_consensus_spectra": consensus,
            "seed42_commitments": seed42,
            "seed42_commitments_kept_by_consensus": seed42_kept}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--set", action="append", required=True, help="NAME=DIR of <spectrum>/seed-*/ runs")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    payload = {}
    for item in args.set:
        name, folder = item.split("=", 1)
        payload[name] = summarise(Path(folder).expanduser())
        s = payload[name]
        print(f"{name}: {s['committing_runs']} committing runs on {s['spectra_with_a_commitment']}/{s['spectra']} spectra;"
              f" other seeds commit to the same circuit {s['same_commitment']['numerator']}/{s['same_commitment']['denominator']},"
              f" select it {s['same_selected']['numerator']}/{s['same_selected']['denominator']};"
              f" majority consensus on {s['majority_consensus_spectra']} spectra, seed-42 commitments kept"
              f" {s['seed42_commitments_kept_by_consensus']}/{s['seed42_commitments']}")
    args.out.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
