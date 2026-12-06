"""Measure parent reset/start hold repair across the actual previously failing instances."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

parser = argparse.ArgumentParser()
parser.add_argument("batch", type=int)
parser.add_argument("stages", type=int)
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
p = root.parent / "PARENT-HOLD/qc"
rows = [r for r in json.loads((p / "collect/receipt.json").read_text())["ports"]
        if r["bus"] in ("arst_n", "start_i") and r["hold_ff_ps"] < 0]
pairs = sorted({(r["src"], r["dst"]) for r in rows})
# Start with the pair that has the worst ideal reset slack. Batch by physical pairs,
# never substitute a measurement for another instance of the same type.
pairs.sort(key=lambda pair: min(r["hold_ff_ps"] for r in rows if (r["src"],r["dst"])==pair))
members = pairs[args.batch*3 : args.batch*3+3]
if not members:
    raise ValueError("batch outside target inventory")
targets = [r for r in rows if (r["src"], r["dst"]) in members]
out = Path.cwd()
seams = [r["port"] for r in targets]
specs = {f"{r['dst']}/{r['bus']}":{"stages":args.stages} for r in targets}
(out / "targets.json").write_text(json.dumps(seams,indent=2)+"\n")
(out / "spec.json").write_text(json.dumps(specs,indent=2)+"\n")
def run(script, *argv):
    subprocess.run([sys.executable, str(script), *map(str, argv)], check=True)
run(root / "clock/pair_top.py", p/"top_rst.v", out/"top.v", *sorted({i for m in members for i in m}))
run(root / "cones/prune.py", root/"clock/invtree", out/"top.v", out/"tree")
os.environ["ECO_SPEC"] = str(out / "spec.json")
# Reporting only the target seam groups saves path enumeration time. All cells,
# clock transfers, and parasitics in the cut still participate in propagation.
sys.dont_write_bytecode = True
sys.path[:0] = [str(p/"tools/die_plan"), str(root/"family")]
import die_sta
import runpy
original = die_sta.sta_tcl
def report_targets(top_path, top_name, inst_mods, mod_files, corner, libs, out_txt, mode, period_ps, groups, *a, **kw):
    selected = [(k,v) for k,v in groups if k in seams]
    if len(selected) != len(seams):
        raise ValueError(f"seam coverage {len(selected)}/{len(seams)}")
    return original(top_path, top_name, inst_mods, mod_files, corner, libs, out_txt, mode, period_ps, selected, *a, **kw)
die_sta.sta_tcl = report_targets
script = root / ("family/eco_stitched.py" if args.stages else "clock/parent_sta.py")
sys.argv = [str(script), "--top", str(out/"top.v"), "--tree", str(out/"tree"), "--out", str(out/"measure"), "--setup-uncertainty", "0"]
runpy.run_path(str(script),run_name="__main__")
