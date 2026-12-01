#!/usr/bin/env python3
"""rows_kv_hubwi_host_stations.py IN OUT REPORT : bind the KV-HR-DEEPCLK host parent on kv3_hub_Wi (KVT-HUBWI 12-01).

The C2 tree still binds physical/die_plan/qwen_kvsys/bind/kv_host_wi/parent.sv of 11-18 (sha 3b1b89ee), the parent from before
main 261f8e4cf31 (11-24): +1 boundary station on 5 hr-core output bundles (peer allocated_valid -> prompt among them: zero-wire
TT floor -196 ps without it) and negative-level lockup latches on the ingest / order inputs.  That commit was LEC-proven
(69722/69722, declared cycles) and passed the hroot_full protocol sim; its plan row stayed DIAGNOSTIC and was never composed.

The row regenerates the parent in the (private, forked) row tree with the committed generator
tools/die_plan/kv_hubwi_parent_stations.py and requires the exact input and output hashes.  It does NOT close the type: the
cdc_hi.rdata -> ingest.d_v and cdc_ci.wfull -> ingest.w_rdy paths and the host-core placement are open.
Run by row_gate in its launch tree (IN is <gate>/work/*.json); no other plan key changes."""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

OLD = "3b1b89ee3a90cd5856cefb33c1de4aa72c42ca3f7bfd67bdf74acfa5073e633a"
NEW = "f85496ee4e54ec02c702113fe9d6595448e273d166587a949ce57bed245e6b44"
SPEC = {"schema": "kv-hubwi.parent_stations_spec.v1",
        "note": "KV-HR-DEEPCLK 11-24, COORD ruling 03:1x (pre-approved cycles): +1 station per bundle on hr core boundary paths under the 150 ps wire+margin budget (per-path census bnd.py on signed hr libs, early-tap credit); lockup latches on the ingest / order inputs with a setup arc <= 227 ps (residual clock skew fallback). Ready / reset ports are never stationed (ingest d_rdy, prompt host_rst_n excluded).",
        "stations": [
            {"inst": "host__qkd_hr_core_guard", "prefixes": ["u_native__request_", "u_native__result_cr", "u_native__cancel_released"], "stages": 1},
            {"inst": "host__qkd_hr_core_peer", "prefixes": ["u_peer_codec__cancel_release_", "u_coordinator__dispatch", "u_coordinator__token_grant_", "u_coordinator__allocated_", "u_coordinator__fault", "u_coordinator__identity_fault"], "stages": 1},
            {"inst": "host__qkd_hr_core_queue", "prefixes": ["u_marker_consumer__certificate_", "u_bootbarrier__out_"], "stages": 1},
            {"inst": "host__qkd_hr_cdc_pc", "prefixes": ["u_rx__o_"], "stages": 1},
            {"inst": "host__qkd_hr_core_tx", "prefixes": ["u_ctrl__cancel_valid", "u_ctrl__cancel_tag", "u_ctrl__cancel_generation"], "stages": 1}],
        "latches": [
            {"inst": "host__qkd_hr_ingest_eng", "ports": ["d_data", "d_v", "in_v"]},
            {"inst": "host__qkd_hr_core_order", "ports": ["u_dispatch__hb_cr", "u_dispatch__ing"]}]}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def put(p, data):
    tmp = p.with_name(p.name + ".rowtmp")
    tmp.write_bytes(data)
    os.replace(tmp, p)          # new inode: never writes through a hard link


def main():
    src, out, rep = (Path(a).resolve() for a in sys.argv[1:4])
    root = Path.cwd()          # the gate's launch tree: rt tools, the private fork's data (symlinked)
    d = (root / "physical/die_plan/qwen_kvsys/bind/kv_host_wi").resolve()
    if not src.parent.parent in d.parents:
        raise SystemExit(f"HUBWI-STATIONS: {d} is outside this gate's directory {src.parent.parent}: never write a shared tree")
    raw = json.loads(src.read_text())
    have = sha(d / "parent.sv")
    if have not in (OLD, NEW):
        raise SystemExit(f"HUBWI-STATIONS: parent.sv {have[:12]} is neither the pre-station parent nor the proven one")
    if have == OLD:
        gen = root / "tools/die_plan/kv_hubwi_parent_stations.py"
        if not gen.is_file():
            raise SystemExit("HUBWI-STATIONS: generator kv_hubwi_parent_stations.py not found")
        os.chmod(d, os.stat(d).st_mode | 0o200)
        put(d / "parent_src.sv", (d / "parent.sv").read_bytes())
        put(d / "parent_stations_spec.json", (json.dumps(SPEC, indent=1) + "\n").encode())
        # the generator writes parent.sv in place: unlink the (possibly hard-linked) old file first
        (d / "parent.sv").unlink()
        (d / "parent.sv").write_bytes(b"")
        subprocess.run([sys.executable, "-I", str(gen), "--dir", str(d)], check=True)
        if sha(d / "parent.sv") != NEW:
            raise SystemExit(f"HUBWI-STATIONS: generated parent {sha(d / 'parent.sv')[:12]} != proven {NEW[:12]}")
    t = raw["partition_types"]["kv3_hub_Wi"]
    t["note"] = t.get("note", "") + " | KVT-HUBWI 12-01: u_host parent = KV-HR-DEEPCLK stations (+1 cycle on 5 bundles) + input latches, parent.sv f85496ee"
    out.write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    rep.write_text(json.dumps({"row": "hubwi_host_stations", "parent_before": have, "parent_after": NEW, "types": ["kv3_hub_Wi"]}))
    print("HUBWI_HOST_STATIONS", have[:12], "->", NEW[:12])


if __name__ == "__main__":
    main()
