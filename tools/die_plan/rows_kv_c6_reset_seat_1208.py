#!/usr/bin/env python3
"""C6 only: keep prior wavefront parents and reseat the io_E6 reset output."""
import argparse
import collections
import json
import os
from pathlib import Path
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("record", type=Path)
parser.add_argument("plan", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--tools", required=True)
parser.add_argument("--tree", required=True)
args = parser.parse_args()
sys.path.insert(0, args.tools)
os.environ["OT_REPO_ROOT"] = args.tree
os.chdir(args.tree)
import reset_tree as reset
import schema

def load(path):
    return schema.Plan(json.loads(path.read_text()), path)

record, base = load(args.record), load(args.plan)
previous = reset.wf_plan(record)["parts"]
current = reset.wf_plan(base)["parts"]
raw = json.loads(args.plan.read_text())
pins = raw.setdefault("reset", {}).setdefault("parent_pins", {})
for name, part in current.items():
    old_parent = previous.get(name, {}).get("parent")
    if old_parent and old_parent != part.get("parent"):
        pins[name] = old_parent

trial = schema.Plan(raw, args.plan)
bad = reset.pinned_out_of_reach(trial)
expected = ("sys_SE", "io_E6")
if [tuple(row[:2]) for row in bad] != [expected]:
    raise SystemExit(f"C6 reset: unexpected pinned misses: {bad}")
child, parent = expected
parent_type = base.parts[parent]["type"]
child_type = base.parts[child]["type"]
entry = reset.wf_solve(trial)["choice"][child_type]
entry_xy = base.to_die(child, entry)
def distance(site_xy):
    return sum(abs(x - y) for x, y in zip(base.to_die(parent, site_xy), entry_xy))

seat = min(reset.face_sites(trial, parent_type), key=lambda s: distance(s["xy"]))
face = seat["face"]
name = f'{face}{seat["j"]}'
x, y = seat["xy"]
options = ((x - 8.64, y), (x + 8.64, y)) if face in "SN" else ((x, y - 8.64), (x, y + 8.64))
reseat = min((reset._snap(base, *xy) for xy in options), key=distance)
face_sites = raw["partition_types"][parent_type].setdefault("reset", {}).setdefault("face_sites_um", {})
face_sites[name] = list(reseat)

fixed = schema.Plan(raw, args.plan)
solution = reset.wf_solve(fixed)
far = reset.pinned_out_of_reach(fixed)
unreachable = solution["unreachable"]
if far or unreachable:
    raise SystemExit(f"C6 reset: pinned misses {far}, unreachable {unreachable}")
solved = reset.wf_plan(fixed)["parts"]
wrong_parents = [name for name, part in solved.items() if name in previous and part.get("parent") != previous[name].get("parent")]
if wrong_parents:
    raise SystemExit(f"C6 reset: changed parent after repair: {wrong_parents}")
for label, left, right in (("base", base, fixed), ("record", record, fixed)):
    changed = collections.defaultdict(list)
    for kind, typ in raw["partition_types"].items():
        if typ.get("hard"):
            continue
        a = reset.for_type(left, kind) if kind in left.types else {}
        b = reset.for_type(right, kind)
        if any(a.get(key) != b.get(key) for key in ("root", "outs", "relays")):
            changed[kind.split("_")[1]].append(kind)
    print(label, "changed_count", {k: len(v) for k, v in changed.items()}, flush=True)
    print(label, "changed_pc", changed.get("pc", []), flush=True)

args.output.write_text(json.dumps(raw, indent=1) + "\n")
print(f"C6 reset: {len(pins)} pinned; {parent_type} {name} {seat['xy']} -> {reseat}; "
      f"nearest pinned hop {bad[0][2]} -> {distance(reseat):.3f} um; "
      f"max release {max(row['release'] for row in solved.values() if 'release' in row)}", flush=True)
