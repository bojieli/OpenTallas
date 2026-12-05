"""Merge a routed crossing with the six LEF-matched core layouts in the parent inventory."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

p = argparse.ArgumentParser()
p.add_argument("tools", type=Path)
p.add_argument("inventory", type=Path)
p.add_argument("lef_dir", type=Path)
p.add_argument("routed_def", type=Path)
p.add_argument("output", type=Path)
args = p.parse_args()
args.output.mkdir(exist_ok=False)
inv = json.loads(args.inventory.read_text())
lefs = sorted(args.lef_dir.glob("*.lef"))
if len(lefs) != 6:
    raise ValueError(f"Expected six crossing masters, found {len(lefs)}")

def check_digest(path, expected):
    with path.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    if digest != expected:
        raise ValueError(f"Mismatched SHA256 for {path}")

cmd = [sys.executable, "-I", str(args.tools / "merged_gds_drc.py"), "run",
       "--parent-def", str(args.routed_def), "--design", "kv3_hgland_e", "--deck", "beol",
       "--out", str(args.output), "--mem-gb", "48"]
allow_empty = set()
odb_map = {}
for lef in lefs:
    master = lef.stem
    record = inv[master]
    gds, odb = Path(record["gds"]), Path(record["odb"])
    check_digest(lef, record["lef_sha256"])
    check_digest(gds, record["gds_sha256"])
    check_digest(odb, record["odb_sha256"])
    meta = json.loads(Path(str(gds) + ".json").read_text())
    if meta.get("db_sha256") != record["odb_sha256"]:
        raise ValueError(f"Source database mismatch for {master}")
    allow_empty.update(re.escape(cell) for cell in meta.get("empty_cells", []) if cell.startswith("ot_rom_"))
    odb_map[master] = str(odb)
    cmd.extend(["--core", f"{master}={gds}", "--lef", str(lef)])
if allow_empty:
    cmd.extend(["--allow-empty", "^(?:" + "|".join(sorted(allow_empty)) + ")$"])
map_path = args.output / "core_odb_map.json"
map_path.write_text(json.dumps(odb_map, indent=2))
subprocess.run(cmd, check=True, env={**os.environ, "OT_MDRC_CORE_ODB_MAP": str(map_path.resolve())})
