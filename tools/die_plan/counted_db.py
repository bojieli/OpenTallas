#!/usr/bin/env python3
"""counted_db: THE record of a unit is the one whose database STAGE1-TALLY.tsv counts (R26 C5, 12-08).  No tool may take the
newest file instead: a unit with no counted row raises NotCounted, and a candidate that cannot be shown to be that database is
not used."""
import os
from pathlib import Path

TALLY = Path(os.environ.get("OT_STAGE1_TALLY", str(Path.home() / "coord" / "lanes" / "STAGE1-TALLY.tsv")))
DIE_OF = {"qwen_compute": "QC", "qc": "QC", "s81": "S81", "qwen_kvsys": "KV", "kv": "KV", "head": "HEAD", "s81_head": "HEAD"}


class NotCounted(RuntimeError):
    pass


def table(path=None):
    """{(DIE, unit): (database sha256, record sha256)} of the counted rows"""
    import viewpull
    f = Path(path or TALLY)
    if not f.is_file():
        raise NotCounted("no count table %s" % f)
    return viewpull.counted(f.read_text().splitlines())


def counted(die, unit, rows=None):
    rows = table() if rows is None else rows
    key = (DIE_OF.get(str(die).lower(), die), unit)
    if key not in rows:
        raise NotCounted("%s %s has no counted record" % key)
    return rows[key]


def of_unit(unit, rows=None):
    """for callers that know the unit but not the die: the one counted database of that name; ambiguity raises"""
    rows = table() if rows is None else rows
    got = sorted({v for (_d, u), v in rows.items() if u == unit})
    if len(got) != 1:
        raise NotCounted("%s: %d counted records" % (unit, len(got)))
    return got[0]
