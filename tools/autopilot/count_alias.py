#!/usr/bin/env python3
"""Owner counting decisions as tables (2026-12-01): alias element names of one design, and types retired from the type count."""
import os
from pathlib import Path

LANES = Path(os.environ.get("COUNT_COORD", str(Path.home() / "coord"))) / "lanes"


def _rows(path, n):
    try:
        lines = Path(path).read_text().splitlines()
    except OSError:
        return []
    return [f for f in (ln.split("\t") for ln in lines if ln.strip() and not ln.startswith("#")) if len(f) >= n]


def aliases(path=None):
    """-> {(die, alias element): element}"""
    return {(f[0], f[1]): f[2] for f in _rows(path or LANES / "COUNT-ALIAS.tsv", 3)}


def retired(path=None):
    """-> {(die, type): (module, reason)}"""
    return {(f[0], f[1]): (f[2], f[4]) for f in _rows(path or LANES / "COUNT-OWNER-RETIRED.tsv", 5)}


def retired_element(die, element, table):
    """True when an archived element is a retired type or its module"""
    return any(die == d and element in (t, m) for (d, t), (m, _) in table.items())
