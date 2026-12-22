#!/usr/bin/env python3
"""QC-PIPE-RTL row C-CBF-S2-PIPE v1 (cbf_q00_s2 / cbf_q01_s2): the two register pairs that miss TT setup (SIGN-QC-REST, cbf_q00_s2
TT WS -184.70 ps, gate -42; every cell on LVT/SLVT still -134.96 ps).  Plan edit only, defaults of every other type untouched.

  PAIR 2 (30 ends, -184.70): half-period crossing arc  ring slot flop (falling fclk) -> select AO222/AO21 + wire -> u_dsel/y flop of
    the count-aligned landing ring rx_flit_serdes_rx_i (set_max_delay 416.5).  Key partition_types.<T>.landing_ring_slot_capture =
    ['rx_flit_serdes_rx_i'] makes clock_landings.py emit ot_dp_clk_landing_ca(s) ... .RCAP(1): every slot is captured by its own flop
    on rclk, the one-hot select (delayed copy of di) is applied after those flops.  ZERO cycles, same K / strap / guards / ring depth
    (bench rtl/test/meso/ca/run_rcap_bench.sh: identical lag window to RCAP=0 over K, DEPTH, WFALL).  Applied to cbf_q00_s2 and to
    cbf_q01_s2 (same ring module and bus, no timed record yet).
  PAIR 1 (80 ends, -130.13): flop-to-flop wire u_u_fab_u_x_0_1.u_st.b_d -> u_bout_bc_o01 (961 ps of repeaters, no logic).  A FIRM
    station (internal_stations[] entry conn bus:bc_o01, realised by kit_istations.py as u_ist_bc_o01_<j>, data + epoch together,
    before u_bout_bc_o01) at the given sites, +len(regs_um) CYCLES on lane c_W5_bf_00__bc01 (fixed_cycles; the latency table row is
    recomputed from the schema's own lane_latency).  Only the lane of the single cbf_q00_s2 instance changes.
usage: rows_qc_cbf_s2_pipe.py IN.json OUT.json --regs-um "x,y;x,y" [--from-um x,y --to-um x,y] [--no-q01]"""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

RING_BUS = "rx_flit_serdes_rx_i"
LANE = "c_W5_bf_00__bc01"
BUS = "bc_o01"


def apply(plan, regs_um, from_um, to_um, q01=True):
    pt = plan["partition_types"]
    t0 = pt["cbf_q00_s2"]
    types = ["cbf_q00_s2"] + (["cbf_q01_s2"] if q01 else [])
    for tn in types:
        if "landing_ring_slot_capture" in pt[tn]:
            raise ValueError(f"{tn}: row already applied")
        pt[tn]["landing_ring_slot_capture"] = [RING_BUS]
    if any(e.get("conn") == "bus:" + BUS for e in t0.get("internal_stations", [])):
        raise ValueError("cbf_q00_s2 already has stations on " + BUS)
    bus = next(b for b in t0["buses"] if b["name"] == BUS and b["dir"] == "out")
    if not regs_um:
        raise ValueError("no station sites")
    t0.setdefault("internal_stations", []).append(dict(
        conn="bus:" + BUS, from_um=list(from_um), to_um=list(to_um), regs_um=[list(r) for r in regs_um],
        bits=int(bus["width"]) + 1,  # data + epoch (the plan's na_i00: width 514, bits 515)
        launch="u_xstn01.a_d", capture="face flop",
        note=f"C-CBF-S2-PIPE: {len(regs_um)} FIRM station(s) (data + epoch) between the column station and the N face; counted in the lane fixed_cycles"))
    lane = next(l for l in plan["lanes"] if l["id"] == LANE)
    if int(lane.get("fixed_cycles", 0)) != 0:
        raise ValueError(f"lane {LANE} already carries fixed_cycles {lane['fixed_cycles']}")
    lane["fixed_cycles"] = len(regs_um)
    row = plan["latency"]["lanes"][LANE]
    n = len(regs_um)
    row["cycles"] += n
    row["natural"] += n
    row["fixed"] += n
    return plan


def _xy(s):
    x, y = s.split(",")
    return [float(x), float(y)]


def main(argv):
    if len(argv) < 3 or "--regs-um" not in argv:
        print(__doc__)
        return 2
    regs = [_xy(r) for r in argv[argv.index("--regs-um") + 1].split(";")]
    plan = json.loads(Path(argv[1]).read_text())
    fr = _xy(argv[argv.index("--from-um") + 1]) if "--from-um" in argv else regs[0]
    to = _xy(argv[argv.index("--to-um") + 1]) if "--to-um" in argv else regs[-1]
    plan = apply(plan, regs, fr, to, q01="--no-q01" not in argv)
    Path(argv[2]).write_text(json.dumps(plan, indent=1) + "\n")
    print("C-CBF-S2-PIPE applied:", argv[2])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
