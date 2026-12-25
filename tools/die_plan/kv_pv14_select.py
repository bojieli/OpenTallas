#!/usr/bin/env python3
"""Create an isolated KV v4ne T1Q0_24 D2 retiming candidate from bound RTL.

Run after the alternating-polarity delay pass. This is an explicit experiment
on one emitted station. Neither the generator nor signed inputs are changed.
"""
import argparse
import hashlib
import json
from pathlib import Path

from kit_dly_ap import AP_MODULE

TOP = "module kv3_pv_v4ne_part_bound ("
LANDING = """    qkd_rlyi_258s u_pv_u_T1Q0_24_r0 (
        .a(i_pvw__u_TNQN_N_rN_b_d2_q[257:0]),
        .b(w_pv_u_T1Q0_24_r0_b),
        .ck(clk),
        .s(pd3_i_pvw_u_TNQN_N_rN_b_d2_257[0]),
        .y({i_pvw__u_TNQN_N_rN_b_d2_q[257], pd4_i_pvw_u_TNQN_N_rN_b_d2_257[0], w_pv_u_g1_j_y[255:0]})
    );"""
DELAY = ("    ot_dp_dly_ap #(.W(258), .D(2)) u_d2_pv_u_T1Q0_24_r0_b "
         "(.clk(clk), .d(w_pv_u_T1Q0_24_r0_b), .q(d2_pv_u_T1Q0_24_r0_b));")
REPLACEMENT = """    ot_pv14_select u_d2_pv_u_T1Q0_24_r0_b (
        .clk(clk),
        .s(pd3_i_pvw_u_TNQN_N_rN_b_d2_257[0]),
        .a(i_pvw__u_TNQN_N_rN_b_d2_q[256:0]),
        .y({pd4_i_pvw_u_TNQN_N_rN_b_d2_257[0], w_pv_u_g1_j_y[255:0]}),
        .tag(w_pv_u_T1Q0_24_r0_b[257]),
        .q(d2_pv_u_T1Q0_24_r0_b)
    );"""
RTL = Path(__file__).with_suffix(".sv")
TRUNK = Path(__file__).resolve().parents[2] / "rtl/qwen_sys/split_20261014/qkd_pv_rtrunk.sv"


def apply(text):
    """Refuse a changed source topology instead of guessing at a connection."""
    if "ot_pv14_select" in text or "ot_pv14_group" in text:
        raise ValueError("candidate already present")
    for name, fragment in (("top", TOP), ("landing", LANDING), ("delay", DELAY),
                           ("AP module", AP_MODULE.strip())):
        if text.count(fragment) != 1:
            raise ValueError(f"expected one matching {name}")
    top = text.split(TOP, 1)[1].partition("endmodule")
    if not top[1] or "module " in top[0] or LANDING not in top[0] or DELAY not in top[0]:
        raise ValueError("landing and delay must be inside the same top")
    # Keep the landing and every other branch, including both long tag paths.
    return text.replace(DELAY, REPLACEMENT, 1) + "\n" + RTL.read_text()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bound", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    src = args.bound.read_bytes()
    # Compare against the same primitive used for the equivalence test.
    trunk = args.bound.with_name("qkd_pv_rtrunk.sv").read_bytes()
    if trunk != TRUNK.read_bytes():
        parser.error("qkd_pv_rtrunk.sv differs from the tested RTL")
    candidate = apply(src.decode()).encode()
    with args.candidate.open("xb") as out:
        out.write(candidate)
    print(json.dumps({"trunk_sha256": hashlib.sha256(trunk).hexdigest(),
                      "input_sha256": hashlib.sha256(src).hexdigest(),
                      "candidate_sha256": hashlib.sha256(candidate).hexdigest(),
                      "station": "u_pv_u_T1Q0_24_r0", "added_cycles": 0}))


if __name__ == "__main__":
    main()
