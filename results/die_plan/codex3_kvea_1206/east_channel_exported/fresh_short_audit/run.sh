#!/usr/bin/env bash
set -euo pipefail
tool=/srv/opentallas-scratch3/claude/rt-data/5099653cd004/tools/die_plan
export CORE_ODB_PATH=/srv/opentallas-scratch2/claude/COREGDS-PACK/odb
export EXPORT_DIR=$(realpath ../../ea_east_channel_routed_export)
python3 - <<'PY'
import json
import os
import re
from decimal import Decimal
from pathlib import Path

export = Path(os.environ["EXPORT_DIR"])
stage1 = json.loads((export / "stage1.json").read_text())
masters = {}
with (export / "6_final.def").open() as design:
    for line in design:
        if line.startswith("END COMPONENTS"):
            break
        entry = re.match(r"\s*-\s+(u_head2_e[04])\s+(\S+)", line)
        if entry:
            masters[entry[1]] = entry[2]

with Path("new_markers.jsonl").open("w") as out:
    for index, item in enumerate(stage1["fresh_drc"]["short_markers"]):
        bbox, layer = item["bbox"].split(" on Layer ")
        coords = [int(Decimal(x.strip()) * 4000) for pair in bbox.split(" - ")
                  for x in pair.strip("()").split(",")]
        source_inst = next(part[5:] for part in item["sources"].split() if part.startswith("inst:"))
        row = dict(zone="HARDCORE", category=f"SHORT.{layer}", bbox_dbu=coords,
                   window=index, master=masters[source_inst], count=1)
        print(json.dumps(row), file=out)

paths = {}
for core, info in stage1["core_lineage"].items():
    master = f"kv3_head_eighth_{core}"
    basename = f'{master}__{info["odb_sha256"][:12]}.odb'
    assert (Path(os.environ["CORE_ODB_PATH"]) / basename).is_file()
    paths[master] = f"/cores/{basename}"
Path("cores.json").write_text(json.dumps(paths))
PY
sha256sum "$tool/merged_net_witness_odb.py" "$EXPORT_DIR/6_final.odb" "$EXPORT_DIR/fresh.rpt" new_markers.jsonl > inputs.sha256
docker run --rm --user "$(id -u):$(id -g)" --cpus=2 -e HOME=/tmp \
    -v "$PWD:/out" -v "$EXPORT_DIR:/export:ro" -v "$tool:/tool:ro" \
    -v "$CORE_ODB_PATH:/cores:ro" -e NW_OUT=/out -e NW_PARENT_ODB=/export/6_final.odb \
    -e NW_CORES="$(cat cores.json)" openroad/orfs:asap7lock \
    /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -python -no_init -exit /tool/merged_net_witness_odb.py
PYTHONDONTWRITEBYTECODE=1 python3 - "$tool" <<'PY'
import json
from pathlib import Path
import sys
sys.path.insert(0, sys.argv[1])
from merged_net_witness import witness

source = json.loads(Path("../../ea_east_channel_routed_export/stage1.json").read_text())["fresh_drc"]["short_markers"]
rows = json.loads(Path("net_ownership.json").read_text())
assert len(rows) == len(source)
for row in rows:
    assert f'inst:{row["inst"]}' in source[row["window"]]["sources"]
    row["same_pin_witness"] = witness(row)
Path("fresh_short_witness.json").write_text(json.dumps(rows, indent=2) + "\n")
PY
