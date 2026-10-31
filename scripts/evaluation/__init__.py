"""Evaluation layer of the JES manuscript.

This package reads the per-spectrum reports that the production engine
already wrote. It never imports engine internals and it never changes a
stored decision. The three conceptual layers of the roadmap are:

* ``engine`` — the Rust pipeline in ``crates/`` (frozen for this campaign);
* ``evaluation`` — this package: derive outcome variables, recompute rates,
  reclassify references and audit denominators;
* ``paper`` — the generated tables, figures and prose in
  ``paper-evaluation/`` and ``docs/paper/``.

Every generated artefact records its provenance (source commit, evaluation
commit, input manifest hash, generation time, operation type, refit and
rerank flags). Nothing here launches a fit unless a caller explicitly asks
for it.
"""

from __future__ import annotations

EVALUATION_VERSION = "1.0.0"
