#!/usr/bin/env python3
"""rows_kv_hubwi_host_stations.py IN OUT REPORT : bind the KV-HR-DEEPCLK host parent on kv3_hub_Wi (KVT-HUBWI 12-01).

The C2 tree still binds physical/die_plan/qwen_kvsys/bind/kv_host_wi/parent.sv of 11-18 (sha 3b1b89ee).  The row regenerates it with the
committed generator tools/die_plan/kv_hubwi_parent_stations.py and the spec below (the 261f8e4cf31 output stations; elastic stages on
the cdc_hi read, cdc_ci write and read handshakes; reset relay on the prompt reset outputs; input stations; die-leg output stations).
Checks: LEC of the +define+KVHW_WIRE form against parent_src.sv (rtl/test/kvhw_hubwi_pipes/lec_kvhw.sh), protocol bench
run_kvhw_pipes.sh.  The gate stays NOT-READY at SPLIT_LANE_REFERENCE until the reference is re-exported (owner KV-INT-R3).
Run by row_gate in its launch tree (IN is <gate>/work/*.json); no other plan key changes."""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

OLD = "3b1b89ee3a90cd5856cefb33c1de4aa72c42ca3f7bfd67bdf74acfa5073e633a"
NEW = "ac9d5f348fb6f9eb85240a6f15b4472e7b34ef9b349bf3edfe07556306cbbb4a"
SPEC = json.loads(r'''{"schema": "kv-hubwi.parent_stations_spec.v1", "note": "KV-HR-DEEPCLK 11-24, COORD ruling 03:1x (pre-approved cycles): +1 station per bundle on hr core boundary paths under the 150 ps wire+margin budget (per-path census bnd.py on signed hr libs, early-tap credit); lockup latches on the ingest / order inputs with a setup arc <= 227 ps (residual clock skew fallback). Ready / reset ports are never stationed (ingest d_rdy, prompt host_rst_n excluded). KVT-HUBWI 12-01: fifo_pipes on the hx read / ox write handshakes (zero-wire TT floors -281 / -232), reset_relay on the prompt reset outputs. Lockup latches removed (half-cycle setup paths); input_station on prompt execution_active; ox read stage. Die-leg stations: phy_adp tx_flit / tx_v +3 (macro to the FDI port, 1.4 mm) and guard physical_faults +2 (die landing to guard, 2 mm).", "stations": [{"inst": "host__qkd_hr_core_guard", "prefixes": ["u_native__request_", "u_native__result_cr", "u_native__cancel_released"], "stages": 1}, {"inst": "host__qkd_hr_core_peer", "prefixes": ["u_peer_codec__cancel_release_", "u_coordinator__dispatch", "u_coordinator__token_grant_", "u_coordinator__allocated_", "u_coordinator__fault", "u_coordinator__identity_fault"], "stages": 1}, {"inst": "host__qkd_hr_core_queue", "prefixes": ["u_marker_consumer__certificate_", "u_bootbarrier__out_"], "stages": 1}, {"inst": "host__qkd_hr_cdc_pc", "prefixes": ["u_rx__o_"], "stages": 1}, {"inst": "host__qkd_hr_core_tx", "prefixes": ["u_ctrl__cancel_valid", "u_ctrl__cancel_tag", "u_ctrl__cancel_generation"], "stages": 1}, {"inst": "host__qkd_hr_phy_adp_0", "prefixes": ["tx_flit", "tx_v"], "stages": 3}, {"inst": "host__qkd_hr_phy_adp_1", "prefixes": ["tx_flit", "tx_v"], "stages": 3}, {"inst": "host__qkd_hr_phy_adp_2", "prefixes": ["tx_flit", "tx_v"], "stages": 3}, {"inst": "host__qkd_hr_phy_adp_3", "prefixes": ["tx_flit", "tx_v"], "stages": 3}, {"inst": "host__qkd_hr_phy_adp_4", "prefixes": ["tx_flit", "tx_v"], "stages": 3}, {"inst": "host__qkd_hr_phy_adp_5", "prefixes": ["tx_flit", "tx_v"], "stages": 3}, {"inst": "host__qkd_hr_phy_adp_6", "prefixes": ["tx_flit", "tx_v"], "stages": 3}, {"inst": "host__qkd_hr_phy_adp_7", "prefixes": ["tx_flit", "tx_v"], "stages": 3}], "latches": [], "fifo_pipes": [{"inst": "host__qkd_hr_cdc_hi", "prefix": "u_hx__", "side": "read", "precompute": {"net": "\\g_mu.u_rank.g_mu.u_qm.bad_native "}, "quiet": ["_1926_"]}, {"inst": "host__qkd_hr_cdc_ci", "prefix": "u_ox__", "side": "write", "quiet": ["_1979_"], "ready": "\\g_mu.u_rank.g_mu.u_qm.e_wrdy "}, {"inst": "host__qkd_hr_cdc_ci", "prefix": "u_ox__", "side": "read", "stages": 1, "quiet": ["_1939_"]}], "reset_relays": [{"inst": "host__qkd_hr_core_prompt", "port": "u_control__host_rst_n", "stages": 3}, {"inst": "host__qkd_hr_core_prompt", "port": "u_control__link_rst_n", "stages": 3}, {"inst": "host__qkd_hr_core_prompt", "port": "u_control__hbm_rst_n", "stages": 3}, {"inst": "host__qkd_hr_core_prompt", "port": "u_control__die_rst_n", "stages": 3, "follow": [{"inst": "host__qkd_hr_core_prompt", "port": "u_control__boot_go"}]}], "input_stations": [{"inst": "host__qkd_hr_core_prompt", "ports": ["u_program__execution_active"], "stages": 1}, {"inst": "host__qkd_hr_core_guard", "ports": ["u_guard__physical_faults"], "stages": 2}]}''')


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
