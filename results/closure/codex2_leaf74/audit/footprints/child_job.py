import json
import os
import subprocess
from pathlib import Path
d = Path(__file__).resolve().parent
pack = d.parents[1] / "core-pack"
mapping = json.loads((pack / "witness_map.json").read_text())
receipts = json.loads((pack / "core_receipts.json").read_text())
out = d / "child_boxes"
out.mkdir(exist_ok=True)
rows = {}
for rec in receipts:
    if not any(k.startswith("ot_sram_") for k in rec["nested_empty"]):
        continue
    m = rec["master"]
    db = (pack / mapping[m]).resolve(strict=True)
    assert db.is_relative_to(pack)
    cmd = ["docker","run","--rm","--user",f"{os.getuid()}:{os.getgid()}","--cpus=2",
           "-e","HOME=/tmp","-e",f"CHECK_MASTER={m}","-e",f"CHECK_SHA={rec['source_odb_sha256']}",
           "-v",f"{d}:/audit:ro","-v",f"{db}:/db.odb:ro","-v",f"{out}:/out",
           "openroad/orfs:asap7lock","/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad",
           "-threads","2","-python","-exit","/audit/read_child.py"]
    subprocess.run(cmd, check=True)
    rows[m] = json.loads((out / f"{m}.json").read_text())
    assert rows[m]["memories"], m
(out / "nested.json").write_text(json.dumps(rows, indent=2) + "\n")
print("nested SRAMs",sum(len(r["memories"]) for r in rows.values()),flush=True)
