#!/usr/bin/env python3
"""KV-HG 2026-12-25: as-built definition with the boot-loaded lane values, from the current one.

  asbuilt_hb.py plan_of_record/asbuilt_v5_R2e.json OUT.json

Changes: netlist and map (kv_hubboot_netlist.py), the param_regen hook, the new RTL files.  Stops if the input is not the
definition the netlist was made from."""
import json
import sys

NET = "physical/die_plan/qwen_kvsys/bind/kv45/die_bound_native_mission_lc_kst2"
HB = "rtl/qwen_sys/kv_hubboot_20261225/"
FILES = [HB + f for f in ("qkd_ahub_static_dw_st.sv", "qkd_kv_hub_boot_ext.sv", "qkd_kv_hub_boot_ext_hubc.sv", "qkd_kv_hub_glue.sv",
                          "qkd_kv_hub_start.sv", "qkd_kv_lane_ring.sv", "qkd_kvs_attn_r18.sv")]
FILES += ["rtl/qwen_sys/kv_bootage_20261019/qkd_kvs_attn_r17.sv", "rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbfl.sv"]
# environment the bind and every compile of this definition need (kv_bootage.py)
ENV = dict(OT_KV_BOOT_WIDE="1", OT_KV_BOOT_AGES="1", OT_KV_PVFIN_FLOOR="1")


def convert(d):
    if d["netlist"] != [NET + ".v.gz"] or d["map_file"] != "inputs/asbuilt_map_binder2_kst2.json":
        raise ValueError(f"unexpected input: netlist {d['netlist']} map {d['map_file']}")
    p = d["param_regen"]
    if p["file"] != "physical/die_plan/qwen_kvsys/r8/kv_pv_col_regen_d24.py":
        raise ValueError(f"unexpected hook {p['file']}")
    old = p["declare"].pop("qkd_kvs_attn_fl")
    if old != {"ZB_ADD": 0, "FR_LEAD": 0}:
        raise ValueError(f"unexpected declare {old}")
    d["netlist"], d["map_file"] = [NET + "_hb.v.gz"], "inputs/asbuilt_map_binder2_kst2_hb.json"
    p["file"] = "physical/die_plan/qwen_kvsys/r8/kv_pv_col_regen_hb.py"
    p["declare"]["qkd_kvs_attn_fl_r18"] = {"FR_LEAD": 0}
    for f in FILES:
        if f not in d["prefer"]:
            d["prefer"].append(f)
    d["kv_hub_boot"] = dict(env=ENV, note="KV-HG 12-25: lane values of hub_C and the E read start come from boot words "
                            "(tools/qwen_kv_die/kv_hub_boot_fields.py); derived values in param_regen.json record.boot_values; "
                            "bind check tools/qwen_kv_die/kv_join_go_check.py")
    return d


if __name__ == "__main__":
    d = convert(json.load(open(sys.argv[1])))
    json.dump(d, open(sys.argv[2], "w"), indent=1)
    print("written", sys.argv[2])
