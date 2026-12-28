#!/usr/bin/env python3
"""stage1_tally.py -- per-type STAGE-1 tally of the current plan, per die (OWNER 12-06: stage 1 = exported detailed routing).

A unit (plan type or hard-core design) is stage 1 when it has
  EVIDENCE  a routed-tier record of its own name: hash-bound exported detailed route, all-layer short scan 0, macros powered
            (routed_tier strict flags; router DRC may be open), or
  SIGNOFF   it is signed off in the current plan (nested tiers) but no record of its name carries that evidence, or
A type credited only by tile composition is PROVISIONAL (OWNER 12-07): not stage 1, not signed, listed on its own line.
  ALIAS     a TYPE-TEMPLATE member (OWNER 11-19 build-once: the wave probe verified the same plan layout key AND bound RTL key on the
            counted plan) whose representative has its own hash-bound EVIDENCE record; column alias_of names the representative.
Exports from a lane's own kit count and are labelled PRIVATE-OUTLINE (widened / re-sized outline) or PRIVATE-KIT (OWNER 12-06).
Everything else is listed with its furthest stage and owner (lanes/TYPE-STATUS.tsv, lanes/CLASS-OWNERS.tsv).
Writes lanes/STAGE1-TALLY.tsv (one row per unit), lanes/STAGE1-SUMMARY.txt, lanes/EQUIVALENCE-PENDING.tsv and lanes/REPLICATION.tsv.
Columns layout_replace / db_verified / equivalence: tally_marks.py (marks only; they add or remove no credit).  Reads only otherwise.

    python3 stage1_tally.py --tiers routed_tier.tsv

PUBLISH-PATH-TRUTH 12-16: do NOT pass --coord ~/coord.  Every ledger AND every output resolves under
<coord>/lanes, and ~/coord is a symlink to the live hub only on intel2 -- on the hub/rtx-pro box it is
a stale real directory whose hold list had 28 rows against 1047 live, and on the epycs it does not
exist.  With no --coord the tools resolve the one absolute hub path (hub_coord.HUB_COORD) and refuse
to publish anywhere else; set COUNT_COORD for a test or a deliberate dry run.
"""
import csv
HEX64_RE = __import__("re").compile(r"^[0-9a-f]{64}$")
import fnmatch
import fcntl
import gzip
import hashlib
import json
import os
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

DIES = (("s81", "S81"), ("s81_head", "HEAD"), ("qwen_compute", "QC"), ("qwen_kvsys", "KV"), ("hbm", "HBM"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import count_alias  # noqa: E402
import count_inputs  # noqa: E402
import hub_coord  # noqa: E402
import merged_drc_gate  # noqa: E402
import owner_list  # noqa: E402
import repair_ledger  # noqa: E402
import swap_allowed  # noqa: E402
import tally_marks  # noqa: E402
import three_numbers  # noqa: E402

VARIANT = re.compile(r"__(a\d+_\d{4}|legalrows_\d+)$")
# read from the export's source path (INFERRED, the outline itself is not measured here): a kit that declares its own outline (WxH run
# directory, widen / stretch / room arm), or one built in a lane's private/ tree
PRIVATE_OUTLINE = re.compile(r"(__\d+(\.\d+)?x\d+(\.\d+)?/|widen|wide_|_wide|stretch|[-_/]room)", re.I)
PRIVATE_KIT = re.compile(r"/private/")
YES = (True, "True")
EVIDENCE, SIGNOFF, COMPOSED = "EVIDENCE", "SIGNOFF", "COMPOSED"
ALIAS = "ALIAS"


def plan_units(cache):
    """-> {die: {unit key: dict(names, signed, composed, unmatched, kind)}} of the counted current plan"""
    out = defaultdict(dict)
    for e in (cache.get("plans") or {}).values():
        die = e.get("die")
        st, sd, composed = e.get("signed_types") or {}, e.get("signed_designs") or {}, e.get("abutment_credited") or {}
        unmatched = set(e.get("design_unmatched") or {})
        types = dict(e.get("plan_types") or {})
        for t in st:
            types.setdefault(t, None)
        for t, m in types.items():
            names = {t} | ({m} if m else set())
            out[die][t] = dict(kind="type", names=names, signed=t in st and t not in composed, composed=t in composed,
                               unmatched=bool(names & unmatched))
        designs = dict(e.get("designs") or {})
        for k in sd:
            designs.setdefault(k, {})
        for k, d in designs.items():
            m = (d or {}).get("module") or k.split("#", 1)[0]
            key = k if k not in out[die] else k + "#core"
            out[die][key] = dict(kind="core", names={m, k.split("#", 1)[0]}, signed=k in sd, composed=False, unmatched=m in unmatched)
    return out


def table(path):
    """a lanes tsv with # comments and a header row starting 'die' -> {(die, type): row dict}"""
    try:
        lines = [ln for ln in Path(path).read_text().split("\n") if ln and not ln.startswith("#")]
    except OSError:
        return {}
    if not lines:
        return {}
    head = lines[0].split("\t")
    rows = [dict(zip(head, ln.split("\t"))) for ln in lines[1:]]
    return {(r.get("die"), r.get("type")): r for r in rows}


def blocker_of(die, unit, cls):
    """OWNER 12-07: columns are built flat (composition does not count): the old class names are not the blocker"""
    if die == "S81" and "COLUMN-FAMILY-HOLD" in cls:
        return COLUMN_FLAT
    return cls


COLUMN_FLAT = "COLUMN-FLAT-BUILD (waits its own flat route record)"
COLUMN_HELD = "COLUMN-FAMILY-HOLD (waits the family's flat example to route)"


def column_holds(rows, cfg):
    """an open S81 column under a die hold_items pattern says so (kit_wave.json is the one place the hold stands)"""
    pats = [p for p in (((cfg.get("dies") or {}).get("s81") or {}).get("hold_items") or {}) if p.startswith("col_")]
    for r in rows:
        if r["die"] == "S81" and r["blocker"] == COLUMN_FLAT and any(fnmatch.fnmatchcase(r["unit"], p) for p in pats):
            r["blocker"] = COLUMN_HELD
    return rows


def template_aliases(cfg, state, cache):
    """-> {(die short, member): representative} from the wave's verified TYPE-TEMPLATE probe (kit_wave_state plans[..].templates),
    used only when the probe read the very plan that is counted, templates are on for the die and the probe had no error."""
    short, out = dict(DIES), {}
    for e in (cache.get("plans") or {}).values():
        die = e.get("die")
        d = (cfg.get("dies") or {}).get(die) or {}
        shas = {s for s in (e.get("wave_plan_sha"), e.get("plan_sha")) if s}
        if die not in short or not shas or d.get("type_template") is False:
            continue
        for key, pc in (state.get("plans") or {}).items():
            if not key.endswith("|%s" % d.get("event")) or pc.get("templates_error"):
                continue
            if not any(str(pc.get("plan_sha") or "").startswith(s) or s.startswith(str(pc.get("plan_sha") or "-")) for s in shas):
                continue
            for member, rep in (pc.get("templates") or {}).items():
                if member != rep and not any(fnmatch.fnmatchcase(member, g) for g in d.get("type_template_build") or []):
                    out[(short[die], member)] = rep
    return out


def apply_aliases(rows, aliases):
    """credit an open member from its representative's own hash-bound stage-1 record; nothing else changes (signed stays)"""
    by = {(r["die"], r["unit"]): r for r in rows}
    for r in rows:
        rep = by.get((r["die"], aliases.get((r["die"], r["unit"]), "")))
        if r["stage1"] == "no" and r["basis"] != COMPOSED and rep and rep["basis"] == EVIDENCE and rep["record"] and rep["odb_sha256"]:
            r.update(stage1="yes", basis=ALIAS, alias_of=rep["unit"], record=rep["record"], odb_sha256=rep["odb_sha256"],
                     drc_router=rep["drc_router"], stage="", blocker="", owner="", deck_mark=rep.get("deck_mark", ""), record_drc=rep.get("record_drc", ""),
                     wire_top=rep.get("wire_top", ""), grt_overflow=rep.get("grt_overflow", ""), plan_unjudged=rep.get("plan_unjudged", ""))
    return rows


def pin_scan_line(rows, lanes, done=None):
    """R22 12-08: how many counted units the pin-aware short scan has read; the others are pending, not dropped"""
    from routed_tier import pin_sweep
    if done is None:
        done = pin_sweep(lanes)
    one = [r for r in rows if r["stage1"] == "yes" and r["die"] != "HBM"]
    nodb = sum(not r["odb_sha256"] for r in one)
    covered = sum(r["odb_sha256"] in done for r in one if r["odb_sha256"])
    return "BLOCK-PIN SHORT SCAN (mode pins-only: block pin shapes against routed shapes, not a whole-design check; wired/nets and expected pins per row in STAGE1-EVIDENCE-SCANS.tsv; active four dies, stage 1 = %d): %d scanned, %d scan pending, %d with no database to scan (signed flag only)\n" % (
        len(one), covered, len(one) - covered - nodb, nodb)


def cell_pins_state(j):
    """COUNT-AUDIT I13 (COORD scanner addendum): a scanner before 484811d937a (12-08 03:12) cannot see cell pins at all, and the result JSON of such a
    scan carries no version.  CELL-PINS-SEEN = the scan read cell pin shapes (stats.cell_pin_shapes > 0); NO-CELLS = the field is there and the block has no
    std cells (stats.cell_insts == 0: nothing to be blind to); CELL-PINS-UNKNOWN = the field is absent or zero on a block with cells, so a 0-shorts result
    cannot be told from a blind one.  '-' = not scanned.  A label only, no count change."""
    if not j:
        return "-"
    st = j.get("stats") or {}
    if (st.get("cell_pin_shapes") or 0) > 0:
        return "CELL-PINS-SEEN"
    if "cell_pin_shapes" in st and "cell_insts" in st and not st.get("cell_insts"):
        return "NO-CELLS"
    return "CELL-PINS-UNKNOWN"


def _scan_json(lanes, sha):
    import json
    try:
        return json.loads((Path(lanes) / "evidence/LAYERS2/pinsweep/results" / (sha + ".json")).read_text())
    except (OSError, ValueError):
        return None


def cell_pins_line(rows, lanes):
    """headline split of the counted units whose scan read shorts 0 by cell_pins_state"""
    c = Counter()
    for r in rows:
        if r["stage1"] == "yes" and r["die"] != "HBM" and r["odb_sha256"]:
            j = _scan_json(lanes, r["odb_sha256"])
            if j and j.get("shorts") == 0:
                c[cell_pins_state(j)] += 1
    return "SHORT SCAN 0 BY CELL PINS (label only, no count change; a scan before 12-08 03:12 could not see cell pins): %d CELL-PINS-SEEN, %d NO-CELLS, %d CELL-PINS-UNKNOWN\n" % (
        c["CELL-PINS-SEEN"], c["NO-CELLS"], c["CELL-PINS-UNKNOWN"])


OLD_STACK = "OLD-STACK.tsv"                  # odb sha256, die, unit, top signal layer (STACK-TOOLS); OWNER 12-08: M10+ is the old stack


def old_stack_line(rows, lanes):
    """counted units whose routed database has signal wire on M10 or above: still counted, shown apart, reroute pending"""
    if not (Path(lanes) / OLD_STACK).exists() and not any(r.get("old_stack") == "yes" for r in rows):
        return "OLD-STACK (signal wire on M10 or above, reroute pending): not listed yet (lanes/OLD-STACK.tsv)\n"
    top = tally_marks.old_stack(lanes)                  # one reader: a granted M10-M11 exception is not old stack (COORD 12-18, R81 D3)
    # + the mark the tally derives from the record's own wire census (COORD 12-19): a row marked old_stack counts here whether or not the listed file has it
    hit = [r for r in rows if r["die"] != "HBM" and r["stage1"] == "yes" and (r["odb_sha256"] in top or r.get("old_stack") == "yes")]
    return "OLD-STACK (signal wire on M10 or above, reroute pending; counted below, shown apart): stage 1 %d, of which signed off %d (%s)\n" % (
        len(hit), sum(r["signed"] == "yes" for r in hit), ", ".join("%s %d" % kv for kv in sorted(Counter(r["die"] for r in hit).items())) or "none")


def grt_gate_line(rows):
    """R100: the "GRT total <= 999" gate for EVERY counted route with wire on M11 or above (routed_tier.grt_gate_why refuses an overflow above 999 before the row is counted): how many counted
    M11 rows carry a recorded last-GRT overflow (<= 999 by construction) and how many do not (an older record, or a kit without a GRT report: read as unread, never as clean)"""
    four = [r for r in rows if r["die"] != "HBM" and r["stage1"] == "yes" and _wire_top(r) >= 11]
    read = [r for r in four if str(r.get("grt_overflow", "")).strip() != ""]
    over = [r for r in read if int(r["grt_overflow"]) > 999]
    return "GRT GATE (counted M11 rows, last GRT-0096 Total overflow <= 999): %d counted M11 rows, overflow read on %d (above 999: %d), NOT read on %d (%s)\n" % (
        len(four), len(read), len(over), len(four) - len(read), ", ".join("%s %d" % kv for kv in sorted(Counter(r["die"] for r in four if r not in read).items())) or "none")


def wire_census_line(rows):
    """COORD 12-19 (review of #375): a counted record with no wire census in its own record (no route_layer / short_scan wire_layers, body not cached, no record id) is never
    derived as old stack: it reads as 'not old stack' when the truth is 'not measured'.  One line says how many, by die; the listed OLD-STACK.tsv still marks what it lists."""
    four = [r for r in rows if r["die"] != "HBM" and r["stage1"] == "yes"]
    none = [r for r in four if not _wire_top(r)]
    return "WIRE CENSUS: %d of %d counted records carry no wire census (old-stack not derivable from the record; only OLD-STACK.tsv can mark them) (%s)\n" % (
        len(none), len(four), ", ".join("%s %d" % kv for kv in sorted(Counter(r["die"] for r in none).items())) or "none")


def grt_layer_line(rows, lanes):
    """R86 P21 (COUNT-AUDIT): the grt_layer column is blank for 'clean' and for 'never checked' alike (it only marks a mismatch); this line tells them apart from the same reader:
    how many counted rows have a usable GRT layer verdict in GRT-LAYER-FINDINGS.tsv (joined on the counted odb_sha256).  No row = not checked, never read as clean."""
    found = tally_marks.grt_layer_findings(lanes)
    four = [r for r in rows if r["die"] != "HBM" and r["stage1"] == "yes"]
    clean = sum(found.get(r["odb_sha256"]) == "clean" for r in four)
    bad = sum(found.get(r["odb_sha256"]) == "mismatch" for r in four)
    return "GRT LAYER: checked %d of %d counted databases (clean %d, mismatch %d); not checked = no row, never read as clean\n" % (clean + bad, len(four), clean, bad)


def _wire_top(r):
    try:
        return int(r.get("wire_top") or 0)
    except (TypeError, ValueError):
        return 0


def net_line(rows, lanes):
    """REVIEW-R23: stage 1 that stands = stage 1 minus old-stack records (re-route pending) and units counted on the signed flag alone"""
    old = tally_marks.old_stack(lanes)
    parts, tot, to, tf, tv = [], 0, 0, 0, 0
    for _, short in DIES[:4]:
        one = [r for r in rows if r["die"] == short and r["stage1"] == "yes"]
        o = sum(r["odb_sha256"] in old or r.get("old_stack") == "yes" for r in one)
        f = sum(r["basis"] == SIGNOFF and r.get("db_verified") != "PASS" for r in one)    # a fetched and checked database is not flag-only
        tv += sum(r["basis"] == SIGNOFF and r.get("db_verified") == "PASS" for r in one)
        parts.append("%s %d" % (short, len(one) - o - f))
        tot, to, tf = tot + len(one), to + o, tf + f
    more = "; includes %d signed-flag units kept because their database was fetched and checked (SIGNED-VERIFIED.tsv)" % tv if tv else ""
    return "NET stage 1 (active four): %d = %d - %d old-stack - %d signed-flag-only unverified (%s)%s\n" % (tot - to - tf, tot, to, tf, ", ".join(parts), more)


def is_held(item, held):
    """a count hold names this record or this database (lanes/COUNT-DO-NOT-COUNT.tsv)"""
    return merged_drc_gate.id_match(item.get("record"), held[0]) or merged_drc_gate.id_match(item.get("odb_sha256"), held[1])


# owner 12-10: ONLY these six non-routed reasons (routed_tier.py, lowercased substrings of the real reason text) are labels, not blockers.
# Every other non-routed reason is a real gate and stays a blocker -- including ones added after 12-10 (12-08-dated code, landed later):
# drop_unswept's "no pin-pair scan of this database" and drop_pc_unchecked's "... pcc / pcf clock pin check ...", neither of which is one
# of the six below.  This must be a deny-by-default allowlist, not a 3-string denylist: a denylist silently admits every future gate.
EXPORT_ONLY_OK = (
    "all-layer short scan",                                 # scan        (routed_tier._routed_reason)
    "short scan was of another database",                   # scan        (routed_tier._routed_reason)
    "macros not powered",                                    # PG          (routed_tier._routed_reason)
    "pin-metal check",                                        # PG          (routed_tier.pin_metal_missing)
    "hashless record",                                        # hash-bound evidence (routed_tier._routed_reason)
    "record database sha",                                    # hash-bound evidence (routed_tier._routed_reason)
    "outline of this database not read",                      # outline     (routed_tier.drop_wrong_outline)
    "stage-1 die-bay read-back",                              # die-bay     (routed_tier.drop_diebay_unread)
    "router drc count from 5_2_route.json not recorded",      # router-DRC  (routed_tier._routed_reason)
)


def host_held(c):
    """a signed-store record with a valid lanes/ARCHIVE-PENDING.tsv marker (two hosts, full read-back younger than 72 h; archive_pending.py): it counts like an
    INDEX row.  A record in ledger state 'meta' has another label and stays out here until its INDEX row exists."""
    return c.get("source") == "STORE" and (c.get("archive_pending") or "").startswith("ARCHIVE-PENDING hosts ")


def citable(c):
    """may a unit cite this row: an archive INDEX row, or a host-held record"""
    return c.get("source", "INDEX") == "INDEX" or host_held(c)


def export_only(c, held):
    """owner 12-10 (routed rule): an exported detailed-route record (record sha and database sha256 present, current plan) counts as stage 1; scan,
    PG, hash-bound evidence, outline, die-bay and router-DRC gates stay as labels.  Held rows and known shorts stay out."""
    if c.get("plan", "current") != "current" or not citable(c):
        return False
    if not (HEX64_RE.match(c.get("record") or "") and HEX64_RE.match(c.get("odb_sha256") or "")):
        return False
    why = (c.get("reason") or "").lower()
    return any(k in why for k in EXPORT_ONLY_OK) and not is_held(c, held)


def pick_record(cite, legacy=False):
    """R49-21 (COORD): the record a unit cites among its candidates.  Evidence first (routed timing, then routed DRC), then the NEWEST record
    (its `generated` time), then the record id as the last tie-break.  legacy=True (a unit listed in lanes/RECORD-PICK-LEGACY.tsv: the 113 units
    whose published row would change with the newest pick, 12-12) keeps the OLD order, evidence then the lowest record id, until RECORDS-HYGIENE
    binds the unit explicitly with DIE-BOUND.  A DIE-BOUND database narrows `cite` before this is called and still overrides."""
    cands = sorted(cite, key=lambda c: c.get("record") or "")                               # last tie-break: record id
    if not legacy:
        cands.sort(key=lambda c: c.get("generated") or "", reverse=True)                     # newest first (stable: ties keep the id order)
    cands.sort(key=lambda c: (c.get("routed_timing_evidence") not in YES, c.get("routed_drc_evidence") not in YES))
    cands.sort(key=lambda c: "OUTLINE MISMATCH" in (c.get("reason") or ""))               # OWNER 12-13: a record at the plan slot size still beats one that owes a plan row
    return cands[0] if cands else {}


def legacy_picks(path):
    """lanes/RECORD-PICK-LEGACY.tsv  die <tab> unit <tab> why  -> {(die, unit)}"""
    try:
        return {(f[0], f[1]) for f in (ln.rstrip("\n").split("\t") for ln in open(path) if ln.strip() and not ln.startswith(("#", "die\t"))) if len(f) >= 2}
    except OSError:
        return set()


def counter_signed_dbs(cache):
    """-> {(die, type or design): [database sha256 or None, ...]} of the records the counter signs each unit on (plans[..].signed_types /
    signed_designs name them by "<scan host>:<path>"; cache signed_records carries their odb_sha)"""
    by_path = {}
    for r in cache.get("signed_records") or []:
        p = str(r.get("path") or "")
        key = p if p.startswith("origin/") or ":" in p.split("/", 1)[0] else "%s:%s" % (r.get("scan_host") or r.get("host") or "", p)
        by_path.setdefault(key, set()).add(r.get("odb_sha") or None)
    out = defaultdict(list)
    for e in (cache.get("plans") or {}).values():
        for d in (e.get("signed_types") or {}, e.get("signed_designs") or {}):
            for name, paths in d.items():
                for x in paths or ():
                    shas = by_path.get(str(x).split(" ", 1)[0]) or {None}
                    out[(e.get("die"), name.split("#", 1)[0])].extend(shas)
    return out


def notreal_dbs(path):
    """NOTREAL-GATE 12-22, second line: the database shas lanes/NOTREAL-MASTER.tsv (written by the export drain when a file of the unit held an OT_NOTREAL_*
    master: time, host, odb, sha, why) names.  Such a database is never counted at stage 1 or signed, whatever an INDEX row or a counter record says."""
    return frozenset(f[3].strip() for f in tally_marks._lines(path) if len(f) >= 4 and f[3].strip() not in ("", "-"))


def tally(items, cache, type_status=None, class_owners=None, held=(frozenset(), frozenset()), bound=None, aliases=None, legacy_pick=frozenset(),
          keep=None, allowed=frozenset(), waiting=None, via_pin=None, left=None, fits=None, notreal=frozenset()):
    """-> list of one dict per current-plan unit"""
    type_status, class_owners = type_status or {}, class_owners or {}
    aliases = aliases or {}
    by_name, signed_by_name = defaultdict(list), defaultdict(list)
    # DECK-MARK 12-15: the databases a merged-deck FAIL holds or marks (any source: INDEX or signed-store records)
    deck_dbs = {c.get("odb_sha256") for c in items if c.get("odb_sha256") and (c.get("deck_mark") or c.get("deck_hold") in YES)}
    counter_dbs = counter_signed_dbs(cache)
    for c in items:
        if not citable(c):
            continue
        if c.get("odb_sha256") and c.get("odb_sha256") in notreal:
            continue                       # NOTREAL-GATE: a placeholder database is neither stage-1 evidence nor a signed export
        die, element = c.get("die"), c.get("element") or ""
        stem = VARIANT.sub("", element)
        alias = aliases.get((die, element)) or aliases.get((die, stem))
        for name in {alias} if alias else {element, stem}:
            if c.get("routed_evidence", c.get("routed")) in YES or export_only(c, held):
                by_name[(die, name)].append(c)
            if c.get("signed_off") in YES and not is_held(c, held):
                signed_by_name[(die, name)].append(c)
    out = []
    units = plan_units(cache)
    for die, short in DIES:
        for key, u in sorted(units.get(die, {}).items()):
            recs = [c for n in u["names"] for c in by_name.get((die, n), ())]
            own = [x for n in u["names"] for x in counter_dbs.get((die, n), ())]
            # NOTREAL-GATE 12-22 (COORD): a unit whose counter-signed record names a placeholder database is NOT signed, so it has no SIGNOFF basis either
            sg = u["signed"] and not any(x and x in notreal for x in own)
            if recs:
                basis = EVIDENCE
            elif sg:
                basis = SIGNOFF
            else:
                basis = ""
            prov = u["composed"] and not recs
            # 12-08: a row never cites a held record while an unheld one exists (qfd_tile_nk_a0c cited its logic-empty database)
            cite = [c for c in recs if not is_held(c, held)]
            if recs and not cite and sg:
                cite = [c for n in u["names"] for c in signed_by_name.get((die, n), ())]
                if cite and not any(c.get("short_scan") == "PASS" and c.get("power") == "POWERED" for c in cite):
                    basis = SIGNOFF                         # the unheld signed export shows no short scan + power of its own
            cite = cite or recs
            want = (bound or {}).get((short, key))          # 12-08: the database the die view is bound to is the one to cite
            if want and sg and not any((c.get("odb_sha256") or "") == want for c in cite):
                alt = [c for n in u["names"] for c in signed_by_name.get((die, n), ()) if (c.get("odb_sha256") or "") == want]
                if alt:                                      # the bound database is signed but carries no routed evidence of its own
                    cite, basis = alt, SIGNOFF
            cite_all = cite                                  # before the DIE-BOUND narrowing: the swap guard looks for the counted record here
            cite = [c for c in cite if want and (c.get("odb_sha256") or "") == want] or cite
            best = pick_record(cite, legacy=(short, key) in legacy_pick)
            # COORD R83 (3): a counted unit's record changes only when SWAP-ALLOWED.tsv names the NEW record (a gate result cited); otherwise the
            # counted record stays and the candidate is reported as waiting.  A counted record that is no longer among the candidates cannot be kept.
            counted = (keep or {}).get((short, key))              # (record, odb sha) of the previously counted record
            # identity of the counted record: its record id, or -- 59 live units are counted with a blank record -- its database sha
            changed = counted and best and ((best.get("record") != counted[0]) if counted[0] else (bool(counted[1]) and (best.get("odb_sha256") or "") != counted[1]))
            if changed and (short, key, best.get("record") or "") not in allowed:
                prev = [c for c in cite_all if ((c.get("record") == counted[0]) if counted[0] else ((c.get("odb_sha256") or "") == counted[1]))]
                if not prev:                                 # the counted record left the candidates (evidence lost, a hold, an index flap): announced, the unit swaps
                    if left is not None:
                        left.append((short, key, counted[0] or counted[1], best.get("record") or "", counted[1]))
                elif want and (best.get("odb_sha256") or "") == want and want != counted[1] and (fits is None or (short, key, want[:12]) in fits):
                    # R86 P28 (COUNT-AUDIT): the pin is the authorisation only for a database that DIE-FIT.tsv says FITS this die's plan for this unit; no row, or a verdict other
                    # than FITS, and the unit does not swap: it falls into the branch below (waiting, the counted record kept), so the candidate is reported in CANDIDATES-WAITING
                    # COORD R83 ruling (F1): a DIE-BOUND row is itself an explicit, guarded COORD ledger row = the authorisation to move the unit to that database
                    if via_pin is not None:
                        via_pin.append((short, key, counted[0] or counted[1], best.get("record") or "", want))
                else:
                    if waiting is not None:
                        waiting.append((short, key, counted[0] or counted[1], best.get("record") or "", best.get("odb_sha256") or "",
                                        "timing=%s drc=%s" % ("yes" if best.get("routed_timing_evidence") in YES else "no", "yes" if best.get("routed_drc_evidence") in YES else "no"),
                                        best.get("generated") or ""))
                    best = prev[0]
            private = ""
            if best and is_held(best, held):
                private = "CITES-HELD-RECORD"
                if not sg:                          # COORD 12-08: only held records left = not stage 1; returns by itself
                    basis = ""
            if basis == EVIDENCE and not sg:
                if u["unmatched"] or all(PRIVATE_OUTLINE.search(c.get("src") or "") for c in recs):
                    private = "PRIVATE-OUTLINE"
                elif all(PRIVATE_KIT.search(c.get("src") or "") for c in recs):
                    private = "PRIVATE-KIT"
            ts = type_status.get((short, key.split("#")[0])) or type_status.get((short, key)) or {}
            co = class_owners.get((short, key.split("#")[0])) or class_owners.get((short, key)) or {}
            # DECK-MARK 12-15: a spacing-only merged-deck FAIL on the cited database is a stage-1 mark and a sign-off hold (OWNER 11-30)
            deck_mark = best.get("deck_mark", "") if basis else ""
            # sign-off held (OWNER 11-30 merged DRC) only when the COUNTER'S OWN signed records of the unit all name a database a
            # merged-deck FAIL holds or marks (re-review of PR 29: an exported record is not the counter's; a signed record still in
            # the store, or one whose database is unknown, keeps the sign-off)
            deck_held_signoff = bool(own) and all(x and x in deck_dbs for x in own)
            out.append(dict(die=short, unit=key, kind=u["kind"], stage1="yes" if basis else "no", basis=COMPOSED if prov else basis,
                            signed="yes" if sg and not deck_held_signoff else "no",
                            outline=private, repair_unproven=best.get("repair_unproven", ""), deck_mark=deck_mark, record_drc=best.get("record_drc", "") if basis else "", wire_top=best.get("wire_top", "") if basis else "", grt_overflow=best.get("grt_overflow", "") if basis else "", plan_unjudged=best.get("plan_unjudged", "") if basis else "", archive_pending=best.get("archive_pending", ""), record=best.get("record", ""), odb_sha256=best.get("odb_sha256", ""), scan_die_um=best.get("scan_die_um", ""), drc_router=best.get("drc_router", ""),
                            stage="" if basis else "tile-composed" if prov else (ts.get("stage") or co.get("stage_reached") or "unknown"),
                            blocker="" if basis else "PROVISIONAL tile-composed: no assembled routed block" if prov
                            else blocker_of(short, key, co.get("class") or ts.get("cause_class") or "unknown"),
                            owner=owner_list.owner_of(short, key) if (not basis or not sg) else "", alias_of=""))   # R15: the owner list, never a lane name from a stale table
    return out


def summary(rows):
    """{die: Counter}: units, stage1, by basis, private, remaining"""
    t = defaultdict(Counter)
    for r in rows:
        c = t[r["die"]]
        c["units"] += 1
        c["stage1"] += r["stage1"] == "yes"
        c["signed"] += r["signed"] == "yes"
        c["unsigned_stage1"] += r["stage1"] == "yes" and r["signed"] == "no"
        c["private"] += bool(r["outline"])
        if r["stage1"] != "yes":             # R43-06: ONE selected set (stage1 == yes); every other row is remaining, whatever its basis label says
            c["remaining"] += 1
            if r["basis"] == COMPOSED:
                c[COMPOSED] += 1
        elif r["basis"]:
            c[r["basis"]] += 1
    return t


def summary_text(rows, stamp):
    t = summary(rows)
    out = ["STAGE-1 TALLY (current plan, units = plan types + hard-core designs) %s" % stamp,
           "stage1 = exported detailed route; EVIDENCE = hash-bound, short scan 0, powered; SIGNOFF = signed off, record carries no such evidence",
           "die\tunits\tstage1\tevidence\tsignoff_only\tunsigned_stage1\tprivate\tremaining"]
    cols = ("units", "stage1", EVIDENCE, SIGNOFF, "unsigned_stage1", "private", "remaining")
    total = Counter()
    for _, short in DIES:
        out.append("\t".join([short] + [str(t[short][k]) for k in cols]))
        if short != "HBM":
            total.update(t[short])
    out.append("\t".join(["active4"] + [str(total[k]) for k in cols]))
    out.append("PROVISIONAL tile-composed (inside remaining; NOT stage 1, NOT signed): %s" % (
        ", ".join("%s %d" % (s, t[s][COMPOSED]) for _, s in DIES if t[s][COMPOSED]) or "0"))
    out.append("ALIAS credit (inside stage1: same layout and bound RTL as a recorded representative): %s" % (
        ", ".join("%s %d" % (s, t[s][ALIAS]) for _, s in DIES if t[s][ALIAS]) or "0"))
    for _, short in DIES[:4]:
        rest = [r for r in rows if r["die"] == short and r["stage1"] == "no"]
        owes = [r["unit"] for r in rows if r["die"] == short and r["stage1"] == "yes" and r.get("old_stack") == "yes"]
        out.append("%s remaining %d by furthest stage: %s" % (short, len(rest), ", ".join("%s %d" % kv for kv in Counter(r["stage"] for r in rest).most_common())))
        if owes:                                            # 12-08: counted on an old-stack database is not done
            out.append("%s still to reroute although counted (old stack): %d (%s)" % (short, len(owes), ", ".join(owes[:6])))
        out.append("%s remaining by owner: %s" % (short, "; ".join("%s %d" % kv for kv in Counter(r["owner"][:60] for r in rest).most_common(8))))
    return "\n".join(out) + "\n"


def family(r):
    """replication group of an unsigned or open unit"""
    u, die = r["unit"].split("#")[0], r["die"]
    for pat, name in ((r"^col_(h\d+_r\d+)", "col_"), (r"^ot_s81sl_leaf", "leaf"), (r"^ot_s81sl_", "slice-other"), (r"^serdes", "serdes"),
                      (r"^svc_", "svc"), (r"^dsdv_", "dsdv"), (r"^dsfd_", "dsfd"), (r"^kv3_hg", "hg/hgi"), (r"^kv3_pv", "pv"),
                      (r"^kv3_pc", "pc"), (r"^(kv3_hub|kv3_sys|qkd_)", "hub/sys/cores"), (r"^cb", "cb"), (r"^sl[ew]_", "su/st/fe/fw"), (r"^hd_", "hd")):
        m = re.match(pat, u)
        if m:
            return name + (m.group(1) if name == "col_" else "")
    return "other"


def replication_text(rows, stamp, capacity=""):
    """lanes/REPLICATION.tsv in the stage-1 frame: one row per (die, family) with open units"""
    groups = defaultdict(list)
    for r in rows:
        if r["die"] != "HBM":
            groups[(r["die"], family(r))].append(r)
    left = sum(r["stage1"] == "no" for g in groups.values() for r in g)
    out = ["# REPLICATION.tsv %s: STAGE-1 frame (tools/autopilot/stage1_tally.py, generated; do not edit). Stage 1 = exported detailed routing; "
           "timing = stage 2; merged DRC + equivalence = stage 3; nothing later gates anything earlier. Non-HBM units without stage 1: %d. "
           "Per unit: lanes/STAGE1-TALLY.tsv" % (stamp, left),
           "die\tfamily\tunits\tstage1\tsigned\tno_stage1\tfurthest_stage_of_open\tmain_blocker\towner"]
    order = {s: i for i, (_, s) in enumerate(DIES)}
    for (die, fam), g in sorted(groups.items(), key=lambda kv: (order[kv[0][0]], -sum(r["stage1"] == "no" for r in kv[1]), kv[0][1])):
        rest = [r for r in g if r["stage1"] == "no"]
        if not rest:
            continue
        top = lambda k, n=3: "; ".join("%s %d" % kv for kv in Counter(r[k][:50] for r in rest).most_common(n))
        out.append("\t".join([die, fam, str(len(g)), str(len(g) - len(rest)), str(sum(r["signed"] == "yes" for r in g)), str(len(rest)),
                              top("stage", 5), top("blocker"), top("owner")]))
    if capacity:
        out.append("# CAPACITY " + capacity)
    return "\n".join(out) + "\n"


COLS = ("die", "unit", "kind", "stage1", "basis", "signed", "outline", "record", "odb_sha256", "drc_router", "stage", "blocker", "owner", "alias_of") + tally_marks.COLS + ("signed_record", "signed_record_note")


def _put(path, text):
    tmp = str(path) + ".tmp"
    Path(tmp).write_text(text)
    os.replace(tmp, path)


def previous_tally(path):
    try:
        lines = [ln for ln in Path(path).read_text().split("\n") if ln and not ln.startswith("#")]
    except OSError:
        return {}
    head = lines[0].split("\t") if lines else []
    return {(f[0], f[1]): dict(zip(head, f)) for f in (ln.split("\t") for ln in lines[1:])}


BASELINE_COLS = ("die", "unit", "stage1", "signed", "odb_sha256", "record")


def drop_false_left(left, rows):
    """R84 K11: a COUNTED RECORD LEFT entry is a false alarm when the published row still carries the counted database (SIGNED-VERIFIED writes the counted
    database AFTER the pick, so the pick-time database of w515 differed every hour).  Entries: (die, unit, counted id, new record, counted database)"""
    final_db = {(r["die"], r["unit"]): r.get("odb_sha256") or "" for r in rows}
    return [w for w in left if not (w[4] and final_db.get((w[0], w[1])) == w[4])]


def baseline(lanes):
    """-> (previous rows, warning).  The previous published tally is the baseline of change_rows and units_left_plan: with no readable baseline both are
    silently off.  `.tally.last` is read first, STAGE1-TALLY.tsv when it is missing or unreadable; the warning says which file failed and that no
    change row / left-the-plan check ran against it.  Empty string when a baseline was read.  Never raises, never stops the publish."""
    lanes = Path(lanes)
    bad = []
    for name in (".tally.last", "STAGE1-TALLY.tsv"):
        p = lanes / name
        if not p.exists():
            bad.append("%s missing" % name)
            continue
        try:
            got = previous_tally(p)
        except Exception as e:                         # a corrupt file must not stop the publish
            bad.append("%s unreadable (%s)" % (name, type(e).__name__))
            continue
        head = {k for r in list(got.values())[:1] for k in r}
        if not got or not set(BASELINE_COLS) <= head:
            bad.append("%s has no tally rows" % name if not got else "%s lacks columns %s" % (name, ",".join(sorted(set(BASELINE_COLS) - head))))
            continue
        return got, ("%s; read %s instead" % ("; ".join(bad), name) if bad else "")
    return {}, "no baseline tally (%s): no COUNT-CHANGES rows and no left-the-plan check ran this publish" % "; ".join(bad)


LEFT_PLAN = "unit left the plan"


def units_left_plan(before, rows, lanes):
    """COUNT-AUDIT P0 (REVIEW R79, 12-16 19:05): -> [(die, unit, old row)] for every unit the PREVIOUS run counted (stage 1 or signed) whose id is
    gone from this run's plan, with no same-database successor and no row in lanes/UNIT-LEFT-ACK.tsv (die <tab> unit <tab> why: COORD accepts the loss).
    change_rows compares unit ids, so a plan-key rename (four S81 cores went from a pins hash to file-<name> when their pins files became unreadable)
    removed 4 routed / 5 signed from the published count without one COUNT-CHANGES row."""
    now = {(r["die"], r["unit"]) for r in rows}
    dbs = {r.get("odb_sha256") for r in rows if r.get("odb_sha256") and r.get("stage1") == "yes"}
    acked = {(f[0], f[1]) for f in tally_marks._lines(Path(lanes) / "UNIT-LEFT-ACK.tsv") if len(f) >= 2}
    return [(k[0], k[1], old) for k, old in sorted(before.items())
            if k not in now and k not in acked and "yes" in (old.get("stage1"), old.get("signed"))
            and not (old.get("odb_sha256") and old.get("odb_sha256") in dbs)]


def left_plan_rows(lost, lanes, stamp):
    """COUNT-CHANGES rows for units_left_plan, once per unit: not again while the last row of that unit already says so"""
    try:
        text = (Path(lanes) / "COUNT-CHANGES.tsv").read_text()
    except OSError:
        text = ""
    last = {}
    for ln in text.split("\n"):
        f = ln.split("\t")
        if len(f) >= 6 and not ln.startswith("#"):
            last[(f[1], f[2])] = f[5]
    return ["\t".join([stamp, die, unit, "stage1 %s signed %s" % (old.get("stage1"), old.get("signed")), "left the plan",
                       "%s: no unit of this id in the current plan and no same-database successor; counted before, not published until the plan id is "
                       "restored or COORD acks it in lanes/UNIT-LEFT-ACK.tsv" % LEFT_PLAN])
            for die, unit, old in lost if not (last.get((die, unit)) or "").startswith(LEFT_PLAN)]


SWAP_TEXT = "counted database swapped: "


def change_rows(before, rows, lanes, stamp, items=(), via_pin=frozenset()):
    """one row per unit whose stage-1 or signed credit changed, with the reason read from the hold list"""
    holds = []
    for ln in tally_marks._lines(Path(lanes) / "COUNT-DO-NOT-COUNT.tsv"):
        if len(ln) >= 3 and ln[1].strip() == "HOLD":
            recs, odbs = merged_drc_gate.hold_ids(ln[2])
            kr, ko = merged_drc_gate.key_ids(ln[0])
            holds.append((recs | kr, odbs | ko, ln[2]))
    out = []
    swapped = {}                  # (die, unit) -> "database a -> b" of its last swap row in COUNT-CHANGES: written once, whatever fails after the append
    try:
        for ln in (Path(lanes) / "COUNT-CHANGES.tsv").read_text().split("\n"):
            f = ln.split("\t")
            if len(f) >= 6 and not ln.startswith("#") and f[5].startswith(SWAP_TEXT):
                swapped[(f[1], f[2])] = f[5][len(SWAP_TEXT):].split(",")[0]       # the LAST swap row of the unit: A->B, B->A, A->B again is three real swaps
    except OSError:
        pass
    why_db = {c.get("odb_sha256"): c.get("reason") or "" for c in items if c.get("routed") not in YES and c.get("odb_sha256")}
    excluded = {(f[0], f[1]): f[2] for f in tally_marks._lines(Path(lanes) / "SIGNED-EXCLUDE.tsv") if len(f) >= 3}
    for r in rows:
        old = before.get((r["die"], r["unit"]))
        if old is None:
            continue
        if (old.get("stage1"), old.get("signed")) == (r["stage1"], r["signed"]):
            # COORD R82 P9/N1: a counted unit whose counted DATABASE changed is a credit that moved: log it once (no count change).  A record id alone
            # changing (alias donors get the representative's record) is not logged.
            ob, nb = old.get("odb_sha256") or "", r.get("odb_sha256") or ""
            if r["stage1"] == "yes" and ob and nb and ob != nb:
                tag = "database %s -> %s" % (ob[:12], nb[:12])
                if swapped.get((r["die"], r["unit"])) != tag:
                    out.append("\t".join([stamp, r["die"], r["unit"], "stage1 yes signed %s" % old.get("signed"), "stage1 yes signed %s" % r["signed"],
                                          "%s%s, record %s -> %s (count unchanged)%s" % (SWAP_TEXT, tag, (old.get("record") or "-")[:12], (r.get("record") or "-")[:12],
                                                                                    "; SWAP VIA DIE-BOUND PIN" if (r["die"], r["unit"]) in via_pin else "")]))
            continue
        why = next((t for recs, odbs, t in holds if merged_drc_gate.id_match(old.get("record"), recs)
                    or merged_drc_gate.id_match(old.get("odb_sha256"), odbs)), "")
        if r["signed"] != old.get("signed") and (r["die"], r["unit"]) in excluded:
            why = "SIGNED-EXCLUDE: " + excluded[(r["die"], r["unit"])]
        why = why or why_db.get(old.get("odb_sha256") or "-", "")
        if not why:
            gained = (r["stage1"], r["signed"]).count("yes") > (old.get("stage1"), old.get("signed")).count("yes")
            same = old.get("odb_sha256") == r.get("odb_sha256")
            if gained and (r.get("slot_fit") or "").startswith("OUTLINE-OWED"):     # OPS-LANE 12-14 (COORD, review R56): a tool rule, not a hold lift
                out.append("\t".join([stamp, r["die"], r["unit"], "stage1 %s signed %s" % (old.get("stage1"), old.get("signed")),
                                      "stage1 %s signed %s" % (r["stage1"], r["signed"]),
                                      ("counted at stage 1 with the plan row owed (OWNER 12-13 outline rule, tool change, not a hold lift); database %s" % r.get("odb_sha256", "")[:12])]))
                continue
            why = (("hold or exclusion lifted on database %s" if same else "new record / database %s") % r.get("odb_sha256", "")[:12]) if gained else "no hold row on the earlier database %s: reason not recorded" % old.get("odb_sha256", "")[:12]
        out.append("\t".join([stamp, r["die"], r["unit"], "stage1 %s signed %s" % (old.get("stage1"), old.get("signed")),
                              "stage1 %s signed %s" % (r["stage1"], r["signed"]), why.replace("\t", " ")[:240]]))
    return out


def series_line(rows, stamp):
    act = [r for r in rows if r["die"] != "HBM"]
    per = lambda f: "\t".join(str(sum(r["die"] == s and f(r) for r in act)) for _, s in DIES[:4])
    return "\t".join([stamp, per(lambda r: r["stage1"] == "yes"), per(lambda r: r["signed"] == "yes"),
                      per(lambda r: r["stage1"] == "yes" and r.get("old_stack") == "yes")])


DRC_SERIES = "DRC-PROVEN-SERIES.tsv"


def drc_proven_line(rows, stamp):
    """COORD 12-18 (R81): one row per publish, HEAD / QC / HEAD+QC signed units whose counted database has a fresh drc_truth real 0 (the table's 'DRC proven');
    needs tally_marks._SWEEP loaded (set_sweep).  STAGE1-SERIES carries no DRC split, so this is its companion"""
    n = lambda die: sum(r["die"] == die and r["stage1"] == "yes" and r["signed"] == "yes" and tally_marks.drc_state(r) == "proven" for r in rows)
    h, q = n("HEAD"), n("QC")
    return "\t".join([stamp, str(h), str(q), str(h + q)])


def _last_per_day(path, col, days=7):
    """-> [(YYYY-MM-DD, value)] the LAST row of each day (a publish's own time order), the newest `days` days; col = column index of the number"""
    try:
        lines = [ln.split("\t") for ln in Path(path).read_text().split("\n") if ln and not ln.startswith("#")]
    except OSError:
        return []
    last = {}
    for f in lines:
        if len(f) > col and f[0][:10].count("-") == 2:
            try:
                last[f[0][:10]] = int(f[col])
            except ValueError:
                pass
    return sorted(last.items())[-days:]


def per_day_lines(lanes, days=7):
    """COORD 12-18 (R81 D: 'published nowhere'): STAGE 1 PER DAY (four dies, the last publish of each day, newest 7 days, with the day-over-day change) from
    STAGE1-SERIES.tsv, and HEAD+QC DRC PROVEN PER DAY from DRC-PROVEN-SERIES.tsv (that series starts at its first row; no earlier history exists)"""
    def fmt(series):
        out, prev = [], None
        for d, v in series:
            out.append("%s %d%s" % (d[5:], v, "" if prev is None else " (%+d)" % (v - prev)))
            prev = v
        return ", ".join(out) or "no data"
    ser = Path(lanes) / "STAGE1-SERIES.tsv"
    try:
        per_day = {}
        for ln in ser.read_text().split("\n"):
            f = ln.split("\t")
            if ln and not ln.startswith("#") and len(f) >= 5 and f[0][:10].count("-") == 2:
                try:
                    per_day[f[0][:10]] = sum(int(x) for x in f[1:5])
                except ValueError:
                    pass
        stage1 = sorted(per_day.items())[-days:]
    except OSError:
        stage1 = []
    drc = _last_per_day(Path(lanes) / DRC_SERIES, 3, days)
    first = ""
    try:
        first = next(ln.split("\t")[0] for ln in (Path(lanes) / DRC_SERIES).read_text().split("\n") if ln and not ln.startswith("#"))
    except (OSError, StopIteration):
        pass
    return ("STAGE 1 PER DAY (four dies, last publish of each day, newest %d days; MM-DD value (change)): %s\n"
            "HEAD+QC DRC PROVEN PER DAY (last publish of each day; series starts %s): %s\n" % (days, fmt(stage1), first[:16] or "at the next publish", fmt(drc)))


def sort_series(path):
    """keep the series in time order (stable); a row with the same time and the same figures as the one before it is dropped"""
    p = Path(path)
    ls = p.read_text().split("\n")
    head = [l for l in ls if l.startswith("#")]
    body = [l for l in ls if l and not l.startswith("#")]
    body.sort(key=lambda l: l.split("\t")[0])
    out = []
    for l in body:
        if out and out[-1].split("\t")[0] == l.split("\t")[0] and out[-1].split("\t")[1:] == l.split("\t")[1:]:
            continue
        out.append(l)
    if out != body or True:
        p.write_text("\n".join(head + out) + "\n")


def _append(path, header, lines):
    if not lines:
        return
    new = not Path(path).exists()
    with open(path, "a") as f:
        f.write((header + "\n" if new else "") + "".join(x + "\n" for x in lines))


PUBLISH_INPUTS = ("NOTREAL-MASTER.tsv", "RECORD-PICK-LEGACY.tsv", "COUNT-DO-NOT-COUNT.tsv", "SIGNED-EXCLUDE.tsv", "UNIT-LEFT-ACK.tsv", "DIE-BOUND.tsv", "DB-OUTLINE.tsv", "SLOT-OUTLINES.tsv",
                  "LEC-UNIT.tsv", "PCCLK-CHECK.tsv", "COLREPAIR-PROVEN.tsv", "DIE-OBLIGATION.tsv", "EXPORT-HOLD.tsv",   # R50-20: the strict-DRC total reads the marks and the export holds
                  "DIE-FIT.tsv",   # R93 N13: decides whether a DIE-BOUND pin may swap a counted unit (die_fit_fits); a change must show in the header
                  "evidence/COUNTED-BYTES-GONE.tsv", "evidence/SIGNED-DRC-SWEEP2/results.tsv", "evidence/SIGNED-DRC-SWEEP2/results-s81-other-lane.tsv",
                  "evidence/S81-DRC-SWEEP-RESULTS.tsv", "evidence/S81-FAM-RECORD-DRC-RESULTS.tsv",
                  tally_marks.DRC_TRUTH_FILE,      # COORD 12-24: drc_truth load-box results replace the older sweep count of the same full sha
                  tally_marks.PIN_GAP_FILE,        # COORD 12-24: block-pin pairs closer than the rule; decides HEAD / QC DRC proven
                  # PUBLISH-PATH-TRUTH 12-16: COORD asked for the ledger-row baseline to be committed so a reader can tell WHICH baseline a
                  # number was gated on.  Committing it records the file; hashing it here records WHICH VERSION this particular run gated on,
                  # in the run's own header, which is what the question actually asks.  `absent` until the first publish seeds it.
                  hub_coord.FLOOR_FILE)


def input_hashes(items, cache_path, lanes):
    sha = lambda b: hashlib.sha256(b).hexdigest()[:12]
    out = {"records": sha(json.dumps(sorted((str(c.get("record")), str(c.get("routed")), str(c.get("signed_off"))) for c in items)).encode()),
           "counter-cache": sha(Path(cache_path).read_bytes())}
    for name in PUBLISH_INPUTS:
        p = Path(lanes) / name
        out[name] = sha(p.read_bytes()) if p.exists() else "absent"
    return out


def roster_text(rows, items, lanes):
    """R32 12-09: every counted S81 column with host and routed-database directory (from its record), PRL (COLUMN-PRL-AUDIT) and deck result"""
    by_rec = {c.get("record"): c for c in items if c.get("record")}
    prl = {}
    for ln in tally_marks._lines(Path(lanes) / "COLUMN-PRL-AUDIT.tsv"):
        if len(ln) >= 4:
            prl[ln[0]] = ln[-1].strip()
    deck = tally_marks.column_deck(lanes)
    out = ["# COLUMN-ROSTER, generated by stage1_tally.py every run: counted S81 columns. src = host:path of the record's signoff.json (the routed database is beside it under run/results/.../base). "
           "prl = COLUMN-PRL-AUDIT (not-audited when the unit is missing there). deck = COLUMN-DECK.tsv",
           "unit\todb_sha256\tsrc\trecord\tprl\tdeck\tsigned"]
    for r in sorted(rows, key=lambda r: r["unit"]):
        if r["die"] == "S81" and r["unit"].startswith("col_") and r["stage1"] == "yes":
            c = by_rec.get(r.get("record")) or {}
            out.append("\t".join([r["unit"], r.get("odb_sha256", ""), str(c.get("src") or ""), r.get("record", ""),
                                  prl.get(r["unit"], "not-audited"), deck.get(r.get("odb_sha256", ""), "none"), r["signed"]]))
    return "\n".join(out) + "\n"


def proven_counts(rows, lanes, done=None):
    """(counted units whose database has a pin-aware scan with shorts 0, counted units): R40 11, stage 1 is proven only for these"""
    from routed_tier import pin_sweep
    if done is None:
        done = pin_sweep(lanes)
    one = [r for r in rows if r["stage1"] == "yes" and r["die"] != "HBM"]
    return sum(done.get(r["odb_sha256"]) == 0 for r in one if r["odb_sha256"]), len(one)


def unscanned_by_die(rows, lanes, done=None):
    """R50-21: counted units (stage 1, four dies) without a pin-aware scan with shorts 0 on their database, per die; 'name' text for the headline"""
    from routed_tier import pin_sweep
    if done is None:
        done = pin_sweep(lanes)
    c = Counter(r["die"] for r in rows if r["stage1"] == "yes" and r["die"] != "HBM" and (not r["odb_sha256"] or done.get(r["odb_sha256"]) != 0))
    return "%d (%s)" % (sum(c.values()), ", ".join("%s %d" % (s, c.get(s, 0)) for _, s in DIES[:4]))


def _scan_flag(j, st):
    """R41 A1: the pins-only scan is not a whole-design check; a row is flagged when wired << nets, pins are not expected-checked, or nothing was read"""
    if not j:
        return "NOT-SCANNED"
    n, w = st.get("nets") or 0, st.get("wired") or 0
    f = ["pins-expected-unchecked"]
    if n and w < 0.9 * n:
        f.append("wired<90%%nets (%d of %d)" % (w, n))
    if not j.get("pin_shapes"):
        f.append("no-pin-shapes")
    return ";".join(f)


def attach_signed_records(rows, cache, lanes):
    """R43-07: signed_record = the counter's signed record (store_id sha256) whose odb_sha equals the cited database of a signed row; the column
    `record` stays the exported (EVIDENCE) record.  '' when no signed record names that database (e.g. a record that predates odb_sha256)."""
    by = {}
    for rec in cache.get("signed_records") or []:
        sid, sha = str(rec.get("store_id") or ""), str(rec.get("odb_sha") or "")
        if sid and sha:
            by.setdefault(sha, sid)
    try:
        rdb = merged_drc_gate.load_record_dbs(Path(lanes) / "RECORD-DB.tsv")
    except Exception:
        rdb = {}
    for rid, db in rdb.items():          # a hashless record bound to its database by RECORD-DB.tsv
        if len(rid) == 64:
            by.setdefault(db, rid)
    for r in rows:
        if r.get("signed") != "yes":
            r["signed_record"], r["signed_record_note"] = "", ""
            continue
        sha, rid = r.get("odb_sha256") or "", r.get("record") or ""
        sid = by.get(sha, "")
        r["signed_record"] = sid
        # R52 12-12: loud, not silent -- a signed row the independent counter list does not confirm says why, instead of a bare blank
        if not sid:
            r["signed_record_note"] = "no independent signed-record entry names this database"
        elif sid != rid:
            r["signed_record_note"] = "independent signed-record %s is a different record of the same database than the cited %s" % (sid[:12], rid[:12])
        else:
            r["signed_record_note"] = ""


def daily_signed(lanes):
    """R43-09: per day, how many units became signed by a NEW run / database (a record signed after the last count) and how many by a LIFT or swap
    (an exclusion or hold lifted on a database that was already counted).  From COUNT-CHANGES.tsv (rows: time run die unit before after reason)."""
    import collections
    new, lift, other = collections.Counter(), collections.Counter(), collections.Counter()
    try:
        lines = (Path(lanes) / "COUNT-CHANGES.tsv").read_text().splitlines()
    except OSError:
        return ""
    for ln in lines:
        f = ln.split("\t")
        if len(f) >= 6 and f[0][:4] == "2026" and "signed no" in f[3] and "signed yes" in f[4]:
            day = f[0][:10]
            if f[5].startswith("hold or exclusion lifted"):
                lift[day] += 1
            elif f[5].startswith("new record"):
                new[day] += 1
            else:
                other[day] += 1
    days = sorted(set(new) | set(lift) | set(other))
    return ("# date\tsigned_by_new_run_or_database\tsigned_by_lift_or_swap\tsigned_other (from COUNT-CHANGES.tsv; EXTRACTED; rows lost before 12-11 00:00 are not included)\n"
            + "".join("%s\t%d\t%d\t%d\n" % (d, new[d], lift[d], other[d]) for d in days))


def explorer_split(rows, lanes):
    """R43-06: counted / resolved / viewable / awaiting pack / not in the snapshot, all over the SAME selected set (rows with stage1 == yes, HBM out);
    snapshot = evidence/RECORDS-HYGIENE/ROUTED-EXPLORER-1210.tsv (die unit counted export state pack).  None without the snapshot."""
    p = Path(lanes) / "evidence/RECORDS-HYGIENE/ROUTED-EXPLORER-1210.tsv"
    try:
        snap = {(f[0], f[1]): f for f in (ln.split("\t") for ln in p.read_text().splitlines()) if len(f) >= 6}
        when = time.strftime("%m-%d %H:%M", time.localtime(p.stat().st_mtime))
        age_days = (time.time() - p.stat().st_mtime) / 86400.0
    except OSError:
        return None
    one = [r for r in rows if r["stage1"] == "yes" and r["die"] != "HBM"]
    got = [snap.get((r["die"], r["unit"])) for r in one]
    miss = sum(g is None for g in got)
    resolved = sum(g is not None and g[4] not in ("not served", "ERR") for g in got)
    view = sum(g is not None and g[5] == "Y" for g in got)
    # COUNT-AUDIT I10 (R79): the snapshot lists EVERY plan unit, so "resolved" only means the unit has a row; `since` = counted now, not counted in the snapshot
    since = sum(g is not None and g[2] != "yes" for g in got)
    return dict(counted=len(one), resolved=resolved, viewable=view, awaiting=len(one) - view - miss, unknown=miss, when=when, age_days=age_days, since=since)


def explorer_numbers(rows, lanes):
    x = explorer_split(rows, lanes)
    if x is None:
        return "THREE NUMBERS: explorer table not found\n"
    return ("THREE NUMBERS (counted / listed in the explorer snapshot / layout viewable, same selected set as the headline; SNAPSHOT of %s, %.1f days old, "
            "%d counted units were not counted when it was taken; \"listed\" means the unit has a row, not that it is served now): %d / %d / %d (awaiting pack %d, not in the snapshot %d)\n") % (
        x["when"], x["age_days"], x["since"], x["counted"], x["resolved"], x["viewable"], x["awaiting"], x["unknown"])


def alias_line(lanes):
    """R41 B14: units counted on a database that an exported record holds under a donor element (no record under their own name)"""
    p = Path(lanes) / "evidence/RECORDS-HYGIENE/ALIAS-62-1210.tsv"
    try:
        n = Counter(ln.split("\t")[0] for ln in p.read_text().splitlines() if ln.strip())
    except OSError:
        return ""
    return "SAME-DATABASE ALIASES (counted, no record under their own unit name; the donor element holds the exported record of the same database; separate from ALIAS credit above): %d (%s)\n" % (
        sum(n.values()), ", ".join("%s %d" % kv for kv in sorted(n.items())))


def evidence_scan_text(rows, lanes, stamp):
    """R40 10: per EVIDENCE row the numbers of its pin-aware scan (sweep result JSON), PG and the merged-DRC witness, so the flip is more than a sha fetch"""
    import json
    res = Path(lanes) / "evidence/LAYERS2/pinsweep/results"
    pg = {}
    for f in tally_marks._lines(Path(lanes) / "SIGNED-VERIFIED.tsv"):
        if len(f) >= 6 and len(f[2]) == 64:
            pg[f[2]] = f[5]
    wit = {}
    for f in tally_marks._lines(Path(lanes) / "MDRC-WITNESS.tsv"):
        if len(f) >= 3:
            wit[(f[0], f[1])] = f[2]
    out = ["# %s EVIDENCE rows with the numbers of their pin-aware scan (sweep result of that database sha256). pins_expected: '-' until the scan is run with --expect-pins (TOOL-CHECKS guard)" % stamp,
           "die\tunit\todb_sha256\tshorts\twired\tnets\tpins_inspected\tpins_expected\tpg\tpowered_macros\tbasis\tmerged_drc_witness_sha_run\tscan_flag\tscanner_cell_pins\tscanner_version"]
    for r in rows:
        if r["stage1"] != "yes" or (r["basis"] != EVIDENCE and (r["die"], r["unit"]) not in wit) or not r["odb_sha256"] or r["die"] == "HBM":
            continue
        try:
            j = json.loads((res / (r["odb_sha256"] + ".json")).read_text())
        except (OSError, ValueError):
            j = None
        st = (j or {}).get("stats") or {}
        out.append("\t".join(str(x) for x in (r["die"], r["unit"], r["odb_sha256"], j["shorts"] if j else "not scanned", st.get("wired", "-"), st.get("nets", "-"),
                   j.get("pin_shapes", "-") if j else "-", "-", pg.get(r["odb_sha256"], "-"), st.get("macros", "-") if j else "-", r["basis"], wit.get((r["die"], r["unit"]), "-"), _scan_flag(j, st),
                   cell_pins_state(j), (j or {}).get("scanner_version", "-"))))
    return "\n".join(out) + "\n"


def _here():
    return Path(__file__).resolve().parent


PATCHED_TOOL_FILES = ("routed_tier.py", "stage1_tally.py", "tally_marks.py", "grt_layer_table.py")      # #196: tally_marks imports grt_layer_table; a patched copy without it marked nothing, silently
RT_CURRENT_ENV = "OT_RT_CURRENT"
RT_CURRENT_DEFAULT = "/srv/opentallas-scratch2/claude/rt/current"


def _patched_copy_drift(here):
    """OPS-LANE 12-15 (COUNT-CHANGES flap, kv3_pc_v1/PCCLK, confirmed live): COORD reports this is the second time this
    drift pattern has bitten -- a 'patched hub-local copy' (tools-patched in its own path) is a frozen snapshot of
    PATCHED_TOOL_FILES made once, from some base rt release, so it can be run beside rt/current while a fix is in
    flight; nothing ever told it that rt/current had since moved on, so it kept silently publishing pre-fix numbers
    for hours after rt/current (and a sibling process reading rt/current directly) had already been fixed.
    -> '' when `here` is not a patched copy, rt/current cannot be
    resolved (RT_CURRENT_ENV, else RT_CURRENT_DEFAULT -- missing in a dev/test sandbox is normal, not an error), or the
    three tracked tool files match rt/current byte for byte; otherwise a one-line, human-readable warning naming exactly
    which files differ.  Never a publish gate (OWNER: archive/count never blocks) -- it only makes drift impossible to
    miss in the published header and in lanes/PATCHED-COPY-DRIFT.tsv, instead of invisible for however many hours."""
    if "tools-patched" not in str(here):
        return ""
    try:
        live = Path(os.environ.get(RT_CURRENT_ENV, RT_CURRENT_DEFAULT)).resolve(strict=True) / "tools" / "autopilot"
    except OSError:
        return ""
    read = lambda p: p.read_bytes() if p.is_file() else None          # a file missing on either side (renamed/relocated
    diffs = [n for n in PATCHED_TOOL_FILES if read(here / n) != read(live / n)]  # upstream) is drift too, not "nothing to compare"
    if not diffs:
        return ""
    return "PATCHED COPY DRIFT: %s differ from rt/current (%s) -- this patched copy may be running tool code older or newer than the live release; verify before trusting a count from here" % (
        ", ".join(diffs), live.parent.parent)


def _tools_line(here=None, drift=None):
    """OPS-LANE 12-14 (COORD): the exact tool files that wrote this count; a hub-local patched copy carries its dir name.
    OPS-LANE 12-15: also names any drift from rt/current (_patched_copy_drift), so a stale patched copy is visible every
    run.  `drift`: pass the value _write_locked already computed for PATCHED-COPY-DRIFT.tsv, so a patched copy's three
    tool files are not re-read and re-compared against rt/current a second time every run; omit it (None) to compute it
    here, e.g. for a standalone call."""
    import hashlib
    here = here or _here()
    shas = ", ".join("%s %s" % (n, hashlib.sha256((here / n).read_bytes()).hexdigest()[:16]) for n in PATCHED_TOOL_FILES if (here / n).is_file())
    root = here.parent.parent.name
    if drift is None:
        drift = _patched_copy_drift(here)
    return "%s; %s%s" % (("patched hub-local copy " + root) if "tools-patched" in str(here) else "release " + root, shas, (" -- " + drift) if drift else "")


def _label_extra(rows, unscanned):
    """OPS-LANE 12-14 (COORD, review R56 A4/A5/A7): the exact labels for three header gaps; text only, no count change"""
    act = [r for r in rows if r["die"] != "HBM"]
    blank = sum(1 for r in act if not (r.get("outline") or ""))
    out = ["OUTLINE COLUMN (EXTRACTED): filled on %d of %d rows (private kit / private outline only); blank means the plan outline is not compared in this column (the OUTLINE MISMATCH hold is the blocker column), NOT outline verified" % (len(act) - blank, len(act))]
    if any(r.get("unit") == "cbf_q00_s2" and r.get("stage1") == "yes" for r in act):
        out.append("QC cbf_q00_s2 (EXTRACTED): counted at stage 1 on a hand-added outline row in DB-OUTLINE.tsv (record short_scan.die_um 1235.52 x 2531.52 vs plan 1952.64 x 3352.32) with real DRC markers; OUTLINE-OWED-LIKE, no count change")
    fam = sum(bool(r.get("fam_drc")) for r in act)
    if fam:
        out.append("FAM-RECORD-DRC UNJUDGED on %d routed units. The fam_drc column reports candidates pending Lef58EolKeepOut review. Only independent evidence determines DRC status." % fam)
    mc = [r for r in act if r.get("mdrc_core")]
    if mc:
        n = lambda k: sum(k in r["mdrc_core"] for r in mc)
        out.append("MDRC-CORE (report only, the count is NOT changed): %d counted parent(s) whose merged-DRC PASS names cores that are not the counted core dbs: %d MISMATCH, %d UNKNOWN, %d VIEW-ONLY, %d with a candidate core (column mdrc_core): %s%s"
                   % (len(mc), n("MDRC-CORE-MISMATCH"), n("MDRC-CORE-UNKNOWN"), n("MDRC-CORE-VIEW-ONLY"), n("candidate core"), ", ".join("%s %s" % (r["die"], r["unit"]) for r in mc[:12]), " ..." if len(mc) > 12 else ""))
    km = [r for r in act if r.get("kit_marker")]
    if km:
        out.append("KIT-MARKER (label only, the count is NOT changed): %d counted routed unit(s) have a database that came from a kit carrying a measurement marker (lanes/KIT-MARKERS.tsv, bound by database sha256): %s%s"
                   % (len(km), ", ".join("%s %s" % (r["die"], r["unit"]) for r in km[:12]), " ..." if len(km) > 12 else ""))
    if tally_marks._CONFLICTS:
        out.append(tally_marks.sweep_conflict_line())
    if unscanned:
        out.append("UNSCANNED %s (ESTIMATE of their short state): counted on record evidence (basis EVIDENCE), block-pin short scan not run; no count change" % unscanned)
    return "\n".join(out)


def _headline_goal(rows):
    """R88 Q20: show timing plus proven DRC against all counted HEAD and QC units."""
    def counts(die):
        counted = [r for r in rows if r["die"] == die and r["stage1"] == "yes"]
        return tally_marks.drc_counts(counted)[0], len(counted)

    h, nh = counts("HEAD")
    q, nq = counts("QC")
    return (f"HEAD+QC sign-off, timing + DRC proven: {h + q} of {nh + nq} counted units "
            f"(HEAD {h} of {nh}, QC {q} of {nq})")


def mdrc_waived_line(rows, lanes):
    """OWNER 12-22 "4. yes.": counted units whose merged-DRC gate passed on a COORD-allowlisted WAIVED row, as their OWN number (never a measured PASS: DRC proven counts measured rows only).
    -> a text line ending in a newline, empty when there is none"""
    import merged_drc_gate as G
    waived = G.waived_rows(Path(lanes) / "MERGED-DRC.tsv")
    db, rec = {f[0] for f in waived}, {f[1] for f in waived if len(f[1]) >= 12}
    # the counter's gate credits a waiver by database sha OR record id (the same identity a measured PASS has), so the line keys on both
    hit = [r for r in rows if r["die"] != "HBM" and r["stage1"] == "yes" and r["signed"] == "yes"
           and (r.get("odb_sha256") in db or (len(r.get("record") or "") >= 12 and any(w.startswith(r["record"]) or r["record"].startswith(w) for w in rec)))]
    if not hit:
        return ""
    by = ", ".join("%s %d" % (s, sum(r["die"] == s for r in hit)) for _, s in DIES[:4] if any(r["die"] == s for r in hit))
    return "MERGED-DRC WAIVED (owner ruling 12-22, NOT a measured PASS; DRC proven above counts measured rows only): %d (%s)\n" % (len(hit), by)


def mdrc_deck_only_line(rows, lanes):
    """OWNER 12-22 (deck-only M4.S.5 / M5.S.5): counted units whose merged-DRC verdict is a FAIL made of ONLY deck-only rules (merged_drc_gate.DECK_ONLY_RULES), as their OWN number
    ("deck-only class N"): never a measured PASS (DRC proven counts measured rows only).  -> a text line ending in a newline, empty when there is none"""
    import merged_drc_gate as G
    rid = G.deck_only_rows(G._rows(Path(lanes) / "MERGED-DRC.tsv"))
    db, rec = {f[0] for f in rid}, {f[1] for f in rid if len(f[1]) >= 12}
    hit = [r for r in rows if r["die"] != "HBM" and r["stage1"] == "yes" and r["signed"] == "yes"
           and (r.get("odb_sha256") in db or (len(r.get("record") or "") >= 12 and any(w.startswith(r["record"]) or r["record"].startswith(w) for w in rec)))]
    if not hit:
        return ""
    by = ", ".join("%s %d" % (s, sum(r["die"] == s for r in hit)) for _, s in DIES[:4] if any(r["die"] == s for r in hit))
    return "MERGED-DRC DECK-ONLY CLASS (owner ruling 12-22: M4.S.5 / M5.S.5 only, NOT a measured PASS; DRC proven above counts measured rows only): deck-only class %d (%s)\n" % (len(hit), by)


def _tier_record(rid):
    """the signed record body by its 64-hex id from the counter's hash-checked tier cache (count_hourly.STATE/tier_record_cache); None = not readable here"""
    try:
        import count_hourly
        raw = gzip.decompress((count_hourly.STATE / "tier_record_cache" / (rid + ".json.gz")).read_bytes())
        if hashlib.sha256(raw).hexdigest() != rid:
            return None
        d = json.loads(raw)
        return d if isinstance(d, dict) else None
    except Exception:                                                           # a report line never stops a publish: any failure = not readable here
        return None


def mdrc_hard_unproved_line(rows, lanes, record_of=None, proven=None):
    """COORD 12-22 (COUNT-AUDIT table): of the units counted as 'timing + DRC proven' (HEAD / QC, stage1 yes, signed yes, drc_state proven), how many carry hard macros (merged_drc_gate.mgd_hard_macros of
    their counted record, date-independent) and have neither a measured PASS nor a WAIVED row in force for exactly the counted database or record.  REPORT LINE ONLY: it changes no count and no rule.
    A record with no macro data at all (blind) is not claimed clean unless lanes/evidence/MDRC-MASTERS/CHECKED.tsv names its database + record with result 'none' (instance masters read from the database);
    a record not readable here makes the number UNKNOWN ('at least n'), never 0.  -> a text line ending in a newline, empty when no unit is proven"""
    import merged_drc_gate as G
    record_of = record_of or _tier_record
    proven = proven or (lambda r: tally_marks.drc_state(r) == "proven")
    done = G.load_gate_passed(Path(lanes) / "MERGED-DRC.tsv")
    checked = set()
    try:
        for ln in (Path(lanes) / "evidence" / "MDRC-MASTERS" / "CHECKED.tsv").read_text().splitlines():
            f = ln.split("\t")
            if ln and not ln.startswith("#") and len(f) >= 4 and f[3] == "none":
                checked.add((f[0], f[1]))                                       # odb sha256, record sha256: exactly the counted pair
    except OSError:
        pass
    pr = [r for r in rows if r["die"] in ("HEAD", "QC") and r["stage1"] == "yes" and r["signed"] == "yes" and proven(r)]
    if not pr:
        return ""
    hard, blind, unread, by_masters = [], 0, 0, 0
    for r in pr:
        rec = r.get("record") or ""
        if (r.get("odb_sha256"), rec) in checked:
            by_masters += 1
            continue
        try:
            body = record_of(rec) if len(rec) == 64 else None
            if body is None:
                unread += 1
            elif G.mgd_hard_macros(body):
                if not G.passed((r.get("odb_sha256"), rec), done):
                    hard.append(r)
            elif G.mgd_blind(body):
                blind += 1
        except Exception:                                                       # a malformed record body (corners a list, macro_libs not a list ...) is not readable, never a crash of the publish
            unread += 1
    by = ", ".join("%s %d" % (d, sum(r["die"] == d for r in hard)) for d in ("HEAD", "QC"))
    n = ("%d" % len(hard)) if not unread else "UNKNOWN (at least %d)" % len(hard)
    return ("OF THE PROVEN (%d), report line only, no change of the count rule: %s with hard macros without merged-layout DRC on the counted database (%s); "
            "%d proven records carry no macro data (blind, children unknown), %d checked by instance masters (no hard macro), %d proven records not readable here\n") % (len(pr), n, by, blind, by_masters, unread)


DEFECT_CLASSES = ("LOGIC DEFECT, REBUILD REQUIRED", "CONNECTION DEFECT",
                  "SPLIT INPUT WORD IN T29.1")      # COORD 12-26 (XS4-RTL): S81 columns, rebuild with D2; the routing is real, so they stay routed.  Plan D was withdrawn


def defect_line(rows):
    """COORD 12-25: units that stay routed (stage 1) although a defect of the function or of the netlist is measured carry a die_obligation mark that starts
    with, or has after a separator, one of DEFECT_CLASSES.  One line per publish with the total per class and die; report only, no count change.  Empty without such a unit."""
    out = []
    for c in DEFECT_CLASSES:
        hit = [r for r in rows if r["stage1"] == "yes" and re.search(r"(?:^|[|;] ?)" + re.escape(c), r.get("die_obligation") or "")]
        if hit:
            by = ", ".join("%s %d" % (d, sum(r["die"] == d for r in hit)) for _, d in DIES[:4] if any(r["die"] == d for r in hit))
            out.append("%s: %d counted routed units (%s), of them signed %d" % (c, len(hit), by, sum(r["signed"] == "yes" for r in hit)))
    return "MEASURED DEFECT MARKS (counted at stage 1, report only, no count change): %s\n" % "; ".join(out) if out else ""


TOTAL_NOTES = "COUNT-TOTAL-NOTES.txt"


def total_notes(lanes, rows=()):
    """COORD 12-26: open questions about what the plan total covers (units in no list yet), one line each in lanes/COUNT-TOTAL-NOTES.txt ('#' = comment), printed
    under the routed number.  {routed} and {units} (or {units+N}, N = units missing from the list) are filled from this publish.  Text only: it changes no count.  Absent file = no line; an unreadable one is named, never an error for the count"""
    try:
        text = (Path(lanes) / TOTAL_NOTES).read_text()
    except FileNotFoundError:
        return ""
    except (OSError, UnicodeDecodeError) as e:
        return "NOTE ON THE TOTAL: %s could not be read (%s)\n" % (TOTAL_NOTES, type(e).__name__)
    act = [r for r in rows if r["die"] != "HBM"]
    text = text.replace("{routed}", str(sum(r["stage1"] == "yes" for r in act)))
    text = re.sub(r"\{units(?:\+([0-9]{1,5}))?\}", lambda m: str(len(act) + int(m.group(1) or 0)), text)
    return "".join("NOTE ON THE TOTAL: %s\n" % " ".join(ln.split())[:400] for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith("#"))


def published_text(rows, stamp, run, hashes, scanned, proven=None, viewable=None, unscanned=None, drift=None, notes="", three=""):
    act = [r for r in rows if r["die"] != "HBM"]
    line = lambda f: "%d (%s)" % (sum(map(f, act)), ", ".join("%s %d" % (s, sum(r["die"] == s and f(r) for r in act)) for _, s in DIES[:4]))
    return ("# THE published count (four dies; HBM parked, not included). One writer: tools/autopilot/stage1_tally.py under a lock.\n"
            "run %s written %s; sign-off counter scan %s\n"
            "%sHEADLINE (%s): %s; signed as counted %d / routed %d (%s; clean routed, no mark: %d; block-pin short scan done: %s) across the four dies; of the signed: DRC proven %d / unknown %d / fail %d; routed under the current gate (no die-pad-hit label) %d of %d; signed units with no database %d; HBM parked, separate, not in the headline: signed %d\n"
            "SIGNED OFF (sign-off counter): %s\n"
            "ROUTED, stage 1 (NOT a sign-off number): %s\n"
            "%s"
            "CLEAN ROUTED, NO MARK: %d of %d routed; UNMARKED SIGNED: %d of %d signed (marks: layout, merged-deck / PRL / repair controls, slot, keepout, old stack, obligation, parameters, router DRC, no die-bay read-back, equivalence)\n"
            "ALTERNATIVE SIGNED TOTALS (marks only, no count change): %d signed as counted (QC %d); %d if units with no alternative witness are withheld (QC %d); %d if every unit whose counter source failed is withheld (QC %d); %d if the %d signed units carrying a DRC FAIL mark (fresh drc_truth real markers) are withheld (EXTRACTED)\n"
            "SIGNED WITH DRC FAIL (signed, counted with marks; real DRC markers from a fresh drc_truth, by the die_obligation mark or by a sweep result file (split in the brackets); EXTRACTED; no count change): %d (%s)\n"
            "%s\n"
            "NO READBACK (die bays): %d counted records (units launched without a die-bay pre-check; counted with the mark until a read-back passes)\n"
            "LABELS (R43-75): signed / routed / clean routed = EXTRACTED (counter scan + export records + marks tables, this run); viewable / awaiting pack = EXTRACTED from the explorer snapshot, ESTIMATE for units not in the snapshot; block-pin short scan = EXTRACTED (sweep result files); per-unit hidden-pad and stale-pad marks = ESTIMATE unless the mark says unit-level check\n"
            "tally columns 'basis' EVIDENCE / SIGNOFF say how stage 1 was shown, not that a unit is signed off\n"
            "%s\n"
            "inputs: %s\n"
            "per-unit changes with reasons: COUNT-CHANGES.tsv\n"
            "TOOLS (written by): %s\n") % (
                run, stamp, scanned, three, "superseded by THREE NUMBERS above; old definition, kept for tools" if three and not three.startswith("THREE NUMBERS: NOT COMPUTED") else "use this one", _headline_goal(act), sum(r["signed"] == "yes" for r in act), sum(r["stage1"] == "yes" for r in act),
                ("routed (viewable) %d, exported awaiting pack %d, not in the explorer snapshot %d" % (viewable["viewable"], viewable["awaiting"], viewable["unknown"])) if viewable else "viewable not computed",
                tally_marks.clean_counts(act)[0], ("%d of %d" % proven + (", unscanned %s" % unscanned if unscanned else "")) if proven else "not computed",
                *tally_marks.drc_counts(act), len(tally_marks.current_gate_routed(act)), sum(r["stage1"] == "yes" for r in act),
                sum(r["signed"] == "yes" and r["stage1"] == "yes" and tally_marks.db_gone(r) for r in act),
                sum(r["signed"] == "yes" for r in rows if r["die"] == "HBM"), line(lambda r: r["signed"] == "yes"), line(lambda r: r["stage1"] == "yes"), defect_line(act) + notes,
                *tally_marks.clean_counts(act), *tally_marks.alt_signed(act), *tally_marks.drc_fail_alt(act), *tally_marks.drc_fail_line(act), tally_marks.strict_drc_text(act).rstrip(chr(10)), tally_marks.no_readback_count(act),
                _label_extra(rows, unscanned), " ".join("%s=%s" % kv for kv in hashes.items()), _tools_line(drift=drift))


def three_block(rows, lanes):
    """OWNER 12-27: the three numbers; when an input is missing, say so and keep the old headline (never publish a guess)"""
    try:
        return three_numbers.text(rows, lanes)
    except Exception as e:
        return "THREE NUMBERS: NOT COMPUTED this run (%s: %s)\n" % (type(e).__name__, " ".join(str(e).split())[:200])


def three_first(three, body):
    """PUBLISHED-COUNT leads with the three numbers and the old strict table says it is superseded; unchanged when the numbers were not computed"""
    if not three or three.startswith("THREE NUMBERS: NOT COMPUTED"):
        return body
    old = "THREE-NUMBER TABLE (strict"
    return three + body.replace(three, "").replace(old, "SUPERSEDED by THREE NUMBERS at the top (old definition, kept for tools): " + old)


def held_note(lanes):
    """COORD 12-09: the holds tagged PIN-SHORT are two classes: real M7 pin-to-pin shorts, and the open CFG7 macro clock (CFG7-CLOCK-OPEN:
    the clock never reaches the macro clk and ends on a VDD strap; an open, not a short).  Held counts by class and die."""
    import collections
    try:
        lines = (lanes / "COUNT-DO-NOT-COUNT.tsv").read_text().split("\n")
    except OSError:
        return ""
    cls = {"real pin-to-pin shorts": "[C-ROUTE-DRC-REAL]: PIN-SHORT", "CFG7-CLOCK-OPEN": "[C-ROUTE-DRC-REAL]: CFG7-CLOCK-OPEN"}
    out = ""
    for name, tag in cls.items():
        c = collections.Counter()
        for ln in lines:
            if tag in ln:
                w = ln.split(tag, 1)[1].lstrip(": ").split()
                die = (w[0].split("/")[0] if w else "") or "?"
                c[{"qwen_compute": "QC", "qwen_kvsys": "KV"}.get(die, die)] += 1
        if c:
            out += "HELD %s (not stage 1, not signed off): %d databases (%s), lanes/COUNT-DO-NOT-COUNT.tsv; replacements count when they pass\n" % (
                name, sum(c.values()), ", ".join("%s %d" % kv for kv in sorted(c.items())))
    return out


def write(items, cache_path, coord, stamp=None):
    """one writer at a time; a run on an older counter scan than the published one writes nothing.

    PUBLISH-PATH-TRUTH 12-16: the ledger gates live HERE, not only in main(), because
    routed_tier.py --rate-row is a second entry point into the publish path and calls write()
    directly.  A missing or collapsed required ledger raises instead of publishing a number.

    The gate runs TWICE, and the first one is the point (reviewer finding 2).  mkdir and the lock
    file are themselves writes: a refusal raised after them left .tally.lock behind on a tree the run
    had just declared unfit, which is a trace of a publish that never happened.  So check first, with
    no side effects at all, and then check again under the lock -- the second is the authoritative
    one, because a ledger can be truncated between the two."""
    hub_coord.check_ledgers(coord)                     # BEFORE mkdir, before the lock: no side effects
    lanes = hub_coord.lanes(coord)
    lanes.mkdir(parents=True, exist_ok=True)
    with open(lanes / ".tally.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        for said in hub_coord.check_ledgers(coord):    # authoritative: raises CoordError, no number
            print("stage1_tally: %s" % said, file=sys.stderr)
        ok, said = count_inputs.commit(coord)          # REVIEW-R28: never publish from a row a restore could drop
        if not ok:
            print("stage1_tally: NOT PUBLISHED, count inputs not committed: %s" % said, file=sys.stderr)
            return []
        rows = _write_locked(items, cache_path, coord, stamp)
        if rows:
            hub_coord.record_rows(coord)               # the row counts this publish was produced from
        return rows


PIN_SCAN_REASONS = ("no pin-pair scan of this database", "scanner version changed: re-scan pending",
                    "scanner version changed: re-scan pending (no version recorded)")      # = routed_tier.NO_PIN_PAIR* (a test pins it)


def pin_scan_wanted(items):
    """-> sorted [(die, element, db sha256)] of the current-plan exports dropped for want of a pins-only scan (PIN-SCAN-WANTED.tsv)"""
    return sorted({(c.get("die") or "", c.get("element") or "", c.get("odb_sha256") or "") for c in items
                   if c.get("reason") in PIN_SCAN_REASONS and c.get("plan", "current") == "current"})


def publish_scan_requests(items, rows, swept):
    """R86 P30: queue each counted ODB on first publication and until swept.
    Preserve gate requests. The pinsweep worker keys jobs by database SHA.
    A nonzero result is a finding, not a missing scan.
    """
    wanted = pin_scan_wanted(items)
    requested = {sha for _, _, sha in wanted}
    active = {short: die for die, short in DIES[:4]}
    for row in rows:
        die = active.get(row["die"])
        sha = row.get("odb_sha256") or ""
        if (die and row["stage1"] == "yes" and HEX64_RE.fullmatch(sha)
                and sha not in swept and sha not in requested):
            wanted.append((die, row["unit"], sha))
            requested.add(sha)
    return sorted(wanted)


def die_fit_fits(path):
    """lanes/DIE-FIT.tsv (die, unit, stage1, signed, db 12 hex, verdict, ...) -> {(die, unit, db12)} of the rows whose verdict is FITS.  A missing file is an EMPTY set (no swap
    via a DIE-BOUND pin without a FITS row: fail closed), not 'no requirement'."""
    newest = {}
    for f in tally_marks._lines(path):                  # PLAN-SUPERSEDE 12-25: the file only grows; the NEWEST (last) row of a (die, unit, db12) decides
        if len(f) >= 6:
            newest[(f[0].strip(), f[1].strip(), f[4].strip())] = f[5].strip()
    return {k for k, v in newest.items() if v == "FITS"}


WITHHOLD_ENV = "OT_COUNT_WITHHOLD_MDRC_WARN"       # COORD 12-22: withholding is a switch, default OFF until the list has been seen


def mdrc_warn_units(rows, items, lanes):
    """COORD 12-22 (COUNT-AUDIT audit): counted units (stage1 yes, not HBM) the count never lowered although (a) the LATEST decisive merged-DRC verdict of their counted database or record is
    a FAIL / LANDING-FAIL that is neither a deck-only FAIL (deck_free) nor a WAIVED row in force, or (b) a HOLD row of COUNT-DO-NOT-COUNT.tsv keyed ONLY by a host:dir/ (no record / ODB id in key or
    text: hold_identities gives it no identity) whose directory is the INDEX src of the unit's counted database.  -> [(row, [reason, ...])] in row order.  Reads only; changes nothing."""
    lanes = Path(lanes)
    mrows = merged_drc_gate._rows(lanes / "MERGED-DRC.tsv")
    latest = merged_drc_gate.latest_verdicts(mrows)
    waived = merged_drc_gate.load_waived(lanes / "MERGED-DRC.tsv")
    by_db, by_rec = {}, []
    for f in latest.values():
        if f[5] in ("FAIL", "LANDING-FAIL") and not merged_drc_gate.deck_free(mrows, f) and f[0] not in waived and not (len(f[1]) >= 12 and f[1] in waived):
            by_db[f[0]] = f
            if len(f[1]) >= 12:
                by_rec.append(f)
    sup = merged_drc_gate.superseded_holds(lanes / "MERGED-DRC.tsv")
    dir_holds = {}
    try:
        for ln in (lanes / "COUNT-DO-NOT-COUNT.tsv").read_text().split("\n"):
            f = ln.split("\t")
            if ln.startswith("#") or len(f) < 3 or f[1].strip() != "HOLD" or f[0].startswith(("db:", "RECORD:", "INDEX:")) or ":" not in f[0]:
                continue
            if "KNOWN-DEFECT[C-MERGED-DRC]" in ln and f[0].strip().rstrip("/") + "/" in sup:
                continue
            if merged_drc_gate.logic_released(f[2], lanes / "MERGED-DRC.tsv"):
                continue
            recs, odbs = merged_drc_gate.hold_ids(f[2])
            krecs, kodbs = merged_drc_gate.key_ids(f[0])
            if recs | odbs | krecs | kodbs:
                continue                                    # held by identity: hold_identities already applies it
            dir_holds[f[0].strip().partition(":")[2].rstrip("/") + "/"] = ln.split("\t")[2][:120]
    except OSError:
        pass
    src_of = {}
    for c in items:
        if c.get("src") and (c.get("odb_sha256") or c.get("record")):
            d = c["src"].partition(":")[2] if ":" in c["src"] and not c["src"].startswith("/") else c["src"]
            src_of.setdefault(c.get("odb_sha256") or "", set()).add(d.rstrip("/") + "/")
            src_of.setdefault(c.get("record") or "", set()).add(d.rstrip("/") + "/")
    out = []
    for r in rows:
        if r["die"] == "HBM" or r.get("stage1") != "yes":
            continue
        why = []
        db, rec = r.get("odb_sha256") or "", r.get("record") or ""
        f = by_db.get(db) or next((g for g in by_rec if len(rec) >= 12 and (g[1].startswith(rec) or rec.startswith(g[1]))), None)
        if f:
            why.append("merged-DRC %s on database %s record %s: %s" % (f[5], f[0][:12], f[1][:12], (f[6] if len(f) > 6 else "")[:100]))
        dirs = (src_of.get(db, set()) | src_of.get(rec, set())) if (db or rec) else set()
        for d in sorted(dirs & set(dir_holds)):
            why.append("HOLD keyed by directory only %s: %s" % (d, dir_holds[d]))
        if why:
            out.append((r, why))
    return out


def mdrc_warn_text(warn, stamp, withheld):
    """-> (PUBLISHED-COUNT block, COUNT-MDRC-WARN.tsv text)"""
    tsv = "# %s counted units with a latest merged-DRC FAIL on the counted database / record, or a directory-only HOLD (COUNT-AUDIT 12-22): die unit signed stage1 database record reason; withheld=%s\n" % (stamp, "yes" if withheld else "no")
    tsv += "".join("\t".join((r["die"], r["unit"], r["signed"] if not withheld else "withheld", r["stage1"], (r.get("odb_sha256") or "")[:12], (r.get("record") or "")[:12], " | ".join(w))) + "\n" for r, w in warn)
    if not warn:
        return "", tsv
    sig = [(r, w) for r, w in warn if r["signed"] == "yes" or withheld]
    by = ", ".join("%s %d" % (s, sum(r["die"] == s for r, _ in warn)) for _, s in DIES[:4] if any(r["die"] == s for r, _ in warn))
    txt = ("WARN MERGED-DRC FAIL / DIRECTORY-ONLY HOLD ON THE COUNTED DATABASE (report only: %s; ledger lanes/COUNT-MDRC-WARN.tsv; switch %s=1 withholds signed, default off): %d counted units (%s), of them signed %d%s\n"
           % ("WITHHELD from signed this run" if withheld else "the count is NOT changed", WITHHOLD_ENV, len(warn), by, len(sig),
              (": " + "; ".join("%s %s" % (r["die"], r["unit"]) for r, _ in sig[:12]) + (" ..." if len(sig) > 12 else "")) if sig else ""))
    return txt, tsv


def _write_locked(items, cache_path, coord, stamp=None):
    stamp = stamp or time.strftime("%Y-%m-%d %H:%M")
    lanes = hub_coord.lanes(coord)
    cache = json.loads(Path(cache_path).read_text())
    held = merged_drc_gate.hold_identities(lanes / "COUNT-DO-NOT-COUNT.tsv")
    bound = {(f[0], f[1]): f[2] for f in tally_marks._lines(lanes / "DIE-BOUND.tsv") if len(f) >= 3}     # die <tab> unit <tab> db sha256 <tab> evidence
    seen_pin, dup_pins = {}, []
    for f in tally_marks._lines(lanes / "DIE-BOUND.tsv"):                       # R84 K6: a duplicate key is resolved by file order (the last row wins): say so
        if len(f) >= 3:
            if (f[0], f[1]) in seen_pin and seen_pin[(f[0], f[1])] != f[2]:
                dup_pins.append("%s %s %s -> %s" % (f[0], f[1], seen_pin[(f[0], f[1])][:12], f[2][:12]))
            seen_pin[(f[0], f[1])] = f[2]
    aliases = count_alias.aliases(lanes / "COUNT-ALIAS.tsv")
    before, baseline_warn = baseline(lanes)
    allowed, bad_swaps = swap_allowed.read(lanes)
    waiting, via_pin, left = [], [], []
    fits = die_fit_fits(lanes / "DIE-FIT.tsv")
    rows = tally(items, cache, table(lanes / "TYPE-STATUS.tsv"), table(lanes / "CLASS-OWNERS.tsv"), held, bound, aliases, legacy_pick=legacy_picks(lanes / "RECORD-PICK-LEGACY.tsv"),
                 keep={k: (v.get("record") or "", v.get("odb_sha256") or "") for k, v in before.items() if v.get("stage1") == "yes" and (v.get("record") or v.get("odb_sha256"))},
                 allowed=allowed, waiting=waiting, via_pin=via_pin, left=left, fits=fits,
                 notreal=notreal_dbs(lanes / "NOTREAL-MASTER.tsv"))
    try:
        ap = Path(coord) / "autopilot"
        cfg = json.loads((ap / "kit_wave.json").read_text())
        column_holds(rows, cfg)
        apply_aliases(rows, template_aliases(cfg, json.loads((ap / "kit_wave_state.json").read_text()), cache))
    except (OSError, ValueError) as e:                  # no wave files: no alias credit, the tally is still written
        print("stage1_tally: alias credit skipped: %s" % e, file=sys.stderr)
    tally_marks.ensure_bytes_gone_file(lanes)           # header-only until the verified-absent census writes rows
    tally_marks.apply(rows, lanes)
    attach_signed_records(rows, cache, lanes)
    warn = mdrc_warn_units(rows, items, lanes)
    withheld = os.environ.get(WITHHOLD_ENV) == "1"
    if withheld:
        for r, _w in warn:
            if r.get("signed") == "yes":
                r["signed"] = "no"
                r["blocker"] = (r.get("blocker") + "; " if r.get("blocker") else "") + "merged-DRC FAIL / directory-only HOLD on the counted database (withheld by %s)" % WITHHOLD_ENV
    warn_block, warn_tsv = mdrc_warn_text(warn, stamp, withheld)
    scanned = float(cache.get("generated") or 0)
    try:
        last = float((lanes / ".tally.scan").read_text())
    except (OSError, ValueError):
        last = 0.0
    if scanned and scanned < last - 0.01:                # %f rounds to 6 places: the same scan must republish
        print("stage1_tally: counter scan older than the published one: nothing written", file=sys.stderr)
        return rows
    hashes = input_hashes(items, cache_path, lanes)
    run = "%s-%s" % (time.strftime("%m%d%H%M%S"), hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest()[:8])
    drift = _patched_copy_drift(_here())                # OPS-LANE 12-15: logged every run it is seen, not just in the header, so its start time is on record
    _append(lanes / "PATCHED-COPY-DRIFT.tsv", "# time\trun\tnote", [("%s\t%s\t%s" % (stamp, run, drift))] if drift else [])
    last_tally = lanes / ".tally.last"                  # REVIEW-R27: untracked baseline; a hub sync restored the tracked tally and re-logged old rows
    if bad_swaps:
        print("stage1_tally: malformed rows in %s (ignored, never a permission): %s" % (swap_allowed.NAME, ", ".join(bad_swaps[:5])), file=sys.stderr)
    if waiting:                                        # COORD R83 (3): loud, in the header line too, never a publish gate
        note = "CANDIDATE WAITING: %d counted unit(s) keep their counted record, a newer candidate has no row in %s (first: %s %s candidate %s db %s)" % (
            len(waiting), swap_allowed.NAME, waiting[0][0], waiting[0][1], waiting[0][3][:12], waiting[0][4][:12])
        print("stage1_tally: " + note, file=sys.stderr)
        for w in waiting:
            print("stage1_tally: candidate waiting: %s %s counted record %s, candidate record %s db %s" % (w[0], w[1], w[2][:12], w[3][:12], w[4][:12]), file=sys.stderr)
        drift = (drift + "; " if drift else "") + note
    left = drop_false_left(left, rows)
    for tag, xs in (("SWAP VIA DIE-BOUND PIN", via_pin), ("COUNTED RECORD LEFT THE CANDIDATES", left)):
        for w in xs:
            print("stage1_tally: %s: unit %s %s counted record %s -> %s" % (tag, w[0], w[1], w[2][:12], w[3][:12]), file=sys.stderr)
        if xs:                                         # R84: EVERY unit by name in the header line (a hidden second unit is the next real alarm)
            drift = (drift + "; " if drift else "") + "%s: %d unit(s): %s" % (tag, len(xs), ", ".join("%s %s %s -> %s" % (w[0], w[1], w[2][:12], w[3][:12]) for w in xs))
    if dup_pins:
        print("stage1_tally: DIE-BOUND DUPLICATE KEYS (the last row wins): %s" % "; ".join(dup_pins), file=sys.stderr)
        drift = (drift + "; " if drift else "") + "DIE-BOUND DUPLICATE KEYS: %d unit(s): %s" % (len(dup_pins), "; ".join(dup_pins))
    if not before:                                     # COORD R83 (F3): no baseline = the swap guard has nothing to hold: loud in the header line
        drift = (drift + "; " if drift else "") + "SWAP GUARD OFF: no baseline"
    if baseline_warn:                                  # COORD R82 (C): never silent, never a publish gate
        print("stage1_tally: ADVISORY " + baseline_warn, file=sys.stderr)
        drift = (drift + "; " if drift else "") + "ADVISORY " + baseline_warn
    try:
        tally_marks.drc_truth_check(lanes, rows)     # COORD 12-24: a bad ROW of DRC-TRUTH-RESULTS.tsv is skipped and named (never improves a unit); only an unusable file stops the tally
    except tally_marks.DrcTruthError as e:
        raise hub_coord._refusal("DRC-TRUTH-RESULTS.tsv is not valid", "a row of lanes/%s" % tally_marks.DRC_TRUTH_FILE, str(lanes / tally_marks.DRC_TRUTH_FILE),
                                 "header row, then rows that match their result.json under lanes/evidence/DRC-TRUTH/ and name a counted database", str(e)[:400],
                                 "fix the header or readability of the file")
    for u, s12, why in tally_marks._TRUTH_SKIPPED:
        print("stage1_tally: DRC-TRUTH-RESULTS SKIPPED ROW %s %s: %s" % (u, s12, why), file=sys.stderr)
    try:
        tally_marks.pin_gap_rows(lanes)              # COORD 12-24: without the ledger every HEAD / QC unit would silently turn unproven, or stay proven unscanned
    except tally_marks.PinGapError as e:
        raise hub_coord._refusal("PIN-GAP-RESULTS.tsv is not usable", "the pin-gap ledger lanes/%s" % tally_marks.PIN_GAP_FILE, str(lanes / tally_marks.PIN_GAP_FILE),
                                 "header row and at least one valid row", str(e)[:400], "restore the ledger (owner COUNT-AUDIT)")
    lost = units_left_plan(before, rows, lanes)
    if lost:                                           # COUNT-AUDIT P0: a counted unit vanished by id: log it and publish nothing (never a lower number silently)
        _append(lanes / "COUNT-CHANGES.tsv", "# time\tdie\tunit\tbefore\tafter\treason", left_plan_rows(lost, lanes, "%s run %s" % (stamp, run)))
        print("stage1_tally: NOT PUBLISHED, %d counted unit(s) left the plan (first: %s %s); restore the plan id or ack in UNIT-LEFT-ACK.tsv" % (
            len(lost), lost[0][0], lost[0][1]), file=sys.stderr)
        return []                                      # a hard stop: no rows = write() records no ledger baseline and main() exits non-zero (#156 review)
    _append(lanes / "COUNT-CHANGES.tsv", "# time\tdie\tunit\tbefore\tafter\treason", change_rows(before, rows, lanes, "%s run %s" % (stamp, run), items, via_pin={(w[0], w[1]) for w in via_pin}))
    _append(lanes / "STAGE1-SERIES.tsv", "# time\tstage1 S81 HEAD QC KV\t\t\t\tsigned S81 HEAD QC KV\t\t\t\told-stack S81 HEAD QC KV",
            [series_line(rows, stamp)])
    sort_series(lanes / "STAGE1-SERIES.tsv")                                   # COORD R37 C1: the series stays in time order whoever stamped the row
    if not rows:
        raise RuntimeError("no plan units in %s: nothing written" % cache_path)
    tally_marks.set_sweep(lanes, rows)
    _append(lanes / DRC_SERIES, "# time\tHEAD DRC proven\tQC DRC proven\tHEAD+QC DRC proven", [drc_proven_line(rows, stamp)])
    _put(lanes / "STAGE1-TALLY.tsv", "# %s tools/autopilot/stage1_tally.py\n" % stamp + "\n".join(
        ["\t".join(COLS)] + ["\t".join(str(r.get(k, "")).replace("\t", " ") for k in COLS) for r in rows]) + "\n")
    note = held_note(lanes)
    _put(lanes / ".tally.last", (lanes / "STAGE1-TALLY.tsv").read_text())
    from routed_tier import pin_sweep
    swept = pin_sweep(lanes)
    _put(lanes / "STAGE1-SUMMARY.txt", net_line(rows, lanes) + repair_ledger.summary_line(lanes.parent) + per_day_lines(lanes) + pin_scan_line(rows, lanes, swept) + cell_pins_line(rows, lanes) + explorer_numbers(rows, lanes) + alias_line(lanes) + old_stack_line(rows, lanes) + wire_census_line(rows) + grt_gate_line(rows) + grt_layer_line(rows, lanes)
         + tally_marks.provisional_waiver_line(lanes) + tally_marks.edge_waiver_line(rows) + tally_marks.summary_lines(rows) + tally_marks.unknown_after_drop_line([r for r in rows if r["die"] != "HBM"]) + tally_marks.three_number_table(rows) + summary_text(rows, stamp) + note)
    _put(lanes / "CANDIDATES-WAITING.tsv", "# %s die\tunit\tcounted record\tcandidate record\tcandidate database\ttier of the candidate\tgenerated (swap_allowed.py list-waiting)\n" % stamp
         + "".join("\t".join(w[:2] + (w[2], w[3], w[4], w[5], w[6])) + "\n" for w in waiting))
    _put(lanes / "EQUIVALENCE-PENDING.tsv", tally_marks.pending_text(rows, lanes, stamp))
    mtc, msum, mcnt = tally_marks.marks_to_clear(rows)                       # OWNER 12-10: other marks are fixed and re-routed; refreshed every count run
    _put(lanes / "MARKS-TO-CLEAR.tsv", mtc)
    _put(lanes / "MARKS-TO-CLEAR-SUMMARY.tsv", msum)
    pp = lanes / "MARKS-TO-CLEAR-PROGRESS.tsv"
    _put(pp, tally_marks.marks_progress(pp.read_text() if pp.exists() else "", mcnt, stamp, tally_marks.marks_jobs(lanes)))
    _put(lanes / "STAGE1-EVIDENCE-SCANS.tsv", evidence_scan_text(rows, lanes, stamp))
    _put(lanes / "SIGNED-DAILY.tsv", daily_signed(lanes))
    wanted = publish_scan_requests(items, rows, swept)
    _put(lanes / "PIN-SCAN-WANTED.tsv", "# %s pins-only sweeps requested for waiting exports and counted databases without a sweep: die element db_sha256\n" % stamp
         + "".join("\t".join(w) + "\n" for w in wanted))
    unread = sorted({(c.get("die") or "", c.get("element") or "", c.get("odb_sha256") or "") for c in items
                     if c.get("reason") == "outline of this database not read" and c.get("plan", "current") == "current"})
    _put(lanes / "OUTLINE-WANTED.tsv", "# %s exports not taken in until the die area of the database is in DB-OUTLINE.tsv: die element db_sha256\n" % stamp
         + "".join("\t".join(w) + "\n" for w in unread))
    _put(lanes / "REPLICATION.tsv", replication_text(rows, stamp))
    _put(lanes / "COLUMN-ROSTER.tsv", roster_text(rows, items, lanes))
    three = three_block(rows, lanes)
    body = (tally_marks.skipped_lines() + published_text(rows, stamp, run, hashes,
                                                      time.strftime("%Y-%m-%d %H:%M", time.localtime(scanned)) if scanned else "unknown", proven_counts(rows, lanes, swept),
                                                      explorer_split(rows, lanes), unscanned_by_die(rows, lanes, swept), drift, total_notes(lanes, rows), three) + tally_marks.provisional_waiver_line(lanes) + tally_marks.edge_waiver_line(rows) + mdrc_waived_line(rows, lanes) + tally_marks.pin_gap_line(rows) + warn_block + mdrc_deck_only_line(rows, lanes) + mdrc_hard_unproved_line(rows, lanes) + per_day_lines(lanes))
    _put(lanes / "PUBLISHED-COUNT.txt", three_first(three, body))
    _put(lanes / "COUNT-MDRC-WARN.tsv", warn_tsv)
    _put(lanes / ".tally.scan", "%f\n" % scanned)
    return rows


def refusal_post(coord, err):
    """one line in lanes/posts/COUNT-ALARM.md (where count_alarm posts) per NEW refusal of a publish; a post that cannot be written never hides the refusal itself"""
    post = hub_coord.lanes(coord) / "posts" / "COUNT-ALARM.md"
    text = "ALARM [stage1_tally -> COORD, TABLE-AUTO] COUNT NOT PUBLISHED, the last published numbers stay: %s" % " ".join(str(err).split())[:600]
    try:
        last = post.read_text().splitlines()[-1:] if post.exists() else []
        if last and last[0].endswith(text):
            return False
        post.parent.mkdir(parents=True, exist_ok=True)
        with open(post, "a") as f:
            f.write("- %s %s\n" % (time.strftime("%Y-%m-%d %H:%M"), text))
        return True
    except OSError as e:
        print("stage1_tally: the refusal could not be posted: %s" % e, file=sys.stderr)
        return False


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tiers", required=True, help="routed_tier.py --write-tsv output")
    # PUBLISH-PATH-TRUTH 12-16: default=None on both, or an unpassed flag silently outranks the env
    # var (hub_coord.resolve / hub_coord.cache_path hold the precedence and the fail-closed gate).
    ap.add_argument("--cache", default=None, help="counter cache (default: $%s, else $HOME/.local/state/fleet-viz/release_tree_plan_cache.json)" % hub_coord.CACHE_ENV)
    ap.add_argument("--coord", default=None, help="coord tree to read ledgers from and write outputs to (default: $%s, else the hub %s)" % (hub_coord.COORD_ENV, hub_coord.HUB_COORD))
    a = ap.parse_args(argv)
    csv.field_size_limit(10 ** 9)
    coord = hub_coord.resolve(a.coord)                 # raises CoordError off the hub unless asked
    cache = hub_coord.cache_path(a.cache, default=str(Path.home() / ".local/state/fleet-viz/release_tree_plan_cache.json"))
    with open(a.tiers) as fh:
        items = list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))
    try:
        rows = write(items, cache, coord)
    except hub_coord.CoordError as e:                   # the last published numbers stay; COORD 12-24: say so at once, count_alarm only notices an old stamp after 90 minutes
        refusal_post(coord, e)
        raise
    if not rows:                                        # nothing published (counted unit left the plan, or inputs not committed): cron must see a failure, and no unpublished number is printed
        print("stage1_tally: nothing published (see the messages above)", file=sys.stderr)
        return 3
    print(summary_text(rows, time.strftime("%Y-%m-%d %H:%M")) + repair_ledger.summary_line(coord), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
