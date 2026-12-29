#!/usr/bin/env python3
"""tally_marks.py -- marks on the stage-1 tally rows (RECORDS-HYGIENE 12-08, FIX-LEDGER F11 / F19 / F39).  Marks never add or remove
stage 1 or signed credit; they say what is still owed.  All inputs are optional tables under <coord>; a missing one marks nothing.

  layout_replace  a counted unit whose layout is to be replaced (COORD 12-08: the record stays counted until the replacement records).
                  lanes/PD-LINT.tsv rows with counted=yes and severity HIGH, plus lanes/LAYOUT-REPLACE.tsv  die <tab> unit <tab> reason
  db_verified     a unit counted on the signed flag alone whose database was fetched and checked:
                  lanes/SIGNED-VERIFIED.tsv  die <tab> unit <tab> db sha256 <tab> sha_ok <tab> pin shorts <tab> PG verdict <tab> database block name <tab> note
                  PASS (the database block is the unit itself, sha_ok=yes, 0 pin shorts, PG PASS, all-layer scan 0 in lanes/SHORT-SCAN.tsv) fills the database sha; anything else is FAIL, to be listed for a hold
  mdrc_recheck    a counted merged-DRC PASS under re-check: lanes/evidence/MDRC-CORES/affected.tsv  class die element db sha256 ...
  slot_fit        lanes/SLOT-CHECK.tsv (die unit db sha256 verdict action ...): the cited database against the die plan's slot and ports
  die_keepout     lanes/evidence/LAYERS2/DIE-KEEPOUT-VIOLATED.tsv (db sha256 unit state ...): mark only; rows with state clean are not marked
  old_stack       the cited database has signal wire on M10 or above (lanes/OLD-STACK.tsv): counted, but still owes a reroute
  die_obligation  lanes/DIE-OBLIGATION.tsv (die unit text): counted, the die must supply something for this block
  router_drc      the cited record carries router DRC > 0: counted at routed, not routed+DRC; the owner column names the lane that repairs it
  router_drc      also lanes/DRC-FRESH.tsv (die unit text): a fresh bare check_drc count that replaces the route-step count in the mark
  param_default   lanes/PARAM-DEFAULT.tsv (die unit text): the build ran with leaf parameters at their default (the bind dropped the overrides);
                  counted at the routed tier, never signed until rebuilt on the recompiled pair image (list the unit in SIGNED-EXCLUDE.tsv too)
  lanes/LEC-UNIT.tsv  die <tab> unit <tab> verdict <tab> evidence [<tab> db sha256] : a measured verdict.  Without a database it applies whatever database the
                  row cites, and a NOT-EQUIVALENT found once is written there: a measured mismatch never reads PENDING again.
  lanes/LEC-OVERRIDE.tsv  id <tab> EQUIVALENT | UNPROVEN <tab> evidence : replaces an earlier verdict that was judged wrong
  equivalence     EQUIVALENT only with a recorded proof of the counted record or database (lanes/COUNT-LEC-AUDIT.tsv,
                  lanes/LEC-EVIDENCE.tsv  id <tab> verdict  with id = record id or db sha256, >= 12 hex); NOT-EQUIVALENT if one says so;
                  PENDING otherwise.  lanes/EQUIVALENCE-PENDING.tsv lists the pending units and, from
                  lanes/EQUIV-PENDING-ADDITIONS.tsv (die <tab> scope <tab> change <tab> lane), changes not yet in any counted record.
"""
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ACTIVE = ("S81", "HEAD", "QC", "KV")
COLS = ("layout_replace", "db_verified", "equivalence", "mdrc_recheck", "slot_fit", "die_keepout", "old_stack", "die_obligation", "param_default", "router_drc", "no_readback", "gate_check", "open_pins", "slot_unchecked", "archive_pending", "record_drc", "bytes_gone", "grt_layer", "trim_spacing", "plan_errors")
MARK_COLS = ("layout_replace", "mdrc_recheck", "slot_fit", "die_keepout", "old_stack", "die_obligation", "param_default", "router_drc", "no_readback", "open_pins", "record_drc", "bytes_gone", "grt_layer", "trim_spacing", "plan_errors")   # slot_unchecked is a label, not a mark

COLS += ("fam_drc",)  # Advisory FAM candidates are excluded from MARK_COLS.
COLS += ("mdrc_core",)  # MDRC-CORE 12-24 (COORD): advisory LABEL, report only: the core shas of the merged-DRC PASS against the counted core dbs; never a mark class, never a count change
COLS += ("kit_marker",)  # COORD 12-23: advisory LABEL (kit_marker_label.py, bound by database sha); never a mark class, never a count change

COLS += ("plan_unjudged",)  # GATE-SCOPE 12-25 (COORD): PLAN GATE PARTLY UNJUDGED, from the cited record; a mark, never a count change
MARK_COLS += ("plan_unjudged",)


def is_marked(r):
    """a row carries a mark: any mark column, or equivalence unproven / not equivalent"""
    return any(r.get(c) for c in MARK_COLS) or r.get("equivalence") in ("NOT-EQUIVALENT", "UNPROVEN")


def open_pin_table(lanes):
    """lanes/MDRC-COLUMN-OPENPINS.tsv (MDRC-CORES pinned landing check; unit token = the column's last name segment) -> {token: open pins on cfg7_seq}"""
    out = {}
    for f in _lines(Path(lanes) / "MDRC-COLUMN-OPENPINS.tsv"):
        if len(f) >= 4 and f[0] != "unit" and f[3].strip().isdigit():
            out[f[0].strip()] = int(f[3])
    return out


def open_pins_count(rows):
    cols = [r for r in rows if r["stage1"] == "yes" and r["die"] == "S81" and r["unit"].startswith("col_")]
    return sum(1 for r in cols if r.get("open_pins")), len(cols)


def no_valid_deck_count(rows):
    """S81 columns counted at routed whose merged-deck result is not a valid PASS: not run, spacing-only FAIL, PRL not loaded, or withdrawn"""
    return sum(1 for r in rows if r["stage1"] == "yes" and r["die"] == "S81" and r["unit"].startswith("col_")
               and any(k in (r.get("mdrc_recheck") or "") for k in ("merged deck not run", "merged deck FAIL", "PRL table not loaded", "withdrawn")))


# OWNER 12-10 (verbatim): "equivalence pending is not problem. other marks should be fixed and rerouted".  PENDING is never a mark; NOT-EQUIVALENT is a
# defect and "equivalence unproven" (some points undecided) is its own mark.  MARKS-TO-CLEAR: one row per (counted unit, mark class).
CLASS_FIX = {   # class: (fix route, blocking item)
    "layout-to-replace": ("re-route", "replacement layout of the block (owner of the type)"),
    "merged-deck-not-run": ("check-only", "merged-deck run on the counted database (MDRC-CORES)"),
    "PRL": ("re-route", "PRL table loaded in the route (COL-CREDIT / column family)"),
    "mdrc-recheck": ("check-only", "merged-DRC re-check result (MDRC-CORES)"),
    "merged-deck-fail-spacing": ("ECO", "spacing/width/enclosure markers of the merged deck: repair, then merged-deck re-run (sign-off hold, not a stage-1 hold)"),
    "landing-withdrawn": ("check-only", "MDRC-CORES pinned rerun (wrong core build withdrawn)"),
    "open-pins-cfg7_seq": ("ECO", "view/counted-core mismatch: re-landing ECO or re-route; open-pin numbers under reconciliation (MDRC-CORES, COL-CREDIT)"),
    "repair-controls-unproven": ("check-only", "controls not passed (fresh check_drc, template hashes): lanes/COLREPAIR-PROVEN.tsv"),
    "router-DRC>0": ("ECO", "route-step or fresh check_drc violations to repair"),
    "record-DRC-rule FAIL": ("ECO", "the cited record's own drc_truth count rule is not met (real DRC candidates); repair or classify"),
    "record-DRC-NOT-MEASURED": ("check-only", "the record's own drc_truth classifier did not run (infrastructure error): re-run it, then classify"),
    "grt-layer-mismatch": ("re-route", "router layer differs from the kit's effective layer (the ODB keeps the floorplan layer): regenerate with the layer set at floorplan, re-route"),
    "plan-errors": ("re-route", "the kit was generated with OT_PLAN_VALIDATE_SCOPE=type (die plan port-geometry errors on other blocks were set aside, DO_NOT_COUNT_PLAN_ERRORS): regenerate it from a plan without those errors"),
    "plan-gate-partly-unjudged": ("check-only", "a full plan gate that passes on a plan with this type unchanged (bind_gate_scope.py clear), then the record judged again"),
    "trim-spacing": ("re-route", "KV post-route strap trim moved strap starts: fresh check_drc shows new M5 Metal Spacing markers the router's count does not see; the halo rebuild replaces the record"),
    "counted-bytes-not-found": ("check-only", "the counted database's bytes are not on the fleet or in AGIdock: re-export or rebuild if a re-check is wanted; the unit stays counted on its exported record (OWNER: archive is bulk)"),
    "slot-fit": ("re-route", "outline / slot fit of the counted database against the die plan"),
    "keepout": ("ECO", "die keepout / clock-reset reservation conflict (die lane)"),
    "old-stack": ("re-route", "built on the old metal stack: re-route on the 13-layer stack"),
    "pin-moved": ("re-route", "signal / clock pins of the cited database off the plan ports (die lane decides plan vs database; fit table lanes/DIE-FIT.tsv, detail slot/pinmoved6.tsv)"),
    "archive-pending": ("check-only", "rtx-pro verification of the exported record (AUTO-EXPORT drain); the count does not wait"),
    "slot-not-checked": ("check-only", "pin dump of the cited database or plan ports for the unit (DIE-FIT)"),
    "no-die-bay-readback": ("check-only", "a die-bay read-back of the database (kit die_bays.tsv)"),
    "gate-unverifiable": ("re-sign-off", "internal-hold gate evidence readable from a record"),
    "signed-source-unverified": ("re-sign-off", "counter source file gone or on a terminated host: re-sign-off from the archived database"),
    "not-equivalent": ("re-route", "repair or retire (owner answer): rebuild from the die RTL"),
    "equivalence-unproven": ("check-only", "undecided compare points: LEC re-run"),
    "parameters-default": ("re-route", "rebuild with the die-bound leaf parameters"),
    "die-obligation": ("ECO", "die-side obligation (ties, relay, receipts) owned by the die lane"),
}
UNCLASSIFIED = ("unclassified", "mark class with no CLASS_FIX entry: add one to tools/autopilot/tally_marks.py")
_warned = set()


def class_fix(cls):
    """(fix route, blocking item) of a mark class; an unknown class is counted under 'unclassified' and logged once, never fatal to the publish"""
    fix = CLASS_FIX.get(cls)
    if fix is None:
        if cls not in _warned:
            _warned.add(cls)
            print("tally_marks: WARNING mark class %r has no CLASS_FIX entry; counted under 'unclassified'" % cls, file=sys.stderr)
        return UNCLASSIFIED
    return fix


DIE_RANK = {"HEAD": 0, "QC": 1, "S81": 2, "KV": 3}
MARK_OWNERS = {
    "merged-deck-not-run": "MDRC-CORES",
    "PRL": "COL-CREDIT",
    "mdrc-recheck": "MDRC-CORES",
    "landing-withdrawn": "MDRC-CORES",
    "merged-deck-fail-spacing": "MDRC-CORES",
    "open-pins-cfg7_seq": "COL-CREDIT",
    "repair-controls-unproven": "COL-CREDIT",
    "archive-pending": "AUTO-EXPORT",
}
DIE_MARKS = {"die-obligation", "pin-moved", "slot-not-checked", "no-die-bay-readback"}
DIE_OWNERS = {"HEAD": "DIE-ASSEMBLY", "QC": "DIE-QC", "S81": "DIE-S81-KV", "KV": "DIE-S81-KV"}
LAYOUT_OWNERS = {"HEAD": "HEAD-FIX", "QC": "QC-PLACE", "KV": "KV-AREA"}


def mark_owner(r, cls):
    """Route marks with no unit owner to the lane that can clear them."""
    owner = r.get("owner")
    if owner and owner != "-":
        return owner
    if cls in MARK_OWNERS:
        return MARK_OWNERS[cls]

    die = r["die"]
    if cls in DIE_MARKS:
        return DIE_OWNERS[die]
    if cls in {"gate-unverifiable", "signed-source-unverified"}:
        return "SIGN-QC-HEAD" if die in {"QC", "HEAD"} else "RECORDS-HYGIENE"
    if cls == "equivalence-unproven":
        return "QC-EQUIV" if die == "QC" else "RECORDS-HYGIENE"
    if die != "S81":
        return LAYOUT_OWNERS[die]

    unit = r["unit"]
    if unit.startswith("col_"):
        return "COL-CREDIT"
    if unit.startswith(("ot_s81sl_leaf", "kv_leaf")):
        return "PLACE-S81-LEAF"
    return "PLACE-S81-SVC"



def mark_classes(r):
    """-> [(class, current state text)] for every non-PENDING mark of one counted row"""
    out = []
    if r.get("layout_replace"):
        out.append(("layout-to-replace", r["layout_replace"]))
    m = r.get("mdrc_recheck") or ""
    low = m.lower()                                   # classify the whole text once: the PRL text itself contains semicolons (COORD R37 C4)
    for cls, key, text in (("landing-withdrawn", "withdrawn", "landing/deck result withdrawn"), ("PRL", "prl table", "PRL table not loaded in the route"),
                           ("repair-controls-unproven", "clock-repair record", "clock-repair record: controls not passed"),
                           ("merged-deck-not-run", "merged deck not run", "merged deck not run"),
                           ("merged-deck-fail-spacing", "merged deck fail, spacing", "merged deck FAIL, spacing/width/enclosure only"),
                           ("mdrc-recheck", "re-check", m[:120])):
        if key in low:
            out.append((cls, text))
    if r.get("open_pins"):
        out.append(("open-pins-cfg7_seq", r["open_pins"]))
    if r.get("router_drc"):
        out.append(("router-DRC>0", r["router_drc"]))
    if r.get("record_drc"):
        out.append(("record-DRC-NOT-MEASURED" if r["record_drc"].startswith("record DRC NOT MEASURED") else "record-DRC-rule FAIL", r["record_drc"]))
    if r.get("bytes_gone"):
        out.append(("counted-bytes-not-found", r["bytes_gone"]))
    if r.get("grt_layer"):
        out.append(("grt-layer-mismatch", r["grt_layer"]))
    if r.get("trim_spacing"):
        out.append(("trim-spacing", r["trim_spacing"]))
    if r.get("plan_errors"):
        out.append(("plan-errors", r["plan_errors"]))
    if r.get("plan_unjudged"):
        out.append(("plan-gate-partly-unjudged", r["plan_unjudged"]))
    if r.get("slot_fit"):
        out.append(("pin-moved" if r["slot_fit"].startswith("PIN-MOVED") else "slot-fit", r["slot_fit"]))
    if r.get("die_keepout"):
        out.append(("keepout", r["die_keepout"]))
    if r.get("old_stack"):
        out.append(("old-stack", "built on the old metal stack"))
    if r.get("no_readback"):
        out.append(("no-die-bay-readback", r["no_readback"]))
    if r.get("slot_unchecked"):
        out.append(("slot-not-checked", r["slot_unchecked"]))
    if r.get("archive_pending"):
        out.append(("archive-pending", r["archive_pending"]))
    if r.get("gate_check"):
        out.append(("gate-unverifiable", r["gate_check"]))
    ob = r.get("die_obligation") or ""
    if "counter source unverified" in ob:
        out.append(("signed-source-unverified", ob))
    elif ob:
        out.append(("die-obligation", ob))
    if r.get("param_default"):
        out.append(("parameters-default", r["param_default"]))
    if r.get("equivalence") == "NOT-EQUIVALENT":
        out.append(("not-equivalent", "equivalence verdict NOT-EQUIVALENT"))
    elif r.get("equivalence") == "UNPROVEN":
        out.append(("equivalence-unproven", "equivalence unproven, some points undecided"))
    return out


def marks_to_clear(rows):
    """-> (TSV text of lanes/MARKS-TO-CLEAR.tsv, TSV text of the summary by die and class)"""
    one = [r for r in rows if r["stage1"] == "yes" and r["die"] in ACTIVE]
    body = []
    for r in sorted(one, key=lambda x: (DIE_RANK.get(x["die"], 9), x["unit"])):
        for cls, state in mark_classes(r):
            route, block = class_fix(cls)
            fields = [
                r["die"], r["unit"], cls, state.replace("\t", " ")[:200],
                mark_owner(r, cls), route, block,
                "signed" if r["signed"] == "yes" else "routed",
            ]
            body.append((DIE_RANK[r["die"]], cls, "\t".join(fields)))
    body.sort(key=lambda x: (x[0], x[1]))
    head = "die\tunit\tclass\tcurrent_state\towner_lane\tfix_route\tblocking_item\tcounted_as\n"
    cnt = Counter()
    for _, cls, line in body:
        cnt[(line.split("\t")[0], cls)] += 1
    summ = "die\tclass\tunits\tfix_route\n" + "".join("%s\t%s\t%d\t%s\n" % (d, c, n, class_fix(c)[0]) for (d, c), n in sorted(cnt.items(), key=lambda kv: (DIE_RANK.get(kv[0][0], 9), -kv[1])))
    return head + "".join(x[2] + "\n" for x in body), summ, cnt


def marks_progress(prev_text, cnt, stamp, jobs=None):
    """MARKS-TO-CLEAR progress per class (COORD R39/R40): the first count seen of a class is its baseline (a hand note may re-baseline it); later runs show now and
    cleared = baseline - now.  jobs = {class: job id} from lanes/MARKS-JOBS.tsv; a class with no job id prints 'no owner'.
    prev_text = the previous MARKS-TO-CLEAR-PROGRESS.tsv text; cnt = Counter {(die, class): units} -> new text"""
    base = {}
    for ln in (prev_text or "").split("\n"):
        f = ln.split("\t")
        if len(f) >= 4 and f[0] != "class" and not ln.startswith("#"):
            try:
                base[f[0]] = (int(f[1]), f[2], f[7] if len(f) > 7 else "")
            except ValueError:
                pass
    now = Counter()
    for (die, cls), n in cnt.items():
        now[cls] += n
    jobs = jobs or {}
    out = ["# class\tbaseline_units (first count seen; a note re-baselines)\tbaseline_time\tunits_now\tcleared_since_baseline (negative = grew)\tfix_route\tjob_id (no owner = no job)\tnote\tupdated " + stamp,
           "class\tbaseline_units\tbaseline_time\tunits_now\tcleared\tfix_route\tjob_id\tnote"]
    for cls in sorted(set(now) | set(base), key=lambda c: -now.get(c, 0)):
        b, bt, note = base.get(cls, (now.get(cls, 0), stamp, ""))
        out.append("\t".join([cls, str(b), bt, str(now.get(cls, 0)), str(b - now.get(cls, 0)), class_fix(cls)[0], jobs.get(cls) or "no owner", note]))
    return "\n".join(out) + "\n"


def marks_jobs(lanes):
    """lanes/MARKS-JOBS.tsv: class <tab> job id (the running job or lane that clears the class)"""
    return {f[0]: f[1] for f in _lines(Path(lanes) / "MARKS-JOBS.tsv") if len(f) >= 2}


def clean_pending_marked(rows):
    """the old basis, shown for one cycle: clean routed counting equivalence PENDING as a mark -> (clean, routed, unmarked signed, signed)"""
    one = [r for r in rows if r["stage1"] == "yes" and r["die"] in ACTIVE]
    sg = [r for r in one if r["signed"] == "yes"]
    bad = lambda r: is_marked(r) or r.get("equivalence") == "PENDING"
    return sum(not bad(r) for r in one), len(one), sum(not bad(r) for r in sg), len(sg)


def router_drc_read(lanes):
    """lanes/ROUTER-DRC-READ.tsv (die unit db sha256 count source): the router DRC count read from the record of an EVIDENCE row (COORD 12-10: marks get fixed)"""
    out = {}
    for f in _lines(Path(lanes) / "ROUTER-DRC-READ.tsv"):
        if len(f) >= 4 and len(f[2]) == 64:
            try:
                out[f[2]] = (float(f[3]), f[4] if len(f) > 4 else "")
            except ValueError:
                pass
    return out


def evidence_checked(lanes):
    """lanes/SIGNED-VERIFIED.tsv (die unit db sha256 sha_ok pin_shorts pg ...): databases whose sha matched the INDEX, with pin-aware shorts 0 and pg_connectivity PASS.
    COORD ruling 12-10: stage 1 = exported route + short scan 0 + PG pass; such a row counts as EVIDENCE, a router DRC count is a mark attribute, not a requirement"""
    out = set()
    for f in _lines(Path(lanes) / "SIGNED-VERIFIED.tsv"):
        if len(f) >= 6 and len(f[2]) == 64 and f[3].strip() == "yes" and f[4].strip() == "0" and f[5].strip() == "PASS":
            out.add(f[2])
    return out


def alt_signed(rows):
    """COORD R36 (Codex): alternative signed totals, marks only: -> (signed, QC signed, signed if units with no alternative witness are withheld,
    its QC, signed if every unit whose counter source failed is withheld, its QC)"""
    sg = [r for r in rows if r["stage1"] == "yes" and r["signed"] == "yes" and r["die"] in ACTIVE]
    nw = [r for r in sg if "counter source unverified" in (r.get("die_obligation") or "") and "alternative witness: no" in (r.get("die_obligation") or "")]
    un = [r for r in sg if "counter source unverified" in (r.get("die_obligation") or "")]
    q = lambda xs: sum(r["die"] == "QC" for r in xs)
    return len(sg), q(sg), len(sg) - len(nw), q(sg) - q(nw), len(sg) - len(un), q(sg) - q(un)


def drc_fail_signed(rows):
    """signed rows with a real DRC marker from a fresh drc_truth: the DRC FAIL mark (COORD 12-11) OR a sweep real > 0 on the counted database
    (drc_state 'fail'); one set for the strict-DRC total and the three-number table (R57 A1: 283 vs 269)"""
    return [r for r in rows if r["stage1"] == "yes" and r["signed"] == "yes" and r["die"] in ACTIVE and drc_state(r) == "fail"]


def drc_fail_alt(rows):
    """-> (signed total if those units are withheld, how many are withheld)"""
    sg = [r for r in rows if r["stage1"] == "yes" and r["signed"] == "yes" and r["die"] in ACTIVE]
    bad = drc_fail_signed(rows)
    return len(sg) - len(bad), len(bad)


def drc_fail_line(rows):
    bad = drc_fail_signed(rows)
    # OPS-LANE 12-14 (COORD, review R56): the set is the DRC FAIL mark in die_obligation OR a sweep real > 0 on the counted database; only the first is a tally column
    marked = [r for r in bad if "DRC FAIL:" in (r.get("die_obligation") or "")]
    return len(bad), (", ".join("%s %d" % kv for kv in sorted(Counter(r["die"] for r in bad).items())) or "none") + \
        "; %d carry the DRC FAIL mark in the die_obligation column, %d only in the sweep result files (SIGNED-DRC-SWEEP2 / S81-DRC-SWEEP-RESULTS, fresh drc_truth real > 0 on the counted database; not a tally column)" % (len(marked), len(bad) - len(marked))


_ROW_TOTAL = {}      # (odb sha256, real count) -> total markers of the sweep row that gave that count
_TRUTH_TOTAL = {}    # the same for an applied drc_truth row (its markers column); a waiver may name either total, the pass 1 report must have exactly that many blocks
_SWEEP = {}          # odb sha256 -> real marker count of the newest OK SIGNED-DRC-SWEEP2 row of that exact database (R56 C1)


CAVEAT_TOKEN = "caveat=UNJUDGED_EOL"     # a sweep row carrying this whole-word token inside any column after the 4th (e.g. "foo,caveat=UNJUDGED_EOL") is advisory: Lef58EolKeepOut two-net M4-M7 markers have no classifier rule
_CAVEAT = {}         # odb sha256 -> real-candidate count of an advisory (caveat) row; never in _SWEEP, never DRC proven
_CONFLICTS = {}      # odb sha256 -> sorted [(file, count)] when two rows (in one file or in two) give different counts for one database
_BAD_CAVEAT = []     # (file, sha12, token) of every caveat= token that is not the known one (a misspelling would silently count as judged)
_CAVEAT_ANY = re.compile(r"(?<![A-Za-z0-9_])caveat=[A-Za-z0-9_]*")
_CAVEAT_RE = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(CAVEAT_TOKEN) + r"(?![A-Za-z0-9_])")


def _sweep_rows(path):
    """Yield (database SHA, candidate count, caveated) from completed sweep rows; the caveat is a labelled column, not a file name."""
    try:
        text = path.read_text()
    except OSError:
        return
    lines = text.splitlines()
    if text and not text.endswith("\n"):
        lines = lines[:-1]          # a last line without its newline is a row cut mid-write: never read it as a row
    for line in lines:
        c = line.split("\t")
        if len(c) > 3 and re.fullmatch(r"[0-9a-f]{64}", c[1]) and c[2] == "OK" and c[3].isdigit():
            for x in c[4:]:
                for t in _CAVEAT_ANY.findall(x):
                    if t != CAVEAT_TOKEN:
                        _BAD_CAVEAT.append((path.name, c[1][:12], t))
            _ROW_TOTAL[(c[1], int(c[3]))] = int(c[4]) if len(c) > 4 and c[4].isdigit() else None       # the row's own marker total (edge waiver cross-check)
            yield c[1], int(c[3]), any(_CAVEAT_RE.search(x) for x in c[4:])


DRC_TRUTH_FILE = "evidence/DRC-TRUTH-RESULTS.tsv"
DRC_TRUTH_DIR = "DRC-TRUTH"            # result.json copies live under lanes/evidence/DRC-TRUTH/, named in the result_json column relative to lanes/evidence
DRC_TRUTH_SCHEMA = "opentallas.drc_truth.v1"
DRC_TRUTH_COLUMNS = ("full_sha", "unit", "markers", "real", "real_before", "result_json", "result_sha256", "tool_sha256", "load_box", "time")
_TRUTH = {}          # odb sha256 -> real count of the validated drc_truth row that set _SWEEP for that exact database
_TRUTH_CHANGES = []  # (unit, sha12, old sweep count or None, new count, applied) of every validated row
_TRUTH_SKIPPED = []  # (unit, sha12, reason) of every row of DRC-TRUTH-RESULTS.tsv the LAST read refused: a skipped row never reaches _SWEEP
_HEX64 = re.compile(r"[0-9a-f]{64}")
_UINT = re.compile(r"[0-9]+")


class DrcTruthError(RuntimeError):
    """DRC-TRUTH-RESULTS.tsv itself is unusable (unreadable, wrong header): no row can be trusted.  A single bad ROW is never this error: it is SKIPPED and named (_TRUTH_SKIPPED)"""


def _grid2(v):
    return isinstance(v, list) and len(v) == 2 and all(isinstance(x, int) and not isinstance(x, bool) for x in v)


def _uint(v):
    return isinstance(v, int) and not isinstance(v, bool) and v >= 0


def drc_truth_rows(lanes):
    """COORD 12-24: a fresh drc_truth load-box result on the SAME full database sha is the more exact measurement and replaces an older sweep count.
    lanes/evidence/DRC-TRUTH-RESULTS.tsv (header row, then one row per database; '#' lines are comments), absent = no override.  EVERY row is checked
    against its result.json (a copy under lanes/evidence/DRC-TRUTH/, named relative to lanes/evidence); ANY malformed row
    is SKIPPED (COORD 12-24: one bad row must not stop the four dies): it is recorded in _TRUTH_SKIPPED (unit, sha12, reason), named at the top of
    PUBLISHED-COUNT and in the log, and it never sets a count.  Only an unreadable file or a wrong header raises DrcTruthError.  -> [dict(sha, unit, real, real_before, unjudged)] in file order"""
    del _TRUTH_SKIPPED[:]
    path = Path(lanes) / DRC_TRUTH_FILE
    if not path.exists():
        return []
    ev = (Path(lanes) / "evidence").resolve()
    class _Skip(Exception):
        pass
    def bad(n, why):
        raise _Skip("row %s: %s" % (n, why))
    try:
        text = path.read_text()
    except (OSError, UnicodeDecodeError) as e:
        raise DrcTruthError("%s unreadable: %s" % (DRC_TRUTH_FILE, e))
    lines = [(i, ln) for i, ln in enumerate(text.splitlines(), 1) if ln.strip() and not ln.startswith("#")]
    if not lines:
        return []
    if lines[0][1].split("\t") != list(DRC_TRUTH_COLUMNS):
        raise DrcTruthError("%s row %s: the header must be exactly %s" % (DRC_TRUTH_FILE, lines[0][0], "\t".join(DRC_TRUTH_COLUMNS)))
    cut = text and not text.endswith("\n")          # a last line without its newline is a row cut mid-write: skipped, never read
    out = []
    for k, (n, ln) in enumerate(lines[1:], 1):
        c = ln.split("\t")
        try:
            if cut and k == len(lines) - 1:
                bad(n, "the last row ends without a newline: cut mid-write")
            one = _one_truth_row(n, c, ev, bad)
        except _Skip as e:
            _TRUTH_SKIPPED.append(((c[1].strip() if len(c) > 1 and c[1].strip() else "?"), (c[0][:12] if c else "?") or "?", str(e)))
            continue
        out.append(one)
    # two valid rows of ONE database with different real counts: which is right is a measurement, not a typo: BOTH are skipped (the sweep count stands)
    reals = defaultdict(set)
    for o in out:
        reals[o["sha"]].add(o["real"])
    clash = {k for k, v in reals.items() if len(v) > 1}
    if clash:
        for o in out:
            if o["sha"] in clash:
                _TRUTH_SKIPPED.append((o["unit"], o["sha"][:12], "two rows of this database disagree on real (%s): both skipped" % "/".join(map(str, sorted(reals[o["sha"]])))))
        out = [o for o in out if o["sha"] not in clash]
    return out


def _one_truth_row(n, c, ev, bad):
    if len(c) != len(DRC_TRUTH_COLUMNS):
        bad(n, "%d columns, expected %d" % (len(c), len(DRC_TRUTH_COLUMNS)))
    sha, unit, markers, real, real_before, rel, rsha, tsha, lb, _time = c
    if not _HEX64.fullmatch(sha): bad(n, "full_sha is not 64 lowercase hex")
    if not unit.strip() or unit != unit.strip(): bad(n, "unit is blank")
    for k, v in (("markers", markers), ("real", real), ("real_before", real_before)):
        if not (_UINT.fullmatch(v) and v.isascii()): bad(n, "%s %r is not a count" % (k, v))
    if lb != "1": bad(n, "load_box is %r: only a load-box result (1) may replace a sweep count" % lb)
    if not _HEX64.fullmatch(rsha) or not _HEX64.fullmatch(tsha): bad(n, "result_sha256 / tool_sha256 is not 64 lowercase hex")
    parts = rel.split("/")
    if not (rel.startswith(DRC_TRUTH_DIR + "/") and rel.endswith(".json") and ".." not in parts and "" not in parts):
        bad(n, "result_json %r must be a path under %s/ relative to lanes/evidence" % (rel, DRC_TRUTH_DIR))
    rp = ev / rel
    if not rp.is_file() or rp.is_symlink() or ev not in rp.resolve().parents:
        bad(n, "result_json %s is not a regular file under lanes/evidence" % rel)
    try:
        raw = rp.read_bytes()
    except OSError as e:
        bad(n, "result_json %s unreadable: %s" % (rel, e))
    if hashlib.sha256(raw).hexdigest() != rsha: bad(n, "sha256 of %s is not the result_sha256 of the row" % rel)
    try:
        d = json.loads(raw)
    except ValueError as e:
        bad(n, "%s is not JSON: %s" % (rel, e))
    if not isinstance(d, dict): bad(n, "%s is not a JSON object" % rel)
    if d.get("schema") != DRC_TRUTH_SCHEMA: bad(n, "result.json schema %r, expected %s" % (d.get("schema"), DRC_TRUTH_SCHEMA))
    if d.get("odb_sha256") != sha: bad(n, "result.json odb_sha256 %s is not the row's full_sha" % str(d.get("odb_sha256"))[:12])
    if "error" in d: bad(n, "result.json carries an error: %s" % str(d["error"])[:100])
    if d.get("tool_sha256") != tsha: bad(n, "result.json tool_sha256 is not the row's tool_sha256")
    lbx = d.get("load_box")
    if not isinstance(lbx, dict): bad(n, "result.json has no load_box receipt (a run without OT_DRC_TRUTH_LOAD_BOX=1)")
    ps = lbx.get("passes")
    if not (isinstance(ps, list) and all(isinstance(p, dict) and _uint(p.get("markers")) for p in ps)):
        bad(n, "load_box.passes is not a list of completed passes")
    if not ps:
        bad(n, "load_box.passes is empty: no completed pass (a 0-marker run of an older drc_truth.py does not prove that the load-box run happened)")
    if d.get("report_markers") == 0:       # a clean block runs no moved pass: passes[0] alone must prove that pass 1 ran and the checker named its gcell grid
        p0, o, st = ps[0], ps[0].get("origin"), ps[0].get("step")
        sl, sh = p0.get("shape_layers"), p0.get("shapes")
        # DOCUMENTED LIMIT: the grid-only proof says 'the load-box run happened' (container exit 0, complete report, one named gcell grid); it does NOT prove that the metal was loaded.
        # the loaded-shape counts (DRT-0033 lines) are optional, because a real zero-violation check log may not print them; if either is given both must be consistent
        shapes_ok = (sl is None and sh is None) or (_uint(sl) and sl > 0 and _uint(sh) and sh >= sl)
        if not (len(ps) == 1 and _grid2(o) and _grid2(st) and st[0] > 0 and st[1] > 0 and shapes_ok):
            bad(n, "report_markers is 0 and load_box.passes[0] does not prove that pass 1 ran (one pass, origin + step of the gcell grid; shape counts, if given, consistent)")
    cls = [d.get(k) for k in ("class_a", "class_b", "class_c", "class_d", "class_e", "class_l", "real_candidates")] + [d.get("class_m", 0)]    # class_m: M3 corners the manual allows, written only when there is one
    if not (all(_uint(v) for v in cls) and _uint(d.get("report_markers"))): bad(n, "a class count or report_markers is missing or not a count")
    if sum(cls) != d["report_markers"]: bad(n, "classes add up to %d, report_markers is %d (a truncated or inconsistent report)" % (sum(cls), d["report_markers"]))
    so = lbx.get("shifted_only_undecided", 0)       # rows made for an all-grid-class marker (Min Step) that only a moved grid reported: counted in report_markers, not in pass 1
    if not _uint(so): bad(n, "load_box.shifted_only_undecided is not a count")
    if ps[0]["markers"] + so != d["report_markers"]: bad(n, "first pass has %d markers (+ %d moved-grid-only), report_markers is %d" % (ps[0]["markers"], so, d["report_markers"]))
    for k in ("real_before", "dismissed", "undecided_kept_real", "real_after"):
        if not _uint(lbx.get(k)): bad(n, "load_box.%s is missing or not a count" % k)
    if lbx["real_before"] - lbx["dismissed"] != lbx["real_after"] or lbx["undecided_kept_real"] > lbx["real_after"]:
        bad(n, "load_box counts do not add up (before %s, dismissed %s, after %s, undecided %s)" % (lbx["real_before"], lbx["dismissed"], lbx["real_after"], lbx["undecided_kept_real"]))
    if d["real_candidates"] != lbx["real_after"] or d["real_candidates"] != int(real): bad(n, "real %s, result.json real_candidates %s, load_box.real_after %s differ" % (real, d["real_candidates"], lbx["real_after"]))
    if lbx["real_before"] != int(real_before): bad(n, "real_before %s, result.json %s" % (real_before, lbx["real_before"]))
    if d["report_markers"] != int(markers): bad(n, "markers %s, result.json report_markers %s" % (markers, d["report_markers"]))
    if not (_uint(d.get("eol_m4_m7_confirmed")) and _uint(d.get("eol_m4_m7_unjudged"))): bad(n, "eol_m4_m7_confirmed / eol_m4_m7_unjudged missing")
    return dict(sha=sha, unit=unit, real=int(real), real_before=int(real_before), unjudged=d["eol_m4_m7_unjudged"], markers=int(markers))


def drc_truth_check(lanes, rows):
    """the valid rows that name a counted database of the tally.  Every other row is SKIPPED and named in _TRUTH_SKIPPED (a typo cannot hide, and
    cannot stop the tally); raises DrcTruthError only when the file itself is unusable"""
    tr = drc_truth_rows(lanes)
    have = {r["odb_sha256"] for r in rows if r.get("odb_sha256")}
    keep = []
    for t in tr:
        if t["sha"] not in have:
            _TRUTH_SKIPPED.append((t["unit"], t["sha"][:12], "database is not a counted database of the tally: a typo, or the sha moved"))
        else:
            keep.append(t)
    return keep


def skipped_lines():
    """the PUBLISHED-COUNT lines (first in the file) naming every DRC-TRUTH-RESULTS.tsv row of the last read that was skipped; '' when none"""
    if not _TRUTH_SKIPPED:
        return ""
    return "DRC-TRUTH-RESULTS SKIPPED %d row(s), no count taken from them (unit sha12 reason):\n%s" % (
        len(_TRUTH_SKIPPED), "".join("  SKIPPED ROW %s %s: %s\n" % x for x in _TRUTH_SKIPPED))


def _apply_drc_truth(lanes, rows=()):
    _TRUTH.clear(); _TRUTH_TOTAL.clear(); del _TRUTH_CHANGES[:]
    for t in (drc_truth_check(lanes, rows) if rows else drc_truth_rows(lanes)):
        old = _SWEEP.get(t["sha"])
        new = t["real"]
        # an M4-M7 EOL marker nobody judged is no proof of a LOWER count (and no proof of 0 where there is no sweep row); a higher count always stands
        applied = not (t["unjudged"] > 0 and new < (old if old is not None else 1))
        if applied:
            _SWEEP[t["sha"]] = new
            _TRUTH[t["sha"]] = new
            _TRUTH_TOTAL[(t["sha"], new)] = t["markers"]
        _TRUTH_CHANGES.append((t["unit"], t["sha"][:12], old, new, applied))
    for u, s12, why in _TRUTH_SKIPPED:
        print("TALLY WARNING DRC-TRUTH-RESULTS: SKIPPED ROW %s %s: %s" % (u, s12, why), file=sys.stderr)
    if _TRUTH_CHANGES:
        moved = [x for x in _TRUTH_CHANGES if x[2] is not None and x[2] != x[3] and x[4]]
        skipped = [x for x in _TRUTH_CHANGES if not x[4]]
        print("TALLY NOTICE DRC-TRUTH-RESULTS: %d database(s) take their sweep count from a drc_truth load-box result; %d beat a judged sweep row (unit sha12 old->new): %s%s" % (
            len(_TRUTH), len(moved), "; ".join("%s %s %s->%s" % (u, s, o, n) for u, s, o, n, _a in moved) or "none",
            ("; NOT applied (unjudged M4-M7 EOL markers, a lower count is not proven): " + "; ".join("%s %s %s->%s" % x[:4] for x in skipped)) if skipped else ""), file=sys.stderr)


def set_sweep(lanes, rows=()):
    """Bind judged sweeps and advisory (caveated) rows separately by full database SHA; report every sha two files disagree on."""
    ev = Path(lanes) / "evidence"
    _SWEEP.clear(); _ROW_TOTAL.clear(); _CAVEAT.clear(); _CONFLICTS.clear(); _BAD_CAVEAT.clear()
    seen = {}
    # Judged files fill _SWEEP (a sha two judged rows disagree on takes the worse count); a caveat row or the FAM file only fills _CAVEAT, so a judged row always beats it.
    for name in ("SIGNED-DRC-SWEEP2/results-s81-other-lane.tsv", "SIGNED-DRC-SWEEP2/results.tsv", "S81-DRC-SWEEP-RESULTS.tsv", "S81-FAM-RECORD-DRC-RESULTS.tsv"):
        for sha, n, cav in _sweep_rows(ev / name):
            # FAM has not adjudicated two-net Lef58EolKeepOut markers on M4-M7: that file is advisory whatever its rows say
            if cav or name == "S81-FAM-RECORD-DRC-RESULTS.tsv":
                _CAVEAT[sha] = n
            else:
                _SWEEP[sha] = max(n, _SWEEP.get(sha, n))      # two judged rows that disagree resolve to the WORSE count, never the last
            seen.setdefault(sha, []).append((name, n))
    for sha, by in seen.items():
        if len({n for _, n in by}) > 1:                       # two files, or two rows of one file
            _CONFLICTS[sha] = sorted(set(by))
    if _CONFLICTS:
        print("TALLY WARNING: %d database sha(s) have different sweep counts in two result rows (the worse count is used; a judged row beats a caveat/FAM row): %s" % (
            len(_CONFLICTS), "; ".join("%s %s" % (k[:12], v) for k, v in sorted(_CONFLICTS.items()))), file=sys.stderr)
    if _BAD_CAVEAT:
        print("TALLY WARNING: %d unknown caveat= token(s) in sweep rows (counted as JUDGED; known token %s): %s" % (
            len(_BAD_CAVEAT), CAVEAT_TOKEN, "; ".join("%s %s %s" % x for x in _BAD_CAVEAT[:10])), file=sys.stderr)
    _apply_drc_truth(lanes, rows)        # COORD 12-24: the exact measurement of the SAME full sha replaces the older count, in both directions
    _edge_waive(lanes)
    _PIN.clear()
    try:
        _PIN.update(pin_gap_rows(lanes))
    except PinGapError as e:           # no ledger = nothing scanned = nothing proven on HEAD / QC; the publish path refuses before it gets here
        print("TALLY WARNING PIN-GAP: %s" % e, file=sys.stderr)
    for row in rows:
        count = _CAVEAT.get(row.get("odb_sha256"))
        row["fam_drc"] = ("UNJUDGED candidates=%d (Lef58EolKeepOut M4-M7)" % count
                          if count is not None and row.get("stage1") == "yes" else "")
    return len(_SWEEP)


EDGE_WAIVER = "DRC-EDGE-WAIVER.tsv"
EDGE_BASIS = "OWNER 12-23: window-edge-only errors dismissed"
STRAP_BASIS = "OWNER 12-23: strap-margin-only errors dismissed"
STRAP_DIR = "STRAP-MARGIN"
STRAP_COLUMNS = ("rule", "layer", "box_nm", "net", "required_layer_nm", "required_net_nm", "required_nm", "dist_a_nm", "method_a", "dist_b_nm", "method_b",
                 "nearest_layer", "nearest_net", "nearest_box_nm")
STRAP_AGREE_NM = 1            # the two independent distance measurements agree within this many nm
EDGE_COLUMNS = ("die", "unit", "odb_sha256", "sweep_real", "sweep_total", "sweep_row", "seam_verdict", "seam_sha256", "artefact", "real", "undecided", "anomaly", "basis")
_EDGE = {}           # odb sha256 -> number of sweep markers the owner's 12-23 window-edge ruling dismissed on that exact database
_EDGE_STRAP = set()    # shas whose waiver row is the strap-margin basis (reported separately)
_EDGE_BAD = []       # (unit, why) of every refused waiver row


def _edge_waive(lanes):
    """OWNER 12-23 ("may I dismiss layout errors that appear only at the edge of the checker's own window? yes"): one row per database in
    lanes/DRC-EDGE-WAIVER.tsv (columns EDGE_COLUMNS, header row first) sets that database's sweep real count to 0 ONLY when every point holds:
    the sha is a full 64-hex sha with a judged (not caveat) sweep row; sweep_real equals the count the sweep rows give now (a newer, worse sweep
    cancels the row); sweep_total is the raw total of the sweep or drc_truth row and artefact + real are the distinct markers of the pass 1 report (every marker is accounted for by the SEAM-REVIEW verdict); real, undecided and
    anomaly are all 0; the basis is exactly EDGE_BASIS; seam_verdict and seam_sha256 are named.  Anything else is refused and logged, never
    partly applied.  Not a general switch: a database without its own row keeps its count."""
    _EDGE.clear(); _EDGE_BAD.clear(); _EDGE_STRAP.clear()
    try:
        lines = [l for l in (Path(lanes) / EDGE_WAIVER).read_text().split("\n") if l.strip() and not l.startswith("#")]
    except OSError:
        return
    hdr = lines[0].split("\t") if lines else []
    if tuple(hdr[:len(EDGE_COLUMNS)]) != EDGE_COLUMNS:
        _EDGE_BAD.append(("-", "header is not %s" % ",".join(EDGE_COLUMNS)))
        return
    for l in lines[1:]:
        r = dict(zip(hdr, l.split("\t")))
        sha, unit = r.get("odb_sha256", ""), r.get("unit", "")
        def ints(*ks):
            try:
                return [int(r[k]) for k in ks]
            except (KeyError, ValueError):
                return None
        v = ints("sweep_real", "sweep_total", "artefact", "real", "undecided", "anomaly")
        why = ""
        if not re.fullmatch(r"[0-9a-f]{64}", sha): why = "odb_sha256 is not a full sha"
        elif v is None: why = "a count is not a number"
        elif sha not in _SWEEP: why = "no judged sweep row for this database"
        elif v[0] != _SWEEP[sha] or v[0] <= 0: why = "sweep_real %s is not the current sweep count %s" % (v[0], _SWEEP[sha])
        elif v[1] not in (_ROW_TOTAL.get((sha, v[0])), _TRUTH_TOTAL.get((sha, v[0]))):
            why = "sweep_total %d is not the sweep row's own total %s (drc_truth row: %s)" % (v[1], _ROW_TOTAL.get((sha, v[0])), _TRUTH_TOTAL.get((sha, v[0])))
        elif r.get("basis") not in (EDGE_BASIS, STRAP_BASIS): why = "basis is not the owner's"
        elif r.get("basis") == EDGE_BASIS and (v[3] or v[4] or v[5]): why = "real/undecided/anomaly not all 0"
        elif r.get("basis") == STRAP_BASIS and v[3] < 1: why = "strap-margin row: real %d must be >= 1" % v[3]
        elif r.get("basis") == STRAP_BASIS and (v[4] or v[5]): why = "undecided/anomaly not 0"
        elif not r.get("seam_verdict") or not re.fullmatch(r"[0-9a-f]{64}", r.get("seam_sha256", "")): why = "SEAM verdict file or its sha256 missing"
        if not why:
            why = _edge_verdict_why(Path(lanes), sha, r["seam_sha256"], v[1], v[2] + v[3], strap_real=v[3] if r.get("basis") == STRAP_BASIS else 0)
        if why:
            _EDGE_BAD.append((unit, why)); continue
        _EDGE[sha] = v[0]; _SWEEP[sha] = 0
        if r.get("basis") == STRAP_BASIS:
            _EDGE_STRAP.add(sha)


def edge_dismissed(lanes):
    """-> {full odb sha256: markers the owner's window-edge ruling dismissed on that exact database}: the rows _edge_waive accepts (the single check; auto_export's
    export gate reuses it so a database counts as DRC-clean there only when this table covers its real candidates)"""
    set_sweep(lanes)
    return dict(_EDGE)


def _first_pass_counts(lanes, sha):
    """(violation blocks, distinct markers) of the pass 1 report; None when it is missing or unreadable (then _edge_markers_why refuses)"""
    try:
        keys = _rpt_keys((lanes / "evidence" / "EDGE-WAIVER" / sha / "p1.rpt").read_text())
    except (OSError, ValueError):
        return None
    return None if keys is None else (len(keys), len(set(keys)))


def _edge_verdict_why(lanes, sha, seam_sha, total, accounted, strap_real=0):
    """COORD 12-23: the row's assertions are not the only control.  The SEAM-REVIEW verdict file must sit at lanes/evidence/EDGE-WAIVER/<full db sha>.json, its sha256 must be
    the row's seam_sha256, and its content must give: first-pass markers == the DISTINCT markers of the pass 1 report, every verdict of every pass ARTEFACT (no REAL / UNDECIDED key), the verdict counts
    summing to the markers of all passes, anomaly 0 and pass1_real / pass1_undecided 0.  WAIVER-DUP 12-25 (slw_fe_v2__cle312294d: 1125 blocks, 1087 distinct, 38 printed twice): total is the RAW count of the sweep or
    drc_truth row and must be the block count of the pass 1 report; accounted (artefact + real of the row) must be the distinct count.  -> why not, '' when it holds"""
    import hashlib
    f = lanes / "evidence" / "EDGE-WAIVER" / (sha + ".json")
    try:
        raw = f.read_bytes()
    except OSError:
        return "no SEAM verdict copy at evidence/EDGE-WAIVER/%s.json" % sha[:12]
    if hashlib.sha256(raw).hexdigest() != seam_sha:
        return "the SEAM verdict copy's sha256 is not the row's seam_sha256"
    first = _first_pass_counts(lanes, sha)
    if first and first[0] != total:
        return "sweep_total %d is not the %d violation blocks of the pass 1 report" % (total, first[0])
    distinct = first[1] if first else total
    if accounted != distinct:
        return "artefact + real %d is not the %d distinct markers of the first pass (not every marker is accounted for)" % (accounted, distinct)
    try:
        d = json.loads(raw)
        marks, ver = d["markers"], d["verdicts"]
        okv = (lambda k: k.endswith(": ARTEFACT") or (strap_real > 0 and k.endswith((": REAL", ": UNDECIDED"))))
        ok = (isinstance(marks, list) and marks and marks[0] == distinct and isinstance(ver, dict) and ver
              and all(okv(k) for k in ver)
              and d["anomaly"] == 0
              and ((d["pass1_real"] == 0 and d["pass1_undecided"] == 0 and not d.get("pass1_real_or_undecided")) if not strap_real
                   else 0 <= d["pass1_real"] + d["pass1_undecided"] <= strap_real))
    except (ValueError, KeyError, TypeError, AttributeError):
        return "the SEAM verdict copy is not a readable verdict"
    if not ok:
        return "the SEAM verdict copy does not show every marker of every pass ARTEFACT (first pass %s of %d distinct)" % (marks[0] if marks else "-", distinct)
    return _edge_markers_why(lanes, sha, marks, ver, d.get("reported_per_pass"), strap_real=strap_real)


_RPT_BLOCK = re.compile(r"violation type:[ \t]*(.*)\n(?:[^\n]*\n)*?[ \t]*bbox = \(([-\d.]+), ([-\d.]+)\) - \(([-\d.]+), ([-\d.]+)\) on Layer (\S+)")


def _rpt_keys(text):
    """[(rule, layer, x0, y0, x1, y1 in nm)] of every violation block of a DRC report; None when a block has no bbox line"""
    heads = text.count("violation type:")
    out = [(m.group(1).strip(), m.group(6), *(round(float(m.group(i)) * 1000) for i in (2, 3, 4, 5))) for m in _RPT_BLOCK.finditer(text)]
    return out if len(out) == heads else None


def _rpt_conflict(text, keys):
    """the first (rule, layer, box) that two blocks of one report share while their texts differ (another net or source: two violations, not one printed
    twice), None when every repeated block is a word for word repeat.  keys = _rpt_keys(text)"""
    seen = {}
    for k, block in zip(keys, text.split("violation type:")[1:]):
        if seen.setdefault(k, block.split()) != block.split():
            return k
    return None


def _edge_markers_why(lanes, sha, marks, ver, rpp=None, strap_real=0):
    """COORD 12-23 (hd_spn: 3395 per-pass sum vs 3394 distinct): the verdict rows are compared with the markers THEMSELVES, as SET EQUALITY: the distinct
    (rule, layer, box in nm) keys over every per-pass report of lanes/evidence/EDGE-WAIVER/<sha>/ (p<i>.rpt + p<i>.done.txt, i = 1..passes of the verdict json)
    must be exactly the keys of verdict.tsv there: no missing, no extra, no duplicate row, one verdict per key (all ARTEFACT), first_pass and the per-pass presence
    string as the reports say, per-pass distinct counts as the verdict json's markers, the verdict json's 'first seen in pass k' counts as the rows'.  A marker seen in
    several passes counts once.  A missing report, a report whose done.txt block count is not its blocks, or any difference refuses.  -> why not, '' when it holds"""
    d = lanes / "evidence" / "EDGE-WAIVER" / sha
    if not d.is_dir():
        return "no per-pass marker evidence folder evidence/EDGE-WAIVER/%s/" % sha[:12]
    # COORD 12-24 (hd_spn be95616542fa, SEAM-REVIEW): the verdict json's markers[] counts each marker under the pass it was FIRST seen in (a marker seen in passes 2 and 6 is filed
    # under 2); the distinct markers of a pass report are reported_per_pass[p].  The per-pass count is compared with reported_per_pass; the real protection (every distinct marker of
    # every pass has exactly one verdict row, first-seen counts == markers[]) stays strict below.  A verdict without reported_per_pass gets it computed from the rows, no free pass.
    if rpp is not None and not (isinstance(rpp, list) and len(rpp) == len(marks) and all(isinstance(x, int) and not isinstance(x, bool) for x in rpp)):
        return "the verdict json's reported_per_pass is not one count per pass"
    passes = []
    for i, want in enumerate(marks, 1):
        try:
            text, done = (d / ("p%d.rpt" % i)).read_text(), (d / ("p%d.done.txt" % i)).read_text()
        except (OSError, ValueError):       # ValueError: UnicodeDecodeError, not UTF-8
            return "pass %d report or its done.txt is missing or unreadable in evidence/EDGE-WAIVER/%s/" % (i, sha[:12])
        keys = _rpt_keys(text)
        m = re.search(r"\bmarkers=(\d+)", done)
        if keys is None:
            return "pass %d report has a violation block without a bbox line" % i
        clash = _rpt_conflict(text, keys)
        if clash:
            return "pass %d: marker %s is printed twice with different texts (another net or source), these are two violations" % (i, clash)
        if not m or int(m.group(1)) != len(keys):
            return "pass %d: done.txt markers=%s is not the report's %d blocks" % (i, m.group(1) if m else "-", len(keys))
        if rpp is not None and len(set(keys)) != rpp[i - 1]:
            return "pass %d: the report has %d distinct markers, the verdict's reported_per_pass says %d" % (i, len(set(keys)), rpp[i - 1])
        passes.append(set(keys))
    try:
        lines = [l for l in (d / "verdict.tsv").read_text().split("\n") if l.strip()]
    except (OSError, ValueError):
        return "verdict.tsv is missing or unreadable in evidence/EDGE-WAIVER/%s/" % sha[:12]
    if not lines:
        return "verdict.tsv is empty in evidence/EDGE-WAIVER/%s/" % sha[:12]
    hdr = lines[0].split("\t")
    rows, seen, first_count, real_keys = {}, {}, {}, set()
    for ln in lines[1:]:
        r = dict(zip(hdr, ln.split("\t")))
        try:
            key = (r["rule"], r["layer"], *(int(v) for v in r["box_nm"].split(",")))
            fp, rep = int(r["first_pass"]), r["reported_per_pass"]
        except (KeyError, ValueError):
            return "verdict.tsv has an unreadable row: %s" % ln[:80]
        if key in seen:
            return "verdict.tsv has marker %s twice%s" % (key, " with different verdicts" if seen[key] != r.get("verdict") else "")
        seen[key] = r.get("verdict")
        if r.get("verdict") != "ARTEFACT" and not (strap_real and r.get("verdict") in ("REAL", "UNDECIDED")):
            return "verdict.tsv: marker %s is %s, not ARTEFACT%s" % (key, r.get("verdict"), "" if strap_real else " (REAL / UNDECIDED only under the strap-margin basis)")
        rows[key] = (fp, rep)
        if r.get("verdict") != "ARTEFACT":
            real_keys.add(key)
    union = set().union(*passes)
    if union != set(rows):
        return "verdict.tsv rows are not the distinct markers of the pass reports: %d missing, %d extra" % (len(union - set(rows)), len(set(rows) - union))
    if rpp is None:                       # computed from the reports and verdict.tsv: the rows' presence strings must give the reports' distinct counts
        for i, ps in enumerate(passes):
            if sum(1 for _k, (_fp, rp) in rows.items() if rp[i:i + 1] == "Y") != len(ps):
                return "pass %d: the verdict has no reported_per_pass and the rows' presence strings do not give the report's %d distinct markers" % (i + 1, len(ps))
    for key, (fp, rep) in rows.items():
        present = "".join("Y" if key in ps else "-" for ps in passes)
        if rep != present or fp != present.index("Y") + 1:
            return "verdict.tsv: marker %s says first pass %s / presence %s, the reports say %s" % (key, fp, rep, present)
        first_count[(fp, seen[key])] = first_count.get((fp, seen[key]), 0) + 1
    if len(real_keys) != strap_real:
        return "verdict.tsv has %d non-ARTEFACT marker(s) (REAL or UNDECIDED), the waiver row says real %d" % (len(real_keys), strap_real)
    want = {"first seen in pass %d: %s" % (k[0], k[1]): n for k, n in first_count.items()}
    if ver != want:
        return "the verdict json's counts %s are not the rows' first-seen counts %s" % (ver, want)
    return _strap_margin_why(lanes, sha, real_keys) if real_keys else ""


def _strap_margin_why(lanes, sha, real_keys):
    """OWNER 12-23 (question 2, "yes"): layout errors caused only by the safety margin around power straps are dismissed when the measured distance to
    real metal meets the layer's AND the net's own required spacing.  lanes/evidence/STRAP-MARGIN/<full db sha>/margin.tsv: line 1 `# odb_sha256 <sha>`, line 2
    the STRAP_COLUMNS header, then one row per marker: its key (rule, layer, box_nm = x0,y0,x1,y1), the required spacings (required_nm = the larger of
    the layer's and the net's), TWO distances to real metal by two different methods and the nearest real metal.  The row keys must be EXACTLY the
    non-ARTEFACT markers of verdict.tsv (REAL and UNDECIDED; each marker is dismissed under exactly one class: ARTEFACT by the window-edge verdict, the others by this table).  Refused:
    a missing table, another sha, a row that is not numeric or unmeasured, required_nm != max(layer, net), a distance below required_nm (either
    measurement), two measurements that differ by more than STRAP_AGREE_NM or use the same method, a duplicate row, a marker without a row or a row
    for a marker that is ARTEFACT.  -> why not, '' when it holds"""
    f = lanes / "evidence" / STRAP_DIR / sha / "margin.tsv"
    try:
        lines = [l for l in f.read_text().split("\n") if l.strip()]
    except (OSError, ValueError):
        return "no strap-margin table evidence/%s/%s/margin.tsv" % (STRAP_DIR, sha[:12])
    if len(lines) < 3 or lines[0].strip() != "# odb_sha256 %s" % sha:
        return "strap-margin table does not name this database sha (line 1 must be '# odb_sha256 <full sha>')"
    hdr = lines[1].split("\t")
    if tuple(hdr) != STRAP_COLUMNS:
        return "strap-margin table header is not %s" % ",".join(STRAP_COLUMNS)
    seen = set()
    for ln in lines[2:]:
        cells = ln.split("\t")
        r = dict(zip(hdr, cells))
        if len(cells) != len(hdr):
            return "strap-margin row has %d fields, not %d: %s" % (len(cells), len(hdr), ln[:80])
        try:
            key = (r["rule"], r["layer"], *(int(v) for v in r["box_nm"].split(",")))
            if len(key) != 6:
                raise ValueError
            rl, rn, rq, da, db = (int(r[k]) for k in ("required_layer_nm", "required_net_nm", "required_nm", "dist_a_nm", "dist_b_nm"))
        except (KeyError, ValueError):
            return "strap-margin row is unmeasured or unreadable: %s" % ln[:80]
        if key in seen:
            return "strap-margin table has marker %s twice" % (key,)
        seen.add(key)
        if rq != max(rl, rn) or rq <= 0:
            return "strap-margin marker %s: required_nm %d is not max(layer %d, net %d)" % (key, rq, rl, rn)
        if not r["method_a"].strip() or not r["method_b"].strip() or r["method_a"].strip() == r["method_b"].strip():
            return "strap-margin marker %s: the two measurements must name two different methods" % (key,)
        if abs(da - db) > STRAP_AGREE_NM:
            return "strap-margin marker %s: the two measurements differ (%d vs %d nm)" % (key, da, db)
        if min(da, db) < rq:
            return "strap-margin marker %s: distance %d nm is below the required %d nm" % (key, min(da, db), rq)
        if not r["nearest_layer"].strip() or not r["nearest_box_nm"].strip():
            return "strap-margin marker %s names no nearest real metal" % (key,)
    if seen != real_keys:
        return "strap-margin table keys are not the REAL markers of verdict.tsv: %d missing, %d extra" % (len(real_keys - seen), len(seen - real_keys))
    return ""


def edge_waiver_line(rows):
    """one report line: how many counted units are DRC proven only through the owner's window-edge dismissal (never silent)"""
    n = [r for r in rows if r.get("stage1") == "yes" and r.get("odb_sha256") in _EDGE]
    bad = "; %d row(s) refused (first: %s)" % (len(_EDGE_BAD), "%s: %s" % _EDGE_BAD[0]) if _EDGE_BAD else ""
    strap = sum(1 for r in n if r.get("odb_sha256") in _EDGE_STRAP)
    more = " (%d of them with strap-margin markers dismissed on measured distances, STRAP-MARGIN table)" % strap if strap else ""
    return "DRC WINDOW-EDGE DISMISSAL (OWNER 12-23): %d counted unit(s) have their sweep markers dismissed by a DRC-EDGE-WAIVER row (SEAM verdict copy checked by sha256 and counts, not re-run)%s%s\n" % (len(n), more, bad) if (n or _EDGE_BAD) else ""


def sweep_conflict_line():
    return "SWEEP CONFLICTS (EXTRACTED): %d database sha(s) with different counts in two result rows%s" % (
        len(_CONFLICTS), "".join("; %s %s" % (k[:12], v) for k, v in sorted(_CONFLICTS.items())))


def router_bound(r):
    """the counted router DRC 0 is bound to this database: a recorded router count of 0 (drc_router) or a PASS database check (db_verified)"""
    v = r.get("drc_router")
    zero = (v == 0 and not isinstance(v, bool)) if isinstance(v, (int, float)) else (str(v or "").strip() in ("0", "0.0"))     # a numeric 0 from a caller is bound too
    return zero or (r.get("db_verified") or "") == "PASS"


def _drc_state_no_pins(r):
    """drc_state before the pin-gap condition -> 'proven' (fresh drc_truth real 0 on the counted database sha, no DRC FAIL mark) / 'fail' (DRC FAIL mark, or a sweep real > 0 on the
    counted sha) / 'unknown' (no sweep result for the counted database yet; the SWEPT row of the table says how many per die)"""
    real = _SWEEP.get(r.get("odb_sha256") or "")
    if "DRC FAIL:" in (r.get("die_obligation") or "") or (real or 0) > 0:
        return "fail"
    if r.get("trim_spacing"):
        return "unknown"           # a post-route trim added spacing markers a fresh check_drc sees: not proven until the rebuild replaces the record
    if real == 0 and not router_bound(r):
        return "unknown"            # real 0 alone is not proof: the router DRC must be bound to this database too (count_rule)
    return "proven" if real == 0 else "unknown"


PIN_GAP_FILE = "evidence/PIN-GAP-RESULTS.tsv"
PIN_GAP_COLUMNS = ("unit", "odb_sha256", "pairs", "min_gap_nm", "rule", "scan_file", "scan_sha256", "tool_sha256", "measured_at")
PIN_GAP_BOXES = "pin_boxes"          # optional 10th column (COORD 12-24): how many pin boxes the scan read; once the header has it, a row with none or 0 is refused
PIN_GAP_RULE = "rules_wide"          # COORD 12-24: this rule set decides (M7 end-to-end 72 nm); a row of another rule set proves nothing
PIN_GAP_TOOLS = ("d236cb4180c730260604d630ace74ab58ac79352f45268661a3eebb3afca8ea2",       # hub PIN-GAP/rules_wide/pin_gap_rules.py: pair_gap_nm asks 72 nm tip to tip
                 "e38ea1a22c571ee40b7dbec53f5ed366a3cce3bc00cd10de2b3d0873d67107c8")       # tools/die_plan/pin_gap_rules.py: pair_gap_wide_nm, the same verdict
PIN_GAP_DIES = ("HEAD", "QC")        # where the condition binds; S81 and KV are reported only until COORD decides
_PIN = {}            # full odb sha256 -> number of block-pin pairs closer than the rule; no entry = not scanned = never proven on PIN_GAP_DIES
_PIN_SKIPPED = []    # (unit, sha12, reason) of every ledger row the LAST read refused


class PinGapError(RuntimeError):
    """PIN-GAP-RESULTS.tsv itself is unusable (missing, empty, wrong header, no valid row): nothing may be published.  A single bad ROW is skipped and named"""


def pin_gap_rows(lanes):
    """COUNT-AUDIT / COORD 12-24: the sweep reads routed shapes against pins but not two block pins against each other.  -> {full sha: pairs} from the pin-gap
    ledger, bound to the full database sha only.  Two rows of one database: the worse count, named on stderr.  A malformed row is skipped and named (= no row)"""
    del _PIN_SKIPPED[:]
    path = Path(lanes) / PIN_GAP_FILE
    try:
        text = path.read_text()
    except (OSError, UnicodeDecodeError) as e:
        raise PinGapError("%s unreadable: %s" % (PIN_GAP_FILE, e))
    lines = [ln for ln in text.splitlines() if ln.strip() and not ln.startswith("#")]
    hdr = lines[0].split("\t") if lines else []
    if hdr not in (list(PIN_GAP_COLUMNS), list(PIN_GAP_COLUMNS) + [PIN_GAP_BOXES]):
        raise PinGapError("%s: the first row must be exactly %s, optionally followed by %s" % (PIN_GAP_FILE, " ".join(PIN_GAP_COLUMNS), PIN_GAP_BOXES))
    out = {}
    for k, ln in enumerate(lines[1:], 1):
        c = ln.split("\t")
        why = ""
        if k == len(lines) - 1 and not text.endswith("\n"): why = "the last row ends without a newline: cut mid-write"
        elif len(c) != len(hdr): why = "%d columns, expected %d" % (len(c), len(hdr))
        elif not _HEX64.fullmatch(c[1]): why = "odb_sha256 is not 64 lowercase hex"
        elif not _UINT.fullmatch(c[2]): why = "pairs %r is not a count" % c[2]
        elif c[4] != PIN_GAP_RULE: why = "rule %r is not %s" % (c[4], PIN_GAP_RULE)
        elif not (_HEX64.fullmatch(c[6]) and _HEX64.fullmatch(c[7])): why = "scan_sha256 / tool_sha256 is not 64 lowercase hex"
        elif c[7] not in PIN_GAP_TOOLS: why = "tool %s is not one of the rules files with the 72 nm tip-to-tip rule" % c[7][:12]
        elif not (c[0].strip() and c[5].strip() and c[8].strip()): why = "unit, scan_file or measured_at is blank"
        elif len(hdr) > len(PIN_GAP_COLUMNS) and not (_UINT.fullmatch(c[9]) and int(c[9]) > 0): why = "pin_boxes %r: the scan read no pin box" % c[9]
        if why:
            _PIN_SKIPPED.append((c[0].strip() or "?", (c[1][:12] if len(c) > 1 else "") or "?", why))
            continue
        n = int(c[2])
        if out.get(c[1], n) != n:
            print("TALLY WARNING PIN-GAP: two rows of %s %s disagree (%d / %d pairs): the worse count is used" % (c[0], c[1][:12], out[c[1]], n), file=sys.stderr)
        out[c[1]] = max(n, out.get(c[1], n))
    for x in _PIN_SKIPPED:
        print("TALLY WARNING PIN-GAP: SKIPPED ROW %s %s: %s" % x, file=sys.stderr)
    if not out:
        raise PinGapError("%s has no valid row" % PIN_GAP_FILE)
    return out


def drc_state(r):
    """_drc_state_no_pins, and on HEAD / QC a 'proven' unit also needs a pin-gap scan of exactly the counted database with 0 pairs:
    pairs > 0 -> 'fail', no row -> 'unknown'.  On S81 / KV the scan is only reported (pin_gap_line)"""
    st = _drc_state_no_pins(r)
    if r.get("die") not in PIN_GAP_DIES or st == "fail":
        return st
    pairs = _PIN.get(r.get("odb_sha256") or "")
    if pairs:
        return "fail"
    return "unknown" if pairs is None else st


def pin_gap_line(rows):
    """the PIN-GAP line of PUBLISHED-COUNT: how many units that are proven without the condition have a scan, and which ones it withholds"""
    sg = [r for r in rows if r["stage1"] == "yes" and r["signed"] == "yes"]
    pn = lambda r: _PIN.get(r.get("odb_sha256") or "")
    cand = [r for r in sg if r["die"] in PIN_GAP_DIES and _drc_state_no_pins(r) == "proven"]
    held = ["%s %s (%s)" % (r["die"], r["unit"], "pin scan open" if pn(r) is None else "%d pin pairs" % pn(r)) for r in cand if pn(r) != 0]
    out = "PIN-GAP: scanned %d of %d proven candidates, withheld: %s" % (sum(pn(r) is not None for r in cand), len(cand), ", ".join(held) or "none")
    for d in ACTIVE:
        if d not in PIN_GAP_DIES:
            xs = [r for r in sg if r["die"] == d]
            hit = [r["unit"] for r in xs if pn(r)]
            out += "; %s report only: pin scan open %d of %d signed, with pin pairs %d%s" % (
                d, sum(pn(r) is None for r in xs), len(xs), len(hit), " (%s)" % ", ".join(hit) if hit else "")
    if _PIN_SKIPPED:
        out += "; SKIPPED ledger rows %d: %s" % (len(_PIN_SKIPPED), "; ".join("%s %s: %s" % x for x in _PIN_SKIPPED))
    return out + "\n"


BYTES_GONE = ("COUNTED-BYTES-GONE.tsv",)
BYTES_GONE_COLUMNS = ("die", "unit", "sha256", "reason", "census_date", "method", "verified_copies")
BYTES_GONE_HEADER = "\t".join(BYTES_GONE_COLUMNS) + "\n"
BYTES_GONE_OLD_HEADERS = ("die\tunit\tsha256\treason\n", "die\tunit\tsha256\treason\tcensus_date\tmethod\n")


def bytes_gone_read(lanes):
    """COUNT-AUDIT: {(die, unit): {sha256: text}} of counted units whose database has ZERO verified copies in the disk lane's by-bytes census
    (fleet, rtx-pro, AGIdock under any path form incl. .odb.zst, by size then sha256; evidence lanes/evidence/COUNTED-BYTES-CENSUS-1218.tsv).
    lanes/evidence/COUNTED-BYTES-GONE.tsv, columns die, unit, sha256, reason, census_date, method, verified_copies; a row without census_date, method or reason, or whose verified_copies is not exactly 0, is malformed
    (no census evidence = not checked, never gone).  The legacy S81-SIGNED-DB-GONE-30.tsv is no longer read (12-18: its 30 rows were a lookup gap).
    The mark binds to the sha; a SET of shas per unit; malformed rows are logged, never silent."""
    out, bad = {}, []
    name = BYTES_GONE[0]
    try:
        text = (Path(lanes) / "evidence" / name).read_text()
    except OSError:
        return out
    for n, ln in enumerate(text.split("\n"), 1):
        if not ln.strip() or ln.startswith(("#", "die\t")):
            continue
        c = ln.split("\t")
        if len(c) >= 7 and re.fullmatch(r"[0-9a-f]{64}", c[2]) and all(x.strip() for x in c[3:6]) and c[6].strip() == "0":
            out.setdefault((c[0], c[1]), {})[c[2]] = "%s [census %s, %s]" % (c[3].strip(), c[4].strip(), c[5].strip())
        else:
            bad.append("%s:%d" % (name, n))
    if bad:
        print("tally_marks: %s: %d malformed row(s) skipped (first 3: %s)" % (name, len(bad), ", ".join(bad[:3])), file=sys.stderr)
    return out


TRIM_SPACING_FILE = "KV-TRIM-SPACING.tsv"
TRIM_SPACING_COLUMNS = ("die", "unit", "odb_sha256", "markers_before", "markers_after", "new_m5_spacing", "measured_by")


TRIM_AT = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", re.ASCII)       # UTC with seconds: plain string order is time order


def _trim_at_ok(at, limit, calendar):
    """measured_at: exactly YYYY-MM-DDTHH:MM:SSZ, a real calendar time, not later than `limit` (epoch seconds)"""
    import time as _time
    if not TRIM_AT.fullmatch(at) or at[17:19] == "61":              # strptime accepts :61; a leap second is :60 at most
        return False
    try:
        t = calendar.timegm(_time.strptime(at, "%Y-%m-%dT%H:%M:%SZ"))
    except (ValueError, OverflowError):
        return False
    return t <= limit


def trim_spacing_read(lanes, now=None):
    """COUNT-AUDIT (KV-PV-STRAP, COORD 12-18): {odb sha256: mark text} from lanes/evidence/KV-TRIM-SPACING.tsv (die, unit, odb_sha256, markers_before, markers_after,
    new_m5_spacing, measured_by[, measured_at]).  The trimmed KV records keep the router DRC of 5_2_route.json, which the trim does not change; a fresh
    drt::check_drc shows new M5 Metal Spacing markers at the moved strap starts.

    CONTRACT: the file is APPEND-ONLY.  A re-measure of the same database is a NEW row at the end; rows are never edited or removed.  The LATEST row of a sha
    wins: by file order, or, when BOTH the stored row and the new row carry the optional measured_at column (UTC, exactly YYYY-MM-DDTHH:MM:SSZ, e.g. 2026-12-18T09:05:00Z), by the later
    measured_at (an earlier time that appears later in the file does not override a later measurement; EQUAL times: the later file row).  measured_at must be a
    real calendar time (parsed, not just pattern-matched: 2026-13-45T99:99:99Z is refused), upper-case Z only, and no later than now + 5 minutes (a future-dated
    row, a zero row above all, would otherwise outrank every later real measurement forever): such rows are malformed.  MIXED rows of one sha: once a
    sha has a row WITH measured_at, a later row of that sha WITHOUT one is malformed (it cannot be ordered against the stamped row; refused, logged); a stamped
    row after unstamped ones is accepted and from then on the sha is ordered by time.
    WRITER RULES: measured_at is OPTIONAL; the single writer (KV-PV-STRAP, appending on the hub) should keep FILE ORDER only and leave the column out.  If it is
    written, the writing host must be NTP-synced.  RETROACTIVITY: a row stamped more than 5 minutes ahead of the PUBLISH clock (a fast host)
    is refused as malformed until the publish clock comes within 5 minutes of it; from then on it is valid and outranks every row of that sha with an
    earlier time, including rows appended after it: the same file gives a different answer on a later publish.  Seconds :60 are allowed (leap second), :61 is not.
    A row is well formed with a 64-hex lower-case sha, ASCII-digit integers in markers_before, markers_after and new_m5_spacing (no sign, space, underscore,
    decimal point or non-ASCII digit: those would raise ValueError in int() and abort the publish), a non-blank measured_by and, if present, a UTC
    measured_at; anything else is malformed: logged (count and first 3), never a mark.  new_m5_spacing > 0 marks.  new_m5_spacing == 0 is a valid
    re-measure of the SAME database and clears an earlier mark of that sha, but only when markers_after <= markers_before (a row whose database GAINED
    markers while reporting 0 new M5 spacing markers is contradictory: malformed, the earlier mark stays).  Binding is by the counted sha ALONE (unit and
    die are labels, not keys): the halo rebuild is a new database and clears the mark.  An absent file = nothing measured."""
    import calendar
    import time as _time
    limit = (_time.time() if now is None else now) + 300
    rows, bad = {}, []
    name = TRIM_SPACING_FILE
    try:
        text = (Path(lanes) / "evidence" / name).read_text(errors="replace")
    except OSError:
        return {}
    for n, ln in enumerate(text.split("\n"), 1):
        if not ln.strip() or ln.startswith(("#", "die\t")):
            continue
        raw = ln.split("\t")
        c = [x.strip() for x in raw]
        ints = raw[3:6] if len(raw) >= 7 else []                  # the integers are NOT stripped: ' 5' is malformed
        at = c[7] if len(c) >= 8 else ""
        if not (len(c) >= 7 and re.fullmatch(r"[0-9a-f]{64}", c[2]) and c[6] and all(re.fullmatch(r"[0-9]+", x, re.ASCII) for x in ints)
                and (not at or _trim_at_ok(at, limit, calendar))):        # ASCII digits only: '\u00b2' passes isdigit() and fails int()
            bad.append("%s:%d" % (name, n))
            continue
        before, after, new = (int(x) for x in ints)
        if new == 0 and after > before:
            bad.append("%s:%d" % (name, n))
            continue
        prev = rows.get(c[2])
        if prev and prev[0] and not at:
            bad.append("%s:%d" % (name, n))                          # mixed: an unstamped row cannot be ordered against the stamped one
            continue
        if prev and at and prev[0] and at < prev[0]:
            continue                                              # an older measurement appended later does not override a newer one
        rows[c[2]] = (at, new, "post-route strap trim: %d new M5 Metal Spacing marker(s) in a fresh check_drc (markers %d -> %d; measured by %s)" % (new, before, after, c[6]))
    if bad:
        print("tally_marks: %s: %d malformed row(s) skipped (first 3: %s)" % (name, len(bad), ", ".join(bad[:3])), file=sys.stderr)
    return {sha: v[2] for sha, v in rows.items() if v[1] > 0}
    for n, ln in enumerate(text.split("\n"), 1):
        if not ln.strip() or ln.startswith(("#", "die\t")):
            continue
        raw = ln.split("\t")
        c = [x.strip() for x in raw]
        ints = raw[3:6] if len(raw) >= 7 else []                  # the integers are NOT stripped: ' 5' is malformed
        if (len(c) >= 7 and re.fullmatch(r"[0-9a-f]{64}", c[2]) and c[6] and all(re.fullmatch(r"[0-9]+", x, re.ASCII) for x in ints)):    # ASCII digits only: '\u00b2' passes isdigit() and fails int()
            before, after, new = (int(x) for x in ints)
            if new > 0:
                out[c[2]] = "post-route strap trim: %d new M5 Metal Spacing marker(s) in a fresh check_drc (markers %d -> %d; measured by %s)" % (new, before, after, c[6])
            else:
                out.pop(c[2], None)               # a re-measure of the SAME database found no new marker: the latest row of a sha wins (file order = time order)
        else:
            bad.append("%s:%d" % (name, n))
    if bad:
        print("tally_marks: %s: %d malformed row(s) skipped (first 3: %s)" % (name, len(bad), ", ".join(bad[:3])), file=sys.stderr)
    return out


def grt_layer_read(lanes):
    """COUNT-AUDIT (GRT-FLOW-FIX): {odb sha256: mark text} of the counted databases whose kit's GRT layer check found GRT-LAYER-MISMATCH, from
    lanes/evidence/GRT-LAYER-FINDINGS.tsv (grt_layer_table.read_rows, the writer's own reader).  Bound by SHA, not by unit name.  ANY mismatch row of a sha
    marks it (a later clean row never silently clears one).  clean = verified clean, NO ROW = not checked (never read as clean); NO-LINE / UNREADABLE stay
    advisory (no mark).  Malformed rows are reported to stderr, not dropped silently."""
    try:
        import grt_layer_table as G
    except ImportError:                                   # a tools tree without the writer module: nothing to read, said once
        print("tally_marks: grt_layer_table.py missing: no GRT layer marks", file=sys.stderr)
        return {}
    rows, bad = G.read_rows(str(Path(lanes) / "evidence" / "GRT-LAYER-FINDINGS.tsv"))
    if bad:
        print("tally_marks: GRT-LAYER-FINDINGS.tsv: %d malformed row(s) skipped (first 3: %s)" % (len(bad), ", ".join(bad[:3])), file=sys.stderr)
    out = {}
    for r in rows:
        if r["finding"] == "GRT-LAYER-MISMATCH" and r["odb_sha256"] not in out:
            out[r["odb_sha256"]] = "GRT layer mismatch: router layer %s vs effective %s (kit %s)" % (r["grt_0021"] or "?", r["effective"] or "?", r["kit"] or "?")
    return out


def grt_layer_findings(lanes):
    """R86 P21: {odb sha256: 'mismatch' | 'clean'} of the databases whose kit GRT layer check left a USABLE verdict in lanes/evidence/GRT-LAYER-FINDINGS.tsv (same reader as
    grt_layer_read).  Any mismatch row wins over a clean one.  NO-LINE / UNREADABLE rows and databases with no row are absent: not checked, never read as clean."""
    try:
        import grt_layer_table as G
    except ImportError:
        return {}
    rows, _bad = G.read_rows(str(Path(lanes) / "evidence" / "GRT-LAYER-FINDINGS.tsv"))
    out = {}
    for r in rows:
        if r["finding"] == "GRT-LAYER-MISMATCH":
            out[r["odb_sha256"]] = "mismatch"
        elif r["finding"] == "clean":
            out.setdefault(r["odb_sha256"], "clean")
    return out


HEADER_LOCK_WAIT_S = 30.0


def ensure_bytes_gone_file(lanes, wait_s=None, _hook=None):
    """COUNT-AUDIT (#183 review): the writer creates lanes/evidence/COUNTED-BYTES-GONE.tsv with its header when it is missing (no rows: the disk lane's
    verified-absent census writes them).  COORD 12-18: a file that holds ONLY an older header (4 or 6 columns, written before verified_copies existed)
    gets the current header, in place, under the same flock the row writers take (flock on the file itself); a file with any other content is never
    touched.  The upgrade is cosmetic and runs inside the publish lock, so the flock is a BOUNDED non-blocking retry (wait_s, default 30 s): a hung lock
    holder costs one skipped upgrade (logged), never a hung publish.  A file renamed over the path between open and flock is detected by inode and
    skipped.  `_hook(stage)` is a test seam ("after_read", "after_write")."""
    import fcntl
    import time
    p = Path(lanes) / "evidence" / BYTES_GONE[0]
    if not p.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_name(p.name + ".tmp")
        tmp.write_text(BYTES_GONE_HEADER)
        os.replace(tmp, p)
        return True
    wait = HEADER_LOCK_WAIT_S if wait_s is None else wait_s
    try:
        with open(p, "r+", encoding="utf-8") as fh:
            deadline = time.monotonic() + wait
            while True:
                try:
                    fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except OSError:                               # lock held by another writer
                    if time.monotonic() >= deadline:
                        print("tally_marks: COUNTED-BYTES-GONE.tsv header upgrade skipped: file lock held for %.0fs (cosmetic, retried next publish)" % wait, file=sys.stderr)
                        return False
                    time.sleep(0.05)
            try:
                try:
                    here, there = os.fstat(fh.fileno()), os.stat(p)
                except OSError:
                    return False
                if (here.st_ino, here.st_dev) != (there.st_ino, there.st_dev):      # renamed over while we waited: we hold the orphan
                    return False
                text = fh.read()                              # read under the lock: a locked appender has finished or not started
                if _hook:
                    _hook("after_read")
                if text in BYTES_GONE_OLD_HEADERS and os.fstat(fh.fileno()).st_size == len(text.encode("utf-8")):    # an unlocked append since the read: leave it
                    fh.seek(0)
                    fh.write(BYTES_GONE_HEADER)
                    fh.truncate()
                    fh.flush()
                    os.fsync(fh.fileno())
                    if _hook:
                        _hook("after_write")
                    return True
            finally:
                fcntl.flock(fh.fileno(), fcntl.LOCK_UN)
    except (OSError, UnicodeDecodeError):                     # unreadable or not UTF-8: leave the file exactly as it is
        pass
    return False


def db_gone(r):
    """R57 A3: a signed unit whose counted database is gone from every store (the credit cannot be re-checked): the S81 list, or a bytes_gone mark"""
    return bool(r.get("bytes_gone"))


def current_gate_routed(rows):
    """R57 A5: routed units that pass today's stage-1 rule, i.e. carry no die-pad-hit label (the ROUTED tier refuses a short scan with die-pad hits)"""
    return [r for r in rows if r["stage1"] == "yes" and r["die"] in ACTIVE and "DIE-PAD-HITS" not in (r.get("die_obligation") or "")]


def drc_counts(rows):
    """-> (proven, unknown, fail) over the signed stage-1 units, for the headline"""
    tm = [r for r in rows if r["stage1"] == "yes" and r["signed"] == "yes" and r["die"] in ACTIVE]
    c = Counter(drc_state(r) for r in tm)
    return c["proven"], c["unknown"], c["fail"]


def three_number_table(rows):
    """OWNER 12-12 (via COORD), R56 C1: strict numbers per die.  ROUTING = stage 1 (exported detailed route).  TIMING = routed units whose counted
    record passes the count rule (router DRC 0, TT setup >= -42 ps, internal FF hold >= 0; the "signed" column).  DRC is three-way over the
    timing-pass units: PROVEN = fresh drc_truth real 0 on the counted database, FAIL = real marker, UNKNOWN = no sweep result for that database."""
    one = [r for r in rows if r["stage1"] == "yes" and r["die"] in ACTIVE]
    tm = [r for r in one if r["signed"] == "yes"]
    st = {k: [r for r in tm if drc_state(r) == k] for k in ("proven", "unknown", "fail")}
    cell = lambda xs, d: sum(r["die"] == d for r in xs)
    out = ["THREE-NUMBER TABLE (strict, per die; routing = stage-1 routed, timing = count-rule timing pass (DRC 0, TT >= -42 ps, internal FF >= 0), "
           "DRC = timing pass with no fresh real marker (the owner's third number = proven + unknown); of which DRC proven = fresh drc_truth real 0 on the counted database, "
           "DRC unknown = no judged sweep result for that database yet (see the swept row), DRC fail = a real marker (mark or sweep real > 0))",
           "number\t" + "\t".join(ACTIVE) + "\ttotal"]
    drc = st["proven"] + st["unknown"]                 # COORD 12-12: the owner's third number keeps its row: timing pass with no fresh real marker (= proven + unknown)
    for name, xs in (("routing", one), ("timing", tm), ("DRC", drc), ("DRC proven", st["proven"]), ("DRC unknown", st["unknown"]), ("DRC fail", st["fail"]),
                     ("routed under the current gate (no die-pad-hit label)", current_gate_routed(rows)),
                     ("signed with no database (db_gone)", [r for r in tm if db_gone(r)]),
                     ("swept (sweep result bound to the counted sha)", [r for r in tm if (r.get("odb_sha256") or "") in _SWEEP]),
                     ("FAM-RECORD-DRC UNJUDGED (advisory only)", [r for r in tm if r.get("fam_drc")])):
        out.append(name + "\t" + "\t".join(str(cell(xs, d)) for d in ACTIVE) + "\t%d" % len(xs))
    return "\n".join(out) + "\n"


def provisional_waiver_line(lanes):
    """COORD 12-13: units whose SDC-provenance waiver row is COORD-provisional (not one of the owner-accepted waiver units) are NOT in the headline signed
    number; they are shown on their own line until the owner decides.  -> text line ending in a newline (empty when there is no such row)"""
    f = Path(lanes) / "SDC-PROVENANCE-WAIVER.tsv"
    try:
        lines = [l for l in f.read_text().split("\n") if l.strip() and not l.startswith("#")]
    except OSError:
        return ""
    hdr = lines[0].split("\t") if lines else []
    units = []
    for l in lines[1:]:
        r = dict(zip(hdr, l.split("\t")))
        if "COORD provisional" in (r.get("owner_quote") or "") and r.get("unit"):
            units.append(r["unit"])
    if not units:
        return ""
    return "SIGNED UNDER COORD-PROVISIONAL WAIVER (owner decision pending; NOT in the headline signed number, not counted until the owner decides): %d (%s)\n" % (
        len(units), ", ".join(sorted(set(units))))


def strict_drc_text(rows):
    """R44-04: strict-DRC signed total (a labelled alternative; the headline does not change), per die, with the withheld units named,
    and the per-die split of the 'counter source failed' total"""
    sg = [r for r in rows if r["stage1"] == "yes" and r["signed"] == "yes" and r["die"] in ACTIVE]
    bad = drc_fail_signed(rows)
    un = [r for r in sg if "counter source unverified" in (r.get("die_obligation") or "")]
    split = lambda xs: ", ".join("%s %d" % (d, sum(r["die"] == d for r in xs)) for d in sorted(ACTIVE) if sum(r["die"] == d for r in xs))
    rest = [r for r in sg if r not in bad]
    return ("STRICT-DRC SIGNED TOTAL (labelled alternative, headline unchanged; signed units with a fresh drc_truth real > 0 withheld): %d (%s); withheld %d: %s (EXTRACTED)\n"
            ) % (len(rest), split(rest), len(bad), ", ".join("%s %s" % (r["die"], r["unit"]) for r in bad) or "none") + unknown_after_drop_line(rows) + (
            "COUNTER-SOURCE-FAILED SPLIT: %d signed units withheld in the alternative above (%s); signed left %d (%s)\n") % (
        len(un), split(un) or "none", len(sg) - len(un), split([r for r in sg if r not in un])) + three_number_table(rows)


def unknown_after_drop_line(rows):
    """review of #308: the strict-DRC alternative is more optimistic by the signed units never re-measured on the counted database; say how many, beside it"""
    sg = [r for r in rows if r["stage1"] == "yes" and r["signed"] == "yes" and r["die"] in ACTIVE]
    bad = drc_fail_signed(rows)
    unknown = [r for r in sg if drc_state(r) == "unknown" and r not in bad]
    dropped = [r for r in unknown if (r.get("die_obligation") or "").startswith("DRC FAIL MARK DROPPED")]
    return ("STRICT-DRC UNKNOWN AFTER DROP: %d signed units kept in the strict-DRC total are DRC unknown (no judged sweep on the counted database); %d of these had a stale "
            "DRC FAIL mark dropped (die_obligation 'DRC FAIL MARK DROPPED'): the strict total is more optimistic only about those %d\n" % (len(unknown), len(dropped), len(dropped)))


def gate_unverifiable(rows):
    sg = [r for r in rows if r["stage1"] == "yes" and r["signed"] == "yes" and r["die"] in ACTIVE]
    bad = [r for r in sg if r.get("gate_check")]
    return len(bad), len(sg), Counter(r["die"] for r in bad)


def clean_counts(rows):
    """-> (clean routed, routed, unmarked signed, signed) over the four dies"""
    one = [r for r in rows if r["stage1"] == "yes" and r["die"] in ACTIVE]
    sg = [r for r in one if r["signed"] == "yes"]
    return sum(not is_marked(r) for r in one), len(one), sum(not is_marked(r) for r in sg), len(sg)


def clean_counts_slot_strict(rows):
    """clean routed / unmarked signed when 'slot not checked' is also counted as a mark -> (clean, routed, unmarked signed, signed)"""
    one = [r for r in rows if r["stage1"] == "yes" and r["die"] in ACTIVE]
    sg = [r for r in one if r["signed"] == "yes"]
    bad = lambda r: is_marked(r) or r.get("slot_unchecked")
    return sum(not bad(r) for r in one), len(one), sum(not bad(r) for r in sg), len(sg)


def slot_unchecked_count(rows):
    return sum(bool(r.get("slot_unchecked")) for r in rows if r["stage1"] == "yes" and r["die"] in ACTIVE)


def no_readback_count(rows):
    return sum(bool(r.get("no_readback")) for r in rows if r["stage1"] == "yes" and r["die"] in ACTIVE)
HEX = re.compile(r"^[0-9a-f]{12,64}$")


def _lines(path):
    try:
        text = Path(path).read_text(errors="replace")
    except OSError:
        return []
    return [ln.split("\t") for ln in text.split("\n") if ln.strip() and not ln.startswith("#")]


def _unit(name):
    return name[:-5] if name.endswith("#core") else name


def layout_marks(lanes):
    """-> {(die, unit): reason text}"""
    got = defaultdict(list)
    lint = _lines(Path(lanes) / "PD-LINT.tsv")
    if lint:
        head = {n: i for i, n in enumerate(lint[0])}
        need = ("die", "unit", "counted", "defect_class", "severity")
        if all(n in head for n in need):
            classes = defaultdict(set)
            for f in lint[1:]:
                if len(f) > max(head[n] for n in need) and f[head["counted"]] == "yes" and f[head["severity"]] == "HIGH":
                    classes[(f[head["die"]], f[head["unit"]])].add(f[head["defect_class"]])
            for k, v in classes.items():
                got[k].append("PD-LINT HIGH: " + ",".join(sorted(v)))
    for f in _lines(Path(lanes) / "LAYOUT-REPLACE.tsv"):
        if len(f) >= 3 and f[2] not in got[(f[0], f[1])]:
            got[(f[0], f[1])].append(f[2])
    return {k: "; ".join(v) for k, v in got.items() if v}


def _masters(unit):
    """database block names that are this unit: its own name, a core design without the #outline/pins suffix, a QC wrapper"""
    u = _unit(unit)
    return (u, u.split("#")[0], "qfd_qc_%s_part" % u)


def verified(lanes):
    """-> {(die, unit): (db sha256, 'PASS' | 'FAIL')}; the last row of a unit wins.  PASS also needs an all-layer short scan of that
    database in lanes/SHORT-SCAN.tsv with 0 and none above 0 (a pin-only sweep alone is not one)."""
    out, scans = {}, {}
    for f in _lines(Path(lanes) / "SHORT-SCAN.tsv"):
        if len(f) >= 2 and len(f[0]) == 64 and scans.get(f[0], "0") == "0":
            scans[f[0]] = f[1]
    for f in _lines(Path(lanes) / "SIGNED-VERIFIED.tsv"):
        if len(f) >= 7 and len(f[2]) == 64 and HEX.match(f[2]):
            ok = f[3] == "yes" and f[4] == "0" and f[5] == "PASS" and scans.get(f[2]) == "0" and (f[6] in _masters(f[1]) or re.fullmatch("hc_" + re.escape(_unit(f[1])) + r"(__\w+)?", f[6]) is not None)     # 12-08: an export of a sibling is not this unit
            out[(f[0], f[1])] = (f[2], "PASS" if ok else "FAIL")
    return out


def proofs(lanes):
    """-> {id prefix (12 hex): 'EQUIVALENT' | 'NOT-EQUIVALENT'}; a NOT-EQUIVALENT row sticks"""
    rows = []
    for f in _lines(Path(lanes) / "COUNT-LEC-AUDIT.tsv"):
        if len(f) > 4:
            rows.append((f[2], f[4]))
    rows += [(f[0], f[1]) for f in _lines(Path(lanes) / "LEC-EVIDENCE.tsv") if len(f) >= 2]
    out = {}
    for key, verdict in rows:
        v = verdict.strip().upper().replace("_", "-").replace(" ", "-")
        if v in ("EQUIVALENT", "NOT-EQUIVALENT") and HEX.match(key) and out.get(key[:12]) != "NOT-EQUIVALENT":
            out[key[:12]] = v
    for f in _lines(Path(lanes) / "LEC-OVERRIDE.tsv"):
        if len(f) >= 3 and HEX.match(f[0]) and f[1] in ("EQUIVALENT", "UNPROVEN") and f[2].strip():
            out[f[0][:12]] = f[1]
    return out


PROOF_LOST = "AUDIT ROW, PROOF FILE LOST"


def proof_lost(lanes):
    """COORD 12-26: lanes/EQUIV-PROOF-LOST.tsv  db sha256 (64 hex) <tab> where the file was looked for : the ledger says EQUIVALENT for this database, but the proof file it names
    was not found.  The unit then shows PROOF_LOST in place of EQUIVALENT: neither PENDING nor a mark, no count change.  Remove the row when a new proof is recorded"""
    return {f[0] for f in _lines(Path(lanes) / "EQUIV-PROOF-LOST.tsv") if len(f) >= 2 and len(f[0]) == 64 and HEX.match(f[0]) and f[1].strip()}


DIE = {"s81": "S81", "s81_head": "HEAD", "qwen_compute": "QC", "qwen_kvsys": "KV", "hbm": "HBM"}


def rechecks(lanes):
    """-> {(die, unit): 'RE-CHECK <class>'}"""
    out = {(DIE.get(f[1], f[1]), re.sub(r"_part$", "", f[2])): "RE-CHECK " + f[0]     # the die-plan name of a core is <unit>_part
           for f in _lines(Path(lanes) / "evidence" / "MDRC-CORES" / "affected.tsv")
           if len(f) >= 4}
    for f in _lines(Path(lanes) / "MDRC-MARK.tsv"):             # R30 12-09: die <tab> unit <tab> text ("merged deck not run", "...under review")
        if len(f) >= 3:
            out[(f[0], f[1])] = f[2]
    return out


def slot_fit(lanes):
    """-> {(die, unit, db sha256): 'VERDICT: action'} of the units whose cited database does not simply fit its die slot"""
    return {(f[0], f[1], f[2]): f[3] + ": " + f[4] for f in _lines(Path(lanes) / "SLOT-CHECK.tsv") if len(f) >= 5 and len(f[2]) == 64}


def keepout(lanes):
    """-> {db sha256: state} (STACK-TOOLS list; clean rows mark nothing)"""
    out = {f[0]: f[2] for p in (Path(lanes) / "evidence" / "LAYERS2" / "DIE-KEEPOUT-VIOLATED.tsv", Path(lanes) / "DIE-KEEPOUT-EXTRA.tsv")
           for f in _lines(p) if len(f) >= 3 and len(f[0]) == 64 and f[2].strip() != "clean"}
    for f in _lines(Path(lanes) / "DIE-KEEPOUT-EXTRA.tsv"):       # COORD 12-09: a row "die <tab> unit <tab> text" marks the unit, whichever database is cited
        if len(f) >= 3 and len(f[0]) < 64 and f[2].strip() != "clean":
            out[(f[0], f[1])] = f[2]
    return out


def unit_verdicts(lanes):
    """-> {(die, unit, db sha256 or ''): verdict}; the last row of a key wins.  A 5th column (db sha256) limits a verdict to that database:
    an EQUIVALENT proof of a replacement never lifts the mismatch recorded for the unit's other databases."""
    return {(f[0], f[1], f[4].strip() if len(f) > 4 else ""): f[2] for f in _lines(Path(lanes) / "LEC-UNIT.tsv")
            if len(f) >= 4 and f[2] in ("EQUIVALENT", "NOT-EQUIVALENT", "UNPROVEN") and f[3].strip()}


M11_DEFAULT_UNIT = "*"
M11_DEFAULT_BASIS = "counted (OWNER 12-23: M11 default)"


def m10_m11_exceptions(lanes):
    """lanes/M10-M11-EXCEPTIONS.tsv (unit, layer, reason, owner, counted, die, db_sha12): -> [(unit, die lower-case or '' = any die, layer number, db_sha12 or '' = any
    database)] of the COUNTED exceptions granted at M10 or M11 (OWNER 12-08: signal metal on M10-M11 only by exception; M12-M13 is never excepted).
    Rules (#259 review): the `counted` column must START with 'counted' ('counted (baseline route)', 'counted at stage 1 (cited db)', ...): an ARM row
    ('arm (not counted)', written by m11_exception.py), 'unrouted' and 'not the cited database' except nothing; die and layer are required (a row of
    fewer than six columns is refused); die '-' and db_sha12 blank or '-' are wildcards; a db_sha12 that is not exactly 12 lower-case hex digits is
    MALFORMED: the row is refused and logged, never a wildcard (a malformed sha used to except the unit for ANY database, including a re-route)"""
    out, bad = [], []
    for n, f in enumerate(_lines(Path(lanes) / "M10-M11-EXCEPTIONS.tsv"), 1):
        lay = (f[1] if len(f) > 1 else "").strip().lstrip("M")
        if f and f[0].strip() == "unit":
            continue                                                   # the header row
        if not (len(f) >= 6 and lay.isdigit() and int(lay) in (10, 11)):
            if len(f) > 1 and lay.isdigit() and int(lay) in (10, 11):
                bad.append("%s (fewer than 6 columns)" % f[0].strip())
            continue
        sha12 = f[6].strip() if len(f) > 6 else ""
        if f[0].strip() == M11_DEFAULT_UNIT:
            # OWNER 12-23 "up to M11 no longer an exception": ONE wildcard row per die grants M10+M11 to every unit and database of that die; it needs a die,
            # the layer M11 and the exact basis text, and it never reaches M12+ (granted() caps it at M11)
            die = f[5].strip().lower()
            if die in ("", "-") or int(lay) != 11 or not f[4].strip().startswith(M11_DEFAULT_BASIS):
                bad.append("* (wildcard row needs a die, layer M11 and counted basis %r)" % M11_DEFAULT_BASIS)
                continue
            out.append((M11_DEFAULT_UNIT, die, 11, ""))
            continue
        if sha12 not in ("", "-") and not re.fullmatch(r"[0-9a-f]{12}", sha12):
            bad.append("%s (db_sha12 %r)" % (f[0].strip(), sha12[:20]))
            continue
        if not re.match(r"counted\b", f[4].strip()):
            continue
        die = f[5].strip().lower()
        out.append((f[0].strip(), "" if die in ("", "-") else die, int(lay), "" if sha12 in ("", "-") else sha12))
    blank11 = [u for u, _d, lay, sh in out if lay == 11 and not sh]
    if blank11:
        print("tally_marks: M10-M11-EXCEPTIONS.tsv: %d counted M11 row(s) name no db_sha12 and grant nothing at M11 (first 3: %s)" % (len(blank11), ", ".join(blank11[:3])), file=sys.stderr)
    if bad:
        print("tally_marks: M10-M11-EXCEPTIONS.tsv: %d refused row(s) (first 3: %s)" % (len(bad), "; ".join(bad[:3])), file=sys.stderr)
    return out


def granted(exc, unit, die, sha, lay):
    """True when a COUNTED M10-M11 exception row (m10_m11_exceptions tuples: unit, die ('' = any), layer, sha12 ('' = any)) grants this unit / die / database at layer `lay`
    (an exception at M11 covers M10 too; M12 and above are never granted)"""
    # a row naming no database (blank sha) is the old M10 wildcard; it never grants an M11 record: M11 wire needs a row bound to its database (review of #375: a hand-written
    # counted row with a blank sha at M11 cleared any record of the unit)
    if lay > 11:
        return False                                                  # M12 and above are never granted, by any row
    return any(((u == unit and lay <= elay and (not d or d == (die or "").lower()) and ((sh and (sha or "").startswith(sh)) or (not sh and lay <= 10)))
                or (u == M11_DEFAULT_UNIT and d and d == (die or "").lower())) for u, d, elay, sh in exc)


def old_stack(lanes):
    """-> {database sha256} of the OLD-STACK.tsv rows (signal wire on M10 or above) that are NOT a granted M10-M11 exception: an OLD-STACK row at M10/M11
    whose unit is listed in M10-M11-EXCEPTIONS.tsv at that layer or higher (same db_sha12 when the exception names one) is excepted and carries no
    old-stack mark; an unlisted M10+ row, and every M12+ row, stays marked (COORD 12-18, R81 D3)"""
    exc = m10_m11_exceptions(lanes)
    out = set()
    for f in _lines(Path(lanes) / "OLD-STACK.tsv"):
        if len(f) >= 4 and len(f[0]) == 64 and f[3].lstrip("M").isdigit() and int(f[3].lstrip("M")) >= 10:
            lay = int(f[3].lstrip("M"))
            if granted(exc, f[2].strip(), f[1].strip(), f[0], lay):
                continue
            out.add(f[0])
    return out


def recheck_passed(lanes):
    """lanes/MDRC-RECHECK-PASS.tsv  db sha256 <tab> PASS <tab> source: a merged-DRC re-check of exactly that database passed on the current
    deck with the exact child builds (MDRC-CORES 12-09); clears the RE-CHECK mark of a unit citing it"""
    return {f[0] for f in _lines(Path(lanes) / "MDRC-RECHECK-PASS.tsv") if len(f) >= 2 and len(f[0]) == 64 and f[1].strip() == "PASS"}


def column_deck(lanes):
    """lanes/COLUMN-DECK.tsv  db sha256 <tab> PASS | FAIL | OPEN <tab> note : the merged-deck + landing result of a column database
    (MDRC-CORES; ERROR rows count as not run).  -> {db sha256: verdict}"""
    out = {}
    for f in _lines(Path(lanes) / "COLUMN-DECK.tsv"):
        if len(f) >= 2 and len(f[0]) == 64 and f[1].strip() in ("PASS", "FAIL", "OPEN", "LANDING-FAIL"):      # DECK-MARK 12-15
            out[f[0]] = f[1].strip()
    for f in _lines(Path(lanes) / "COLUMN-DECK-WITHDRAWN.tsv"):       # MDRC-CORES 12-09: results from the wrong core build: marked, never PASS
        if len(f) >= 1 and len(f[0]) == 64 and out.get(f[0]) in ("PASS", None):
            out[f[0]] = "WITHDRAWN"
    return out


WITHDRAWN_TEXT = "landing/deck result withdrawn: wrong core build, rerun pending (MDRC-CORES)"


def outline_said(routed_tier, outlines, r):
    """EXPORT-GATE 12-12 (proposal, R49-21 follow-up): the outline verdict of a tally row.  A database whose size is on record (pin sweep, DB-OUTLINE)
    is judged by it; otherwise by the cited record's OWN short-scan die size (row scan_die_um "WxH"), so an unread database no longer passes a
    mismatch unseen.  No size anywhere stays "UNREAD" (not a mismatch: nothing to compare)."""
    wh = None
    try:
        wh = tuple(float(x) for x in str(r.get("scan_die_um") or "").split("x")) or None
        wh = wh if wh and len(wh) == 2 else None
    except ValueError:
        wh = None
    return routed_tier.outline_verdict(outlines, r["die"], r["unit"], r.get("odb_sha256") or "", wh)


ODB_NAMED = re.compile(r"\bodb ([0-9a-f]{8,64})\b")
DRC_FAIL_TEXT = "DRC FAIL:"                 # the consumers (drc_state, drc_fail_line) match this with `in`, anywhere in the text: so does the guard
OBLIGATION_DROPPED = "DRC FAIL MARK DROPPED: named db %s != counted %s"
OBLIGATION_UNBOUND = "DRC FAIL MARK UNBOUND (names no db)"


def bound_obligation(text, sha, die="", unit=""):
    """COORD R83 (w2104, review of #308): a die_obligation text carrying a 'DRC FAIL:' mark names the database(s) its fresh drc_truth ran on ('odb
    06ee51d397ee = the counted database').  A mark that asserts a binding must check it.  Matched like the consumers do (`in`, not startswith).
      * some database it names is a prefix of the counted sha -> kept unchanged ('odb OLD ... odb NEW = counted' is not a false drop);
      * it names databases and none is the counted one -> the mark is about another database: dropped and replaced by the visible label
        'DRC FAIL MARK DROPPED: named db X != counted Y' (no 'DRC FAIL:' in it, so drc_state does not read it as a FAIL), and named on stderr;
      * it names no database -> kept, prefixed 'DRC FAIL MARK UNBOUND (names no db); ' (not checked is not clean).
    No counted database (empty sha) -> unchanged.  A mark is never a count change."""
    if DRC_FAIL_TEXT not in text or not sha:
        return text
    named = ODB_NAMED.findall(text)
    if not named:
        return OBLIGATION_UNBOUND + "; " + text
    if any(sha.startswith(x) for x in named):
        return text
    print("tally_marks: die_obligation DRC FAIL of %s %s names odb %s, counted database is %s: mark dropped (stale)" % (die, unit, named[0], sha[:12]), file=sys.stderr)
    return OBLIGATION_DROPPED % (named[0], sha[:12])


def _hex64(s):
    return bool(re.fullmatch(r"[0-9a-f]{64}", s or ""))


def mdrc_core_findings(rows, lanes):
    """MDRC-CORE 12-24 (COORD), REPORT ONLY.  For every counted row whose LATEST decisive MERGED-DRC verdict is a PASS (basis PASS), or whose database has a WAIVED row in force
    (basis WAIVED): compare the core shas the row names (ledger column 10, <master>=<view odb>:<judged odb>) with the COUNTED database of that core's own unit (a counted tally row of
    the same name, column odb_sha256).  -> [dict(die, unit, basis, date, cls, core, row_sha, counted, note)], one per finding:
      MISMATCH   a named sha is not a counted db of that core, and no candidate waits with it
      UNKNOWN    the row names no core, a core without a sha ('-:-'), or a core that has no counted unit of that name
      VIEW-ONLY  only the view db differs; the judged db is the counted core (the DRC measured the right core)
      CANDIDATE  the sha is the candidate database of the core in CANDIDATES-WAITING (the planned nl switch changes parents one at a time): reported, not a mismatch"""
    import merged_drc_gate as G
    path = Path(lanes) / "MERGED-DRC.tsv"
    led = G._rows(path)
    last = G.latest_verdicts(led)
    waived = {f[0]: f for f in G.waived_rows(path)}
    counted = defaultdict(set)
    for r in rows:
        if r.get("stage1") == "yes" and _hex64(r.get("odb_sha256")):
            counted[r["unit"]].add(r["odb_sha256"])
            counted[_unit(r["unit"])].add(r["odb_sha256"])
    cand = defaultdict(set)
    for f in _lines(Path(lanes) / "CANDIDATES-WAITING.tsv"):
        if len(f) >= 6 and f[0] in ("S81", "KV", "QC", "HBM", "HEAD") and _hex64(f[4]):
            cand[f[1]].add(f[4])
    out = []
    for r in rows:
        if r.get("stage1") != "yes":
            continue
        odb = r.get("odb_sha256") or ""
        f = last.get(odb)
        basis = "PASS"
        if not f or f[5] != "PASS":
            f, basis = waived.get(odb), "WAIVED"
            if not f:
                continue
        base = dict(die=r["die"], unit=r["unit"], basis=basis, date=f[7] if len(f) > 7 else "")
        pairs = G.core_pairs(f)
        if not pairs:
            out.append(dict(base, cls="UNKNOWN", core="", row_sha="", counted="", note="row names no core" + (" (the row says: no macro instances; the DEF was not read)" if "no macro instances" in f[6] else "")))
        for master, view, judged in pairs:
            named = [s for s in (view, judged) if s]
            cs = ",".join(sorted(s[:12] for s in counted.get(master, ())))
            if not named:
                out.append(dict(base, cls="UNKNOWN", core=master, row_sha="", counted=cs, note="the row names no sha for this core"))
            elif master not in counted:
                out.append(dict(base, cls="UNKNOWN", core=master, row_sha=",".join(dict.fromkeys(named)), counted="", note="no counted unit of that name"))
            else:
                # the JUDGED db (second) is what the merged-layout DRC measured; the VIEW db (first) is only the build the parent's abstract came from.  A judged sha that is not
                # the counted core is the MISMATCH; a view sha alone that differs while the judged core IS the counted one is VIEW-ONLY (the DRC judged the right core).
                # A row that names only one of the two judges that one.  (Hand check 12-24: cbf_q00__cl870de686 names view e01f602e8fc4, judged f13163598a4b = the counted nk.)
                judged_side = [s for s in ((judged,) if judged else (view,)) if s]
                for s in judged_side:
                    if s not in counted[master]:
                        out.append(dict(base, cls="CANDIDATE" if s in cand.get(master, ()) else "MISMATCH", core=master, row_sha=s, counted=cs,
                                        note=("judged db" if judged else "view db (the row names no judged db)") + ("" if not (view and judged and view != judged) else "; view db %s" % view[:12])))
                if judged and view and view != judged and view not in counted[master] and judged in counted[master]:
                    out.append(dict(base, cls="VIEW-ONLY", core=master, row_sha=view, counted=cs, note="view db differs, the judged db is the counted core"))
    return out


def mdrc_core_table(rows, lanes):
    """-> {(die, unit): text} of the findings of mdrc_core_findings; mismatch outranks unknown outranks candidate.  A parent with all cores equal gets no text."""
    got = defaultdict(list)
    for x in mdrc_core_findings(rows, lanes):
        got[(x["die"], x["unit"])].append(x)
    out = {}
    for k, xs in got.items():
        text = []
        for cls, head in (("MISMATCH", "MDRC-CORE-MISMATCH (not the counted core db): "), ("UNKNOWN", "MDRC-CORE-UNKNOWN: "),
                          ("VIEW-ONLY", "MDRC-CORE-VIEW-ONLY (judged core is the counted one, only the view db differs): "),
                          ("CANDIDATE", "candidate core (waits in CANDIDATES-WAITING, not a mismatch): ")):
            sel = [x for x in xs if x["cls"] == cls]
            if sel:
                text.append(head + ", ".join((("%s %s" % (x["core"], x["row_sha"][:12])) if cls != "UNKNOWN" else
                                              ("%s %s" % (x["core"], x["note"]) if x["core"] else x["note"])) for x in sel))
        out[k] = "; ".join(text)
    return out


def apply(rows, lanes):
    """set layout_replace / db_verified / equivalence on every row (in place)"""
    layout, ver, lec, mdrc = layout_marks(lanes), verified(lanes), proofs(lanes), rechecks(lanes)
    deck = column_deck(lanes)
    rpass = recheck_passed(lanes)
    slot, keep = slot_fit(lanes), keepout(lanes)
    unit, old, learned = unit_verdicts(lanes), old_stack(lanes), []
    lost = proof_lost(lanes)
    exc = m10_m11_exceptions(lanes)
    import routed_tier                                      # an alias-credited unit is judged against its own slot
    outlines = routed_tier.load_outlines(lanes)
    outline_owed = {}
    for r in rows:
        said = outline_said(routed_tier, outlines, r)
        if said.startswith("MISMATCH") and r.get("stage1") == "yes":
            # OWNER 12-13: counted at stage 1 with a visible mark; the die still owes the plan row (die assembly needs the slot size)
            outline_owed[(r["die"], r["unit"])] = "plan row owed: record %s" % said[len("MISMATCH "):].replace(", plan ", " vs plan ")
    owed = {(f[0], f[1]): f[2] for f in _lines(Path(lanes) / "DIE-OBLIGATION.tsv") if len(f) >= 3}
    pardef = {(f[0], f[1]): f[2] for f in _lines(Path(lanes) / "PARAM-DEFAULT.tsv") if len(f) >= 3}
    fresh = {(f[0], f[1]): f[2] for f in _lines(Path(lanes) / "DRC-FRESH.tsv") if len(f) >= 3}
    gates, passed = routed_tier.diebay_gates(lanes)             # COORD 12-09: a grandfathered record has no die-bay read-back; say so
    gate = {(f[0], f[1]): f[2] for f in _lines(Path(lanes) / "GATE-UNVERIFIABLE.tsv") if len(f) >= 3}
    opens = open_pin_table(lanes)
    evid = evidence_checked(lanes)
    drc_read = router_drc_read(lanes)
    gone = bytes_gone_read(lanes)
    grt = grt_layer_read(lanes)
    trim = trim_spacing_read(lanes)
    import kit_marker_label
    _kw = []
    kitm = kit_marker_label.read(lanes, _kw)
    for _w in _kw:
        print("tally_marks: " + _w, file=sys.stderr)
    mcore = mdrc_core_table(rows, lanes)
    for r in rows:
        unjudged = r.get("plan_unjudged", "")
        rdrc = r.get("record_drc", "")                       # COUNT-AUDIT: set by tally() from the cited record's own drc_truth; the reset below must not drop it
        held_label = r.get("archive_pending", "")            # COORD 12-26: tally() sets it from the cited row; a host-held unit must stay listed (archive owed)
        r.update({c: "" for c in COLS})
        if r["stage1"] != "yes":
            continue
        r["record_drc"], r["plan_unjudged"], r["archive_pending"] = rdrc, unjudged, held_label
        sha_ = r.get("odb_sha256") or ""
        if (r["die"], r["unit"]) in gates and sha_ not in passed:
            r["no_readback"] = "no die-bay read-back (unit launched without a pre-check; record grandfathered, read-back pending)"
        k = (r["die"], _unit(r["unit"]))
        k = k if (k in layout or k in ver) else (r["die"], r["unit"])
        r["layout_replace"] = layout.get(k, "")
        r["mdrc_recheck"] = "" if (r.get("odb_sha256") or "") in rpass else mdrc.get((r["die"], _unit(r["unit"])), "")
        if r.get("repair_unproven"):                         # OWNER 12-09 Option A: counted at routed, marked
            r["mdrc_recheck"] = (r["mdrc_recheck"] + "; " if r["mdrc_recheck"] else "") + r["repair_unproven"]
        if r.get("deck_mark"):                               # DECK-MARK 12-15: a spacing-only deck FAIL ran; it is not "not run"
            r["mdrc_recheck"] = (r["mdrc_recheck"] + "; " if r["mdrc_recheck"] else "") + r["deck_mark"]
        elif r["die"] == "S81" and r["unit"].startswith("col_") and deck.get(r.get("odb_sha256") or "") != "PASS":
            # R31 12-09, a rule not a list: a column without a merged-deck + landing PASS says so (still counted at routed)
            r["mdrc_recheck"] = (r["mdrc_recheck"] + "; " if r["mdrc_recheck"] else "") + (WITHDRAWN_TEXT if deck.get(r.get("odb_sha256") or "") == "WITHDRAWN" else "merged deck not run")
        r["gate_check"] = gate.get((r["die"], r["unit"]), "") if r["signed"] == "yes" else ""        # COORD R36 P5: a label, no count change
        if r["die"] == "S81" and r["unit"].startswith("col_") and r["unit"].split("__")[-1] in opens:       # COORD R36 MDRC-CORES: marks only, counted
            r["open_pins"] = "open pins on cfg7_seq: yes (MDRC-CORES pinned landing check; count under reconciliation)"        # no figures until the two tests agree (COORD 12-10)
        r["slot_fit"] = slot.get((r["die"], r["unit"], r.get("odb_sha256") or ""), "")
        if not r["slot_fit"] and (r["die"], r["unit"]) in outline_owed:
            r["slot_fit"] = "OUTLINE-OWED: " + outline_owed[(r["die"], r["unit"])]
        if r["slot_fit"].startswith("NOT-CHECKED"):                  # COORD 12-10: "slot not checked" is its own class, not a mismatch
            r["slot_unchecked"], r["slot_fit"] = r["slot_fit"], ""
        r["die_keepout"] = "; ".join(x for x in (keep.get((r["die"], r["unit"])), keep.get(r.get("odb_sha256") or "")) if x)   # COORD 12-09: marks add, never replace
        if r["basis"] == "SIGNOFF" and k in ver:
            sha, r["db_verified"] = ver[k]
            if r["db_verified"] == "PASS":
                r["odb_sha256"] = sha
        ids = [x[:12] for x in (r.get("record"), r.get("odb_sha256"), ver.get(k, ("",))[0]) if x]
        found = {lec[i] for i in ids if i in lec}
        vsha = ver.get(k, ("",))[0]                          # COORD 12-26: seven QC cland units read EQUIVALENT from the proof of an OLDER database (SIGNED-VERIFIED's), not of the
        if "EQUIVALENT" in found and vsha and r.get("odb_sha256") and vsha != r["odb_sha256"]:      # counted one; a NOT-EQUIVALENT found that way still shows
            own = {lec[i] for i in (x[:12] for x in (r.get("record"), r.get("odb_sha256")) if x) if i in lec}
            if "EQUIVALENT" not in own:
                found.discard("EQUIVALENT")
        r["die_obligation"] = bound_obligation(owed.get((r["die"], r["unit"]), ""), r.get("odb_sha256") or "", r["die"], r["unit"])
        if (r["die"], r["unit"]) in outline_owed and not r["die_obligation"]:
            r["die_obligation"] = outline_owed[(r["die"], r["unit"])] + "; die assembly needs the slot size (OWNER 12-13)"
        r["param_default"] = pardef.get((r["die"], r["unit"]), "")
        try:
            r["router_drc"] = ("router DRC %g" % float(r.get("drc_router"))) if float(r.get("drc_router") or 0) > 0 else ""
        except ValueError:
            r["router_drc"] = ""
        if (r["die"], r["unit"]) in fresh:                   # COORD 12-09: a fresh bare check_drc beats the route-step count
            r["router_drc"] = fresh[(r["die"], r["unit"])]
        if r["basis"] == "SIGNOFF" and (r.get("odb_sha256") or "") in evid:           # COORD 12-10 ruling on the 69
            r["basis"] = "EVIDENCE"
            n_, src_ = drc_read.get(r.get("odb_sha256") or "", (None, ""))
            if n_ is None:
                r["router_drc"] = r["router_drc"] or "router DRC count not read (stage-1 evidence: database sha matches the index, short scan 0, PG PASS; SIGNED-VERIFIED)"
            elif n_ > 0 and not r["router_drc"]:
                r["router_drc"] = "router DRC %g (%s)" % (n_, src_)
        r["old_stack"] = "yes" if (r.get("odb_sha256") or "") in old else ""
        try:
            top = int(r.get("wire_top") or 0)
        except (TypeError, ValueError):
            top = 0
        if not r["old_stack"] and top >= 12 and not granted(exc, _unit(r["unit"]), r["die"], r.get("odb_sha256") or "", top) \
                and not granted(exc, r["unit"], r["die"], r.get("odb_sha256") or "", top):
            # COORD 12-19 (kv3_pv_v2ne counted with wire on M10 7167 / M11 1904 and no mark): derived from the record's OWN wire census every publish, not from a hand-kept
            # file.  Signal wire on M10+ with no counted M10-M11 exception row (unit + die + the database's sha when the row names one) = old stack, reroute owed
            # OWNER 12-22 / #635 follow-up: the 124 nm stack13 keeps signal wire on M10 / M11 (no exception row needed), so the census alone marks only M12 and above (no block signal
            # above M11).  The census has no pitch: an OFF-pitch M10 / M11 database is marked by the measured rows (lanes/OLD-STACK.tsv from layers_measured.classify), as before
            r["old_stack"] = "yes"
        why = gone.get((r["die"], r["unit"]), {}).get(r.get("odb_sha256") or "")
        r["bytes_gone"] = ("counted bytes have zero verified copies: " + why) if why else ""
        r["grt_layer"] = "" if r["old_stack"] else grt.get(r.get("odb_sha256") or "", "")      # an old-stack unit (router at M10+) already carries the old-stack mark: no double mark
        r["trim_spacing"] = trim.get(r.get("odb_sha256") or "", "")
        r["kit_marker"] = kitm.get(r.get("odb_sha256") or "", "") if r.get("stage1") == "yes" else ""
        r["mdrc_core"] = mcore.get((r["die"], r["unit"]), "") if r.get("stage1") == "yes" else ""
        r["plan_errors"] = kitm.get(r.get("odb_sha256") or "", "") if "DO_NOT_COUNT_PLAN_ERRORS" in kitm.get(r.get("odb_sha256") or "", "") else ""   # PLAN-SCOPE 12-24: a MARK (the row is never clean), whatever the stage
        r["equivalence"] = next((v for v in ("NOT-EQUIVALENT", "UNPROVEN", "EQUIVALENT") if v in found), "PENDING")
        said = unit.get((r["die"], r["unit"], r.get("odb_sha256") or "-")) or unit.get((r["die"], r["unit"], ""))
        if said:
            r["equivalence"] = said
        elif r["equivalence"] == "NOT-EQUIVALENT":
            learned.append("\t".join([r["die"], r["unit"], "NOT-EQUIVALENT", "recorded verdict of record %s" % r.get("record", "")[:12]]))
        if r["equivalence"] == "EQUIVALENT" and (r.get("odb_sha256") or "") in lost:
            r["equivalence"] = PROOF_LOST
    if learned:                                               # sticky: written once, survives a change of the cited database
        with open(Path(lanes) / "LEC-UNIT.tsv", "a") as f:
            f.write("".join(x + "\n" for x in learned))
    return rows


def _by_die(hit):
    c = Counter(r["die"] for r in hit)
    return ", ".join("%s %d" % (d, c[d]) for d in ACTIVE)


def summary_lines(rows):
    one = [r for r in rows if r["stage1"] == "yes" and r["die"] in ACTIVE]
    lay = [r for r in one if r.get("layout_replace")]
    pend = [r for r in one if r.get("equivalence") == "PENDING"]
    neq = sum(r.get("equivalence") == "NOT-EQUIVALENT" for r in one)
    sign = [r for r in one if r["basis"] == "SIGNOFF"]
    unproven = sum(r.get("equivalence") == "UNPROVEN" for r in one)
    mdrc = [r for r in one if r.get("mdrc_recheck")]
    unfit = [r for r in one if r.get("slot_fit")]
    kept = [r for r in one if r.get("die_keepout")]
    owes = [r for r in one if r.get("old_stack")]
    bad = [r for r in one if r.get("equivalence") == "NOT-EQUIVALENT"]
    pdef = [r for r in one if r.get("param_default")]
    rdrc = [r for r in one if r.get("router_drc")]
    rnum = lambda r: "unread" if "not read" in r["router_drc"] else ((r["router_drc"].split() + ["?"])[2] if r["router_drc"].startswith("router DRC") else r["router_drc"][:40])
    sg = [r for r in one if r["signed"] == "yes"]
    marked = [r for r in sg if is_marked(r)]
    cc = clean_counts(rows)
    olds = [r for r in one if r.get("old_stack")]
    return ("SIGNED, NO MARK: %d of %d signed carry no mark (%d carry one: layout, re-check, slot, keepout, old stack, obligation, parameters, router DRC, no die-bay read-back, or equivalence unproven / not equivalent)\n" % (
                len(sg) - len(marked), len(sg), len(marked))
            + "CLEAN ROUTED, NO MARK: %d of %d routed carry no mark\n" % (cc[0], cc[1])
            + "SLOT NOT CHECKED (own class, no pin dump of the cited database or no plan ports; not counted as a slot-fit mismatch): %d units; clean routed, no mark if these count as marks: %d of %d routed; unmarked signed %d of %d\n" % ((slot_unchecked_count(rows),) + clean_counts_slot_strict(rows))
            + "CLEAN ROUTED, NO MARK, OLD BASIS (equivalence PENDING counted as a mark; shown for one cycle, owner 12-10: pending is not a problem): %d of %d routed; UNMARKED SIGNED old basis: %d of %d\n" % clean_pending_marked(rows)
            + "COLUMNS COUNTED AT ROUTED WITH OPEN PINS (PROVISIONAL, count under reconciliation): %d of %d (open pins on cfg7_seq, MDRC-CORES pinned landing check; marks only)\n" % open_pins_count(rows)
            + "COLUMNS COUNTED AT ROUTED WITH NO VALID DECK: %d (merged deck not run, spacing-only deck FAIL, PRL not loaded, or result withdrawn)\n" % no_valid_deck_count(rows)
            + "GATE UNVERIFIABLE (signed, internal-hold gate evidence unreadable; label only, no count change): %d of %d signed (%s)\n" % (
                gate_unverifiable(rows)[0], gate_unverifiable(rows)[1], ", ".join("%s %d" % kv for kv in sorted(gate_unverifiable(rows)[2].items())))
            + "OLD-STACK UNITS (all): %s\n" % (", ".join("%s/%s" % (r["die"], r["unit"]) for r in olds) or "none")
            + "ROUTER DRC > 0 (counted at routed, not routed+DRC; column router_drc; owner = repairing lane): %d (%s)\n" % (
                len(rdrc), ", ".join("%s/%s %s [%s]" % (r["die"], r["unit"], rnum(r), mark_owner(r, "router-DRC>0")) for r in rdrc)[:600] or "none")
            + "PARAMETERS DEFAULT, PENDING PAIR IMAGE (routed, never signed until rebuilt; column param_default): %d (%s)\n" % (
                len(pdef), ", ".join("%s/%s" % (r["die"], r["unit"]) for r in pdef)[:300] or "none")
            + "OLD-STACK REROUTE OWED (counted, column old_stack): %d (%s)\n" % (len(owes), _by_die(owes))
            + "NOT-EQUIVALENT units: %d (%s)\n" % (len(bad), ", ".join("%s/%s" % (r["die"], r["unit"]) for r in bad)[:400] or "none")
            + "SLOT FIT (counted, cited database differs from its die slot or ports; column slot_fit, list lanes/SLOT-CHECK.tsv): %d (%s)\n" % (len(unfit), _by_die(unfit))
            + "DIE KEEPOUT VIOLATED (mark only, counted): %d (%s)\n" % (len(kept), _by_die(kept))
            + "MERGED-DRC UNDER RE-CHECK (counted; PASS may have judged the wrong core build): %d (%s)\n" % (len(mdrc), _by_die(mdrc))
            + "EQUIVALENCE UNPROVEN (checked, some points undecided; listed as pending): %d\n" % unproven
            + "LAYOUT TO BE REPLACED (counted, stands until the replacement records): %d of %d stage 1 (%s)\n" % (len(lay), len(one), _by_die(lay))
            + "EQUIVALENCE PENDING (no recorded proof of the counted record / database): %d of %d stage 1 (%s); NOT-EQUIVALENT %d; "
              "list lanes/EQUIVALENCE-PENDING.tsv\n" % (len(pend), len(one), _by_die(pend), neq)
            + "SIGNED-FLAG-ONLY units %d (column signoff_only below: the record itself carries no route evidence): database verified %d, verification FAILED %d, not verified %d\n" % (
                len(sign), sum(r.get("db_verified") == "PASS" for r in sign), sum(r.get("db_verified") == "FAIL" for r in sign),
                sum(not r.get("db_verified") for r in sign)))


def pending_text(rows, lanes, stamp):
    out = ["# %s tools/autopilot/tally_marks.py: stage-1 units with no recorded equivalence proof, then changes still owing one" % stamp,
           "die\tunit\tbasis\tsigned\trecord\todb_sha256\tchange\tlane"]
    for r in rows:
        if r["stage1"] == "yes" and r.get("equivalence") in ("PENDING", "NOT-EQUIVALENT", "UNPROVEN"):
            out.append("\t".join([r["die"], r["unit"], r["basis"], r["signed"], r.get("record", ""), r.get("odb_sha256", ""),
                                  "" if r["equivalence"] == "PENDING" else r["equivalence"], ""]))
    for f in _lines(Path(lanes) / "EQUIV-PENDING-ADDITIONS.tsv"):
        if len(f) >= 4:
            out.append("\t".join([f[0], f[1], "ADDITION", "", "", "", f[2], f[3]]))
    return "\n".join(out) + "\n"
