#!/usr/bin/env python3
"""archive_pending: the host-held marker of a counted sign-off whose database AGIdock cannot take yet (COORD 12-24; OWNER 12-06: archive/export is asynchronous,
best effort, and never blocks the count).  Ledger lanes/ARCHIVE-PENDING.tsv, append-only, one row per read-back:

  die unit record_sha256 db_sha256 meta_sha256 host1 db_path1 db_sha1 readback1_utc host2 db_path2 db_sha2 readback2_utc reason

A row counts like an INDEX row (archive_gate / routed_tier) only when ALL hold:
  * record_sha256, db_sha256, meta_sha256, db_sha1, db_sha2 are 64 lowercase hex; db_sha1 == db_sha2 == db_sha256; meta_sha256 == record_sha256 (the
    record id IS the sha256 of its signoff.json, signed_store.py);
  * record_sha256 + db_sha256 are a COUNTED record of the unit (the cache's signed record: store_id + odb_sha);
  * host1 != host2 (non-empty, case-insensitive) with absolute paths;
  * both read-backs are UTC 'YYYY-MM-DDTHH:MM:SSZ', not in the future, and the OLDER one is at most 72 h old (the marker lives 72 h from it);
  * no INDEX row of an accepted status holds the same database (an INDEX row takes precedence: the marker then plays no part).
The newest row per (die, unit, db_sha256) decides, so a bad refresh never resurrects an older good row.  A marker within 24 h of its end is valid and
warned about; an expired one is no longer a basis (the unit is not signed through it).  Pure functions, no I/O except read_rows()."""
import datetime
import re

COLUMNS = ("die", "unit", "record_sha256", "db_sha256", "meta_sha256", "host1", "db_path1", "db_sha1", "readback1_utc", "host2", "db_path2", "db_sha2",
           "readback2_utc", "reason")
HEX64 = re.compile(r"[0-9a-f]{64}")
TIME = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ")
MAX_AGE_S = 72 * 3600
WARN_S = 24 * 3600
FUTURE_S = 300
# the ledger names a die S81 / HEAD / QC / KV / HBM, the gate by its plan name: both spellings are one die, no other value is mapped
PLAN_DIE = {"S81": "s81", "HEAD": "s81_head", "QC": "qwen_compute", "KV": "qwen_kvsys", "HBM": "hbm"}


def plan_die(die):
    return PLAN_DIE.get(die, die)


def read_rows(path):
    """-> [row dict] in file order (comments and the header skipped); a missing file = no marker"""
    try:
        text = open(path).read()
    except OSError:
        return []
    rows = []
    for ln in text.split("\n"):
        if not ln.strip() or ln.startswith("#"):
            continue
        f = ln.split("\t")
        if f[0] == "die":
            continue
        rows.append(dict(zip(COLUMNS, f)) | {"_cells": len(f)})
    return rows


def _t(s):
    return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc).timestamp()


def row_state(r, now):
    """-> (state, why, expires_epoch): state 'ok' | 'expiring' (valid, < 24 h left) | 'expired' | 'refused'"""
    if r.get("_cells") != len(COLUMNS):
        return "refused", "row has %s fields, not %d" % (r.get("_cells"), len(COLUMNS)), None
    for k in ("record_sha256", "db_sha256", "meta_sha256", "db_sha1", "db_sha2"):
        if not HEX64.fullmatch(r.get(k) or ""):
            return "refused", "%s is not 64 lowercase hex" % k, None
    if r["meta_sha256"] != r["record_sha256"]:
        return "refused", "meta_sha256 is not record_sha256 (a record id is the sha256 of its signoff.json, signed_store)", None
    if not (r["db_sha1"] == r["db_sha2"] == r["db_sha256"]):
        return "refused", "the two read-back shas are not both equal to db_sha256", None
    h1, h2 = (r["host1"] or "").strip().lower(), (r["host2"] or "").strip().lower()
    if not h1 or not h2 or h1 == h2:
        return "refused", "the two hosts are empty or the same host", None
    if not (r["db_path1"].startswith("/") and r["db_path2"].startswith("/")):
        return "refused", "a database path is not absolute", None
    if not (TIME.fullmatch(r["readback1_utc"] or "") and TIME.fullmatch(r["readback2_utc"] or "")):
        return "refused", "a read-back time is not YYYY-MM-DDTHH:MM:SSZ", None
    try:
        t1, t2 = _t(r["readback1_utc"]), _t(r["readback2_utc"])
    except ValueError:
        return "refused", "a read-back time is not a date", None
    if max(t1, t2) > now + FUTURE_S:
        return "refused", "a read-back time is in the future", None
    end = min(t1, t2) + MAX_AGE_S
    if now >= end:
        return "expired", "oldest read-back %s is older than 72 h" % (r["readback1_utc"] if t1 <= t2 else r["readback2_utc"]), end
    return ("expiring" if end - now < WARN_S else "ok"), "", end


def newest(rows):
    """{(plan die, unit, db_sha256): the last row of the file}; a newer row under either spelling of the die decides"""
    out = {}
    for r in rows:
        out[(plan_die(r.get("die")), r.get("unit"), r.get("db_sha256"))] = r
    return out


def accepted(rows, die, names, counted, index_dbs, now):
    """-> (basis text | None, why, warn): the marker of the unit (die + any of names) whose database + record are one COUNTED pair and that no INDEX row
    already holds.  counted: {(record id, odb sha)}; index_dbs: set of database shas an accepted INDEX row holds."""
    why, found = "no marker", None
    for (d, u, db), r in newest(rows).items():
        if d != plan_die(die) or u not in names:
            continue
        if db in index_dbs:
            why = "an INDEX row holds this database (it takes precedence)"
            continue
        st, w, end = row_state(r, now)
        if st in ("refused", "expired"):
            why = "marker %s: %s" % (st, w)
            continue
        if (r["record_sha256"], r["db_sha256"]) not in counted:
            why = "marker is not of a counted record of this unit (record + database)"
            continue
        until = datetime.datetime.fromtimestamp(end, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        found = ("ARCHIVE-PENDING hosts %s + %s until %s" % (r["host1"], r["host2"], until), None,
                 ("expires %s" % until) if st == "expiring" else None)
        break
    return found if found else (None, why, None)


def for_record(rows, rid, db, now, index_dbs=()):
    """the same rule for a signed-store record (routed_tier's table): the newest marker row of (record id rid, database db) -> (basis, warn) or (None, why)"""
    r = None
    for x in rows:
        if x.get("record_sha256") == rid and x.get("db_sha256") == db:
            r = x
    if r is None:
        return None, "no marker"
    if db in index_dbs:
        return None, "an INDEX row holds this database (it takes precedence)"
    st, w, end = row_state(r, now)
    if st in ("refused", "expired"):
        return None, "marker %s: %s" % (st, w)
    until = datetime.datetime.fromtimestamp(end, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return "ARCHIVE-PENDING hosts %s + %s until %s" % (r["host1"], r["host2"], until), ("expires %s" % until) if st == "expiring" else None
