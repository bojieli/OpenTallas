#!/usr/bin/env python3
"""count_hourly.py -- refresh the release count and append lanes/SIGN-RATE.tsv each hour with no agent (FLOW-29, owner 11-04).

Why: in the limit 11-04 01:30-03:10 nothing rescanned, so SIGN-RATE has a gap from 00:36 to 03:30 and the first sign-off
back counted hours late.  Runs on the coord host, where the cache and the counter live, at :05, nice, by a timer
(systemd/count-hourly.timer).  COORD's own hourly refresh sits around :30 and the render timer at :40.

Each run: stop file -> nothing.  Cache younger than FRESH_S -> no scan (somebody just ran it), the row still goes in.
Otherwise release_tree_plan.py --force.  A scan that fails or leaves the cache unchanged appends no row and exits 1, so
systemctl and the journal show it; a gap in the file stays a true gap.  The row has the same shape as the hand rows, with
'auto' at the end; an hour already holding the same counts gets no new row.  Reads only; it credits nothing.
"""
import base64
import fcntl
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

tools = Path(__file__).resolve().parent
fleet_tools = tools.parent / "fleet"
sys.path.insert(0, str(fleet_tools if fleet_tools.is_dir() else tools))
from count_signoff import archive_record_counts, index_record


def _beside(name):
    """the module file next to this one, whatever another directory on sys.path (or an earlier import) calls by that name: the
    hub's flat coord/tools keeps an older merged_drc_gate for release_tree_plan"""
    import importlib.util
    spec = importlib.util.spec_from_file_location("counter_" + name, tools / (name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


merged_drc_gate = _beside("merged_drc_gate")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "explorer" / "tools"))
import record_meta  # noqa: E402
from signed_store import revoked_odb_shas
sys.path.insert(0, str(tools))
import hub_coord  # noqa: E402
# NOT _beside(): that loads a SECOND module object under its own name, so hub_coord.CoordError would be
# a different class here than in stage1_tally, and `except hub_coord.CoordError` in one would not catch
# the other's refusal -- a silent cross-module miss, found by this file's own test.  A plain import
# keeps one class; the assertion below keeps the stray-copy guarantee _beside was reached for, by
# DETECTING a wrong copy loudly instead of quietly sidestepping it.
if Path(hub_coord.__file__).resolve() != (tools / "hub_coord.py").resolve():
    raise ImportError("count_hourly loaded hub_coord from %s, not the copy beside it at %s: refusing to "
                      "resolve count ledgers through a module that is not the one in this tree"
                      % (hub_coord.__file__, tools / "hub_coord.py"))
import count_alias   # OWNER 12-01: one design counts once; retired types (coll_ucie) are never counted

HOME = Path.home()
# PUBLISH-PATH-TRUTH 12-16 (reviewer finding 1): this driver APPENDS THE HEADLINE lanes/SIGN-RATE.tsv
# and only afterwards calls routed_tier, so a gate that lives downstream never reaches the number this
# file publishes.  The default is the absolute hub, like every other tool in the publish path, and
# run() gates before it writes anything.  $COUNT_COORD still chooses the tree; it no longer excuses a
# tree that is not the hub (that needs COUNT_COORD_ALLOW_NONHUB=1, deliberately and separately).
COORD = Path(os.environ.get(hub_coord.COORD_ENV) or hub_coord.HUB_COORD)
CACHE = Path(os.environ.get("COUNT_CACHE", str(HOME / ".local/state/fleet-viz/release_tree_plan_cache.json")))
# COUNTER-FROM-TREE 12-24 (COORD): the default counter is release_tree_plan.py of THIS tree (tools/fleet beside tools/autopilot), not the flat
# ~/coord/tools copy: that copy was from Dec 16 (no WAIVED handling, an old merged_drc_gate beside it), so counter PRs merged and promoted since
# never took effect on the published count.  $COUNT_TOOL still overrides (a shadow comparison names its own copy).
COUNTER = os.environ.get("COUNT_TOOL", str((fleet_tools if (fleet_tools / "release_tree_plan.py").is_file() else tools) / "release_tree_plan.py"))
COMMIT = os.environ.get("COUNT_COMMIT", str(COORD / "bin" / "coord-commit.sh"))
STATE = Path(os.environ.get("COUNT_STATE", str(HOME / ".local/state/fleet-viz")))
RATE = "lanes/SIGN-RATE.tsv"
LEDGER = Path(os.environ.get("COUNT_LEDGER", str(HOME / ".local/state/ot-auto-export/ledger.json")))
FRESH_S = 30 * 60
SCAN_TIMEOUT_S = 25 * 60
LOCK_WAIT_S = int(os.environ.get("COUNT_LOCK_WAIT_S", str(25 * 60)))
DIES = (("s81", "s81"), ("s81_head", "head"), ("qwen_compute", "qc"), ("qwen_kvsys", "kv"), ("hbm", "hbm"))


VARIANT = re.compile(r"__(a\d+_\d{4}|legalrows_\d+)$")   # AUTO-EXPORT / re-sign name suffixes: the same type as the bare name, not a new unit
INDEX_DIES = {die for die, _ in DIES}


def load_element_alias(path=None):
    """(die, archived element) -> element from tools/autopilot/archive_element_alias.tsv (ARCHIVE-ALIAS-1124): an archived unit exported under a
    wrong element name maps to its real design; the append-only INDEX itself is never edited.  Missing / unreadable file -> {}."""
    p = path or os.path.join(os.path.dirname(os.path.abspath(__file__)), ".", "archive_element_alias.tsv")
    out = {}
    try:
        lines = open(p).read().splitlines()
    except OSError:
        return out
    for ln in lines[1:]:
        f = ln.split("\t")
        if len(f) >= 3 and f[0] and f[1] and f[2]:
            out[(f[0], f[1])] = f[2]
    return out




def _calendar_day(value):
    from datetime import date
    try:
        return date.fromisoformat(value) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) else None
    except ValueError:
        return None


def verified_sources(coord):
    """Optional, exact releases of private controls. The export reader applies withdrawals first.
    A database lift alone never releases a held record from the count."""
    import importlib.util
    path = tools.parent / "die_plan/codex_lift.py"
    if not path.is_file():
        return {}
    try:
        spec = importlib.util.spec_from_file_location("counter_codex_lift", path)
        reader = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(reader)
        ledger = Path(coord) / "lanes" / reader.LIFT_NAME
        raw = ledger.read_bytes()
        rows = reader.read_lift_file(ledger)
        if raw != ledger.read_bytes():
            return {}
        lines = raw.decode().splitlines()
    except (OSError, UnicodeError):
        return {}
    by_hash = {}
    for line in lines:
        if line.strip():
            by_hash.setdefault(line.split()[0].lower(), []).append(line)
    out = {}
    for db, row in (rows or {}).items():
        ref = row["ref"]
        if by_hash.get(db) != ["\t".join((db, row["unit"], ref))] or len(re.findall(r"WRITTEN\s+LIFT", ref, re.I)) != 1:
            continue
        if any(ref.count(k) != 1 for k in ("VERIFIED-RECORD=", "VERIFIED-SOURCE=", "VERIFIED-DIE=")):
            continue
        m = re.fullmatch(r"COORD (\d{4}-\d{2}-\d{2}) WRITTEN LIFT YES [^\t]*? VERIFIED-RECORD=([0-9a-f]{64}) "
                         r"VERIFIED-SOURCE=([\w.-]+):(/[\w./-]+/signoff\.json) VERIFIED-DIE=([\w.-]+)", ref)
        if not m or not row["unit"]:
            continue
        stamp, rid, host, so, die = m.groups()
        day = _calendar_day(stamp)
        if not day:
            continue
        if set(so.split("/")[1:]) & {"", ".", ".."}:
            continue
        out[die, row["unit"], rid, db] = (host, so), day
    return out


def dnc_held_units(coord, index_lines, ledger=None):
    """COORD ruling 11-29: the any-plan count honours lanes/COUNT-DO-NOT-COUNT.tsv HOLD rows, like the current-plan count.  -> the INDEX
    record ids that are held: a HOLD dir covers any copy of the record (signed-store aliases, the INDEX src, the export ledger entry).
    Nothing is deleted; a PENDING / CLEARED row holds nothing."""
    holds = []
    controls = {}
    releases = verified_sources(coord)
    sup = merged_drc_gate.superseded_holds(Path(coord) / merged_drc_gate.VERDICTS)      # VERDICTS already is "lanes/MERGED-DRC.tsv": it was read from <coord>/lanes/lanes/..., which never exists, so no hold was ever released
    try:
        for ln in (Path(coord) / "lanes" / "COUNT-DO-NOT-COUNT.tsv").read_text().splitlines():
            f = ln.split("\t")
            if "KNOWN-DEFECT[C-MERGED-DRC]" in ln and f[0].strip().rstrip("/") + "/" in sup:
                continue                    # COREGDS-R2: the LATEST merged-DRC verdict of that record is PASS
            if len(f) > 2 and merged_drc_gate.logic_released(f[2], Path(coord) / merged_drc_gate.VERDICTS):
                continue                    # COUNT-INTEG 12-05: a filled merged-DRC PASS ends a logic-empty evidence hold
            if not ln.startswith("#") and len(f) >= 2 and f[1].strip() == "HOLD" and ":" in f[0]:
                h, _, d = f[0].strip().partition(":")
                prefix = d.rstrip("/") + "/"
                stamp = _calendar_day(f[3]) if len(f) == 4 else None
                if d.startswith("/") and stamp and f[2].strip() in ("Codex private canary, never export", "private controls only"):
                    controls.setdefault(h, []).append((prefix, stamp))
                else:
                    holds.append((h, prefix))
    except OSError:
        return set()
    by_host = {}
    for h, d in holds:
        by_host.setdefault(h, []).append(d)
    units = {}
    try:
        doc = json.loads(Path(ledger or HOME / ".local/state/ot-auto-export/ledger.json").read_text()).get("units") or {}
        # SAME-ODB 12-05 (ECO-SHORT, COORD): one database can have several ledger units, one per record (auto_export SUPERSEDE-RECORD:
        # S81 gapped wing 7458e2d025a5 beside the not-SIGNED 2c87809913eb of ODB ee06d5df92cb).  A unit's sign-off directory is a place
        # of ITS record only: keyed by ODB alone, the last unit read gave every row of that database its directory, so the evidence
        # hold beside one record could hold (or release) the other by dict order.  A unit that names no record serves any row (legacy).
        units = {}
        for u in doc.values():
            if isinstance(u, dict) and u.get("odb_sha"):
                units.setdefault(u["odb_sha"], []).append((u.get("host"), u.get("signoff"), u.get("record")))
        for u in doc.values():      # OWNER 11-29: the export ledger's automatic defect field holds its unit
            if isinstance(u, dict) and u.get("known_defect") and u.get("host") and u.get("signoff"):
                by_host.setdefault(u["host"], []).append(os.path.dirname(u["signoff"]).rstrip("/") + "/")
    except (OSError, ValueError, AttributeError):
        pass
    indexed = merged_drc_gate.index_held(Path(coord) / "lanes" / "COUNT-DO-NOT-COUNT.tsv", Path(coord) / merged_drc_gate.VERDICTS)
    identity = set()      # INDEX:<die>/<element>/ holds that are not merged-DRC ones (those hold only the failing database, `indexed`)
    try:
        for ln in (Path(coord) / "lanes" / "COUNT-DO-NOT-COUNT.tsv").read_text().splitlines():
            f = ln.split("\t")
            if len(f) > 1 and f[1].strip() == "HOLD" and f[0].startswith("INDEX:") and "C-MERGED-DRC" not in ln:
                identity.add(f[0].strip().partition(":")[2].rstrip("/") + "/")
    except OSError:
        pass
    # ECO-SHORT 12-05 (COORD): HOLD rows also hold by the record id they name, geometry-defect rows by the database hash too
    rec_ids, odb_ids = merged_drc_gate.hold_identities(Path(coord) / "lanes" / "COUNT-DO-NOT-COUNT.tsv", sup)
    out = set()
    for ln in index_lines:
        f = ln.split("\t")
        if len(f) < 8:
            continue
        rid, places = f[3], []
        if "%s/%s/" % (f[0], f[1]) in by_host.get("INDEXROW", ()):      # COUNT-INTEG 12-05: this INDEX row only (its record also serves another name)
            out.add("INDEXROW:%s/%s" % (f[0], f[1]))
        if rid and (rid in indexed or f[7] in indexed):    # an INDEX:<die>/<element>/ hold: this record's own latest verdict is FAIL
            out.add(rid)
        if rid and (merged_drc_gate.id_match(rid, rec_ids) or merged_drc_gate.id_match(f[7], odb_ids)):
            out.add(rid)
        try:
            with gzip.open(Path(coord) / "signed-store" / "records" / rid[:2] / (rid + ".json.gz"), "rt") as fh:
                e = json.load(fh)
            places += [str(a).partition(":")[::2] for a in (e.get("aliases") or []) + [e.get("origin")] if a]
        except (OSError, EOFError, ValueError):
            pass
        places += [(h, so) for h, so, urec in units.get(f[7], ()) if h and so and (not urec or urec == rid)]
        m = re.search(r"(?:^|\s)([\w.-]+):(/\S+)", f[11] if len(f) > 11 else "")
        if m:
            places.append((m.group(1), m.group(2)))
        # Require the INDEX source itself, and apply the exception only to the identical
        # signed-store or ledger place. A different held alias still vetoes this record.
        allowed, lifted = releases.get((f[0], f[1], rid, f[7]), (None, None))
        # COORD 12-23 (ARCHIVE-SPACE's rows began "ARCHIVE-SPACE 12-23 ..." and two units fell back into the hold): the release is bound to the
        # record id and database sha (the `releases` key) and to the one verified host:path named in the src; the words before it do not matter
        if (not m or m.groups() != allowed or len(f) != 12
                or len(re.findall(r"(?:^|\s)[\w.-]+:/\S+", f[11])) != 1):
            allowed = None
        if (any(path.startswith(d) for h, path in places for d in by_host.get(h, ()))
                or any(path.startswith(d) and ((h, path) != allowed or stamp > lifted)
                       for h, path in places for d, stamp in controls.get(h, ()))):
            out.add(rid or "%s/%s" % (f[0], f[1]))      # a blank record id must never stand for every blank-id row
        if "%s/%s/" % (f[0], f[1]) in identity:      # COORD 11-29: a row with no host path is held by INDEX identity
            out.add(rid or "%s/%s" % (f[0], f[1]))
    return out


def revoked_index_units(coord, index_lines, ledger=None):
    """FFLIB-RETIME 12-03: lanes/COUNT-REVOKED.tsv rows keyed 'sha256:<6_final.v>' or '<scan_host>:<view dir>' must stop the any-plan
    (AGIdock INDEX) count too; revoked_odb_shas reads the 'odb:' keys only, so ten revoked records stayed counted (hd_serdes
    ce0645e8, a PHY rail defect, among them).  A row matches an INDEX record by name (element, variant base, record name / top) and
    netlist sha (signed-store entry, export ledger) or by a record place under the view dir (store aliases / origin, INDEX src,
    ledger).  -> {(die, element, record, odb sha)} to drop.  A netlist known to neither source cannot match: use an 'odb:' key."""
    revs = []
    for name, key in stop_rows(coord)[0]:
        if not key.startswith(("odb:", "odb_sha256:")):
            revs.append((name, key))
    if not revs:
        return set()
    units = {}
    try:
        doc = json.loads(Path(ledger or LEDGER).read_text()).get("units") or {}
        for u in doc.values():                      # one routed DB can have several ledger units, not all with file shas
            if isinstance(u, dict) and u.get("odb_sha"):
                units.setdefault(u["odb_sha"], []).append(u)
    except (OSError, ValueError, AttributeError):
        pass
    by_name = {}
    for name, key in revs:
        by_name.setdefault(name, []).append(key)
    out = set()
    for ln in index_lines:
        f = ln.split("\t")
        if len(f) < 8:
            continue
        e = {}
        if len(f[3]) == 64:
            try:
                with gzip.open(Path(coord) / "signed-store" / "records" / f[3][:2] / (f[3] + ".json.gz"), "rt") as fh:
                    e = json.load(fh)
            except (OSError, EOFError, ValueError):
                pass
        names = {f[1], VARIANT.sub("", f[1])}
        for v in (e.get("name"), e.get("top")):
            if isinstance(v, str) and v:
                names |= {v, v[3:] if v.startswith("dp_") else v}
        keys = [k for n in names for k in by_name.get(n, ())]
        if not keys:
            continue
        us = units.get(f[7]) or []
        nets = {e.get("netlist_sha")} | {(u.get("shas") or {}).get("6_final.v") for u in us}
        nets -= {None, ""}
        places = [str(a).partition(":")[::2] for a in (e.get("aliases") or []) + [e.get("origin")] if a]
        places += [(u["host"], u["signoff"]) for u in us if u.get("host") and u.get("signoff")]
        m = re.search(r"(?:^|\s)([\w.-]+):(/\S+)", f[11] if len(f) > 11 else "")
        if m:
            places.append((m.group(1), m.group(2)))
        for k in keys:
            if k.startswith("sha256:"):
                hit = k[7:] in nets
            else:
                h, _, d = k.partition(":")
                hit = bool(d) and any(ph == h and str(path).startswith(d.rstrip("/") + "/") for ph, path in places)
            if hit:
                out.add((f[0], f[1], f[3], f[7]))
                break
    return out


def row_record(listing, row):
    """the sign-off record of an INDEX row: the body by record id (hash-checked: listing blobs, then the tier cache), the listing's
    by-meta body or the signed store (count_signoff.index_record), last the file the row names ('meta:' blob).  None = unreadable."""
    rid, meta = row.get("record") or "", row.get("meta") or ""
    blobs = listing.get("agidock_record_blobs") or {}

    def parse(raw, check):
        if check and hashlib.sha256(raw).hexdigest() != rid:
            return None
        d = json.loads(raw)
        return d if isinstance(d, dict) else None
    try:
        if len(rid) == 64:
            if rid in blobs:
                d = parse(gzip.decompress(base64.b64decode(blobs[rid])), True)
                if d is not None:
                    return d
            cached = STATE / "tier_record_cache" / (rid + ".json.gz")
            if cached.exists():
                d = parse(gzip.decompress(cached.read_bytes()), True)
                if d is not None:
                    return d
    except (OSError, EOFError, ValueError):
        pass
    d = index_record(listing, row)
    if isinstance(d, dict):
        return d
    try:
        if "meta:" + meta in blobs:
            return parse(gzip.decompress(base64.b64decode(blobs["meta:" + meta])), False)
    except (OSError, EOFError, ValueError):
        pass
    return None


def index_record_counts(listing, row):
    """per-record re-judging: the row's measured record, replayed (count_signoff)"""
    return archive_record_counts(row_record(listing, row), re.search(r"\bR-MINIMAL\b", row.get("src") or "") is not None)


NOTREAL_TSV = "NOTREAL-MASTER.tsv"      # lanes/: time, host, odb, sha, why -- written by auto_export's drain for a database holding an OT_NOTREAL_* master


def notreal_shas(coord):
    """NOTREAL-GATE 12-22 (COORD): database shas named by lanes/NOTREAL-MASTER.tsv (4th column).  A placeholder database is never counted:
    index_row_states calls it revoked, stop_rows holds it as odb:<sha>.  A missing file = nothing was ever recorded."""
    out = set()
    try:
        for ln in (Path(coord) / "lanes" / NOTREAL_TSV).read_text().splitlines():
            f = ln.split("\t")
            if ln.strip() and not ln.startswith("#") and len(f) >= 4 and f[3].strip() not in ("", "-"):
                out.add(f[3].strip())
    except OSError:
        pass
    return out


def index_row_states(index_json, honour_holds=True):
    """-> (row dict, None when the row is a signed unit, else why not) for every AGIdock INDEX row"""
    try:
        a = json.loads(Path(index_json).read_text())
    except (OSError, ValueError):
        return
    lines = (a.get("agidock_index_tsv") or "").splitlines()
    if not lines:
        return
    head = lines[0].split("\t")
    revoked = revoked_odb_shas(COORD)
    notreal = notreal_shas(COORD)
    held = dnc_held_units(COORD, lines[1:]) if honour_holds else set()      # COORD ruling 11-29
    done = merged_drc_gate.load_gate_passed(COORD / merged_drc_gate.VERDICTS)     # OWNER 11-30; the latest verdict of the database wins; a COORD-allowlisted WAIVED row (owner ruling) passes the gate, never as a measured PASS
    gone = revoked_index_units(COORD, lines[1:])
    # "INDEX:<die>/<element>/" merged-DRC holds name no host directory: resolved to the ODBs measured FAIL under them
    indexed = merged_drc_gate.index_held(Path(COORD) / "lanes" / "COUNT-DO-NOT-COUNT.tsv",
                                         Path(COORD) / merged_drc_gate.VERDICTS) if honour_holds else set()

    def why(row):
        rid = row.get("record") or ""
        if row.get("die") not in INDEX_DIES:
            return "die not counted"
        if not row.get("status", "").startswith(("ARCHIVED", "RTX-FULL-AGI-META")):
            return "not an archived export"
        if row.get("sha256") in notreal:
            return "placeholder database (OT_NOTREAL_* master, NOTREAL-MASTER.tsv)"
        if row.get("sha256") in revoked or (row.get("die"), row.get("element"), row.get("record"), row.get("sha256")) in gone:
            return "revoked (COUNT-REVOKED)"
        if ((rid or "%s/%s" % (row.get("die"), row.get("element"))) in held
                or "INDEXROW:%s/%s" % (row.get("die"), row.get("element")) in held
                or row.get("sha256") in indexed or (rid and rid in indexed)):
            return "held (COUNT-DO-NOT-COUNT / known defect)"
        src = row.get("src") or ""
        if "TIER-ROUTED[" in src and "NOT signed off" in src:
            return "stage-1 routed export of a NOT SIGNED record"
        record = row_record(a, row)
        # a listing whose body fetch failed (no agidock_record_blobs) falls back to the declared R-MINIMAL rule, never drops all
        if record is None and a.get("agidock_record_blobs"):
            return "no readable sign-off record"
        if record is not None and record_meta.child_macro_credit(row.get("element"), row.get("src"), record.get("name")):
            return "record is of a child landing macro, not of this unit"
        if not index_record_counts(a, row):
            return "record re-judged: not signed"
        if merged_drc_gate.mgd_needed(record) and not merged_drc_gate.passed((row.get("sha256"), row.get("record")), done):
            return "merged-layout DRC pass missing (latest verdict of this database)"
        return None
    for ln in lines[1:]:
        row = dict(zip(head, ln.split("\t")))
        yield row, why(row)


def archived_index_rows(index_json, honour_holds=True):
    return (row for row, reason in index_row_states(index_json, honour_holds) if reason is None)


def index_rows(index_json, honour_holds=True):
    """-> [(die, element, kind)] of the eligible archived AGIdock rows."""
    return [(r["die"], r["element"], r["kind"]) for r in archived_index_rows(index_json, honour_holds)]


def index_units(index_json):
    """-> exact archive evidence for the eligible archived AGIdock rows."""
    return [dict(die=r["die"], element=r["element"], kind=r["kind"],
                 odb_sha=r["sha256"], src=r.get("src", ""), record=r.get("record", ""))
            for r in archived_index_rows(index_json)]


def ledger_by_odb(path):
    """AUTO-EXPORT ledger (~/.local/state/ot-auto-export/ledger.json) -> {odb sha256: (scan host, signoff.json path, 6_final.v sha256)}"""
    try:
        units = json.loads(Path(path).read_text()).get("units") or {}
    except (OSError, ValueError, AttributeError):
        return {}
    out = {}
    for key, u in units.items():
        if not isinstance(u, dict) or u.get("state") != "done" or not u.get("odb_sha"):
            continue
        val = (u.get("host") or key.partition(":")[0], u.get("signoff") or "", (u.get("shas") or {}).get("6_final.v") or "")
        if u.get("record"):
            out[u["odb_sha"] + "#" + u["record"]] = val       # SAME-ODB 12-05: the unit of this record (see ledger_unit)
            out.setdefault(u["odb_sha"], val)
        else:
            out[u["odb_sha"]] = val
    return out


def ledger_unit(ledger, unit):
    """the ledger entry of an archived unit: its own record's when the ledger knows that record, else the database's; when the ledger
    holds this database only under OTHER records, the directory is not this record's (netlist sha kept: same bytes, same netlist)"""
    odb, rec = unit.get("odb_sha") or "", unit.get("record") or ""
    if rec and odb + "#" + rec in ledger:
        return ledger[odb + "#" + rec]
    host, signoff, vsha = ledger.get(odb, ("", "", ""))
    if rec and any(k.startswith(odb + "#") for k in ledger):
        return "", "", vsha
    return host, signoff, vsha


def stop_rows(coord):
    """COUNT-REVOKED rows (name, key) and COUNT-DO-NOT-COUNT HOLD dirs, read like release_tree_plan.revoked_rows / split_dnc"""
    rev, hold = [], []
    try:
        for ln in (Path(coord) / "lanes" / "COUNT-REVOKED.tsv").read_text().splitlines():
            f = [x.strip() for x in ln.split("\t")]
            if ln.strip() and not ln.startswith("#") and len(f) >= 3 and f[1] and f[2]:
                rev.append((f[1], f[2]))
    except OSError:
        pass
    sup = merged_drc_gate.superseded_holds(Path(coord) / merged_drc_gate.VERDICTS)      # VERDICTS already is "lanes/MERGED-DRC.tsv": it was read from <coord>/lanes/lanes/..., which never exists, so no hold was ever released
    try:
        for ln in (Path(coord) / "lanes" / "COUNT-DO-NOT-COUNT.tsv").read_text().splitlines():
            f = ln.split("\t")
            if "KNOWN-DEFECT[C-MERGED-DRC]" in ln and f[0].strip().rstrip("/") + "/" in sup:
                continue
            if not ln.startswith("#") and len(f) >= 2 and f[1].strip() == "HOLD":
                hold.append(f[0].strip())
    except OSError:
        pass
    hold += ["odb:" + x for x in sorted(notreal_shas(coord))]                      # NOTREAL-GATE 12-22: a placeholder database is held like a revoked one
    hold += ["odb:" + x for x in sorted(merged_drc_gate.index_held(Path(coord) / "lanes" / "COUNT-DO-NOT-COUNT.tsv",
                                                                  Path(coord) / merged_drc_gate.VERDICTS))]
    return rev, hold


DIGEST_NAME = re.compile(r"__(?:cl|pv)[0-9a-f]{8,10}$")   # the type name carries its plan block digest, so the name IS the current block


def credit_archived(cache, units, ledger, rev, hold, alias=None):
    """COUNT-PRIVATE-1124 (flow review #3): a sign-off from a private kit or lane dir reaches the count only through the AGIdock INDEX
    (AUTO-EXPORT ledger), never through the wave scan, so even an EQUIVALENT one stayed 'deferred' until someone wrote a COUNT-CREDIT row
    (sle_st_b_v2 pv41c959f3, slw_fe_v1 cl08d14f0d).  An archived unit whose name (alias, VARIANT, module -> type) is a current-plan TYPE
    whose name carries its block digest, not yet signed there, and not stopped by COUNT-REVOKED (name + 6_final.v sha or host:dir) or a
    COUNT-DO-NOT-COUNT HOLD dir, is credited as a signed type of that plan, once per type.  A unit with no ledger entry is credited only
    when no COUNT-REVOKED row names its type (its netlist is unknown).  -> (cache copy, [(die, type, src)])"""
    alias = load_element_alias() if alias is None else alias
    cache = json.loads(json.dumps(cache))
    owner = {}
    for e in (cache.get("plans") or {}).values():
        # a tile-composed (provisional) type is not signed: a record of its own (an assembled routed block) still credits it
        signed = (set(e.get("signed_types") or {}) | set(e.get("signed_cores") or {}) | set(e.get("signed_designs") or {})) - provisional(e)
        for t, m in (e.get("plan_types") or {}).items():
            owner[(e.get("die"), t)] = (e, signed)
            if m and m != t:
                owner.setdefault((e.get("die"), "\0mod\0" + m), (e, t))
    credited = []
    for u in units:
        die, el = u["die"], alias.get((u["die"], u["element"]), u["element"])
        base = VARIANT.sub("", el)
        for cand in (el, base):
            m = owner.get((die, "\0mod\0" + cand))
            if m:
                base = m[1]
                break
        else:
            base = el if (die, el) in owner else base
        hit = owner.get((die, base))
        if not hit or not DIGEST_NAME.search(base) or base in hit[1]:
            continue
        host, signoff, vsha = ledger_unit(ledger, u)
        # the INDEX src names the record as <host>:<path> (AUTO-EXPORT) even when the ledger has no entry (hand export)
        m = re.search(r"(?:^|\s)([\w.-]+):(/\S+)", u.get("src") or "")
        places = {(host, signoff)} | ({(m.group(1), m.group(2))} if m else set())
        names = {el, base, u["element"]}
        stop = False
        for name, key in rev:
            if name not in names:
                continue
            if key.startswith(("odb:", "odb_sha256:")):
                # RELEC-R2 11-24: a NO-NETLIST row may name the routed ODB sha
                stop = stop or key.partition(":")[2] == (u.get("odb_sha") or "")
            elif not vsha:
                stop = True                      # netlist unknown: any revoked row of the type keeps it out
            elif key.startswith("sha256:"):
                stop = stop or key[7:] == vsha
            else:
                h, _, d = key.partition(":")
                stop = stop or any(h == hh and pp.startswith(d.rstrip("/") + "/") for hh, pp in places if pp)
        for k in hold:
            h, _, d = k.partition(":")
            if h == "odb":
                stop = stop or d == u.get("odb_sha")
                continue
            stop = stop or (bool(signoff) and h == host and signoff.startswith(d.rstrip("/") + "/"))
        if stop:
            continue
        e, signed = hit
        e.setdefault("signed_types", {})[base] = ["INDEX-CREDIT " + (u.get("src") or "")[:300]]
        signed.add(base)
        credited.append((die, base, u.get("src") or ""))
        (hit[0].get("abutment_credited") or {}).pop(base, None)     # its own record: no longer provisional
    return cache, credited


def any_plan_members(cache, rows):
    """archived (AGIdock INDEX) units that the current plan's signed set does not hold, split (COORD r711 correction 11-18):
    deferred = name or VARIANT-stripped name is a type / type module / hard core of that die's current plan that is NOT signed there;
    retired  = no current-plan name at all (never to be re-signed).  Each bucket maps (die, name) to the archived kinds.
    A unit archived under a plan MODULE name is that type; aliases count once; owner-retired types never count."""
    plan_k, signed_k, mod_t = {}, {}, {}
    for e in (cache.get("plans") or {}).values():
        k = plan_k.setdefault(e.get("die"), set())
        sk = signed_k.setdefault(e.get("die"), set())
        for t, m in (e.get("plan_types") or {}).items():
            k.add(t); k.add(m)
            if m and m != t:
                mod_t.setdefault((e.get("die"), m), []).append(t)
        for x in (e.get("hard_cores") or []):
            k.add(x)
        for x in list(e.get("signed_types") or {}) + list(e.get("signed_cores") or {}) + list(e.get("signed_designs") or {}):
            sk.add(x)
        sk.update(e.get("abutment_tiles") or [])      # OWNER 12-03: an abutted type counts once; its tiles are not units of their own
    dfr, ret = {}, {}
    element_alias = load_element_alias()
    alias, gone = count_alias.aliases(), count_alias.retired()
    for die, el, kind in rows:
        el = element_alias.get((die, el), el)
        base = VARIANT.sub("", el)
        if count_alias.retired_element(die, base, gone):      # OWNER 12-01: retired type, never counted
            continue
        if (die, base) in alias:                              # OWNER 12-01: one design counts once
            el = base = alias[die, base]
        sk, pk = signed_k.get(die, set()), plan_k.get(die, set())
        types = mod_t.get((die, el), []) or mod_t.get((die, base), [])
        if el in sk or base in sk or any(t in sk for t in types):
            continue
        if len(types) == 1:
            el = base = types[0]
        bucket = dfr if (el in pk or base in pk) else ret
        bucket.setdefault((die, base), set()).add(kind)
    return {"defer": dfr, "retired": ret}


def any_plan_extra(cache, rows, by_die=False):
    """-> number of any_plan_members, or with by_die {"defer": {short: n}, "retired": {short: n}}"""
    members = any_plan_members(cache, rows)
    if not by_die:
        return len(members["defer"]) + len(members["retired"])
    short = dict(DIES)
    out = {"defer": {}, "retired": {}}
    for key in out:
        for die, _ in members[key]:
            n = short.get(die, die)
            out[key][n] = out[key].get(n, 0) + 1
    return out


def explorer_source_refs(refs):
    """Native signoff paths already selected by the counter for this exact design."""
    return sorted({ref.split(maxsplit=1)[0] for ref in refs or ()
                   if isinstance(ref, str) and re.match(r"^[A-Za-z0-9_.-]+:/\S+/signoff\.json(?:\s|$)", ref)})


def explorer_census(cache, rows):
    """Export the stock census and exact eligible identities for Explorer."""
    dies = {die: dict(current=[], deferred=[], retired=[], provisional=[]) for die, _ in DIES}
    for plan in (cache.get("plans") or {}).values():
        die = plan.get("die")
        if die not in dies:
            continue
        current = dies[die]["current"]
        modules = plan.get("plan_types") or {}
        designs = plan.get("designs") or {}
        composed = plan.get("abutment_credited") or {}
        current.extend(dict(key=name, level="type", name=name, module=modules.get(name), source_refs=explorer_source_refs(refs))
                       for name, refs in (plan.get("signed_types") or {}).items() if name not in composed)
        dies[die]["provisional"].extend(dict(key=name, level="type", name=name, module=modules.get(name), source_refs=explorer_source_refs(refs),
                                             composition="provisional (tile-composed): not counted", tiles=composed[name])
                                        for name, refs in composed.items())
        current.extend(dict(key=key, level="core", name=(designs.get(key) or {}).get("module") or key.split("#", 1)[0],
                            source_refs=explorer_source_refs(refs))
                       for key, refs in (plan.get("signed_designs") or {}).items())
    members = any_plan_members(cache, rows)
    for bucket, source in (("deferred", "defer"), ("retired", "retired")):
        for (die, name), kinds in sorted(members[source].items()):
            dies[die][bucket].append(dict(key=name, name=name, kinds=sorted(kinds)))
    totals = dict(current=0, deferred=0, retired=0, provisional=0, any=0, tile_composed=0)
    for entry in dies.values():
        summary = {k: len(v) for k, v in entry.items()}
        summary["any"] = summary["current"] + summary["deferred"] + summary["retired"]
        summary["tile_composed"] = summary["provisional"]          # OWNER 12-07: outside current and any
        entry["summary"] = summary
        for k, value in summary.items():
            totals[k] += value
    return dict(schema="opentallas.signoff_census.v1", generated=cache.get("generated"), summary=totals, dies=dies)


def provisional(e):
    """types of a plan entry credited only BY TILE COMPOSITION (release_tree_plan.abutment_credit -> abutment_credited)"""
    return set(e.get("abutment_credited") or {})          # the counter keeps them out of signed_types; an older cache still lists them there


def composed_by_die(cache):
    """OWNER 12-07 (supersedes the 12-06 rule): tile-composed types are PROVISIONAL until an assembled routed block exists.  They are NOT in
    the signed totals; this is their separate line, {die short name: n}."""
    short = dict(DIES)
    out = {}
    for e in (cache.get("plans") or {}).values():
        n = len(provisional(e))
        if n:
            name = short.get(e.get("die"), e.get("die"))
            out[name] = out.get(name, 0) + n
    return out


def under_review(cache):
    """COORD 12-24: counted units the counter does not count this run and no acknowledgement row (lanes/COUNT-DROP-ACK.tsv) frees yet: they STAY in the number,
    -> [(plan, kind, name, since, reason)]"""
    out = []
    for plan, kinds in sorted((cache.get("count_under_review") or {}).items()):
        for kind, units in sorted(kinds.items()):
            for name, u in sorted(units.items()):
                out.append((plan, kind, name, u.get("since") or "", u.get("reason") or ""))
    return out


def rate_row(cache, stamp, extra=0):
    """'YYYY-MM-DD HH:MM total s81=37 head=4+5t ... any=NNN auto'.  total = designs + directly signed types per die that MATCH THE CURRENT PLAN
    (the counter matches type names against the counted plan and keeps a renamed type whose plan block digest is unchanged, the same
    real-inputs test as WAVE-FLOW-R2 row_inputs_unchanged).  any=N adds the signed modules whose records exist but whose pins/outline no longer
    match a current plan design (design_unmatched): signed on some plan.  COORD r711 11-18: both numbers on every run and in every row."""
    by = extra if isinstance(extra, dict) else {}
    extra = sum(sum(v.values()) for v in by.values()) if isinstance(extra, dict) else extra
    total, any_extra, parts = 0, extra, []
    for die, short in DIES:
        d = t = 0
        for e in (cache.get("plans") or {}).values():
            if e.get("die") == die:
                d += len(e.get("signed_designs") or {})
                t += len(set(e.get("signed_types") or {}) - provisional(e))
        total += d + t
        parts.append("%s=%d%s" % (short, d, "+%dt" % t if t else ""))
    comp = composed_by_die(cache)
    cstr = (" provisional=" + ",".join("%s:%d" % (k, v) for k, v in comp.items() if v)) if any(comp.values()) else ""
    dfr = "".join(" %s=%s" % (key, ",".join("%s:%d" % (k, v) for k, v in sorted((by.get(src) or {}).items()) if v))
                  for key, src in (("defer", "defer"), ("retired", "retired")) if any((by.get(src) or {}).values()))
    nrev = len(under_review(cache))
    rstr = " review=%d" % nrev if nrev else ""
    return "%s %d %s any=%d%s%s%s auto" % (stamp, total, " ".join(parts), total + any_extra, cstr, dfr, rstr)


def headline(row):
    """COORD r711: 'signed any plan 450 | current plan 395 | deferred re-sign K (s81 n, ..) | retired-plan N (qc n, ..)' from a SIGN-RATE row.
    deferred re-sign = archived on an older block, name still in the current plan, not signed there; retired-plan = old-plan units never re-signed"""
    m = re.match(r"^\S+ \S+\s+(\d+)\s", row or "")
    a = re.search(r"\bany=(\d+)", row or "")
    if not m:
        return ""
    cur = int(m.group(1))
    anyn = int(a.group(1)) if a else cur

    def part(key):
        d = re.search(r"\b%s=(\S+)" % key, row or "")
        items = [x.split(":") for x in d.group(1).split(",")] if d else []
        n = sum(int(v) for _, v in items)
        return n, (" (%s)" % ", ".join("%s %s" % (k, v) for k, v in items) if items else "")
    kd, dt = part("defer")
    nr, rt = part("retired")
    nc, ct = part("provisional")
    prov = "" if not nc else " | provisional tile-composed %d%s, not counted" % (nc, ct)
    rv = re.search(r"\breview=(\d+)", row or "")
    rev = ", of which %d under review" % int(rv.group(1)) if rv else ""
    return "signed %d%s (current plan; no any-plan total is published, R55 F6) | deferred re-sign %d%s | retired-plan %d%s%s" % (cur, rev, kd, dt, nr, rt, prov)


TIER_RATE = "lanes/ROUTED-TIER-RATE.tsv"


def tier_report(idx, stamp, coord=None):
    """TIER-ROUTED 12-06 (OWNER): tier rows per die and the stage-1 tally beside, never inside, the SIGN-RATE row (routed_tier.py
    --rate-row), then one tile-composed row per die.  -> the summary line; any failure -> None (the count row is already written)."""
    coord = Path(coord or COORD)
    try:
        r = subprocess.run([sys.executable, "-I", str(tools / "routed_tier.py"), "--coord", str(coord), "--rate-row", stamp,
                            "--index", str(idx), "--cache", str(CACHE), "--write-unverified", str(coord / "lanes" / "ROUTED-UNVERIFIED.tsv")],
                           capture_output=True, text=True, timeout=900)
        if r.returncode:
            raise RuntimeError("rc %d: %s" % (r.returncode, r.stderr[-300:]))
        comp = composed_by_die(read_cache())
        with open(coord / TIER_RATE, "a") as f:
            for _die, short in DIES:
                f.write("%s %s provisional_tile_composed=%d (tile-composed, no assembled routed block: NOT counted as signed off or stage 1)\n"
                        % (stamp, short, comp.get(short, 0)))
        return (r.stdout.splitlines() or [None])[0]
    except hub_coord.CoordError:    # PUBLISH-PATH-TRUTH 12-16: a refusal to publish is not a report
        raise                       # that can be "skipped" -- swallowing it here is how the gate was
                                    # reported as working while the headline row was already written
    except Exception as e:  # noqa: BLE001 - reporting only, never blocks the count
        print("count_hourly: tier report skipped: %s" % e, file=sys.stderr)
        return None


def counts_of(row):
    return re.sub(r"\s+auto\s*$", "", row.split(" ", 2)[2]) if row.count(" ") >= 2 else ""


DROP_FRAC = 0.85


def last_total(text):
    for r in reversed((text or "").splitlines()):
        m = re.match(r"^\d{4}-\d\d-\d\d \d\d:\d\d\s+(\d+)\s+s81=", r)
        if m:
            return int(m.group(1))
    return 0


def same_hour_same_counts(text, row):
    hour = row[:13]
    return any(r.startswith(hour) and counts_of(r) == counts_of(row) for r in (text or "").splitlines())


def read_cache():
    return json.loads(CACHE.read_text())


def hold_problems(coord, index_json):
    """-> why the hold list cannot be trusted (unreadable, or an identity hold naming nothing the count knows)"""
    known = {p.name.partition(".")[0] for p in (Path(coord) / "signed-store" / "records").glob("*/*.json.gz")}
    try:
        for ln in (json.loads(Path(index_json).read_text()).get("agidock_index_tsv") or "").splitlines()[1:]:
            known.update(x for x in ln.split("\t") if len(x) == 64)
    except (OSError, ValueError):
        pass
    return merged_drc_gate.check_holds(Path(coord) / "lanes" / "COUNT-DO-NOT-COUNT.tsv", known)


def split_hold_problems(problems):
    """COORD 12-08: -> (blocking, unmatched).  A hold row that matches nothing (a record not ingested yet, or a typo) is reported,
    it does not stop the count: 12-08 two such rows stopped every row and tally for half an hour."""
    unmatched = [p for p in problems if p.startswith("hold matches nothing: ")]
    return [p for p in problems if p not in unmatched], unmatched


def report_unmatched_holds(coord, unmatched):
    """lanes/HOLD-PROBLEMS.tsv: the hold rows whose author must check the id (rewritten every run, empty when all match)"""
    try:
        (Path(coord) / "lanes" / "HOLD-PROBLEMS.tsv").write_text("# hold rows that match no record or database: check the id\n"
                                                                 + "".join(p + "\n" for p in unmatched))
    except OSError:
        pass
    if unmatched:
        print("count_hourly: WARNING %d hold row(s) match nothing (lanes/HOLD-PROBLEMS.tsv): %s" % (len(unmatched), "; ".join(unmatched[:5])), file=sys.stderr)


def _take_lock(lock, wait_s=None, step_s=10):
    """-> True once the lock is ours; retries a held lock for wait_s seconds"""
    end = time.monotonic() + (LOCK_WAIT_S if wait_s is None else wait_s)
    while True:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return True
        except OSError:
            if time.monotonic() >= end:
                return False
            time.sleep(step_s)


def _sha12(path):
    try:
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:12]
    except OSError:
        return "unreadable"


def counter_identity(counter=None):
    """-> (log line, [problem]): path + sha of the counter file and of the merged_drc_gate it will load (release_tree_plan._mdrc_gate looks BESIDE itself
    first, then ../autopilot), and the problems: a gate or other sibling that is not the one of this tree.  A flat copy of the counter whose sibling gate is
    older reads WAIVED rows as nothing and counts without noticing; this makes that loud."""
    c = Path(counter or COUNTER).resolve()
    here = c.parent
    gate = next((q for q in (here / "merged_drc_gate.py", here.parent / "autopilot" / "merged_drc_gate.py") if q.is_file()), None)
    mine = (tools / "merged_drc_gate.py").resolve()
    problems = []
    if gate is None:
        problems.append("the counter %s finds no merged_drc_gate.py beside it or in ../autopilot" % c)
    elif _sha12(gate) != _sha12(mine):
        problems.append("the counter %s would load merged_drc_gate %s (sha12 %s), not the one of this tree %s (sha12 %s)" % (c, gate.resolve(), _sha12(gate), mine, _sha12(mine)))
    if here != fleet_tools.resolve() and here != tools.resolve():
        for q in sorted(here.glob("*.py")):
            t = tools / q.name
            if q.name.startswith("test_") or q.resolve() == c or q.name == "merged_drc_gate.py" or not t.is_file():
                continue
            if _sha12(q) != _sha12(t):
                problems.append("sibling %s (sha12 %s) differs from this tree's %s (sha12 %s)" % (q, _sha12(q), t, _sha12(t)))
    line = "count_hourly: counter %s sha12 %s, gate %s sha12 %s" % (c, _sha12(c), gate.resolve() if gate else "none", _sha12(gate) if gate else "-")
    return line, problems


def run(now=None, scan=None, commit=None, force=None):
    """-> process exit code"""
    given_now = now
    now = now or time.time()
    if (STATE / "count_hourly.stop").exists():
        print("count_hourly: stop file, nothing done")
        return 0
    # PUBLISH-PATH-TRUTH 12-16 (reviewer finding 1+2): BEFORE anything is written or scanned.  This
    # driver appends the headline SIGN-RATE row itself and calls routed_tier only afterwards, so a
    # gate further down the chain can never reach the number published here, and a refusal raised
    # down there arrives with the row already on disk.  Raising here means no row, no scan, no
    # partial write -- absent rather than wrong, which is the whole trade.
    hub_coord.resolve(str(COORD))
    for note in hub_coord.check_ledgers(COORD):
        print("count_hourly: %s" % note, file=sys.stderr)
    STATE.mkdir(parents=True, exist_ok=True)
    lock = open(STATE / "count_hourly.lock", "w")
    if not _take_lock(lock):                              # 12-08: the 06:05 tick met a held lock and skipped its hour with rc 0
        print("count_hourly: another run still holds the lock after %d s, no row" % LOCK_WAIT_S, file=sys.stderr)
        return 75
    now = given_now or time.time()                       # after a lock wait the row carries the time of this run
    before = None
    try:
        before = float(read_cache().get("generated") or 0)
    except (OSError, ValueError) as e:
        print("count_hourly: cache unreadable before the scan: %s" % e)
    if force is None:
        force = "--force" in sys.argv[1:]   # COUNT-DIAG-1118: --force used to be ignored, a cache under 30 min old was read as is
    ident, foreign = counter_identity()
    print(ident)                                      # the counter that produced (or would produce) the published count: path + sha
    if foreign and os.environ.get("COUNT_ALLOW_FOREIGN_SIBLINGS") != "1":
        for f in foreign:
            print("count_hourly: FOREIGN SIBLING: " + f, file=sys.stderr)
        print("count_hourly: the counter would run with files of another tree: no scan, no row (COUNT_ALLOW_FOREIGN_SIBLINGS=1 only for a deliberate shadow comparison)", file=sys.stderr)
        return 2
    for f in foreign:
        print("count_hourly: FOREIGN SIBLING (allowed by COUNT_ALLOW_FOREIGN_SIBLINGS=1): " + f, file=sys.stderr)
    if force or before is None or now - before >= FRESH_S:
        rc = (scan or _scan)()
        if rc:
            print("count_hourly: scan rc %s, no row" % rc, file=sys.stderr)
            return 1
    try:
        cache = read_cache()
    except (OSError, ValueError) as e:
        print("count_hourly: cache unreadable: %s, no row" % e, file=sys.stderr)
        return 1
    if now - float(cache.get("generated") or 0) >= FRESH_S:
        print("count_hourly: cache still %d min old after the scan, no row" % ((now - float(cache.get("generated") or 0)) / 60), file=sys.stderr)
        return 1
    idx = CACHE.with_name("agidock_archive_index.json")
    bad, unmatched = split_hold_problems(hold_problems(COORD, idx))
    report_unmatched_holds(COORD, unmatched)
    if bad:                                           # R22 12-08: fail closed on a hold list that cannot be read
        print("count_hourly: %s: no row" % "; ".join(bad[:5]), file=sys.stderr)
        return 1
    # INDEX-CREDIT (main only before the unification; the live hub never ran it) moves the CURRENT-PLAN count: off until decided
    if os.environ.get("COUNT_INDEX_CREDIT") == "1":
        rev, hold = stop_rows(COORD)
        cache, credited = credit_archived(cache, index_units(idx), ledger_by_odb(LEDGER), rev, hold)
        for die, t, src in credited:
            print("count_hourly: INDEX-CREDIT %s/%s (%s)" % (die, t, src[:160]))
    row = rate_row(cache, time.strftime("%Y-%m-%d %H:%M", time.localtime(now)), any_plan_extra(cache, index_rows(idx), by_die=True))
    for plan, kind, name, since, why in under_review(cache):           # COORD 12-24: each unit under review, with its date and reason
        print("count_hourly: UNDER REVIEW (counted, awaiting an acknowledgement row in lanes/COUNT-DROP-ACK.tsv) %s %s %s since %s: %s" % (plan, kind, name, since, why[:160]))
    p = COORD / RATE
    last = last_total(p.read_text() if p.exists() else "")
    total = int(row.split(" ")[2])
    if last and total < DROP_FRAC * last:
        print("count_hourly: total %d is more than %d%% under the last row %d: a degraded scan, no row (cache generated %s)"
              % (total, round((1 - DROP_FRAC) * 100), last, time.strftime("%H:%M:%S", time.localtime(float(cache.get("generated") or 0)))), file=sys.stderr)
        print(row)
        return 1
    if same_hour_same_counts(p.read_text() if p.exists() else "", row):
        print("count_hourly: this hour already holds these counts: " + row)
        print("count_hourly: " + headline(row))             # WAVE-PILOT-FIX 11-19: the summary line also on a repeat run (it ended at the 'already holds' line, which read as a crash)
        return 0
    with open(p, "a") as f:
        f.write(row + "\n")
    print(row)
    print("count_hourly: " + headline(row))
    t = tier_report(idx, row[:16])
    if t:
        print("count_hourly: tiers (separate from the headline): " + t)
        subprocess.run([str(COMMIT), "count hourly tiers (auto)", TIER_RATE], timeout=280, capture_output=True, text=True) if os.access(COMMIT, os.X_OK) else None
    return (commit or _commit)()


def _scan():
    try:
        return subprocess.run([sys.executable, COUNTER, "--force"], cwd=str(COORD), timeout=SCAN_TIMEOUT_S,
                              stdout=subprocess.DEVNULL).returncode
    except subprocess.TimeoutExpired:
        return 124


def _commit():
    """a lost race on coord/state leaves the row in the tree; the next hour's commit carries it"""
    try:
        r = subprocess.run([COMMIT, "count hourly (auto)", RATE], timeout=280, capture_output=True, text=True)
    except subprocess.TimeoutExpired:
        print("count_hourly: coord-commit timed out; the row is in the tree for the next commit", file=sys.stderr)
        return 1
    if r.returncode:
        print("count_hourly: coord-commit rc %d: %s" % (r.returncode, r.stderr[-300:]), file=sys.stderr)
    return r.returncode


if __name__ == "__main__":
    if sys.argv[1:] == ["--explorer-json"]:
        archive = CACHE.with_name("agidock_archive_index.json")
        if not archive.is_file():
            sys.exit("count_hourly: archive index is missing")
        print(json.dumps(explorer_census(read_cache(), index_rows(archive)), separators=(",", ":")))
    else:
        sys.exit(run())
