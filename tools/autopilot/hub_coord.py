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

# PUBLISH-PATH-TRUTH 12-16 (reviewer finding 4).  The first draft refused any drop past 50% of a
# high-water mark, which gets this exactly backwards: ALL THREE of the big required ledgers shrink
# LEGITIMATELY, and the owner has already ordered one bulk hold lift (12-13, every codex unit).  Worse,
# because record_rows only runs after a success, one false refusal wedged every later run too.  A gate
# that refuses the publish precisely when the programme succeeds is worse than no gate.
#
# So the floor is DIRECTION-AWARE and measured against the LAST PUBLISHED count, not a high-water mark:
#   * growth never refuses;
#   * a gradual decline never refuses, so a ledger that empties as work lands cannot wedge the publish;
#   * a ONE-STEP collapse refuses -- which is the actual signature of both failures we care about, a
#     wrong tree (28 where 1047 was) and a truncation.
# max is still recorded, for attribution in the message, but it is not the basis of the check.
COLLAPSE_FRACTION = 0.1            # a single step to under a tenth of the last published count
MIN_TO_JUDGE = 100                 # below this a fraction says nothing; only "emptied" applies

# Ledgers whose shrinkage to zero is a legitimate END STATE, not a defect.  Named, with the reason,
# because an unexplained exemption is the same silence this lane exists to remove.
SHRINK_EXEMPT = {
    "TYPE-STATUS.tsv": "lists the types NOT YET signed off, so it empties as the programme succeeds -- "
                       "a floor here would refuse the publish exactly when we win",
    "EXPORT-HOLD.tsv": "export holds are lifted in bulk and zero is the goal, not a defect",
    "UNIT-LEFT-ACK.tsv": "COORD's acks of a counted unit leaving the plan: each row is removed once the plan id is restored, so it legitimately empties",
    "evidence/COUNTED-BYTES-GONE.tsv": "rows only for a counted sha with ZERO verified copies (the census has none today); header-only is the normal state",
    "OLD-STACK.tsv": "lists the units that still OWE a reroute off M10+, so it empties as the reroutes "
                      "land -- the same win-shaped shrink as TYPE-STATUS, and stage1_tally already "
                      "reports a 'not listed yet' state for it",
}

# Ledgers without which the published count is WRONG, not merely incomplete.
#
# PUBLISH-PATH-TRUTH 12-16 (reviewer finding 5).  The first draft required 9 of the 41 count inputs and
# its comment described that as "4 excluded", which is simply false and hid the other 32 -- including
# COUNT-OWNER-RETIRED.tsv, whose absence inflates the count.  A hand-picked list with a wrong comment
# is worse than no list, because it reads as a considered decision.
#
# The membership rule is now AUTHORED ELSEWHERE, not by my judgement of 41 files:
#   * every name in stage1_tally.PUBLISH_INPUTS is required, EXCEPT the ones that only permit credit.  That set
#     already exists, and it exists precisely because its contents determine the published number --
#     stage1_tally hashes them into the header.  If a file's content changes the number, its ABSENCE
#     changes the number.  A test enforces PUBLISH_INPUTS subset REQUIRED, so adding one there arms
#     Gate A automatically; the two exceptions named in that test are FLOOR_FILE (the collapse baseline
#     itself) and DIE-FIT.tsv (hashed for visibility; absent = no swap, count kept, so it is OPTIONAL).
#   * plus the tables that remove credit outright, read as hold / revoke / retire / dedupe sets:
#     COUNT-DO-NOT-COUNT, COUNT-REVOKED, COUNT-ALIAS (one design counts once), COUNT-OWNER-RETIRED,
#     MERGED-DRC (holds the databases whose merged DRC failed).
#   * plus TYPE-STATUS, which decides the owner/stage of everything not counted.
# Everything else is OPTIONAL_LEDGERS, each with its reason, and the two sets are a TOTAL partition of
# count_inputs.INPUTS -- tested -- so a new count input cannot be silently unclassified again.
REQUIRED_LEDGERS = (
    "COUNT-DO-NOT-COUNT.tsv",      # the hold list -- the file this whole lane exists for
    "COUNT-REVOKED.tsv",
    "COUNT-ALIAS.tsv",             # one design counts once (OWNER 12-01); absent, aliases count twice
    "COUNT-OWNER-RETIRED.tsv",     # reviewer finding 5: absent, retired types are counted again
    "MERGED-DRC.tsv",              # absent, every merged-DRC failure stops being held
    "SIGNED-EXCLUDE.tsv",
    "DIE-BOUND.tsv",
    "DB-OUTLINE.tsv",
    "DIE-OBLIGATION.tsv",
    "RECORD-PICK-LEGACY.tsv",
    "EXPORT-HOLD.tsv",
    "TYPE-STATUS.tsv",
    "SLOT-OUTLINES.tsv",           # the four below are in PUBLISH_INPUTS: their content is hashed into
    "LEC-UNIT.tsv",                # the published header because it moves the number, so their absence
    "PCCLK-CHECK.tsv",             # moves it too
    "COLREPAIR-PROVEN.tsv",
    # The published header hashes the judged sweeps and the advisory FAM rows.
    "evidence/SIGNED-DRC-SWEEP2/results.tsv",
    "evidence/SIGNED-DRC-SWEEP2/results-s81-other-lane.tsv",
    "evidence/S81-DRC-SWEEP-RESULTS.tsv",
    "evidence/S81-FAM-RECORD-DRC-RESULTS.tsv",
    "evidence/PIN-GAP-RESULTS.tsv",    # COORD 12-24: HEAD / QC units are DRC proven only with a row for the counted database; absent, none would be
    # found by the partition test below, not by me reading the list: net_line() subtracts old-stack
    # records from "stage 1 that stands" and swallows OSError, so an absent file inflates the net line
    "OLD-STACK.tsv",
    # #156 / #250 added these two to stage1_tally.PUBLISH_INPUTS; the membership rule above makes them required.  BOTH MUST EXIST ON THE HUB BEFORE this
    # release is promoted: UNIT-LEFT-ACK.tsv (header/comment-only: no acks yet; the guard of #156 reads acked units from it) and
    # evidence/COUNTED-BYTES-GONE.tsv (the tally writer creates it header-only; no rows until the census finds a sha with zero copies)
    "UNIT-LEFT-ACK.tsv",
    "evidence/COUNTED-BYTES-GONE.tsv",
)

# Count inputs that are NOT required, each with the reason it cannot inflate the count.  Three kinds:
# outputs that the count writes rather than reads; a table genuinely absent on the live hub; and
# evidence or waiver tables whose absence makes the count STRICTER (a unit without its evidence is not
# counted, and a waiver that is missing is simply not applied) -- failing safe in the deflating
# direction, which is the direction we can live with.
OPTIONAL_LEDGERS = {
    "INDEX-RECORD.tsv": "names the sign-off record of an archive INDEX row written without one (routed_tier.index_record_rows): absent, those rows have no record and the unit is not routed by them",
    "CODEX-DNC-LIFT.tsv": "absent, private control holds remain in force for all records",
    "STAGE1-SERIES.tsv": "an OUTPUT of the count, appended by stage1_tally; never read as credit",
    ".tally.last": "the swap guard baseline (the previous published tally): absent, the guard is off and the header says so (SWAP GUARD OFF); tracked so a restore cannot silently change it",
    "SWAP-ALLOWED.tsv": "a permission list (swap_allowed.py): absent, no counted unit may change its record and every newer candidate waits; it can only keep a count and its marks",
    "evidence/KV-TRIM-SPACING.tsv": "KV-PV-STRAP's measured new M5 spacing markers of trimmed records; absent = nothing measured, no mark (it can only make the count stricter)",
    "CANDIDATES-WAITING.tsv": "an OUTPUT of the count (the candidates held back by the swap guard, one publish), written by stage1_tally; never read as credit",
    "DRC-PROVEN-SERIES.tsv": "an OUTPUT of the count (one row per publish: HEAD/QC DRC proven), appended by stage1_tally; never read as credit",
    "COUNT-CHANGES.tsv": "an OUTPUT of the count, appended by stage1_tally; never read as credit",
    FLOOR_FILE: "the collapse baseline itself; absent by design until the first successful publish",
    "PWR-PRECHECK.tsv": "genuinely absent on the live hub and correctly treated as empty there",
    "SHORT-SCAN.tsv": "evidence: absent, a database has no short-scan evidence and is NOT counted",
    "SIGNED-VERIFIED.tsv": "evidence: absent, a signed flag has no verification and counts as unverified",
    "LEC-EVIDENCE.tsv": "evidence: absent, a unit has no LEC evidence rather than a passing one",
    "COUNT-LEC-AUDIT.tsv": "an audit report, read for marks only",
    "RECORD-DB.tsv": "evidence: maps records to databases; absent, the record has no database and is marked",
    "DRC-FRESH.tsv": "evidence of a fresh drc_truth; absent, DRC is unknown rather than proven",
    "ROUTER-DRC-READ.tsv": "evidence: absent, router DRC is unread rather than clean",
    "STAGE2-TIMING.tsv": "stage-2 receipts; absent, timing is not credited",
    "DIE-FIT.tsv": "a fit report that only permits DIE-BOUND swaps and is hashed into the publish header (PUBLISH_INPUTS): absent, no pin swaps, the count is kept (fail closed), so it must never stall the hourly count",
    "MDRC-WAIVER-ALLOW.tsv": "COORD-issued owner-ruling allowlist that only PERMITS credit (merged-DRC WAIVED rows; the FIRST valid line of a database wins, a later line never widens it): absent, no waived row passes the gate, nothing is lost",
    "MDRC-WAIVER-RULED.tsv": "COORD-written CLOSED list of the databases the owner ruled a merged-DRC waiver for (the seven QC parents + QC325); the allowlist must be a subset of it: absent, no waived row passes the gate, nothing is lost",
    "COUNT-DIRECT.tsv": "host / signoff.json / record-or-database id(s) (THIRD column) rows the counter reads directly; the merged-DRC WAIVED gate matches the id in the third column only (QC325 rule): absent, no waiver without +direct passes, nothing is lost",
    "DIEBAY-GATE.tsv": "a pre-check report, read for marks only",
    "DIEBAY-READBACK.tsv": "evidence: absent, a unit carries the no-readback mark rather than losing it",
    "SLOT-CHECK.tsv": "a slot report, read for marks only",
    "SLOT-CLEARED.tsv": "a waiver: absent, the slot mark stays rather than being cleared",
    "evidence/DRC-TRUTH-RESULTS.tsv": "COORD 12-24: fresh drc_truth load-box results that replace the older sweep count of the SAME full sha (both directions); absent = no override, the sweep rows stand; present but malformed it stops the tally (tally_marks.drc_truth_rows)",
    "OUTLINE-AGREED.tsv": "a waiver: absent, the outline is not agreed rather than agreed",
    "DIE-KEEPOUT-EXTRA.tsv": "extra keepouts: absent, fewer keepouts are enforced, not more credit",
    "COLUMN-DECK.tsv": "a deck result, read for marks only",
    "COLUMN-DECK-WITHDRAWN.tsv": "a withdrawal list: absent, nothing is withdrawn from the deck marks",
    "MDRC-WITNESS.tsv": "a witness waiver: absent, the merged-DRC mark stays",
    "MDRC-COLUMN-OPENPINS.tsv": "an open-pin report, read for marks only",
    "MARKS-JOBS.tsv": "the marks-progress job list, read for the progress table only",
    "M10-M11-EXCEPTIONS.tsv": "an exception list: absent, no M10/M11 exception is granted",
    "GATE-UNVERIFIABLE.tsv": "an unverifiable-gate list, read for marks only",
    "EXCLUDE-LIFT-OK.tsv": "a lift approval: absent, an exclude is NOT lifted",
    "LEC-OVERRIDE.tsv": "an override: absent, no LEC result is overridden",
    "EQUIV-PROOF-LOST.tsv": "a label list: absent, an EQUIVALENT whose proof file is lost is shown as plain EQUIVALENT; it moves no count",
}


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


def _count(value):
    """-> the value as a row count, or None when it cannot be read as one.

    PUBLISH-PATH-TRUTH 12-16 (reviewer finding 3): the first draft used isinstance(v, int), which
    silently dropped "1047" and 1047.0 -- disarming the gate for that ledger with no note at all --
    and silently ACCEPTED True, because bool subclasses int in Python, giving a floor of 0 and a gate
    that reports as armed while permitting everything.  bool is therefore rejected first and on
    purpose; everything unreadable is reported by the caller, never dropped."""
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, float) and value.is_integer():
        return int(value)
    if isinstance(value, str):
        try:
            return int(value.strip())
        except ValueError:
            return None
    return None


def _baseline(lane, floor_file):
    """-> ({ledger: (max_rows, last_rows)}, notes).  Accepts the legacy bare-int form as both values.
    Anything unreadable is REPORTED, never silently skipped: a baseline that quietly covers fewer
    ledgers than it appears to is the shape of every defect on this lane."""
    try:
        raw = json.loads((lane / floor_file).read_text())
    except OSError:
        return {}, []
    except ValueError as e:
        return {}, ["count ledger baseline %s is not readable JSON (%s): treated as NO BASELINE, so the "
                    "collapse check is OFF for every ledger until the next successful publish rewrites it"
                    % (lane / floor_file, e)]
    if not isinstance(raw, dict):
        return {}, ["count ledger baseline %s holds %s, not an object: treated as NO BASELINE, so the "
                    "collapse check is OFF for every ledger until the next successful publish rewrites it"
                    % (lane / floor_file, type(raw).__name__)]
    out, bad = {}, []
    for name, value in raw.items():
        if isinstance(value, dict):
            mx, last = _count(value.get("max")), _count(value.get("last"))
        else:
            mx = last = _count(value)                 # legacy: one bare number meant both
        if last is None:
            bad.append("%s=%r" % (name, value))
            continue
        out[name] = (mx if mx is not None else last, last)
    notes = []
    if bad:
        notes.append("count ledger baseline %s: %d entr%s unreadable and IGNORED, so those ledgers have no "
                     "collapse check this run: %s" % (lane / floor_file, len(bad),
                                                      "y is" if len(bad) == 1 else "ies are", ", ".join(sorted(bad))))
    return out, notes


def check_ledgers(coord, required=REQUIRED_LEDGERS, floor_file=FLOOR_FILE, fraction=COLLAPSE_FRACTION):
    """Fail closed on a missing or collapsed required ledger.  -> a list of human-readable notes
    (possibly empty) when the run may go ahead; raises CoordError when it may not.

    Two independent gates, because a check that cannot tell "nothing to check" from "the thing is
    missing" is a failing check:

      A. a required ledger that does not exist stops the run UNCONDITIONALLY, on the first run and
         every run after.  This is what catches the hub's absent 54-of-56 ledgers and the epycs'
         absent hold list; neither can ever be read as "no holds".
      B. a required ledger that COLLAPSED IN ONE STEP relative to the last published count stops the
         run -- see COLLAPSE_FRACTION.  Growth and gradual decline never refuse, so a ledger that
         empties as work lands cannot wedge the publish.

    Gate B reports EVERY required ledger in exactly one state, and that is the point: the failure this
    lane keeps finding is a state that reports as one of the other two.
      CHECKED             compared against the last published count
      EXEMPT-BY-DESIGN    named in SHRINK_EXEMPT, with the reason
      TOO-SMALL-TO-JUDGE  last count under MIN_TO_JUDGE, so a fraction means nothing; "emptied" still applies
      NO-BASELINE         nothing recorded yet, or the record was unreadable (also reported on its own)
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
        return ["count ledger collapse check disabled by %s=0 (deliberate dry run); gate A still applied"
                % FLOOR_ENV]
    known, notes = _baseline(lane, floor_file)
    state, refuse = {}, []
    for name in required:
        cur = counts[name]
        if name in SHRINK_EXEMPT:
            state.setdefault("EXEMPT-BY-DESIGN", []).append("%s (%d rows; %s)" % (name, cur, SHRINK_EXEMPT[name]))
            continue
        if name not in known:
            state.setdefault("NO-BASELINE", []).append("%s (%d rows)" % (name, cur))
            continue
        mx, last = known[name]
        floor = int(last * fraction)
        if cur == 0 and last > 0:                       # emptied: refuses at ANY size, fraction or not
            refuse.append((name, cur, last, mx, 1, "emptied"))
        elif last >= MIN_TO_JUDGE and cur < floor:
            refuse.append((name, cur, last, mx, floor, "collapsed in one step"))
        elif last < MIN_TO_JUDGE:
            state.setdefault("TOO-SMALL-TO-JUDGE", []).append(
                "%s (%d rows, last %d < %d: only 'emptied' applies)" % (name, cur, last, MIN_TO_JUDGE))
        else:
            state.setdefault("CHECKED", []).append("%s (%d rows, last %d, floor %d)" % (name, cur, last, floor))
    if refuse:
        raise _refusal(
            "%d required count ledger(s) %s" % (len(refuse), "/".join(sorted({r[5] for r in refuse}))),
            ", ".join("%s (%d rows now, %d at the last publish, %d at most ever)" % (n, c, l, m)
                      for n, c, l, m, _f, _w in refuse),
            ", ".join(str(lane / r[0]) for r in refuse) + " (hub lanes: %s/lanes)" % HUB_COORD,
            ", ".join("%s >= %d rows (%d%% of the %d at the last publish)" % (n, f, int(100 * fraction), l)
                      if w != "emptied" else "%s to hold at least one row (it held %d at the last publish)" % (n, l)
                      for n, _c, l, _m, f, w in refuse),
            "either this is not the hub tree, or a live ledger was truncated; neither may produce a "
            "number, because a count published from a short hold list looks exactly like a good one. "
            "A gradual decline does NOT reach here -- only a one-step collapse does, so this is not a "
            "ledger shrinking as work lands",
            "compare %s against %s/lanes; if the drop is real and deliberate, run once with %s=0 and the "
            "next successful publish rewrites the baseline, so this does not wedge later runs"
            % (lane, HUB_COORD, FLOOR_ENV))
    for kind in ("EXEMPT-BY-DESIGN", "TOO-SMALL-TO-JUDGE", "NO-BASELINE"):
        if state.get(kind):                             # CHECKED is the quiet, expected case
            notes.append("count ledger collapse check, %s (%d): %s" % (kind, len(state[kind]), "; ".join(state[kind])))
    return notes


def record_rows(coord, required=REQUIRED_LEDGERS, floor_file=FLOOR_FILE):
    """remember the row counts a successful publish was produced from, so a later collapse is caught.

    `last` is the basis of the check and follows the ledger in BOTH directions, which is what keeps a
    ledger that legitimately empties from wedging the publish for ever.  `max` only ever grows and is
    reported, never enforced: it is there so a refusal can say how far the file has come down."""
    lane = lanes(coord)
    counts = {n: _rows(lane / n) for n in required}
    if any(v is None for v in counts.values()):
        return
    known, _notes = _baseline(lane, floor_file)
    out = {n: {"max": max(v[0], counts[n]) if n in counts else v[0], "last": counts.get(n, v[1])}
           for n, v in known.items()}
    for n, c in counts.items():
        if n not in out:
            out[n] = {"max": c, "last": c}
    tmp = str(lane / floor_file) + ".tmp"
    Path(tmp).write_text(json.dumps(out, sort_keys=True, indent=1) + "\n")
    os.replace(tmp, lane / floor_file)
