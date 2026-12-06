"""Bind and judge the completed resumed BEOL windows using the pinned kit tools."""
from argparse import Namespace
import json
from pathlib import Path
import sys

sys.path.insert(0, "/work")
import merged_gds_drc as mdrc

out = Path("/out/merged")
meta = json.loads((out / "run_meta.json").read_text())
parent = Path(meta["parent_def"])
pack = Path("/pack")
bound = json.loads((pack / "core_map.json").read_text())
cores = sorted((name, str(pack / path)) for name, path in bound.items())
assert mdrc.sha256_file(parent) == meta["parent_def_sha256"]
assert mdrc.tool_sha256() == meta["tool_sha256"]
assert meta["core_sha256"] == {name: mdrc.sha256_file(path) for name, path in cores}
assert mdrc.sha256_file(out / "beol.lydrc") == mdrc.PINNED_BEOL_DECK_SHA256
inventory = json.loads((out.parent / "empty_hierarchy.json").read_text())
if inventory["unmodelled_nonmemory"]:
    raise ValueError("Merged GDS contains unfilled non-memory cells")
(out / "run_complete").write_text("OT_MGD_DONE\n")
args = Namespace(out=str(out), parent_def=str(parent), halo_um=meta["halo_um"], local=True,
                 lef=[str(p) for p in sorted(Path("/work/macros").glob("*.lef"))],
                 image="openroad/orfs:asap7lock", mem_gb=72, _witness_cores=cores)
rc = mdrc.verdict(args)
result = json.loads((out / "verdict.json").read_text())
owner = json.loads((out.parent / "initial_owner_status.json").read_text())
owner.update(merged_status=result["verdict"], streamed_empty_inventory=inventory)
(out.parent / "owner_status.json").write_text(json.dumps(owner, indent=2) + "\n")
sys.exit(rc)
