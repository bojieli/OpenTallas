"""Run a stitched parent with built tree and existing ILM files. All results must be private."""
import argparse
from pathlib import Path
import re
import shutil
import sys

p = argparse.ArgumentParser()
for arg in ("top", "tree", "out"):
    p.add_argument("--"+arg, required=True, type=Path)
p.add_argument("--inputs", type=Path, default=Path("/srv/opentallas-scratch2/claude/PARENT-HOLD/qc"))
p.add_argument("--parts", type=Path)
p.add_argument("--threads", type=int, default=4)
p.add_argument("--setup-uncertainty", type=float, default=60)
p.add_argument("--corner", choices=("FF","TT"), action="append")
a = p.parse_args()
sys.dont_write_bytecode = True
sys.path[:0] = [str(a.inputs), str(a.inputs / "tools/die_plan")]
import parent_hold
import die_sta
die_sta.UNC_SETUP_PS = a.setup_uncertainty
parts = (a.parts or (a.inputs / "parts")).resolve()
for module in set(re.findall(r"^    (\S+) \S+ \($", a.top.read_text(), flags=re.M)):
    ilm = a.out / "ilm" / module
    ilm.mkdir(parents=True, exist_ok=False)
    for ext in ("v", "spef"):
        n = f"6_final.{ext}"
        src = parts / module / n
        if not src.is_file():
            raise FileNotFoundError(src)
        (ilm / n).symlink_to(src)
    shutil.copyfile(parts / module / "source_ilm.json", ilm / "ilm.json")
sys.argv = ["die_sta.py", "run", "--top", str(a.top.resolve()), "--parts", str(parts),
            "--out", str(a.out.resolve()), "--mode", "ilm", "--spine-tree", str(a.tree.resolve()),
            "--threads", str(a.threads), "--libdir", str(a.inputs / "libs/std")]
for lib in parent_hold.lib_args(a.inputs):
    sys.argv += ["--lib", lib]
for corner in a.corner or ["FF","TT"]:
    sys.argv += ["--corner", corner]
sys.exit(die_sta.main())
