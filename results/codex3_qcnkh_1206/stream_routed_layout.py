"""Create the filled stream while the separately admitted deck is queued."""
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root / "tool-b80"))
import merged_gds_drc as deck

def sha(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def load(path):
    return json.loads(Path(path).read_text())

assert os.getuid() != 0
routed = root.parent / "routed-export/5a5bf603105a"
receipt = load(routed / "EXPORT.json")
odb = routed / "base/6_final.odb"
parent_def = routed / "base/6_final.def"
assert sha(odb) == receipt["sha256"]["base/6_final.odb"]
assert sha(parent_def) == receipt["sha256"]["base/6_final.def"]

previous = root / "full/98d4d8d2c8f1"
reference = load(previous / "verdict.json")
assert reference["verdict"] == "PASS" and reference["tool_sha256"] == deck.tool_sha256()
order = load(previous / "args.json")
bind = load(previous / "bindings.json")
out = root / "stream" / "5a5bf603105a"
out.mkdir(parents=True, exist_ok=False)
lefs = [Path(order[i + 1]) for i, option in enumerate(order) if option == "--lef"]
lef_dir = out / "lefs"
lef_dir.mkdir()
for i, lef in enumerate(lefs):
    os.link(lef, lef_dir / f"{i}_{lef.name}")
cores = []
for i, option in enumerate(order):
    if option == "--core":
        master, source_odb = order[i + 1].split("=", 1)
        assert sha(source_odb) == bind[master]["sha256"] == reference["core_db_sha256"][master]
        cores.append((master, str(previous / f"core_{master}.gds")))

a = SimpleNamespace(out=str(out), parent_def=str(parent_def), design="qfd_tile_nk_a0c",
                    deck="beol", allow_empty="^ot_rom_4096x266_m8$", lef=[str(p) for p in lefs])
mounts = dict(out="/out", tool="/tool", lefs="/lefs", pdef="/pdef",
              **{f"core{i}": f"/core{i}" for i in range(len(cores))})
script = deck.build_script(a, cores, mounts)
# The stock parent-mode command already writes merged.gds. Keep that command
# and the identical stream inputs. The full deck remains a separate job.
lines = script.splitlines()
end = next(i for i, line in enumerate(lines) if " -rd mode=parent " in line)
(out / "layout.sh").write_text("\n".join(lines[:end + 1]) + "\n")
image = "openroad/orfs:asap7lock"
cmd = ["docker", "run", "--rm", "--memory", "12g", "--user", f"{os.getuid()}:{os.getgid()}",
       "-v", f"{out}:/out", "-v", f"{root / 'tool-b80'}:/tool:ro",
       "-v", f"{lef_dir}:/lefs:ro", "-v", f"{parent_def.parent}:/pdef:ro"]
for i, (_, gds) in enumerate(cores):
    cmd += ["-v", f"{Path(gds).parent}:/core{i}:ro"]
with (out / "run.log").open("w") as log:
    subprocess.run(cmd + [image, "bash", "/out/layout.sh"], check=True, stdout=log, stderr=subprocess.STDOUT)
cells = load(out / "parent_cells.json")
assert not cells["missing"] and not cells["empty_allowed"]
assert cells["nested_cells_empty"] == {"ot_qwen_tile_romleaf": ["ot_rom_4096x266_m8"]}
assert Counter(cell["master"] for cell in cells["hard_core_insts"]) == {
    "ot_qwen_tile_node": 1, "ot_qwen_tile_romleaf": 10, "ot_qwen_tile_lsl_rawfault_m3": 8}
meta = dict(master=a.design, db=str(odb), db_sha256=sha(odb),
            parent_def_sha256=sha(parent_def), gds_sha256=sha(out / "merged.gds"),
            nested_child_odb_sha256=reference["core_db_sha256"],
            empty_cells=["ot_rom_4096x266_m8"], merged_drc="PENDING")
(out / "merged.gds.json").write_text(json.dumps(meta, indent=2) + "\n")
print("FILLED_STREAM_PENDING_MERGED_DRC", out, meta["gds_sha256"], flush=True)
