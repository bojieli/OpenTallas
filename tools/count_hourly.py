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

sys.path.insert(0, str(Path(__file__).resolve().parent))
from signed_store import revoked_odb_shas

HOME = Path.home()
COORD = Path(os.environ.get("COUNT_COORD", str(HOME / "coord")))
CACHE = Path(os.environ.get("COUNT_CACHE", str(HOME / ".local/state/fleet-viz/release_tree_plan_cache.json")))
COUNTER = os.environ.get("COUNT_TOOL", str(COORD / "tools" / "release_tree_plan.py"))
COMMIT = os.environ.get("COUNT_COMMIT", str(COORD / "bin" / "coord-commit.sh"))
STATE = Path(os.environ.get("COUNT_STATE", str(HOME / ".local/state/fleet-viz")))
RATE = "lanes/SIGN-RATE.tsv"
FRESH_S = 30 * 60
SCAN_TIMEOUT_S = 25 * 60
DIES = (("s81", "s81"), ("s81_head", "head"), ("qwen_compute", "qc"), ("qwen_kvsys", "kv"), ("hbm", "hbm"))


VARIANT = re.compile(r"__(a\d+_\d{4}|legalrows_\d+)$")   # AUTO-EXPORT / re-sign name suffixes: the same type as the bare name, not a new unit
INDEX_DIES = {die for die, _ in DIES}


def _mdrc():
    import importlib.util
    spec = importlib.util.spec_from_file_location('merged_drc_gate', Path(__file__).resolve().parent / 'merged_drc_gate.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m
merged_drc_gate = _mdrc()


def _count_alias():
    import importlib.util
    spec = importlib.util.spec_from_file_location('count_alias', Path(__file__).resolve().parent / 'count_alias.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m
count_alias = _count_alias()


def row_record(listing, f):
    """the sign-off record of INDEX row f: the listing's by-meta body, the record body by id (hash-checked) or by the file the row
    names (listing['agidock_record_blobs']), the tier report's verified cache, the signed store.  None = unreadable."""
    meta, rid = f[9] if len(f) > 9 else "", f[3]
    for key in ("agidock_count_signoffs", "agidock_signoffs"):
        rec = (listing.get(key) or {}).get(meta)
        if isinstance(rec, dict):
            return rec
    blobs = listing.get("agidock_record_blobs") or {}
    raws = []
    try:
        for k in (rid, "meta:" + meta):
            if k in blobs:
                raw = gzip.decompress(base64.b64decode(blobs[k]))
                if k != rid or hashlib.sha256(raw).hexdigest() == rid:
                    raws.append(raw)
        if len(rid) == 64:
            p = STATE / "tier_record_cache" / (rid + ".json.gz")
            if p.exists():
                raw = gzip.decompress(p.read_bytes())
                if hashlib.sha256(raw).hexdigest() == rid:
                    raws.append(raw)
        for raw in raws:
            rec = json.loads(raw)
            if isinstance(rec, dict):
                return rec
    except (OSError, EOFError, ValueError):
        pass
    if len(rid) == 64:
        try:
            with gzip.open(Path(COORD) / "signed-store" / "records" / rid[:2] / (rid + ".json.gz"), "rt") as fh:
                import signed_store
                return signed_store.unblob(json.load(fh).get("signoff_json"))
        except Exception:  # noqa: BLE001
            pass
    return None


def merged_drc_pending(listing, f, done):
    """OWNER 11-30: True when the INDEX row f is a new block with hard-core macros and has no merged-layout DRC PASS"""
    rec = row_record(listing, f)
    if rec is None and len(f) > 11 and "record verdict NOT SIGNED" in f[11]:
        # GATE-HOLES 12-05: a fresh export of a NOT SIGNED record whose sign-off is not readable yet (listing / store lag) is
        # not counted on its row text; it waits for the record (or a merged-DRC PASS row)
        return not merged_drc_gate.passed((f[7], f[3]), done)
    return merged_drc_gate.mgd_needed(rec) and not merged_drc_gate.passed((f[7], f[3]), done)


# ECO-SHORT 12-05 (COORD decision; main 6c82d0a162b merged_drc_gate.hold_ids): a HOLD row is written beside ONE copy of a record, and a
# scan copy elsewhere stayed counted (cbx_q10__cl89936551 9c80533da34d through an ot-jobs work dir).  Every HOLD row also holds by the
# RECORD ID its text names ("record <hex>", 12+ digits, prefix match); a hold for a defect of the GEOMETRY itself (real route short,
# shorted child core) also by the DATABASE hash it names ("ODB <hex>").  Evidence holds (merged DRC not run, LEC, timing, PG ...) never
# match by database hash: another record of the same database can bring the evidence (S81 gapped wing 7458e2d025a5 / held 2c87809913eb).
GEOMETRY_HOLDS = ("KNOWN-DEFECT[C-ROUTE-DRC-REAL]", "KNOWN-DEFECT[C-CHILD-CORE-SHORT]")


def hold_ids(reason):
    """-> (record id prefixes, ODB sha prefixes) by which a HOLD row with this text holds, beside its host:dir/ key"""
    reason = str(reason or "")
    recs = set(re.findall(r"\brecord ([0-9a-f]{12,64})\b", reason))
    odbs = set(re.findall(r"\bODB (?:sha )?([0-9a-f]{12,64})\b", reason)) if reason.lstrip().startswith(GEOMETRY_HOLDS) else set()
    if reason.lstrip().startswith("KNOWN-DEFECT[C-MDRC-LOGIC-EMPTY]"):     # COUNT-INTEG 12-05: a re-sign inherits a database's PASS, so the
        odbs |= set(re.findall(r"\bdatabase ([0-9a-f]{12,64})\b", reason))  # hold on a FALSE pass is of the database too (ends the same way)
    return recs, odbs


def _id_match(value, prefixes):
    value = str(value or "")
    return len(value) >= 12 and any(value.startswith(p) for p in (prefixes or ()))


def dnc_held_units(coord, index_lines, ledger=None):
    """COORD ruling 11-29: the any-plan count honours lanes/COUNT-DO-NOT-COUNT.tsv HOLD rows, like the current-plan count.  -> the INDEX
    record ids that are held: a HOLD dir covers any copy of the record (signed-store aliases, the INDEX src, the export ledger entry).
    Nothing is deleted; a PENDING / CLEARED row holds nothing."""
    holds = []
    rec_ids, odb_ids = set(), set()
    try:
        for ln in (Path(coord) / "lanes" / "COUNT-DO-NOT-COUNT.tsv").read_text().splitlines():
            f = ln.split("\t")
            if len(f) > 2 and merged_drc_gate.logic_released(f[2], Path(coord) / merged_drc_gate.VERDICTS):
                continue                    # COUNT-INTEG 12-05: a filled merged-DRC PASS ends a logic-empty evidence hold
            if not ln.startswith("#") and len(f) >= 2 and f[1].strip() == "HOLD" and ":" in f[0]:
                h, _, d = f[0].strip().partition(":")
                holds.append((h, d.rstrip("/") + "/"))
                r_, o_ = hold_ids(f[2] if len(f) > 2 else "")
                rec_ids |= r_
                odb_ids |= o_
    except OSError:
        return set()
    by_host = {}
    for h, d in holds:
        by_host.setdefault(h, []).append(d)
    units = {}
    try:
        doc = json.loads(Path(ledger or HOME / ".local/state/ot-auto-export/ledger.json").read_text()).get("units") or {}
        # SAME-ODB 12-05 (ECO-SHORT, COORD; main fe2603f6150): one database can have several ledger units, one per record (auto_export
        # SUPERSEDE-RECORD: S81 gapped wing 7458e2d025a5 beside not-SIGNED 2c87809913eb).  A unit's sign-off directory is a place of ITS
        # record only; keyed by ODB alone the last unit read gave every row of that database its directory.
        units = {}
        for u in doc.values():
            if isinstance(u, dict) and u.get("odb_sha"):
                units.setdefault(u["odb_sha"], []).append((u.get("host"), u.get("signoff"), u.get("record")))
        holds += [(u["host"], os.path.dirname(u["signoff"]).rstrip("/") + "/") for u in doc.values()
                  if isinstance(u, dict) and u.get("known_defect") and u.get("host") and u.get("signoff")]      # OWNER 11-29: auto defect field
        by_host = {}
        for h, d in holds:
            by_host.setdefault(h, []).append(d)
    except (OSError, ValueError, AttributeError):
        pass
    out = set()
    for ln in index_lines:
        f = ln.split("\t")
        if len(f) < 8:
            continue
        rid, places = f[3], []
        if "%s/%s/" % (f[0], f[1]) in by_host.get("INDEXROW", ()):      # COUNT-INTEG 12-05: this INDEX row only (its record also serves another name)
            out.add("INDEXROW:%s/%s" % (f[0], f[1]))
        if rid and (_id_match(rid, rec_ids) or _id_match(f[7], odb_ids)):       # ECO-SHORT 12-05: by record id / shorted database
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
        if any(path.startswith(d) for h, path in places for d in by_host.get(h, ())):
            out.add(rid or "%s/%s" % (f[0], f[1]))      # a blank record id must never stand for every blank-id row
        if "%s/%s/" % (f[0], f[1]) in by_host.get("INDEX", ()):      # COORD 11-29: a row with no host path (view-only wrapper) is held by INDEX identity
            out.add(rid or "%s/%s" % (f[0], f[1]))
    return out


def revoked_index_units(coord, index_lines, ledger=None):
    """FFLIB-RETIME 12-03: lanes/COUNT-REVOKED.tsv rows keyed 'sha256:<6_final.v>' or '<scan_host>:<view dir>' must stop the any-plan
    (AGIdock INDEX) count too; revoked_odb_shas reads the 'odb:' keys only, so ten revoked records stayed counted (hd_serdes
    ce0645e8, a PHY rail defect, among them).  A row matches an INDEX record by name (element, variant base, record name / top) and
    netlist sha (signed-store entry, export ledger) or by a record place under the view dir (store aliases / origin, INDEX src,
    ledger).  -> {(die, element, record, odb sha)} to drop.  A netlist known to neither source cannot match: use an 'odb:' key."""
    revs = []
    try:
        for ln in (Path(coord) / "lanes" / "COUNT-REVOKED.tsv").read_text().splitlines():
            f = [x.strip() for x in ln.split("\t")]
            if ln.strip() and not ln.startswith("#") and len(f) >= 3 and f[1] and f[2] and not f[2].startswith(("odb:", "odb_sha256:")):
                revs.append((f[1], f[2]))
    except OSError:
        pass
    if not revs:
        return set()
    units = {}
    try:
        doc = json.loads(Path(ledger or HOME / ".local/state/ot-auto-export/ledger.json").read_text()).get("units") or {}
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


def drop_revoked(listing):
    """the mirrored INDEX without the records a COUNT-REVOKED netlist-sha / host:dir row names (revoked_index_units)"""
    lines = (listing.get("agidock_index_tsv") or "").splitlines()
    gone = revoked_index_units(COORD, lines[1:])
    if not gone:
        return listing
    def key(ln):
        f = ln.split(chr(9))
        return (f[0], f[1], f[3], f[7]) if len(f) >= 8 else None
    return dict(listing, agidock_index_tsv=chr(10).join(lines[:1] + [ln for ln in lines[1:] if key(ln) not in gone]))


def index_rows(index_json, honour_holds=True):
    """-> [(die, element, kind)] of the ARCHIVED rows of the AGIdock INDEX.tsv the counter mirrored in agidock_archive_index.json"""
    try:
        a = json.loads(Path(index_json).read_text())
    except (OSError, ValueError):
        return []
    rows = []
    a = drop_revoked(a)
    revoked = revoked_odb_shas(COORD)
    lines = (a.get("agidock_index_tsv") or "").splitlines()[1:]
    held = dnc_held_units(COORD, lines) if honour_holds else set()
    done = merged_drc_gate.load_passed(Path(COORD) / merged_drc_gate.VERDICTS)
    for ln in lines:
        f = ln.split("\t")
        if len(f) > 10 and merged_drc_pending(a, f, done):
            continue
        # S1-TALLY 12-06: a row whose sign-off record nobody can read is not a signed unit.  Applied only when the listing carries
        # record bodies: a listing whose body fetch failed must not drop the count.
        if len(f) > 11 and a.get("agidock_record_blobs") and row_record(a, f) is None:
            continue
        if len(f) > 11 and "TIER-ROUTED[" in f[11] and "NOT signed off" in f[11]:
            continue      # COUNT-EXPORT 12-06: a stage-1 routed export of a NOT SIGNED record is a routed-tier row, never a signed unit
        if len(f) > 10 and f[0] in INDEX_DIES and f[7] not in revoked and (f[3] or "%s/%s" % (f[0], f[1])) not in held and "INDEXROW:%s/%s" % (f[0], f[1]) not in held and f[10].startswith(("ARCHIVED", "RTX-FULL-AGI-META")):
            rows.append((f[0], f[1], f[2]))
    return rows


def any_plan_members(cache, rows):
    """archived (AGIdock INDEX) units that the current plan's signed set does not hold, split (COORD r711 correction 11-18):
    deferred = name or VARIANT-stripped name is a type / type module / hard core of that die's current plan that is NOT signed there (the re-sign backlog);
    retired  = no current-plan name at all (old-plan units: QC sta_region_nb0_*, S81 ot_s81_svc_*, KV hub-C split children) that will never be re-signed.
    Units already signed on the current plan are in neither. Each bucket maps (die, base name) to the archived kinds."""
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
    alias, gone = count_alias.aliases(), count_alias.retired()
    for die, el, kind in rows:
        base = VARIANT.sub("", el)
        if count_alias.retired_element(die, base, gone):      # OWNER 12-01: retired type, never counted
            continue
        if (die, base) in alias:                              # OWNER 12-01: one design counts once
            el = base = alias[die, base]
        sk, pk = signed_k.get(die, set()), plan_k.get(die, set())
        if el in sk or base in sk:
            continue
        # a unit archived under its plan MODULE name is that type (main COUNT-PRIVATE-1124): once a type of the module is signed it
        # is not a second unit in the re-sign backlog
        if any(t in sk for t in mod_t.get((die, el), []) + mod_t.get((die, base), [])):
            continue
        bucket = dfr if (el in pk or base in pk) else ret
        bucket.setdefault((die, base), set()).add(kind)
    return {"defer": dfr, "retired": ret}


def any_plan_extra(cache, rows, by_die=False):
    members = any_plan_members(cache, rows)
    dfr, ret = members["defer"], members["retired"]
    if not by_die:
        return len(dfr) + len(ret)
    short = dict(DIES)
    out = {"defer": {}, "retired": {}}
    for key, st in (("defer", dfr), ("retired", ret)):
        for die, _ in st:
            n = short.get(die, die)
            out[key][n] = out[key].get(n, 0) + 1
    return out


def explorer_source_refs(refs):
    """Native signoff paths already selected by the counter for this exact design."""
    return sorted({ref.split(maxsplit=1)[0] for ref in refs or ()
                   if isinstance(ref, str) and re.match(r"^[A-Za-z0-9_.-]+:/\S+/signoff\.json(?:\s|$)", ref)})


def explorer_census(cache, rows):
    """Export the stock census and exact eligible identities for Explorer."""
    dies = {die: dict(current=[], deferred=[], retired=[]) for die, _ in DIES}
    for plan in (cache.get("plans") or {}).values():
        die = plan.get("die")
        if die not in dies:
            continue
        current = dies[die]["current"]
        modules = plan.get("plan_types") or {}
        designs = plan.get("designs") or {}
        composed = plan.get("abutment_credited") or {}
        current.extend(dict(key=name, level="type", name=name, module=modules.get(name),
                            source_refs=explorer_source_refs(refs),
                            **(dict(composition="signed off (tile-composed)", tiles=composed[name]) if name in composed else {}))
                       for name, refs in (plan.get("signed_types") or {}).items())
        current.extend(dict(key=key, level="core", name=(designs.get(key) or {}).get("module") or key.split("#", 1)[0],
                            source_refs=explorer_source_refs(refs))
                       for key, refs in (plan.get("signed_designs") or {}).items())
    members = any_plan_members(cache, rows)
    for bucket, source in (("deferred", "defer"), ("retired", "retired")):
        for (die, name), kinds in sorted(members[source].items()):
            dies[die][bucket].append(dict(key=name, name=name, kinds=sorted(kinds)))
    totals = dict(current=0, deferred=0, retired=0, any=0, tile_composed=0)
    for entry in dies.values():
        summary = {k: len(v) for k, v in entry.items()}
        summary["any"] = sum(summary.values())
        summary["tile_composed"] = sum(1 for x in entry["current"] if x.get("composition"))     # inside current, labelled; not added to any
        entry["summary"] = summary
        for k, value in summary.items():
            totals[k] += value
    return dict(schema="opentallas.signoff_census.v1", generated=cache.get("generated"), summary=totals, dies=dies)


def composed_by_die(cache):
    """OWNER 12-06: types that count as signed off BY TILE COMPOSITION (every tile signed + exported, contract/LEF match, one composition check;
    release_tree_plan.abutment_credit -> plan entry abutment_credited).  They are inside signed_types (the headline total): this is the
    labelled component of that total, {die short name: n}.  Built-signed = total - composed."""
    short = dict(DIES)
    out = {}
    for e in (cache.get("plans") or {}).values():
        st = e.get("signed_types") or {}
        n = sum(1 for k in (e.get("abutment_credited") or {}) if k in st)
        if n:
            name = short.get(e.get("die"), e.get("die"))
            out[name] = out.get(name, 0) + n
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
                t += len(e.get("signed_types") or {})
        total += d + t
        parts.append("%s=%d%s" % (short, d, "+%dt" % t if t else ""))
    comp = composed_by_die(cache)
    cstr = (" composed=" + ",".join("%s:%d" % (k, v) for k, v in comp.items() if v)) if any(comp.values()) else ""
    dfr = "".join(" %s=%s" % (key, ",".join("%s:%d" % (k, v) for k, v in sorted((by.get(src) or {}).items()) if v))
                  for key, src in (("defer", "defer"), ("retired", "retired")) if any((by.get(src) or {}).values()))
    return "%s %d %s any=%d%s%s auto" % (stamp, total, " ".join(parts), total + any_extra, cstr, dfr)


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
    nc, ct = part("composed")
    cur_s = "%d" % cur if not nc else "%d (built-signed %d + signed off (tile-composed) %d%s)" % (cur, cur - nc, nc, ct)
    return "signed any plan %d | current plan %s | deferred re-sign %d%s | retired-plan %d%s" % (anyn, cur_s, kd, dt, nr, rt)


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


def run(now=None, scan=None, commit=None, force=None):
    """-> process exit code"""
    now = now or time.time()
    if (STATE / "count_hourly.stop").exists():
        print("count_hourly: stop file, nothing done")
        return 0
    STATE.mkdir(parents=True, exist_ok=True)
    lock = open(STATE / "count_hourly.lock", "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print("count_hourly: another run holds the lock")
        return 0
    before = None
    try:
        before = float(read_cache().get("generated") or 0)
    except (OSError, ValueError) as e:
        print("count_hourly: cache unreadable before the scan: %s" % e)
    if force is None:
        force = "--force" in sys.argv[1:]   # COUNT-DIAG-1118: --force used to be ignored, a cache under 30 min old was read as is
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
    row = rate_row(cache, time.strftime("%Y-%m-%d %H:%M", time.localtime(now)), any_plan_extra(cache, index_rows(CACHE.with_name("agidock_archive_index.json")), by_die=True))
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
        return 0
    with open(p, "a") as f:
        f.write(row + "\n")
    print(row)
    print("count_hourly: " + headline(row))
    _tier_report(time.strftime("%Y-%m-%d %H:%M", time.localtime(now)))   # TIER-ROUTED 12-06: four counts beside, never inside, the headline
    return (commit or _commit)()


def _tier_report(stamp):
    """TIER-ROUTED 12-06 (OWNER): signed-off / routed / routed+drc / routed+timing per die -> lanes/ROUTED-TIER-RATE.tsv, printed beside the headline.
    Runs the pinned tier snapshot with the exact Stage 2 receipt join; reads only, never touches the
    SIGN-RATE row, and any failure is only logged."""
    tool = COORD / "tools" / "tier-stage2-1206" / "tools" / "autopilot" / "routed_tier.py"
    if not tool.is_file():
        return
    try:
        r = subprocess.run([sys.executable, "-I", str(tool), "--coord", str(COORD), "--rate-row", stamp,
                            "--index", str(CACHE.with_name("agidock_archive_index.json")), "--cache", str(CACHE),
                            "--write-unverified", str(COORD / "lanes" / "ROUTED-UNVERIFIED.tsv")],
                           capture_output=True, text=True, timeout=900)
        lines = r.stdout.splitlines()
        print("count_hourly: tiers (records, separate from the headline): " + (lines[0] if lines else "none"))
        for ln in lines[1:]:
            if ln[:1].isalpha() and "signed_off=" in ln:
                print("count_hourly:   " + ln)
        if r.returncode:
            print("count_hourly: tier report rc %d: %s" % (r.returncode, r.stderr[-300:]), file=sys.stderr)
        else:
            try:     # OWNER 12-06: the tile-composed component, one labelled row per die, never added into the record counts above
                comp = composed_by_die(read_cache())
                with open(COORD / "lanes" / "ROUTED-TIER-RATE.tsv", "a") as fh:
                    for _die, short in DIES:
                        fh.write("%s %s signed_off_tile_composed=%d (types signed off by tile composition; no record of their own; not in the record counts)\n" % (stamp, short, comp.get(short, 0)))
            except Exception as e:  # noqa: BLE001
                print("count_hourly: tile-composed rows skipped: %s" % e, file=sys.stderr)
            subprocess.run([str(COMMIT), "count hourly tiers (auto)", "lanes/ROUTED-TIER-RATE.tsv"], timeout=280, capture_output=True, text=True)
    except Exception as e:  # noqa: BLE001 - reporting only
        print("count_hourly: tier report skipped: %s" % e, file=sys.stderr)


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
