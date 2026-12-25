#!/usr/bin/env python3
"""exclude_autolift: a SIGNED-EXCLUDE row ending in 'AUTOLIFT:<sha12>,<sha12>' lists the databases signed when the unit was excluded.  When the
counter cache holds a signed record of that unit on a database NOT in the list, the row is deleted and committed (the replacement counts
by itself).  Rows without AUTOLIFT stay until someone deletes them.   exclude_autolift.py [--coord ~/coord] [--cache path]"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))


def listed(reason):
    m = re.search(r"AUTOLIFT:([0-9a-f,]+)\s*$", reason.strip())
    return set(m[1].split(",")) if m else None


def approvals(coord):
    """lanes/EXCLUDE-LIFT-OK.tsv  die <tab> unit <tab> db sha12+ <tab> basis: a record verified (flop_fingerprint.py) or named by its lane"""
    try:
        rows = [ln.split("\t") for ln in (Path(coord) / "lanes" / "EXCLUDE-LIFT-OK.tsv").read_text().splitlines() if ln and not ln.startswith("#")]
    except OSError:
        return {}
    out = {}
    for f in rows:
        if len(f) >= 3:
            out.setdefault((f[0], f[1]), set()).add(f[2][:12])
    return out


def lift(lines, signed_dbs, ok=None):
    """lines of SIGNED-EXCLUDE.tsv, signed_dbs {unit: {sha12}}, ok {(die, unit): {sha12}} -> (new lines, lifted [(die, unit)]).
    AUTOLIFT:<shas> lifts on any signed record of another database; LIFT-ON-OK lifts only on an approved database that is signed."""
    out, gone = [], []
    for ln in lines:
        f = ln.split("\t")
        old = listed(f[2]) if len(f) >= 3 and not ln.startswith("#") else None
        if len(f) >= 3 and not ln.startswith("#") and "LIFT-ON-OK" in f[2] and (signed_dbs.get(f[1], set()) & (ok or {}).get((f[0], f[1]), set())):
            gone.append((f[0], f[1]))
            continue
        if old is not None and (signed_dbs.get(f[1], set()) - old):
            gone.append((f[0], f[1]))
            continue
        out.append(ln)
    return out, gone


def signed_dbs_by_unit(c, record_dbs=None):
    """{unit: {sha12}} of the signed records in the counter cache.  A unit is the die plan's name, not the record's top module (hd_spn is
    credited by a record whose top is ot_s81hd_spn_strip): the plan entries' signed / excluded refs name the record paths."""
    dbs, by_path = {}, {}
    for r in c.get("signed_records") or []:
        top = re.sub(r"^dp_", "", str(r.get("top") or r.get("name") or ""))
        sha = str(r.get("odb_sha") or "")[:12]
        if not sha and record_dbs and r.get("store_id"):      # 12-10: a kit record names no database; lanes/RECORD-DB.tsv binds its record id to the exported one
            sha = str(record_dbs.get(str(r["store_id"])[:12]) or record_dbs.get(str(r["store_id"])) or "")[:12]
        if not sha:
            continue
        if top:
            dbs.setdefault(top, set()).add(sha)
        if r.get("path"):
            by_path[str(r["path"])] = sha
    for e in (c.get("plans") or {}).values():
        for key in ("signed_types", "signed_designs", "signed_cores", "excluded_known_defect"):
            for unit, refs in (e.get(key) or {}).items():
                for ref in refs if isinstance(refs, list) else []:
                    path = str(ref).split(" ")[0].partition(":")[2]
                    if path in by_path:
                        dbs.setdefault(unit.split("#")[0], set()).add(by_path[path])
    return dbs


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--coord", default=str(Path.home() / "coord"))
    ap.add_argument("--cache", default=str(Path.home() / ".local/state/fleet-viz/release_tree_plan_cache.json"))
    a = ap.parse_args(argv)
    try:
        c = json.loads(Path(a.cache).read_text())
    except (OSError, ValueError):
        return 0
    from merged_drc_gate import load_record_dbs
    dbs = signed_dbs_by_unit(c, load_record_dbs(Path(a.coord) / "lanes" / "RECORD-DB.tsv"))
    p = Path(a.coord) / "lanes" / "SIGNED-EXCLUDE.tsv"
    lines = p.read_text().split("\n")
    new, gone = lift(lines, dbs, approvals(a.coord))
    if not gone:
        return 0
    import count_inputs
    p.write_text("\n".join(new))
    ok, said = count_inputs.commit(a.coord, "count: auto-lifted SIGNED-EXCLUDE rows, replacement signed: %s" % ", ".join(u for _, u in gone))
    print("lifted", gone, "committed" if ok else said)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
