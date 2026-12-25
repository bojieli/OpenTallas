#!/usr/bin/env python3
"""ROW-18 formal model of the observer ready relay.

Writes one SystemVerilog file made of (a) the REAL ot_dp_landing_collect / ot_dp_landing_face modules cut from
rtl/common/ot_dp_clk_landing.sv, (b) two glue modules whose observer-gating text is the output of the tool's own
clock_landings.gate_observer (without / with spec ready_relay), and (c) a miter with the assertions proved by
prove_observer_relay.sh.  Never retypes the RTL under proof.

usage: gen_observer_relay_formal.py LANDING_SV OUT_SV [mutation]
mutations (text edits of the emitted relay glue; every one must make the proof fail):
  wrong_d    relay D reads cland_up_fault instead of cland_up_ready
  drop_term  the ready AND term is dropped (port reads the old value only)
  bypass     the AND reads the collector output directly (relay flop left dangling)
  two_flops  a second flop is chained after the relay (+2 cycles)
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clock_landings as CL  # noqa: E402

SPEC = dict(module="qfd_sys_face_lctx3_wrapped", instance_suffix="u_sys_face", fault_port="obs_fault", ready_port="seq_cfg_image_ready")
OBS = ("    qfd_sys_face_lctx3_wrapped native_u_sys_face (\n        .obs_fault(old_fault),\n"
       "        .seq_cfg_image_ready(old_ready),\n        .y(y), .yf(yf)\n    );\n")
STUB = ("module qfd_sys_face_lctx3_wrapped (input wire obs_fault, input wire seq_cfg_image_ready, output wire y, output wire yf);\n"
        "    assign y = seq_cfg_image_ready;\n    assign yf = obs_fault;\nendmodule\n")


def cut(text, name):
    m = re.search(r"(?:\(\*[^)]*\*\)\s*)?module\s+" + name + r"\b.*?endmodule", text, re.S)
    if not m:
        raise SystemExit(f"module {name} not found")
    return m.group(0)


def glue(mod, spec, mutation=None):
    body = CL.gate_observer(OBS, spec)
    if mutation:
        before = body
        if mutation == "wrong_d":
            body = body.replace(".d(cland_up_ready)", ".d(cland_up_fault)")
        elif mutation == "drop_term":
            body = body.replace("((old_ready) & cland_up_ready_rq)", "(old_ready)")
        elif mutation == "bypass":
            body = body.replace("((old_ready) & cland_up_ready_rq)", "((old_ready) & cland_up_ready)")
        elif mutation == "two_flops":
            body = body.replace(".q(cland_up_ready_rq));",
                                ".q(cland_up_ready_rq0));\n    wire cland_up_ready_rq0;\n"
                                "    ot_dp_landing_face u_x (.clk(clk), .d(cland_up_ready_rq0), .q(cland_up_ready_rq));")
        else:
            raise SystemExit("unknown mutation " + mutation)
        if body == before:
            raise SystemExit(f"mutation {mutation} did not change the emitted text (stale mutation, proof would be vacuous)")
    return (f"module {mod} (input wire clk, rst_n, ready_i, fault_i, old_ready, old_fault, output wire y, yf);\n"
            "    wire cland_up_ready, cland_up_fault;\n"
            "    ot_dp_landing_collect #(.N(1)) u_cland_up_observer (.clk(clk), .rst_n(rst_n), .ready_i(ready_i), .fault_i(fault_i),\n"
            "        .ready_o(cland_up_ready), .fault_o(cland_up_fault));\n"
            f"{body}endmodule\n")


MITER = r"""
module formal_top (input wire clk, rst_n, ready_i, fault_i, old_ready, old_fault);
    wire y0, yf0, y1, yf1;
    glue_base  b (.clk(clk), .rst_n(rst_n), .ready_i(ready_i), .fault_i(fault_i), .old_ready(old_ready), .old_fault(old_fault), .y(y0), .yf(yf0));
    glue_relay r (.clk(clk), .rst_n(rst_n), .ready_i(ready_i), .fault_i(fault_i), .old_ready(old_ready), .old_fault(old_fault), .y(y1), .yf(yf1));
    reg rst_p = 0, rst_pp = 0, rst_ppp = 0, rdy_p = 0, old_p = 0, y0_p = 0, y1_p = 0;
    always @(posedge clk) begin
        rst_p <= rst_n; rst_pp <= rst_p; rst_ppp <= rst_pp;
        rdy_p <= ready_i; old_p <= old_ready; y0_p <= y0; y1_p <= y1;
    end
    // environment: ready_i never falls while the reset is released (the collector's children are latched ready)
    always @* assume (!(rst_p && rdy_p && !ready_i));
    // P1 rises exactly one cycle later: with the observer's own input held, the relayed gate IS the unrelayed gate one cycle earlier
    always @* assert (!(old_p && old_ready) || (y1 == y0_p));
    // P2 never falls after reset (released >= 3 cycles, ready_i monotone): the relay adds no glitch / drop
    always @* assert (!(rst_n && rst_p && rst_pp && rst_ppp && old_p && old_ready && y1_p) || y1);
    // P3 reset equivalence: reset low at the edge two cycles ago forces the relayed gate low, like the collector one cycle before
    always @* assert (!(!rst_pp && old_ready) || !y1);
    // P4 the fault term is untouched
    always @* assert (yf1 == yf0);
endmodule
"""


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    src = Path(sys.argv[1]).read_text()
    mutation = sys.argv[3] if len(sys.argv) > 3 else None
    out = "\n".join([cut(src, "ot_dp_landing_collect"), cut(src, "ot_dp_landing_face"), STUB,
                     glue("glue_base", SPEC), glue("glue_relay", dict(SPEC, ready_relay=True), mutation), MITER])
    Path(sys.argv[2]).write_text(out)


if __name__ == "__main__":
    main()
