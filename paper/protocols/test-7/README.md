# Test 7 — files

* `LAB_PLAN.md` — laboratory plan (Spanish): networks, chain measurements, settings.
* `PROTOCOL.md` — the sealed protocol; frozen by `scripts/test7/lab.py freeze`.
* `metadata.csv` — template, one row per exported sweep (fields in PROTOCOL §4).
* `components.csv` — template, one row per physical component (fields in PROTOCOL §4).

Copy both CSV files into the source folder `datasets/<YYYYMMDD>/` next to the
unedited exports, fill them in, delete the example rows, then run

    python3 scripts/test7/lab.py check --source datasets/<YYYYMMDD>    # validates, writes nothing
    python3 scripts/test7/lab.py freeze --source datasets/<YYYYMMDD>   # then commit and push
    # archive the frozen commit at Zenodo
    python3 scripts/test7/lab.py bind --binary <released eis> --zenodo-doi <doi>   # commit and push
    python3 scripts/test7/lab.py open --out <run directory>

No engine may run on these files before `open`.
