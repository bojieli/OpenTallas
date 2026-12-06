#!/usr/bin/env python3
"""Check one routed QC parent against the same verified filled NK layout."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
MASTER = "qfd_tile_nk_a0c"
CORE_ODB = "bfa23d1f3970648140f3965ea90a5e66bf21a652a1baa7d6842e063ca845d145"
NODE_ODB = "98d4d8d2c8f129e2b8a3467dc3e8555ca7acd1b25c939276d14bc70f063d4213"
ROM = "ot_rom_4096x266_m8"

def load(path):
    return json.loads(path.read_text())

def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def save(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n")

def main():
    assert os.getuid() != 0
    row = sys.argv[1]
    assert re.fullmatch(r"qwen_compute__cb[fn]_[a-z0-9_]+__[0-9a-f]{8}", row)
    source = ROOT / "inputs" / row
    out = ROOT / "results" / row
    out.mkdir(parents=True, exist_ok=False)
    core = ROOT / "core" / "merged.gds"
    core_meta = load(core.with_suffix(".gds.json"))
    assert core_meta["db_sha256"] == CORE_ODB
    assert core_meta["nested_child_odb_sha256"]["ot_qwen_tile_node"] == NODE_ODB
    assert core_meta["empty_cells"] == [ROM]
    assert digest(core) == core_meta["gds_sha256"]
    original = load(source / "record.json")
    assert original["static"][MASTER]["core_odb_sha256"] == CORE_ODB
    odb_sha = digest(source / "6_final.odb")
    assert odb_sha == original["odb_sha256"] and odb_sha.startswith(row[-8:])
    parent_def = source / "6_final.def"
    if not parent_def.is_file():
        parent_def = out / "6_final.def"
        with parent_def.open("xb") as output:
            subprocess.run(["zstd","-dc",str(source / "6_final.def.zst")], stdout=output, check=True)
    def_sha = digest(parent_def)
    assert def_sha == original["mgd"]["parent_def_sha256"]
    design = original["design"]
    cmd = [sys.executable, "-I", str(ROOT / "tool-b80" / "merged_gds_drc.py"), "run",
           "--design", design, "--parent-def", str(parent_def), "--core", f"{MASTER}={core}",
           "--allow-empty", rf"^{ROM}(?:\$\d+)?$", "--mem-gb", "48", "--out", str(out / "mgd")]
    for lef in sorted((source / "lef").glob("*.lef")) + [ROOT / "rom.lef"]:
        cmd.extend(["--lef", str(lef)])
    data = dict(design=design, odb_sha256=odb_sha, def_sha256=def_sha,
                initial_record_sha256=digest(source / "signoff.json"),
                core_odb_sha256=CORE_ODB, core_gds_sha256=core_meta["gds_sha256"],
                node_odb_sha256=NODE_ODB, command=cmd)
    save(out / "inputs.json", data)
    with (out / "run.log").open("xb") as log:
        env = dict(os.environ, OT_MDRC_CORE_ODB_MAP=str(ROOT / "core" / "odb_map.json"))
        run = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT, env=env)
    verdict = load(out / "mgd" / "verdict.json")
    cells = load(out / "mgd" / "parent_cells.json")
    data.update(verdict=verdict["verdict"], tool_rc=run.returncode, problems=verdict.get("problems"),
                new_hardcore=verdict.get("new_hardcore"), new_parent=verdict.get("new_parent"),
                new_unchecked=verdict.get("new_unchecked"), nested_empty=cells.get("nested_cells_empty"),
                missing=cells["missing"], empty_allowed=cells["empty_allowed"])
    assert not cells["missing"] and not cells["empty_allowed"]
    nested = verdict.get("nested_empty_cells", {})
    assert set(nested) == {MASTER} and set(nested[MASTER]) == {ROM}
    assert [inst["master"] for inst in cells["hard_core_insts"]] == [MASTER] * original["macros"][MASTER]
    save(out / "result.json", data)
    print(row, data["verdict"], data["new_hardcore"], data["new_parent"], flush=True)
    return run.returncode

if __name__ == "__main__":
    sys.exit(main())
