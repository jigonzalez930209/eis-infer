#!/usr/bin/env bash
# Builds the two Python environments the repository needs, inside the repository
# (.venv/ is gitignored). Nothing is read from or written to the home directory.
#   .venv/paper    figures, tables, PDF checks (requirements.txt)
#   .venv/autoeis  external comparison: AutoEIS 0.0.44, impedance.py, pyimpspec
# Requires `uv` (https://docs.astral.sh/uv/). Usage: scripts/setup_envs.sh
set -euo pipefail
cd "$(dirname "$0")/.."
command -v uv >/dev/null || { echo "setup_envs: install uv first" >&2; exit 64; }

uv venv --quiet --clear .venv/paper
uv pip install --quiet --python .venv/paper/bin/python -r requirements.txt
echo "paper environment: $(.venv/paper/bin/python -c 'import matplotlib; print("matplotlib", matplotlib.__version__)')"

uv venv --quiet --clear .venv/autoeis
uv pip install --quiet --python .venv/autoeis/bin/python \
  "autoeis==0.0.44" "impedance==1.7.1" "pyimpspec==5.2.0" matplotlib
.venv/autoeis/bin/python scripts/evaluation/setup_autoeis.py
echo "autoeis environment ready: .venv/autoeis"
