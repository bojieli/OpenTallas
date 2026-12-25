#!/usr/bin/env python3
"""SLE-CTL-RTL: pad_lookahead text transform, fail-closed cases, and exactness of the transformed bound module.

The fixture is the u_rp neighbourhood of the QC sle_ctl bound module, line for line as bind.py emits it (R8 strap sites:
fixed common pad + strap-count bank; cmd_q[115:34] with pad 0).  The transformed module is simulated beside the
untransformed one, same inputs, for several strap-count sets including all 0 and all DMAX: every u_rp output must be
equal in every cycle.  Mutations that must go red: a fixed pad left at its old depth, a pad shortened by one stage too
many, and a leaf that holds one stage too few.

Run: python3 tools/die_plan/test_kit_pad_lookahead.py   (simulation needs iverilog + vvp on PATH; without them the
text checks still run and the script returns 2)"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import kit_pad_lookahead as K  # noqa: E402

DLY = """module ot_dp_dly #(parameter integer W = 1, parameter integer D = 1) (
    input  wire         clk,
    input  wire [W-1:0] d,
    output wire [W-1:0] q
);
    reg [W-1:0] r [0:D-1];
    integer i;
    always @(posedge clk) begin
        r[0] <= d;
        for (i = 1; i < D; i = i + 1) r[i] <= r[i-1];
    end
    assign q = r[D-1];
endmodule
"""
# (site suffix, width, fixed base, DMAX, source expression)
SITES = [("chd_q_1", 536, 6, 6, "x_fw_i_q[535:0]"), ("chd_q", 502, 3, 3, "x_fw_p1_i_q[501:0]"),
         ("cmd_q", 34, 3, 3, "x_fw_p1_i_q[535:502]"), ("tw_addr", 24, 9, 1, "b_tw_data_i_q[1049:1026]"),
         ("tw_data", 1024, 9, 1, "b_tw_data_i_q[1023:0]"), ("tw_kind", 2, 9, 1, "b_tw_data_i_q[1051:1050]"),
         ("tw_we", 1, 9, 1, "b_tw_data_i_q[1052]")]
EARLY = {"chd_q_1", "tw_addr", "tw_data", "tw_kind", "tw_we"}


def bound(name="t_bound", sites=SITES):
    s = [f"module {name} (", "    input wire clk,", "    input wire rst_n,"]
    s += [f"    input wire [3:0] strap_r8pad_u_rp_{n},   // parent-tied R8 pad-count strap (OWNER 10-28): static" for n, *_ in sites]
    s += ["    input wire [1155:0] x_fw_i_q,", "    input wire [535:0] x_fw_p1_i_q,", "    input wire [81:0] x_fw_p2_i_q,",
          "    input wire [1052:0] b_tw_data_i_q,", "    output wire [1037:0] w_u_rp_ctl_chd,", "    output wire [115:0] w_u_rp_ctl_cmd,",
          "    output wire [0:0] w_u_rp_fault,", "    output wire [23:0] w_u_rp_vtw_addr,", "    output wire [1023:0] w_u_rp_vtw_data,",
          "    output wire [1:0] w_u_rp_vtw_kind,", "    output wire [0:0] w_u_rp_vtw_we", ");"]
    for n, w, base, dmax, src in sites:
        s += [f"    wire [{w - 1}:0] r8b_strap_r8pad_u_rp_{n}_f;", f"    wire [{w - 1}:0] r8b_strap_r8pad_u_rp_{n};"]
    for n, w, base, dmax, src in sites:
        s.append(f"    ot_dp_dly #(.W({w}), .D({base})) u_r8b_strap_r8pad_u_rp_{n}_f (.clk(clk), .d({src}), "
                 f".q(r8b_strap_r8pad_u_rp_{n}_f));  // R8 strap site strap_r8pad_u_rp_{n}: fixed common pad {base}")
        s.append(f"    ot_dp_dly_cnt #(.W({w}), .DMAX({dmax})) u_r8b_strap_r8pad_u_rp_{n} (.clk(clk), "
                 f".strap_cnt(strap_r8pad_u_rp_{n}), .d(r8b_strap_r8pad_u_rp_{n}_f), .q(r8b_strap_r8pad_u_rp_{n}));"
                 f"  // R8 strap-count bank (pad = {base} + strap_r8pad_u_rp_{n})")
    s += ["    // as-built dvs_E0.u_core.u_sub.u_rp", "    qfd_dv_s8_rp1 u_u_rp (",
          "        .chd_q({r8b_strap_r8pad_u_rp_chd_q[501:0], r8b_strap_r8pad_u_rp_chd_q_1[535:0]}),", "        .ck(clk),",
          "        .cmd_q({x_fw_p2_i_q[81:0], r8b_strap_r8pad_u_rp_cmd_q[33:0]}),", "        .ctl_chd(w_u_rp_ctl_chd),",
          "        .ctl_cmd(w_u_rp_ctl_cmd),", "        .fault(w_u_rp_fault),", "        .rst_n(rst_n),",
          "        .tw_addr(r8b_strap_r8pad_u_rp_tw_addr[23:0]),", "        .tw_data(r8b_strap_r8pad_u_rp_tw_data[1023:0]),",
          "        .tw_kind(r8b_strap_r8pad_u_rp_tw_kind[1:0]),", "        .tw_we(r8b_strap_r8pad_u_rp_tw_we[0]),",
          "        .vtw_addr(w_u_rp_vtw_addr),", "        .vtw_data(w_u_rp_vtw_data),", "        .vtw_kind(w_u_rp_vtw_kind),",
          "        .vtw_we(w_u_rp_vtw_we)", "    );", "endmodule", ""]
    return "\n".join(s)


LEAF = lambda inst: "u_" + inst  # noqa: E731
ROW = [dict(inst="u_rp", pre=2, nc=536)]


def refused(txt, rows, word):
    try:
        K.apply(txt, "t", rows, LEAF)
    except K.PadLookaheadError as exc:
        assert word in str(exc), (word, str(exc))
        return True
    raise AssertionError(f"not refused: {rows} ({word})")


def text_checks():
    base = bound()
    assert K.apply(base, "t", None, LEAF) == (base, "", None) and K.apply(base, "t", [], LEAF) == (base, "", None)   # opt-in
    out, mods, rep = K.apply(base, "t", ROW, LEAF)
    assert rep["cycles_changed"] == 0 and rep["rows"][0]["state"] == "applied"
    assert "qfd_dv_s8_rp1_la #(.PRE(2), .PRE_NC(536)) u_u_rp (" in out and "qfd_dv_s8_rp1 u_u_rp" not in out
    got = {b["bank"][len("r8b_strap_r8pad_u_rp_"):]: (b["fixed_before"], b["fixed_after"]) for b in rep["rows"][0]["banks"]}
    assert got == {"chd_q_1": (6, 4), "tw_addr": (9, 7), "tw_data": (9, 7), "tw_kind": (9, 7), "tw_we": (9, 7)}, got
    assert rep["rows"][0]["pad_flop_bits_removed"] == 2 * (536 + 24 + 1024 + 2 + 1)
    for n, w, b, _d, _s in SITES:                      # early sites lose 2 stages, the others keep every character
        line = [x for x in out.splitlines() if f" u_r8b_strap_r8pad_u_rp_{n}_f (" in x][0]
        assert f".D({b - 2 if n in EARLY else b}))" in line, line
        old = [x for x in base.splitlines() if f" u_r8b_strap_r8pad_u_rp_{n}_f (" in x][0]
        assert (line == old) == (n not in EARLY)
    assert [x for x in out.splitlines() if "ot_dp_dly_cnt" in x and "module" not in x] == \
        [x for x in base.splitlines() if "ot_dp_dly_cnt" in x]                        # banks and straps untouched
    # the leaf source travels apart.  bind.py reads the bound module's ports (and its leaf instances) from this text by
    # line pattern; module text appended here gave the kit wrapper of sle_ctl__cla4f6f12f the bound-only pins ck, p1,
    # tw_we and vtw_we (live replay 12-22).  The two patterns below are bind.py's own (cmd_kit_rtl: bports, leafm).
    BPORT = r"^\s*(input|output)\s+wire\s+(?:\[(\d+):0\]\s+)?(\w+)"
    assert re.findall(BPORT, out, re.M) == re.findall(BPORT, base, re.M), "the transform changed the bound module's port list"
    assert re.findall(r"^\s*module\s+(\w+)", out, re.M) == re.findall(r"^\s*module\s+(\w+)", base, re.M)
    assert re.findall(BPORT, mods, re.M), "pattern check is blind: the leaf source has no port line it would match"
    assert "qfd_dv_s8_rp1_la" in rep["leaf_modules"] and rep["leaf_modules"] == K.modules(mods)
    assert mods.count("module qfd_dv_s8_rp1_la ") == 1
    out2, mods2, rep2 = K.apply(out, "t", ROW, LEAF)                                         # idempotent
    assert out2 == out and rep2["rows"][0]["state"] == "bound" and mods2 == mods      # the leaf source also then
    # pre == fixed base: the fixed pad becomes a plain assign
    o6, _, r6 = K.apply(base, "t", [dict(inst="u_rp", pre=6)], LEAF)
    assert "assign r8b_strap_r8pad_u_rp_chd_q_1_f = x_fw_i_q[535:0];" in o6 and r6["rows"][0]["nc"] == 536
    assert "ot_dp_dly #(.W(1024), .D(3)) u_r8b_strap_r8pad_u_rp_tw_data_f" in o6
    # nc may take the second chd_q site too (fixed 3 >= pre 2)
    o8, _, r8 = K.apply(base, "t", [dict(inst="u_rp", pre=2, nc=1038)], LEAF)
    assert ".PRE_NC(1038)" in o8 and "ot_dp_dly #(.W(502), .D(1)) u_r8b_strap_r8pad_u_rp_chd_q_f" in o8
    # ---- fail closed
    refused(base, [dict(inst="u_nothing", pre=2)], "no instance")
    refused(base, [dict(inst="u_rp", pre=0)], "pre")
    refused(base, [dict(inst="u_rp", pre=7)], "< pre 7")                              # chd_q_1 fixed pad is 6
    refused(base, [dict(inst="u_rp", pre=4, nc=1038)], "< pre 4")                     # chd_q fixed pad is 3
    refused(base, [dict(inst="u_rp", pre=2, nc=600)], "whole pad banks")
    refused(base, [dict(inst="u_rp", pre=2, nc=100)], "outside")
    refused(base.replace("qfd_dv_s8_rp1 u_u_rp", "qfd_dv_s8_rp1 #(.USE_W_COPIES(1)) u_u_rp"), ROW, "parameter override")
    refused(base.replace("qfd_dv_s8_rp1 u_u_rp", "some_other_leaf u_u_rp"), ROW, "no look-ahead form")
    refused(out, [dict(inst="u_rp", pre=3, nc=536)], "other parameters")
    shared = base.replace("endmodule", "    wire [1:0] spy = r8b_strap_r8pad_u_rp_tw_kind;\nendmodule")
    refused(shared, ROW, "reader(s) besides")                                         # another reader would see it early
    nopad = base.replace(".tw_we(r8b_strap_r8pad_u_rp_tw_we[0])", ".tw_we(b_tw_data_i_q[1052])")
    refused(nopad, ROW, "not the output of an R8 strap-count bank")
    nofix = re.sub(r"^.*u_r8b_strap_r8pad_u_rp_tw_we_f \(.*\n", "", base, flags=re.M).replace(
        ".d(r8b_strap_r8pad_u_rp_tw_we_f), .q(r8b_strap_r8pad_u_rp_tw_we)", ".d(b_tw_data_i_q[1052]), .q(r8b_strap_r8pad_u_rp_tw_we)")
    refused(nofix, ROW, "")
    print("text transform + fail-closed cases: PASS")
    return base, out


TB = """`timescale 1ns/1ps
module tb;
 reg clk=0;always #5 clk=~clk;
 reg rst_n=0;
 reg[3:0]s_chd_q_1=0,s_chd_q=0,s_cmd_q=0,s_tw_addr=0,s_tw_data=0,s_tw_kind=0,s_tw_we=0;
 reg[1155:0]x_fw=0;reg[535:0]x_p1=0;reg[81:0]x_p2=0;reg[1052:0]b_tw=0;
 wire[1037:0]a_ch,b_ch;wire[115:0]a_cc,b_cc;wire a_f,b_f,a_we,b_we;wire[23:0]a_ad,b_ad;wire[1023:0]a_d,b_d;wire[1:0]a_k,b_k;
 t_bound a(.clk(clk),.rst_n(rst_n),.strap_r8pad_u_rp_chd_q_1(s_chd_q_1),.strap_r8pad_u_rp_chd_q(s_chd_q),.strap_r8pad_u_rp_cmd_q(s_cmd_q),
  .strap_r8pad_u_rp_tw_addr(s_tw_addr),.strap_r8pad_u_rp_tw_data(s_tw_data),.strap_r8pad_u_rp_tw_kind(s_tw_kind),.strap_r8pad_u_rp_tw_we(s_tw_we),
  .x_fw_i_q(x_fw),.x_fw_p1_i_q(x_p1),.x_fw_p2_i_q(x_p2),.b_tw_data_i_q(b_tw),.w_u_rp_ctl_chd(a_ch),.w_u_rp_ctl_cmd(a_cc),.w_u_rp_fault(a_f),
  .w_u_rp_vtw_addr(a_ad),.w_u_rp_vtw_data(a_d),.w_u_rp_vtw_kind(a_k),.w_u_rp_vtw_we(a_we));
 t_bound_la b(.clk(clk),.rst_n(rst_n),.strap_r8pad_u_rp_chd_q_1(s_chd_q_1),.strap_r8pad_u_rp_chd_q(s_chd_q),.strap_r8pad_u_rp_cmd_q(s_cmd_q),
  .strap_r8pad_u_rp_tw_addr(s_tw_addr),.strap_r8pad_u_rp_tw_data(s_tw_data),.strap_r8pad_u_rp_tw_kind(s_tw_kind),.strap_r8pad_u_rp_tw_we(s_tw_we),
  .x_fw_i_q(x_fw),.x_fw_p1_i_q(x_p1),.x_fw_p2_i_q(x_p2),.b_tw_data_i_q(b_tw),.w_u_rp_ctl_chd(b_ch),.w_u_rp_ctl_cmd(b_cc),.w_u_rp_fault(b_f),
  .w_u_rp_vtw_addr(b_ad),.w_u_rp_vtw_data(b_d),.w_u_rp_vtw_kind(b_k),.w_u_rp_vtw_we(b_we));
 integer seed=7,n=0,nerr=0,rope=0,twn=0,set,l,r,hold=0,flush=0;
 reg[115:0]cmd;
 task step;begin @(posedge clk);#2;
  if(flush>=24)begin
   if(a_ch!==b_ch||a_cc!==b_cc||a_f!==b_f||a_we!==b_we||a_ad!==b_ad||a_d!==b_d||a_k!==b_k)begin nerr=nerr+1;
    if(nerr<4)$display("MISMATCH set %0d cycle %0d: chd %b cmd %b fault %b/%b we %b/%b addr %b data %b",set,n,a_ch===b_ch,a_cc===b_cc,a_f,b_f,a_we,b_we,a_ad===b_ad,a_d===b_d);end
   if(a.u_u_rp.rp_w)rope=rope+1;
   if(a_we&&!a.u_u_rp.rp_w)twn=twn+1;
  end
  @(negedge clk);n=n+1;flush=flush+1;end endtask
 task drive_cmd;begin x_p1[535:502]=cmd[33:0];x_p2=cmd[115:34];end endtask
 initial begin
  for(set=0;set<NSETS;set=set+1)begin
   // strap counts: set 0 = all 0, set 1 = all DMAX, then random legal mixes
   s_chd_q_1=(set==0)?0:(set==1)?6:$unsigned($random(seed))%7;s_chd_q=(set==0)?0:(set==1)?3:$unsigned($random(seed))%4;
   s_cmd_q=(set==0)?0:(set==1)?3:$unsigned($random(seed))%4;
   r=(set==0)?0:(set==1)?1:$unsigned($random(seed))%2;s_tw_addr=r;s_tw_data=r;s_tw_kind=r;s_tw_we=r;
   rst_n=0;flush=0;x_fw=0;x_p1=0;x_p2=0;b_tw=0;repeat(3)step;rst_n=1;repeat(3)step;
   // the two halves of cmd_q have different pads: a command is held long enough to overlap itself
   cmd=0;cmd[0]=1;cmd[3:1]=7;cmd[7:4]=5;drive_cmd;repeat(12)step;cmd=0;drive_cmd;repeat(12)step;
   n=0;while(n<NCYC)begin
    if(hold==0)begin
     r=$unsigned($random(seed))%10;cmd=0;hold=1;
     if(r<6)begin cmd[0]=1;cmd[115:112]=15;cmd[5:4]=1;cmd[15:6]=$random(seed);hold=12;end
     else if(r<7)begin cmd={$random(seed),$random(seed),$random(seed),$random(seed)};end
     drive_cmd;
    end
    hold=hold-1;
    for(l=0;l<37;l=l+1)x_fw[32*l+:32]=$random(seed);
    x_fw[519:518]=($unsigned($random(seed))%3==0)?2'b11:$random(seed);
    for(l=0;l<16;l=l+1)x_p1[32*l+:32]=$random(seed);x_p1[501:496]=$random(seed);
    for(l=0;l<33;l=l+1)b_tw[32*l+:32]=$random(seed);b_tw[1052]=($unsigned($random(seed))%4==0);
    if($unsigned($random(seed))%300==0)begin #3;rst_n=0;step;step;#6;rst_n=1;end
    step;
   end
  end
  $display("COUNTS rope %0d tw %0d errors %0d",rope,twn,nerr);
  if(nerr!=0)begin $display("FAIL");$fatal(1);end
  if(rope<20*NSETS||twn<20*NSETS)begin $display("FAIL: traffic not exercised");$fatal(1);end
  $display("PASS");$finish;
 end
endmodule
"""


def sim(base, out, la_text=None, nsets=4, ncyc=400):
    """True when the transformed module equals the untransformed one on every compared cycle"""
    srcs = [ROOT / "rtl/qwen_dv/s5/s8/qfd_dv_s8_rp1.sv", ROOT / "rtl/qwen_dv/s5/s8/qfd_dv_s8_kept.sv",
            ROOT / "rtl/qwen_dv/s5/qfd_dv_s5_leaves.sv", ROOT / "rtl/common/ot_dp_dly_cnt.sv"]
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        new = out.replace("module t_bound (", "module t_bound_la (", 1)
        new += "\n" + (la_text if la_text is not None else K.apply(base, "t", ROW, LEAF)[1])
        (td / "a.sv").write_text(DLY + base)
        (td / "b.sv").write_text(new)
        (td / "tb.sv").write_text(TB.replace("NSETS", str(nsets)).replace("NCYC", str(ncyc)))
        r = subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", str(td / "t"), str(td / "a.sv"), str(td / "b.sv"), str(td / "tb.sv")]
                           + [str(s) for s in srcs], capture_output=True, text=True)
        assert r.returncode == 0, r.stdout[-3000:] + r.stderr[-3000:]
        r = subprocess.run(["vvp", str(td / "t")], capture_output=True, text=True)
        tail = [x for x in r.stdout.splitlines() if x.startswith(("COUNTS", "PASS", "FAIL", "MISMATCH"))]
        print("   ", " | ".join(tail[-3:]))
        assert any(x.startswith("COUNTS") for x in tail), r.stdout[-2000:] + r.stderr[-2000:]
        # a run without enough traffic is no verdict in either direction: neither "equal" nor a caught mutation
        assert not any("traffic not exercised" in x for x in tail), "bench census below its floor: " + " | ".join(tail[-2:])
        if r.returncode == 0 and tail[-1] == "PASS":
            return True
        assert any(x.startswith("MISMATCH") for x in tail), r.stdout[-2000:] + r.stderr[-2000:]
        return False


def main():
    base, out = text_checks()
    if not (shutil.which("iverilog") and shutil.which("vvp")):
        print("iverilog / vvp not found: SKIP simulation")
        return 2
    la = (HERE / "pad_lookahead/qfd_dv_s8_rp1_la.sv").read_text()
    assert sim(base, out), "transformed bound module differs from the untransformed one"
    print("bound module, pre 2: equal in every cycle for strap counts all-0, all-DMAX and random mixes: PASS")
    o3, _, _ = K.apply(base, "t", [dict(inst="u_rp", pre=3, nc=1038)], LEAF)
    assert sim(base, o3, nsets=3), "pre 3 nc 1038 differs"
    print("bound module, pre 3 nc 1038: PASS")
    # MUT 1: the transform forgets to shorten one fixed pad (tw_data stays 9 deep while the leaf holds 2 more)
    m1 = out.replace("ot_dp_dly #(.W(1024), .D(7)) u_r8b_strap_r8pad_u_rp_tw_data_f", "ot_dp_dly #(.W(1024), .D(9)) u_r8b_strap_r8pad_u_rp_tw_data_f")
    assert m1 != out and not sim(base, m1, nsets=2), "mutation 1 (pad not shortened) not caught"
    # MUT 2: the select-pair pad one stage too short
    m2 = out.replace("ot_dp_dly #(.W(536), .D(4)) u_r8b_strap_r8pad_u_rp_chd_q_1_f", "ot_dp_dly #(.W(536), .D(3)) u_r8b_strap_r8pad_u_rp_chd_q_1_f")
    assert m2 != out and not sim(base, m2, nsets=2), "mutation 2 (pad one stage short) not caught"
    # MUT 3: the leaf drops one matching delay (the registered select product is taken one cycle late)
    la3 = la.replace("always @(posedge ck) p <= p_d;", "reg p0; always @(posedge ck) begin p0 <= p_d; p <= p0; end")
    assert la3 != la and not sim(base, out, la_text=la3, nsets=2), "mutation 3 (select product late) not caught"
    # MUT 4: the leaf's rope-data copy for the upper half one stage short
    la4 = la.replace("qfd_s8k_la_dly #(.W(512),.D(PRE)) u_dhi", "qfd_s8k_la_dly #(.W(512),.D(PRE-1)) u_dhi")
    assert la4 != la and not sim(base, out, la_text=la4, nsets=2), "mutation 4 (data copy one stage short) not caught"
    print("mutations (pad not shortened / pad too short / select product late / data copy short): all FAIL as required")
    return 0


if __name__ == "__main__":
    sys.exit(main())
