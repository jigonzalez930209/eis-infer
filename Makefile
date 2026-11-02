# Public paper release targets.
PYTHON ?= python3
# Figures use the repository's own environment when it exists (scripts/setup_envs.sh).
FIGPY ?= $(if $(wildcard .venv/paper/bin/python),.venv/paper/bin/python,$(PYTHON))

.PHONY: smoke verify tables figures paper complete check checksums python-test python-develop

smoke:
	$(PYTHON) scripts/paper/capsule.py

tables:
	$(PYTHON) scripts/paper/tables.py --write

figures:
	$(FIGPY) scripts/paper/figures.py --write

paper:
	$(PYTHON) scripts/paper/make_pdf.py --input paper/MANUSCRIPT.md --output paper/MANUSCRIPT.pdf
	$(PYTHON) scripts/paper/make_pdf.py --input paper/SUPPLEMENT.md --output paper/SUPPLEMENT.pdf --with-tables

complete: paper
	cd paper && tectonic complete.tex && mv -f complete.pdf EIS-INFER-complete.pdf

check:
	$(PYTHON) scripts/paper/verify.py

checksums:
	$(PYTHON) scripts/paper/checksums.py --write

verify:
	./scripts/verify.sh

python-test:
	PYTHONPATH=python $(PYTHON) -m unittest discover -s python/tests -q

# Build the native extension into the active virtualenv (needs maturin).
python-develop:
	cd python && maturin develop --release
