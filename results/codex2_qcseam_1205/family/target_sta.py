"""Run baseline seam discovery then stitch an ECO parent with the same ports."""
import json
import os
from pathlib import Path
import runpy
import sys

# Keep original frozen baselines; use the positive-pulse tree for every ECO.
out = Path(sys.argv[sys.argv.index("--out") + 1])
if out.parent.parent.resolve() == Path(__file__).resolve().parent / "data_frozen" and out.name in ("run1", "run2", "run3", "balanced"):
    import subprocess
    root = Path(__file__).resolve().parents[1]
    cone = out.parent / "invtree"
    if not cone.exists():
        subprocess.run([sys.executable, str(root/"cones/prune.py"), str(root/"clock/invtree"),
                        sys.argv[sys.argv.index("--top") + 1], str(cone)], check=True)
    sys.argv[sys.argv.index("--tree") + 1] = str(cone.resolve())
    compact = root / "fast/integrated/parts"
    inventory = json.loads((root / "fast/inventory.json").read_text())
    for group in json.loads(Path(os.environ["TARGETS"]).read_text()):
        row = inventory[group]
        for kind, selected in (("src", "selected_outputs"), ("dst", "selected_inputs")):
            provenance = json.loads((compact / row[kind+"_type"] / "source_ilm.json").read_text())
            if row[kind+"_pin"] not in provenance[selected]:
                raise ValueError(f"compact ILM omits {kind} pin of {group}")
    sys.argv.extend(["--parts",str(compact)])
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

all_seams = die_sta.die_seams
def select_seams(top, parts):
    expected = set(json.loads(Path(os.environ["TARGETS"]).read_text()))
    selected = [s for s in all_seams(top, parts) if s["src"] + "->" + s["dst"] + "/" + s["dst_bus"] in expected]
    found = {s["src"] + "->" + s["dst"] + "/" + s["dst_bus"] for s in selected}
    if found != expected:
        raise ValueError(f"missing target groups {expected - found}")
    return selected
die_sta.die_seams = select_seams
die_sta.write_stitch = eco_stitch
die_sta.ctree_top = eco_tree
runpy.run_path(str(Path(__file__).resolve().parents[1] / "clock/parent_sta.py"), run_name="__main__")
