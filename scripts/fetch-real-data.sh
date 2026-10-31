#!/usr/bin/env bash
# Downloads public real EIS datasets used for validation.
#
# Source: impedance.py example data (MIT license), ECS Hack Week repository.
# Files cover Autolab, BioLogic, CH Instruments, Gamry, Parstat, Powersuite,
# VersaStudio and ZPlot exports, plus a headerless CSV and a deliberately
# malformed BioLogic file without a frequency column.
set -euo pipefail

directory="${1:-data/real}"
base="https://raw.githubusercontent.com/ECSHackWeek/impedance.py/master/data"
mkdir -p "$directory"

files=(
 exampleData.csv
 exampleDataAutolab.txt
 exampleDataBioLogic.mpt
 exampleDataBioLogic_MissingFreq.mpt
 exampleDataCHInstruments.txt
 exampleDataGamry.DTA
 exampleDataGamryABORT.DTA
 exampleDataParstat.txt
 exampleDataPowersuite.txt
 exampleDataVersaStudio.par
 exampleDataZPlot.z
 exampleDataZPlot_noComments.z
 Circuit1_EIS_1.z
 Circuit2_EIS_1.z
 Circuit3_EIS_1.z
)

for name in "${files[@]}"; do
 if [[ -f "$directory/$name" ]]; then
 echo "skip $name"
 continue
 fi
 curl -fsSL --max-time 60 "$base/$name" -o "$directory/$name"
 echo "got $name"
done
echo "datasets in $directory"
