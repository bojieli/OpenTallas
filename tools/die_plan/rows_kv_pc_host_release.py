#!/usr/bin/env python3
"""rows_kv_pc_host_release.py IN OUT REPORT : C-KV-PC-HOST-RELEASE20, kv3_pc_v3 only.  Defines OT_KV_PC_HOST_RELEASE20 (20 reset
copies per HBM slice, host reset release +1 cycle, no data cycles).  Needs the source tree to carry the guarded
qkd_host_pc_slice_die.sv and its re-issued split-lane reference."""
import json, sys
from pathlib import Path

src, out, report = map(Path, sys.argv[1:4])
plan = json.loads(src.read_text())
defines = plan["partition_types"]["kv3_pc_v3"].setdefault("verilog_defines", [])
if "OT_KV_PC_HOST_RELEASE20" in defines:
    raise SystemExit("PC host reset-release row already applied")
defines.append("OT_KV_PC_HOST_RELEASE20")
out.write_text(json.dumps(plan, indent=1) + "\n")
report.write_text(json.dumps({"row": "C-KV-PC-HOST-RELEASE20", "types": ["kv3_pc_v3"], "host_reset_release_cycles_added": 1,
                              "data_cycles_added": 0, "copies_per_slice": 20}, indent=1) + "\n")
print("PC_HOST_RELEASE20")
