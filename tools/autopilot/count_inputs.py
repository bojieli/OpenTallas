#!/usr/bin/env python3
"""count_inputs: the tables the count reads are committed before they are read (REVIEW-R28: a checkout restored to HEAD at 12-08 13:19
dropped uncommitted exclude rows and the signed count flapped).  A committed row cannot be lost by restoring the checkout."""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hub_coord  # noqa: E402  (stdlib only; the name of the ledger-row baseline lives there)

INPUTS = tuple("lanes/" + n for n in (
    "CODEX-DNC-LIFT.tsv", "COUNT-DO-NOT-COUNT.tsv", "COUNT-REVOKED.tsv", "SIGNED-EXCLUDE.tsv", "DIE-BOUND.tsv", "DB-OUTLINE.tsv", "SLOT-OUTLINES.tsv",
    "OUTLINE-AGREED.tsv", "COUNT-ALIAS.tsv", "COUNT-OWNER-RETIRED.tsv", "DIE-OBLIGATION.tsv", "DIE-KEEPOUT-EXTRA.tsv", "SLOT-CHECK.tsv",
    "SLOT-CLEARED.tsv", "PCCLK-CHECK.tsv", "COLREPAIR-PROVEN.tsv", "LEC-UNIT.tsv", "LEC-EVIDENCE.tsv", "LEC-OVERRIDE.tsv", "EQUIV-PROOF-LOST.tsv",
    "COUNT-LEC-AUDIT.tsv", "SHORT-SCAN.tsv", "PWR-PRECHECK.tsv", "SIGNED-VERIFIED.tsv", "OLD-STACK.tsv", "RECORD-DB.tsv",
    "STAGE2-TIMING.tsv", "MERGED-DRC.tsv", "INDEX-RECORD.tsv", "MDRC-WAIVER-ALLOW.tsv", "MDRC-WAIVER-RULED.tsv", "COUNT-DIRECT.tsv",
    # 12-10 21:46 hub loss: tables edited by hand after the last autosave were reverted by a sync; these are committed with the rest
    "EXCLUDE-LIFT-OK.tsv", "ROUTER-DRC-READ.tsv", "MDRC-WITNESS.tsv", "MARKS-JOBS.tsv", "M10-M11-EXCEPTIONS.tsv", "GATE-UNVERIFIABLE.tsv",
    "DIE-FIT.tsv", "DIEBAY-GATE.tsv", "DIEBAY-READBACK.tsv", "DRC-FRESH.tsv", "COLUMN-DECK.tsv", "COLUMN-DECK-WITHDRAWN.tsv",
    "MDRC-COLUMN-OPENPINS.tsv", "STAGE1-SERIES.tsv", "COUNT-CHANGES.tsv", "DRC-PROVEN-SERIES.tsv", "CANDIDATES-WAITING.tsv",
    # PUBLISH-PATH-TRUTH 12-16, found by the REQUIRED/OPTIONAL partition test: the count READS these
    # three and Gate A now REQUIRES them, but they were outside this list -- so the one guarantee this
    # module exists to give (committed BEFORE they are read, so a checkout restore cannot drop a hand
    # edit) did not cover them.  They are tracked in coord git, but committed later and by someone
    # else, which is precisely the 12-08 flap that created this module.  Committing a clean file is a
    # no-op: dirty() only ever lists the modified and untracked ones.
    "EXPORT-HOLD.tsv", "RECORD-PICK-LEGACY.tsv", "SWAP-ALLOWED.tsv", ".tally.last", "TYPE-STATUS.tsv", "UNIT-LEFT-ACK.tsv", "evidence/COUNTED-BYTES-GONE.tsv", "evidence/KV-TRIM-SPACING.tsv",
    "evidence/SIGNED-DRC-SWEEP2/results.tsv", "evidence/SIGNED-DRC-SWEEP2/results-s81-other-lane.tsv",
    "evidence/S81-DRC-SWEEP-RESULTS.tsv", "evidence/S81-FAM-RECORD-DRC-RESULTS.tsv", "evidence/DRC-TRUTH-RESULTS.tsv", "evidence/PIN-GAP-RESULTS.tsv",
    # COORD 12-16 (PUBLISH-PATH-TRUTH): the ledger-row baseline the collapse gate checks against is a
    # recorded INPUT of the count, not scratch.  Two reasons, and the second is the stronger one.
    #   1. durability: an untracked baseline can be dropped by a routine hub sync restore, and the
    #      gate then falls back to "no record yet, nothing to compare".  That is a loud soft fail
    #      rather than a silent one, but it is still a path on which the collapse check STOPS
    #      EXISTING without anyone choosing that.  A gate whose reference can vanish by accident is a
    #      gate that quietly disarms.
    #   2. attribution: committed, a later reader can tell WHICH baseline a published number was
    #      gated on, instead of only that some gate ran.
    # Written by hub_coord.record_rows after a successful publish, so the copy committed at the top of
    # run N is exactly the one run N checked against (commit runs before _write_locked, record_rows
    # after it).  Named from the constant, never spelled twice.
    hub_coord.FLOOR_FILE))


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
