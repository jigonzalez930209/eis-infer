#!/usr/bin/env bash
# Enforces the CONTRIBUTING.md rule: at most 500 lines per .rs file.
set -euo pipefail

limit=500
failed=0

while IFS= read -r file; do
 lines=$(wc -l <"$file")
 if ((lines > limit)); then
 echo "ERROR: $file has $lines lines (maximum $limit)"
 failed=1
 fi
done < <(find crates -type f -name '*.rs' | sort)

if ((failed)); then
 exit 1
fi
echo "OK: no .rs file exceeds $limit lines"
