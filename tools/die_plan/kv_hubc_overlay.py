#!/usr/bin/env python3
"""DIE-KV-HUBC: lay the hub_C delta over a released KV plan + as-built and write a new pair and its landing table.

    kv_hubc_overlay.py PLAN.json ASBUILT.json --tree ROOT --name NEWNAME

Writes plan_of_record/NAME_hb.json, asbuilt_NAME_hb.json (NAME without "n30") and inputs/NAME/r8_landing_<plan>.json; never overwrites.
A null value in the delta removes the key.  A replaced key must still hold the value the delta was made against, else STOP (the delta is stale for this release).
The landing table is the release one with only the host boot rows of the narrow core renamed to the boot block.
"""
import argparse, hashlib, json, os, sys
from pathlib import Path

POR = "physical/die_plan/qwen_kvsys/plan_of_record"


def digest(x):
    return None if x is None else hashlib.sha256(json.dumps(x, sort_keys=True).encode()).hexdigest()


def put(obj, path, want, new, what):
    for k in path[:-1]:
        obj = obj[k]
    have = digest(obj.get(path[-1]))
    if have not in (want, digest(new)):
        sys.exit(f"STOP {what} {'/'.join(path)}: the release value differs from the one the delta was made against")
    if new is None:
        obj.pop(path[-1], None)
    else:
        obj[path[-1]] = new


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan"); ap.add_argument("asbuilt"); ap.add_argument("--tree", required=True); ap.add_argument("--name", required=True)
    a = ap.parse_args()
    root = Path(a.tree).resolve()
    por = root / POR
    d = json.loads((por / "hub_c/delta.json").read_text())
    plan, ab = json.loads(Path(a.plan).read_text()), json.loads(Path(a.asbuilt).read_text())
    for e in d["plan"]:
        put(plan, e["path"], e["base"], e["value"], "plan")
    for e in d["asbuilt"]:
        put(ab, e["path"], e["base"], e["value"], "asbuilt")
    plan["partition_types"]["kv3_hub_C"]["pin_tall_rule"] = True
    table_in = root / ab["land_r8"]
    base = json.loads(table_in.read_text())
    add = d["landing_rows"]
    src = {x["source"] for x in add}
    old = [x for x in base["members"] if x["sink"] == "kvs_ctl" and x["source"] in src]
    sig = lambda rows: sorted((x["source"], json.dumps(x["sink_bits"]), x["asbuilt"], x["bound"], x["pad"], x["landed"]) for x in rows)
    if len(old) != len(add) or sig(old) != sig(add):
        sys.exit("STOP landing table: the host boot rows of this release are not the ones the rename was made for")
    i = base["members"].index(old[0])
    members = [x for x in base["members"] if x not in old]
    members[i:i] = add
    out_plan = por / f"{a.name}_hb.json"
    short = a.name[3:] if a.name.startswith("n30") else a.name
    out_ab = por / f"asbuilt_{short}_hb.json"
    with open(out_plan, "x") as h:
        json.dump(plan, h, indent=1)
    psha = hashlib.sha256(out_plan.read_bytes()).hexdigest()
    table = dict(base, members=members)
    table["plan_binding"] = dict(base["plan_binding"], plan=str(out_plan), plan_sha256=psha, carried_from_plan_sha256=base["plan_binding"]["plan_sha256"],
                                 carried_why="hub_C overlay: only the host boot rows renamed to kvhb_boot; pin_tall_rule on kv3_hub_C")
    tb = por / "inputs" / a.name / f"r8_landing_{psha[:12]}.json"
    os.makedirs(tb.parent)
    with open(tb, "x") as h:
        json.dump(table, h, indent=0)
    ab["land_r8"] = os.path.relpath(tb, root)
    with open(out_ab, "x") as h:
        json.dump(ab, h, indent=1)
    for p in (out_plan, out_ab, tb):
        print(hashlib.sha256(p.read_bytes()).hexdigest()[:12], os.path.relpath(p, root))


if __name__ == "__main__":
    main()
