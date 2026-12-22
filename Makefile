# Public paper release targets.
PYTHON ?= python3
# Date of the paper documents: scripts/paper/paper_date.py (the complete PDF
# below takes it from there too).
export SOURCE_DATE_EPOCH ?= $(shell $(PYTHON) -c "import sys; sys.path.insert(0, 'scripts/paper'); import paper_date; print(paper_date.EPOCH)")
# Figures use the repository's own environment when it exists (scripts/setup_envs.sh).
FIGPY ?= $(if $(wildcard .venv/paper/bin/python),.venv/paper/bin/python,$(PYTHON))

.PHONY: smoke verify figures paper docx submission complete check checksums python-test python-develop docs docs-dev fast-suite

smoke:
	$(PYTHON) scripts/paper/capsule.py

figures:
	$(FIGPY) scripts/paper/jes_figures.py

paper:
	$(PYTHON) scripts/paper/make_pdf.py --input paper/MANUSCRIPT.md --output paper/MANUSCRIPT.pdf
	$(PYTHON) scripts/paper/make_pdf.py --input paper/SUPPLEMENT.md --output paper/SUPPLEMENT.pdf --supplement
	$(PYTHON) scripts/paper/cover_letter.py --input paper/submission/cover_letter.md --output paper/submission/cover_letter.pdf

docx:
	$(PYTHON) scripts/paper/make_docx.py --input paper/MANUSCRIPT.md --output paper/MANUSCRIPT.docx

submission: complete docx
	$(PYTHON) scripts/paper/submission_package.py

complete: paper
	cd paper && if command -v pdflatex >/dev/null; then pdflatex -interaction=nonstopmode complete.tex >/dev/null \
	&& pdflatex -interaction=nonstopmode complete.tex >/dev/null && rm -f complete.aux complete.log complete.out; \
	else tectonic complete.tex; fi && mv -f complete.pdf EIS-INFER-complete.pdf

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

# Documentation site (docs-site/, VitePress): the WebAssembly playground module,
# the generated references and the static build.
docs:
	cd docs-site && npm install --no-audit --no-fund && npm run wasm && npm run build

docs-dev:
	cd docs-site && npm run dev

# Fast suite (scripts/fastsuite/suite.py): every sealed-test endpoint plus the
# physical-circuit sets for one engine build, paired against a stored reference
# run, in under two hours on 28 threads.
#   make fast-suite BIN=target/release/eis NAME=<tag> REF=<reference tag>
fast-suite:
	$(PYTHON) scripts/fastsuite/suite.py run --binary $(BIN) --name $(NAME) --ref $(REF) --workers 14
