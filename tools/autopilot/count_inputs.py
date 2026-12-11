#!/usr/bin/env python3
"""count_inputs: the tables the count reads are committed before they are read (REVIEW-R28: a checkout restored to HEAD at 12-08 13:19
dropped uncommitted exclude rows and the signed count flapped).  A committed row cannot be lost by restoring the checkout."""
import subprocess
from pathlib import Path

INPUTS = tuple("lanes/" + n for n in (
    "COUNT-DO-NOT-COUNT.tsv", "COUNT-REVOKED.tsv", "SIGNED-EXCLUDE.tsv", "DIE-BOUND.tsv", "DB-OUTLINE.tsv", "SLOT-OUTLINES.tsv",
    "OUTLINE-AGREED.tsv", "COUNT-ALIAS.tsv", "COUNT-OWNER-RETIRED.tsv", "DIE-OBLIGATION.tsv", "DIE-KEEPOUT-EXTRA.tsv", "SLOT-CHECK.tsv",
    "SLOT-CLEARED.tsv", "PCCLK-CHECK.tsv", "COLREPAIR-PROVEN.tsv", "LEC-UNIT.tsv", "LEC-EVIDENCE.tsv", "LEC-OVERRIDE.tsv",
    "COUNT-LEC-AUDIT.tsv", "SHORT-SCAN.tsv", "PWR-PRECHECK.tsv", "SIGNED-VERIFIED.tsv", "OLD-STACK.tsv", "RECORD-DB.tsv",
    "STAGE2-TIMING.tsv", "MERGED-DRC.tsv",
    # 12-10 21:46 hub loss: tables edited by hand after the last autosave were reverted by a sync; these are committed with the rest
    "EXCLUDE-LIFT-OK.tsv", "ROUTER-DRC-READ.tsv", "MDRC-WITNESS.tsv", "MARKS-JOBS.tsv", "M10-M11-EXCEPTIONS.tsv", "GATE-UNVERIFIABLE.tsv",
    "DIE-FIT.tsv", "DIEBAY-GATE.tsv", "DIEBAY-READBACK.tsv", "DRC-FRESH.tsv", "COLUMN-DECK.tsv", "COLUMN-DECK-WITHDRAWN.tsv",
    "MDRC-COLUMN-OPENPINS.tsv", "STAGE1-SERIES.tsv", "COUNT-CHANGES.tsv"))


def dirty(coord):
    """inputs that exist and are modified or untracked; None when git cannot say"""
    try:
        r = subprocess.run(["git", "-C", str(coord), "status", "--porcelain", "--untracked-files=all", "--"] + list(INPUTS),
                           capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if r.returncode:
        return None
    return [ln[3:].strip() for ln in r.stdout.splitlines() if ln and (Path(coord) / ln[3:].strip()).exists()]


def commit(coord, why="count inputs read by the count"):
    """-> (True, committed files) or (False, reason).  A coord directory without bin/coord-commit.sh (a test) has nothing to commit."""
    tool = Path(coord) / "bin" / "coord-commit.sh"
    if not tool.exists():
        return True, []
    files = dirty(coord)
    if files is None:
        return False, "git status of the count inputs failed"
    if not files:
        return True, []
    try:
        r = subprocess.run([str(tool), why] + files, cwd=str(coord), capture_output=True, text=True, timeout=300)
    except (OSError, subprocess.TimeoutExpired) as e:
        return False, "commit of %s failed: %s" % (" ".join(files), e)
    if dirty(coord):
        return False, "still uncommitted after coord-commit: %s | %s" % (" ".join(dirty(coord) or files), (r.stdout + r.stderr).strip()[-200:])
    return True, files
