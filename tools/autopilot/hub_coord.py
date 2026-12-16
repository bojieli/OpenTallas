#!/usr/bin/env python3
"""hub_coord: the one absolute hub path that every counting and publishing tool resolves its ledgers
AND its outputs through, plus the fail-closed gates that stop a run instead of publishing a number
from a truncated or missing hold list.

PUBLISH-PATH-TRUTH 12-16.  `--coord` used to default to `Path.home() / "coord"`, and the usage lines
documented exactly that.  Measured on all nine hosts:

    intel2              ~/coord -> /srv/opentallas-scratch2/claude/hub-coord (the live hub)
                        lanes/COUNT-DO-NOT-COUNT.tsv: 1047 rows, 105 CFG7-CLOCK-OPEN holds
    hub / rtx-pro       ~/coord is a REAL, STALE directory; /srv/.../hub-coord does not exist
                        lanes/COUNT-DO-NOT-COUNT.tsv: 28 rows, 0 CFG7-CLOCK-OPEN holds, Nov 11 05:44
    epyc7/9/10/13       ~/coord is a real directory, the hold list does not exist at all
    epyc8/14, intel3    the same, with a stray copy of someone else's output beside it

So a tally run with the DOCUMENTED DEFAULT on the wrong machine read zero count-holds and published
as though none existed -- a silent no-op in the publish path, reached by doing what the usage line
said.  The owner's 12-06 ruling that the hub IS a build host makes that a live invocation.

Resolving through `~/coord` and calling `.resolve()` is NOT enough, and this is the correction this
census forced on the gap_audit fix landed earlier the same day: `.resolve()` follows intel2's symlink
to the real hub, but it cannot tell a stale real directory from the hub.  On a host where `~/coord`
is a real directory it reports success and reads the stale local copy.  Hence:

  * the default is the ABSOLUTE hub path, never `~/coord`;
  * anything else has to be asked for explicitly (flag, or the COUNT_COORD env already used by
    count_hourly.py), so a stray copy cannot drift onto a private tree by accident;
  * and when the resolved directory is not the hub and nothing asked for it, the run REFUSES, loudly,
    naming the path it found.  Failing closed beats publishing a plausible wrong number.

`/srv/opentallas-scratch2/claude/hub-coord` is NOT a shared mount -- it exists on intel2 and nowhere
else -- so refusing on the other eight hosts is the correct behaviour, not a portability bug.

OUTPUTS are covered as well as inputs.  A stray copy that still reads the hub but writes beside
itself is only half fixed, and one that reads a stray ledger and writes the hub's published file is
the actual disaster.  Callers take `lanes()` from here for both directions.
"""
import json
import os
from pathlib import Path

HUB_COORD = "/srv/opentallas-scratch2/claude/hub-coord"
HUB_NAME = "hub-coord"
COORD_ENV = "COUNT_COORD"          # the name count_hourly.py already uses; not a new one
CACHE_ENV = "COUNT_CACHE"
FLOOR_ENV = "COUNT_LEDGER_FLOOR"   # set to 0 to disable the shrink floor for a deliberate dry run
FLOOR_FILE = ".count-ledger-rows.json"
SHRINK_TOLERANCE = 0.5             # a required ledger may lose up to half its rows (holds get lifted
                                   # in bulk); 28 rows where 1047 is current is a 97% collapse

# Ledgers without which the published count is WRONG, not merely incomplete: every one of them can
# only ever remove credit (holds, revocations, exclusions, obligations) or decide which record a unit
# is counted from.  Absent, the count comes out larger and cleaner than the truth.  Deliberately NOT
# the whole of count_inputs.INPUTS: PWR-PRECHECK.tsv, S81-DRC-SWEEP-RESULTS.tsv,
# S81-SIGNED-DB-GONE-30.tsv and DIE-KEEPOUT-VIOLATED.tsv are genuinely absent on the live hub and are
# correctly treated as empty there.
REQUIRED_LEDGERS = (
    "COUNT-DO-NOT-COUNT.tsv",      # the hold list -- the file this whole lane exists for
    "COUNT-REVOKED.tsv",
    "SIGNED-EXCLUDE.tsv",
    "DIE-BOUND.tsv",
    "DB-OUTLINE.tsv",
    "DIE-OBLIGATION.tsv",
    "RECORD-PICK-LEGACY.tsv",
    "EXPORT-HOLD.tsv",
    "TYPE-STATUS.tsv",
)


class CoordError(RuntimeError):
    """the run must stop: no number is produced"""


def resolve(flag=None, env=COORD_ENV, default=HUB_COORD):
    """-> Path of the coord tree to read ledgers from and write outputs to.

    Precedence is explicit flag > env > absolute hub default.  The flag's argparse default MUST be
    None, or an unpassed flag silently outranks the env var and nobody notices.  An explicitly asked
    for tree (flag or env) is honoured without the hub check -- that is the escape hatch for tests
    and deliberate dry runs -- but it still has to exist, and the ledger gates below still apply, so
    `--coord ~/coord` on the wrong host is caught by the 28-rows-where-1047-is-current floor rather
    than quietly obeyed.
    """
    asked = flag or os.environ.get(env) or ""
    path = Path(asked or default)
    try:
        real = path.resolve(strict=True)
    except OSError:
        raise CoordError(
            "coord tree %s does not exist (asked for by %s)" % (path, "--coord" if flag else env if asked else "the built-in hub default")
            + ("" if asked else "; %s is the live hub and exists only on intel2 -- pass --coord or set %s to run anywhere else" % (default, env)))
    if not (real / "lanes").is_dir():
        raise CoordError("coord tree %s has no lanes/ directory: refusing to publish from it" % real)
    if not asked and real.name != HUB_NAME:
        raise CoordError(
            "coord tree %s resolved to %s, which is not the hub (%s): refusing to publish. "
            "~/coord is a symlink to the hub on intel2 but a stale real directory on the hub/rtx-pro "
            "box and absent on the epycs, so a default-resolved run off intel2 reads the wrong "
            "ledgers. Pass --coord or set %s to use another tree deliberately." % (path, real, default, env))
    return real


def lanes(coord):
    """the one lanes/ directory -- for OUTPUTS as much as for inputs"""
    return Path(coord) / "lanes"


def cache_path(flag=None, env=CACHE_ENV, default=None):
    """the counter cache: explicit flag > COUNT_CACHE > the caller's default.  Not under the hub tree
    (it lives in $HOME/.local/state/fleet-viz on the coord host), so there is no absolute default to
    give it here; it is only ever read after `resolve` has accepted the coord tree."""
    return Path(flag or os.environ.get(env) or default)


def _rows(path):
    try:
        return path.read_text().count("\n")
    except OSError:
        return None


def check_ledgers(coord, required=REQUIRED_LEDGERS, floor_file=FLOOR_FILE, tolerance=SHRINK_TOLERANCE):
    """Fail closed on a missing or collapsed required ledger.  -> a list of human-readable notes
    (possibly empty) when the run may go ahead; raises CoordError when it may not.

    Two independent gates, because a check that cannot tell "nothing to check" from "the thing is
    missing" is a failing check:

      A. a required ledger that does not exist stops the run UNCONDITIONALLY, on the first run and
         every run after.  This is what catches the hub's absent 54-of-56 ledgers and the epycs'
         absent hold list; neither can ever be read as "no holds".
      B. a required ledger that has lost more than `tolerance` of its recorded row count stops the
         run.  The record is kept in lanes/<floor_file>, written by `record_rows` after a successful
         publish.  With no record there is genuinely nothing to compare, and that is REPORTED in the
         returned notes rather than passed over in silence -- gate A has already refused the
         dangerous case, so gate B is only ever guarding against later shrinkage.
    """
    lane = lanes(coord)
    counts, missing = {}, []
    for name in required:
        n = _rows(lane / name)
        if n is None:
            missing.append(name)
        else:
            counts[name] = n
    if missing:
        raise CoordError(
            "required count ledgers missing from %s: %s -- refusing to publish. A missing hold or "
            "exclude list is not an empty one; it would publish a larger, cleaner count than the "
            "truth." % (lane, ", ".join(missing)))
    if os.environ.get(FLOOR_ENV) == "0":
        return ["count ledger shrink floor disabled by %s=0 (deliberate dry run)" % FLOOR_ENV]
    try:
        known = json.loads((lane / floor_file).read_text())
    except (OSError, ValueError):
        return ["count ledger row floor: no record in %s yet, nothing to compare; %s will be written "
                "after this publish (%s)" % (lane / floor_file, floor_file,
                                             ", ".join("%s %d" % kv for kv in sorted(counts.items())))]
    collapsed = ["%s %d rows now, %d recorded" % (n, counts[n], known[n])
                 for n in sorted(counts) if isinstance(known.get(n), int) and counts[n] < known[n] * (1.0 - tolerance)]
    if collapsed:
        raise CoordError(
            "required count ledgers collapsed in %s: %s -- refusing to publish. Either this is not "
            "the hub tree, or a live ledger was truncated; neither may produce a number. Check the "
            "tree, then update %s deliberately if the drop is real." % (lane, "; ".join(collapsed), floor_file))
    return []


def record_rows(coord, required=REQUIRED_LEDGERS, floor_file=FLOOR_FILE):
    """remember the row counts a successful publish was produced from, so a later collapse is caught"""
    lane = lanes(coord)
    counts = {n: _rows(lane / n) for n in required}
    if any(v is None for v in counts.values()):
        return
    try:
        known = json.loads((lane / floor_file).read_text())
    except (OSError, ValueError):
        known = {}
    if not isinstance(known, dict):
        known = {}
    known.update(counts)
    tmp = str(lane / floor_file) + ".tmp"
    Path(tmp).write_text(json.dumps(known, sort_keys=True, indent=1) + "\n")
    os.replace(tmp, lane / floor_file)
