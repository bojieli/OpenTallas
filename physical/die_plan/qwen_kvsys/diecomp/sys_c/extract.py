#!/usr/bin/env python3
"""DIECOMP compiler input for the KV type kv3_sys_c, extracted from a plan, its strict bind and the QC peer bind (never typed).

The cross-die status codec is ONE row (links[0].status_codec, read from the QC transmitter); the KV receiver parameter is derived
from it and checked against the bound KV instance with tools/die_plan/peer_abi.py (C-XDIE-ABI-MISMATCH).  A bound receiver that
does not accept the codec is an error, not an input.

    extract.py --tools tools/die_plan --src KV_TREE --plan PLAN --bind KV_BIND --qc QC_TREE:QC_BIND > sys_c-input.json
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

TYPE = "kv3_sys_c"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest() if Path(path).is_file() else None


def derive_receiver(codec):
    """link row -> parameters of the KV receiver"""
    return {"OBS1_COMPAT": 1 if codec == "v1" else 0}


def check_link(codec, kv_end):
    if codec not in kv_end["status_rx_accepts"]:
        raise ValueError(f"C-XDIE-ABI-MISMATCH: QC status codec {codec}, KV receiver accepts {kv_end['status_rx_accepts']}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    for n in ("tools", "src", "plan", "bind", "qc"):
        ap.add_argument("--" + n, required=True)
    a = ap.parse_args(argv)
    sys.path.insert(0, a.tools)
    import peer_abi as PA
    src, plan = Path(a.src), json.loads(Path(a.plan).read_text())
    ptype = plan["partition_types"][TYPE]
    parts = [p for p in plan["partitions"] if p["type"] == TYPE]
    names = {p["name"] for p in parts}
    qt, _, qb = a.qc.partition(":")
    qc = PA.describe_status_end("qc", qt, qb or None)
    kv = PA.describe_status_end("kv", a.src, a.bind)
    if not (qc.get("known") and kv.get("known")):
        raise ValueError(f"unreadable link end: qc {qc.get('why')} kv {kv.get('why')}")
    check_link(qc["status_tx"], kv)
    ports = {p["id"]: p for p in plan["ports"]}
    dataflow = []
    for lane in plan["lanes"]:
        route = [ports[i] for i in lane["ports"]]
        ends = [r.get(e, {}) for r in route for e in ("src", "dst")]
        if any(e.get("part") in names for e in ends):
            dataflow.append({"id": lane["id"], "timing": f"fixed:{lane.get('fixed_cycles')}",
                             "route": [{k: r.get(k) for k in ("src", "dst", "kind", "width")} for r in route]})
    macros = []
    for c in ptype["contents"]:
        views = {k: sha(src / c[k]) for k in ("lef", "lib") if isinstance(c.get(k), str)}
        macros.append({**{k: c[k] for k in ("inst", "module", "origin_um", "orient") if k in c}, "views": views})
    die = plan["die"]
    return {
        "schema": "diecomp.input.v0", "die": "qwen_kvsys",
        "policy": {"period_ps": die["period_ps"], "reach_um": die.get("reach_um"), "grid_um": die.get("grid_um")},
        "types": [{"id": TYPE, "form": "custom block (macros + glue, no hard cores)", "macros": macros,
                   "buses": ptype["buses"], "leaf_params": [
                       {"local_re": "d2d_kv", "module": kv["module"], "params": derive_receiver(qc["status_tx"]),
                        "from": "links[0].status_codec"}],
                   "verilog_defines": ptype.get("verilog_defines", [])}],
        "instances": [{"id": p["name"], "type": TYPE} for p in parts],
        "dataflow": dataflow,
        "links": [{"id": "QC-KV", "tx": "qwen_compute.u_d2d_rom", "rx": "qwen_kvsys.sys_c.u_d2d_kv",
                   "status_codec": qc["status_tx"], "tx_module": qc["module"], "rx_module": kv["module"],
                   "rx_params_bound": kv["params"],
                   "period": "link calendar and token period are hashed link rows (open: see obligations)"}],
        "obligations": [
            {"kind": "rom_profile", "inst": "u_bound.u_dcal.u_profile",
             "why": "the token period is T 293439 (main cbd0b0125d6); the sys_c calendar ROM must carry "
                    "dcal_rom/profiles/cal_pair_onet_1203 (KV-PERIOD-R, adoption held on PC calendar IDs)"}],
        "hints": {"outline_um": ptype["outline_um"], "internal_stations": ptype.get("internal_stations", []),
                  "ft_slots": ptype.get("ft_slots", [])},
        "source": {"plan": str(a.plan), "plan_sha256": sha(a.plan),
                   "kv_bound_rtl_sha256": sha(Path(a.bind) / "rtl" / kv["file"]),
                   "qc_bound_rtl_sha256": sha(Path(qb or "/nonexistent") / "rtl" / qc["file"])},
    }


if __name__ == "__main__":
    print(json.dumps(main(), indent=1, sort_keys=True))
