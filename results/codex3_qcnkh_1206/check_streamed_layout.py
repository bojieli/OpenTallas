"""Run the pinned full merged deck with three workers on the sealed stream."""
import hashlib
import json
import os
from pathlib import Path
import sys
from types import SimpleNamespace

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root / "tool-b80"))
import merged_gds_drc as deck

def sha(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def read(path):
    return json.loads(Path(path).read_text())

assert os.getuid() != 0
tag = "5a5bf603105a"
stream = root / "stream" / tag
data = read(stream / "merged.gds.json")
routed = root.parent / "routed-export" / tag
parent_def = routed / "base/6_final.def"
assert data["db_sha256"] == sha(routed / "base/6_final.odb")
assert data["parent_def_sha256"] == sha(parent_def)
assert data["gds_sha256"] == sha(stream / "merged.gds")
reference = root / "full/98d4d8d2c8f1"
baseline = read(reference / "verdict.json")
assert baseline["verdict"] == "PASS" and baseline["tool_sha256"] == deck.tool_sha256()
assert data["nested_child_odb_sha256"] == baseline["core_db_sha256"]
out = root / "stream-checked" / tag
out.mkdir(parents=True, exist_ok=False)
for name in ("merged.gds", "macros_only.gds", "parent_only.gds", "parent_cells.json"):
    os.link(stream / name, out / name)
fills = out / "fill_inputs"
fills.mkdir()
order = read(reference / "args.json")
lefs = []
cores = []
for i, option in enumerate(order):
    if option == "--lef":
        lefs.append(order[i + 1])
    elif option == "--core":
        master, odb = order[i + 1].split("=", 1)
        assert sha(odb) == baseline["core_db_sha256"][master]
        source = reference / f"core_{master}.gds"
        path = fills / source.name
        os.link(source, path)
        meta = read(source.with_suffix(".gds.json"))
        meta.update(db=odb, db_sha256=sha(odb), gds_sha256=sha(path))
        path.with_suffix(".gds.json").write_text(json.dumps(meta, indent=2) + "\n")
        cores.append(f"{master}={path}")

stock_script = deck.build_script
stock_windows = deck.window_lines
def three_windows(outdir, tool, deck_file, jobs=6):
    return stock_windows(outdir, tool, deck_file, jobs=3)

def already_streamed(a, cores, paths):
    lines = stock_script(a, cores, paths).splitlines()
    end = next(i for i, line in enumerate(lines) if " -rd mode=parent " in line)
    return "\n".join(lines[:3] + lines[end + 1:]) + "\n"

deck.build_script = already_streamed
deck.window_lines = three_windows
args = SimpleNamespace(out=str(out), parent_def=str(parent_def), design="qfd_tile_nk_a0c", lef=lefs, core=cores,
                       allow_empty="^ot_rom_4096x266_m8$", halo_um=1.0, deck="beol", local=False, hier=False,
                       image="openroad/orfs:asap7lock", mem_gb=20)
status = deck.run(args)
if status:
    raise SystemExit(status)
verdict = read(out / "verdict.json")
cells = read(out / "parent_cells.json")
assert verdict["verdict"] == "PASS"
assert verdict["parent_def_sha256"] == data["parent_def_sha256"] == sha(parent_def)
assert verdict["core_db_sha256"] == data["nested_child_odb_sha256"]
assert data["gds_sha256"] == sha(out / "merged.gds")
assert cells["missing"] == cells["empty_allowed"] == []
assert cells["nested_cells_empty"] == {"ot_qwen_tile_romleaf": ["ot_rom_4096x266_m8"]}
data["merged_drc"] = "PASS"
(out / "merged.gds.json").write_text(json.dumps(data, indent=2) + "\n")
print("REPAIRED_NK_MERGED_PASS", data["db_sha256"], data["gds_sha256"], flush=True)
