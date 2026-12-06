"""Run baseline seam discovery then stitch an ECO parent with the same ports."""
import json
import os
from pathlib import Path
import runpy
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, "/srv/opentallas-scratch2/claude/PARENT-HOLD/qc/tools/die_plan")
import die_sta
from parent_seam_cells import apply

make_tree = die_sta.ctree_top

def eco_tree(top, ctree, out):
    src = Path(sys.argv[sys.argv.index("--top") + 1])
    changed, counts = apply(src.read_text(), json.loads(Path(os.environ["ECO_SPEC"]).read_text()), "HB4xp67_ASAP7_75t_R")
    eco_v = out.parent / "seam_cells.v"
    eco_v.write_text(changed)
    replacement = die_sta.read_verilog(eco_v)[top.name]
    print("ECO_CELLS", counts, flush=True)
    return make_tree(replacement, ctree, out)

make_stitch = die_sta.write_stitch

def eco_stitch(top, dirs, sources, out, die_spef=None, leaf_insts=()):
    leaf = set(leaf_insts)
    dirs = dirs.copy()
    for cell, instance, _ in top.insts:
        if instance.startswith("qcseco_"):
            leaf.add(instance)
            dirs[cell] = {"A": ("input", None, None), "Y": ("output", None, None)}
    return make_stitch(top, dirs, sources, out, die_spef, leaf)

die_sta.write_stitch = eco_stitch
die_sta.ctree_top = eco_tree
runpy.run_path(str(Path(__file__).resolve().parents[1] / "clock/parent_sta.py"), run_name="__main__")
