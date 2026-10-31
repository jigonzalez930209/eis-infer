#!/usr/bin/env bash
# Downloads the BatteryDEV/QuantumScape labeled EIS benchmark (real data).
#
# The files are Python-list CSVs: `freq` (Hz), `Z` (complex ohm), `Circuit`
# (topology label) and fitted `Parameters`. The default destination is
# `data/real/batterydev`, which is git-ignored.
set -euo pipefail

DIR="${1:-data/real/batterydev}"
BASE="https://raw.githubusercontent.com/BatteryDEV/AutoECM/main/data"
mkdir -p "$DIR"
curl -sL -o "$DIR/le_name_mapping.json" "$BASE/le_name_mapping.json"
curl -sL -o "$DIR/train_data.csv" "$BASE/train_data.csv"
curl -sL -o "$DIR/test_data.csv" "$BASE/test_data.csv"
echo "BatteryDEV data written to $DIR"
