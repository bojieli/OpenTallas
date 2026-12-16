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
# PUBLISH-PATH-TRUTH 12-16 (reviewer finding 1): WHERE to look and PERMISSION TO LOOK SOMEWHERE THAT
# IS NOT THE HUB are two different decisions, and conflating them left the bypass open.  The first
# draft skipped the hub check whenever a tree was asked for at all, so `--coord ~/coord` -- which
# count_hourly.py passes on every hourly run -- walked straight past it and read the stale 28-row tree
# on a non-intel2 box.  Choosing the tree is now COUNT_COORD / --coord; excusing a non-hub tree is
# this, on its own, so it cannot be granted by accident.
NONHUB_ENV = "COUNT_COORD_ALLOW_NONHUB"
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


# COORD 12-16: "a loud refusal nobody can act on becomes a loud refusal somebody suppresses".  Every
# refusal names WHICH thing failed, WHERE it looked, WHAT it expected and the one-step FIX, so the
# reader can act rather than open an investigation.  One formatter, so no raise site can drift.
REFUSAL_FIELDS = ("WHICH", "WHERE", "EXPECTED", "WHY", "FIX")


def _refusal(headline, which, where, expected, why, fix):
    body = "".join("  %-8s: %s\n" % (k, v) for k, v in
                   zip(REFUSAL_FIELDS, (which, where, expected, why, fix)))
    return CoordError("NOT PUBLISHED -- %s\n%s" % (headline, body.rstrip("\n")))


def allow_nonhub(explicit=None):
    """-> whether a tree that is not the hub may be used.  `explicit` (a caller's own say-so, for
    tests) wins; otherwise NONHUB_ENV must be exactly "1".  Never inferred from the fact that somebody
    passed a path: that inference is what left the live hourly driver bypassing the whole gate."""
    if explicit is not None:
        return bool(explicit)
    return os.environ.get(NONHUB_ENV) == "1"


def resolve(flag=None, env=COORD_ENV, default=HUB_COORD, nonhub=None):
    """-> Path of the coord tree to read ledgers from and write outputs to.

    Precedence for WHERE: explicit flag > env > absolute hub default.  The flag's argparse default
    MUST be None, or an unpassed flag silently outranks the env var and nobody notices.

    PERMISSION to use a tree that is not the hub is a SEPARATE decision (NONHUB_ENV, or `nonhub` for
    a caller that means it).  It is NOT implied by passing a path.  The first draft implied it, and
    the reviewer proved the hole by calling resolve("~/coord") on a stale 28-row box and getting the
    stale tree back -- which is exactly what count_hourly.py does on every hourly run, so the gate
    never reached the headline number at all.
    """
    asked = flag or os.environ.get(env) or ""
    source = "--coord" if flag else ("$" + env) if asked else "the built-in hub default"
    hatch = ("set %s=1 as well, to say deliberately that a non-hub tree is intended" % NONHUB_ENV)
    path = Path(asked or default)
    try:
        real = path.resolve(strict=True)
    except OSError:
        raise _refusal(
            "the coord tree does not exist",
            "the coord tree itself, asked for by %s" % source,
            "%s (hub: %s)" % (path, HUB_COORD),
            "%s to exist and hold a lanes/ directory (the hub tree is %s)" % (path, HUB_COORD),
            "every count ledger and every published output lives under <coord>/lanes",
            "%s is the live hub and exists only on intel2; %s" % (HUB_COORD, hatch))
    if not (real / "lanes").is_dir():
        raise _refusal(
            "the coord tree has no lanes/ directory",
            "%s/lanes, asked for by %s" % (real, source),
            "%s (from %s; hub: %s)" % (real, path, HUB_COORD),
            "%s/lanes to be a directory (the hub tree is %s)" % (real, HUB_COORD),
            "every count ledger and every published output lives under <coord>/lanes",
            "%s is the live hub and exists only on intel2; %s" % (HUB_COORD, hatch))
    if real.name != HUB_NAME and not allow_nonhub(nonhub):
        raise _refusal(
            "the coord tree is not the hub",
            "the coord tree itself, asked for by %s" % source,
            "%s, which resolved to %s (hub: %s)" % (path, real, HUB_COORD),
            "a tree named %r, i.e. %s" % (HUB_NAME, HUB_COORD),
            "~/coord is a symlink to the hub on intel2 but a stale real directory on the hub/rtx-pro "
            "box (28-row hold list against 1047 live) and absent on the epycs, and resolve() cannot "
            "tell a stale real directory from the hub. Passing the path does not make it the hub: "
            "count_hourly.py passes --coord on every hourly run, so treating a passed path as consent "
            "let the live driver past this check entirely",
            "run the count on intel2, where %s exists; or %s" % (HUB_COORD, hatch))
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
        raise _refusal(
            "%d required count ledger(s) missing" % len(missing),
            ", ".join(missing),
            "%s (hub lanes: %s/lanes)" % (lane, HUB_COORD),
            "these files to exist: " + ", ".join(str(lane / n) for n in missing),
            "a missing hold or exclude list is not an empty one -- it publishes a larger, cleaner "
            "count than the truth, and the number is indistinguishable from a good one",
            "if %s is not the hub tree, drop --coord / unset %s so the run resolves %s; if it IS the "
            "hub tree, restore the file(s) from the coord git history before republishing"
            % (lane.parent, COORD_ENV, HUB_COORD))
    if os.environ.get(FLOOR_ENV) == "0":
        return ["count ledger shrink floor disabled by %s=0 (deliberate dry run)" % FLOOR_ENV]
    try:
        known = json.loads((lane / floor_file).read_text())
    except (OSError, ValueError):
        return ["count ledger row floor: no record in %s yet, nothing to compare; %s will be written "
                "after this publish (%s)" % (lane / floor_file, floor_file,
                                             ", ".join("%s %d" % kv for kv in sorted(counts.items())))]
    floor = {n: int(known[n] * (1.0 - tolerance)) for n in counts if isinstance(known.get(n), int)}
    collapsed = [n for n in sorted(floor) if counts[n] < floor[n]]
    if collapsed:
        raise _refusal(
            "%d required count ledger(s) collapsed" % len(collapsed),
            ", ".join("%s (%d rows now, %d recorded)" % (n, counts[n], known[n]) for n in collapsed),
            ", ".join(str(lane / n) for n in collapsed) + " (hub lanes: %s/lanes)" % HUB_COORD,
            ", ".join("%s >= %d rows (%d%% of the %d recorded in %s)"
                      % (n, floor[n], int(100 * (1.0 - tolerance)), known[n], floor_file) for n in collapsed),
            "either this is not the hub tree, or a live ledger was truncated; neither may produce a "
            "number, because a count published from a short hold list looks exactly like a good one",
            "compare %s against %s/lanes; if the drop is real, update %s deliberately, or set %s=0 "
            "for one dry run" % (lane, HUB_COORD, lane / floor_file, FLOOR_ENV))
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
