#!/usr/bin/env python3
"""rows_kv_pc_hubwi_retime.py IN OUT REPORT TYPE [TYPE ...] : C-KV-PC-HUBWI-RETIME for kv3_pc_v1 types.  Adds the verilog
defines OT_KV_PC_HOST_RELEASE20 (existing host reset release, +1 cycle), OT_KV_PC_HBM_RELEASE20 (same for the HBM-domain
reset, +1 cycle) and OT_KVS_GRP_LVREG (group-tile local view registered behind the tap mux, same cycle; strap constant).
The source tree needs the guarded qkd_host_pc_slice_die.sv with its split-lane receipt re-issued
(split_lane_reference_export.py rereceipt) and bind/kv45/group_r2c_native.sv.  The release copies are only spread over
the loads when the kit's synthesis env sets OT_RST_COPIES_MAX (<= 64 recommended); without it copy 0 drives every load."""
import json, sys
from pathlib import Path

DEFINES = ("OT_KV_PC_HOST_RELEASE20", "OT_KV_PC_HBM_RELEASE20", "OT_KVS_GRP_LVREG")


def apply(plan, types):
    for t in types:
        d = plan["partition_types"][t].setdefault("verilog_defines", [])
        if "OT_KV_PC_HBM_RELEASE20" in d:
            raise SystemExit(f"{t}: row already applied")
        d.extend(x for x in DEFINES if x not in d)
    return plan


def main(argv):
    src, out, report, types = Path(argv[0]), Path(argv[1]), Path(argv[2]), argv[3:]
    if not types:
        raise SystemExit("name at least one partition type")
    out.write_text(json.dumps(apply(json.loads(src.read_text()), types), indent=1) + "\n")
    report.write_text(json.dumps({"row": "C-KV-PC-HUBWI-RETIME", "types": types, "defines": DEFINES,
                                  "host_reset_release_cycles_added": 1, "hbm_reset_release_cycles_added": 1,
                                  "data_cycles_added": 0}, indent=1) + "\n")
    print("KV_PC_HUBWI_RETIME")


if __name__ == "__main__":
    main(sys.argv[1:])
