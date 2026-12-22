"""Date of the paper documents, the single place to change it.

Every PDF and Word file of the paper carries this date in its metadata
(SOURCE_DATE_EPOCH, read by pdfTeX, Tectonic and pandoc), so a rebuild gives
the same bytes. Set it to the date of submission: 1797951600 is
2026-12-22 12:00 (UTC-3). The dated text, the cover letter and the cover page
of ``paper/complete.tex``, carry the same date and are edited by hand.
"""
from __future__ import annotations

import os

EPOCH = "1797951600"


def environment() -> dict[str, str]:
    """The process environment with the paper date, unless the caller set one."""
    env = dict(os.environ)
    env.setdefault("SOURCE_DATE_EPOCH", EPOCH)
    return env
