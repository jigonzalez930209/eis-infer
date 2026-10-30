# Public paper release targets.
PYTHON ?= python3
FIGPY ?= $(PYTHON)

.PHONY: smoke verify tables figures paper check checksums

smoke:
	$(PYTHON) scripts/paper/capsule.py

tables:
	$(PYTHON) scripts/paper/tables.py --write

figures:
	$(FIGPY) scripts/paper/figures.py --write

paper:
	$(PYTHON) scripts/paper/make_pdf.py --input paper/MANUSCRIPT.md --output paper/MANUSCRIPT.pdf
	$(PYTHON) scripts/paper/make_pdf.py --input paper/SUPPLEMENT.md --output paper/SUPPLEMENT.pdf --with-tables

check:
	$(PYTHON) scripts/paper/verify.py

checksums:
	$(PYTHON) scripts/paper/checksums.py --write

verify:
	./scripts/verify.sh
