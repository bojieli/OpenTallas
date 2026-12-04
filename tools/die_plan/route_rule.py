#!/usr/bin/env python3
"""route_rule: which route-binding records may sign, be exported and be counted (SIGNOFF-INTEG A 12-03).  One place for signoff.py,
autopilot/auto_export.py and autopilot/count_hourly.py.  Pure python, no dependency on the rest of the tree."""
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA = "opentallas.route_binding.v1"
# The one cutover (UTC), enforced together by signoff.py, autopilot/auto_export.py and autopilot/count_hourly.py.  Before it the
# sign-off reports the binding without blocking on it (a measured defect of the exact database still fails).  A database routed,
# or a sign-off record written, at or after it gets no legacy treatment.
CUTOVER_UTC = "2026-12-07T00:00:00+00:00"
VERIFIED = ("BOUND-IDENTICAL", "BOUND-GEOMETRY", "BOUND-RECEIPT", "RECHECKED")
LEGACY = "RECHECKED-ROUTER-ITER0"          # a distinct state: accepted only for the legacy set below, never as a receipt
LEGACY_INDEX = "route_legacy_index.txt"
# POST_DETAIL_ROUTE hooks that only read the database (sha256 of the file).  Every other post-route hook counts as editing: ORFS
# writes 5_2_route.odb after the hooks, while the DRC count in 5_2_route.json was taken before them.
AUDIT_HOOKS = {
    "f08607e60d53c8a58954ba050c437e3331a2b1ab3eb708090cbb3219a55f2c72": "physical/s81_bf_root_phase/check_placement.tcl",
    "a67683bc22d7ea930e1281efc32124ee7b9fa9af980abdbcf662fcdafd4b9d33": "tools/die_plan/core_clock_overpass_audit.tcl",
    "4303011a36908eeec918f96b399a9fe9145563e3b1e71c79673a6099f6e09a7b": "tools/ref_tile/signal_layer_audit.tcl",
    "e46a99392a927e8b086fbd158a7cc92f24e4256c74129c5506dd2e9ba13d65ed": "physical/qwen_corridor_gate/write_def.tcl",
}
PREHOOK = "5_2_route.prehook.odb"
PREHOOK_LINE = re.compile(r"^OT_PREHOOK_ODB sha1 ([0-9a-f]{40}) 5_2_route\.prehook\.odb\s*$", re.M)


def utc(text):
    """an ISO time with an offset -> aware UTC datetime, else None"""
    try:
        t = datetime.datetime.fromisoformat(str(text).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t.astimezone(datetime.timezone.utc) if t.tzinfo else None


def before_cutover(when):
    t = when if isinstance(when, datetime.datetime) else utc(when)
    return t is not None and t < utc(CUTOVER_UTC)


def legacy_index(here=HERE):
    try:
        return frozenset(x for x in (Path(here) / LEGACY_INDEX).read_text().split("\n") if len(x) == 64 and x[0] != "#")
    except OSError:
        return frozenset()


def enforcing(when=None):
    """is the cutover reached at `when` (aware datetime or ISO text; default now)?  An unreadable time counts as after it"""
    return not before_cutover(datetime.datetime.now(datetime.timezone.utc) if when is None else when)


def eligible(odb_sha, route_log_mtime, here=HERE):
    """may the legacy state be used for this database? -> basis text or None.  route_log_mtime: the epoch seconds that date its
    route (route_bind.legacy_time) or None.  A date at / after the cutover rules it out whatever else holds; without a date only a
    database of the legacy snapshot is eligible."""
    when = None if route_log_mtime is None else datetime.datetime.fromtimestamp(route_log_mtime, datetime.timezone.utc)
    if when is not None and not before_cutover(when):
        return None
    if odb_sha in legacy_index(here):
        return "database in the export INDEX snapshot"
    if when is not None:
        return "route log written %s, before the cutover" % when.isoformat(timespec="seconds")
    return None


def refusal(record, odb_sha, here=HERE):
    """why a sign-off record may not newly be exported / counted for the database odb_sha, or "" when its binding is good"""
    b = ((record.get("route") or {}).get("binding") if isinstance(record, dict) else None)
    if not isinstance(b, dict) or b.get("schema") != SCHEMA:
        return "sign-off record carries no route binding"
    if b.get("odb_sha256") != odb_sha:
        return "route binding names another database (%s)" % str(b.get("odb_sha256"))[:12]
    state = b.get("state")
    drc = ((record.get("checks") or {}).get("drc") or {})
    if state in VERIFIED:
        return "" if drc.get("verdict") == "PASS" else "bound drc check is %s" % drc.get("verdict")
    if state == LEGACY:
        lg = b.get("legacy") or {}
        listed = odb_sha in legacy_index(here)
        dated = lg.get("route_log_utc") is not None and before_cutover(lg["route_log_utc"])
        late = lg.get("route_log_utc") is not None and not before_cutover(lg["route_log_utc"])
        if late or not (listed or dated):
            return "legacy state %s outside the legacy set" % LEGACY
        return "" if drc.get("verdict") == "PASS" else "legacy drc check is %s" % drc.get("verdict")
    return "route binding state %s" % state


def binding_required(record):
    """a route binding is required of every sign-off record written at or after the cutover; a missing or unreadable `generated`
    time counts as after it.  Hard-IP view records have no routed database."""
    if isinstance(record, dict) and str(record.get("schema", "")).startswith("opentallas.hard_ip"):
        return False
    return not before_cutover(record.get("generated") if isinstance(record, dict) else None)


def gate(record, odb_sha, here=HERE):
    """THE predicate of auto_export and count_hourly: "" = may be exported / counted for the database odb_sha, else why not"""
    return refusal(record, odb_sha, here) if binding_required(record) else ""


def snapshot_shas(path):
    """routed-database sha256s of one signed index: an INDEX.tsv (column sha256) or the AGIdock listing (agidock_index_tsv)"""
    text = Path(path).read_text(errors="replace")
    if text.lstrip().startswith("{"):
        text = json.loads(text).get("agidock_index_tsv") or ""
    lines = text.splitlines()
    column = lines[0].split("\t").index("sha256")
    return {f[column] for f in (x.split("\t") for x in lines[1:]) if len(f) > column and re.fullmatch(r"[0-9a-f]{64}", f[column])}


def regenerate_legacy_index(sources, here=HERE, now=None):
    """add the databases of the given signed indexes to the legacy snapshot; refused from the cutover on -> (before, after)"""
    if enforcing(now):
        raise ValueError("the cutover %s has passed: the legacy snapshot is frozen" % CUTOVER_UTC)
    old = legacy_index(here)
    found = set()
    for p in sources:
        got = snapshot_shas(p)
        if not got:
            raise ValueError("%s names no routed database" % p)
        found |= got
    p = Path(here) / LEGACY_INDEX
    head = [x for x in (p.read_text().split("\n") if p.is_file() else []) if x.startswith("#")]
    stamp = "# regenerated %s: %d databases (route_rule.py legacy-index)" % (
        datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), len(old | found))
    head = [x for x in head if not x.startswith("# regenerated ")] + [stamp]
    p.write_text("\n".join(head + sorted(old | found)) + "\n")
    return len(old), len(old | found)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] != "legacy-index":
        sys.exit("usage: route_rule.py legacy-index INDEX.tsv|agidock_archive_index.json [...]")
    print("legacy snapshot: %d -> %d databases" % regenerate_legacy_index(sys.argv[2:]))
