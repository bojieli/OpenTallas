#!/usr/bin/env python3
"""KV-HGRR2-G proofs (the leaf's two assumption checkers; yosys temporal induction on the text extracted from the merged leaf).
usage: g_proof.py OUTDIR
 strap  sqg_hit equals, every cycle, a monitor written on the strap history alone: sq not final two edges back in a start cycle, or any
        change while a schedule is active (so the checker is exact: never silent on a violation of A1's assumption, never set without one;
        under a constant strap it stays 0).  sq, start, reset all free.
 raw    NO read-after-write contract: the score memories' read data of the staged write path equal the unstaged ones unless rawg_hit is
        set, and rawg_hit equals a monitor 'read on the edge after the unstaged write of the same word of the same memory'.
        (Without the contract assumption part A3's P2 is refuted -- A3 mutant mut_no_contract -- so this is the replacement.)
Mutants must be REFUTED.  PASS = both proven, all mutants refuted."""
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
Y = os.environ.get("YOSYS", str(Path.home() / ".local/opentallas-tools/yosys-0.68/bin/yosys"))
LEAF = HERE.parent / "leaves/qkd_astk_ep_s_e.sv"


def block(src, a, b):
    return src[src.index(a):src.index(b)]


def vehicle(src):
    stage = block(src, "// HGRR2-A3 (1) begin", "// HGRR2-A3 (1) end").replace("[127:0] scw_d", "[3:0] scw_d")
    guard = block(src, "// HGRR2-G begin", "// HGRR2-G end")
    s = ["module vehicle(input wire ck, input wire rst_n, input wire [4:0] sq, input wire start_a,",
         "    input wire a_v_sc, input wire a_g_sc, input wire [3:0] a_gam_sc, input wire [3:0] a_k_sc,",
         "    input wire sc_v, input wire [8:0] sc_wa, input wire [3:0] sc_d, input wire [7:0] S_in);",
         "    (* anyconst *) wire [7:0] S;",
         "    reg schedule_active = 0; reg rn4 = 0; always @(posedge ck) rn4 <= rst_n;",
         "    always @(posedge ck or negedge rn4) if (!rn4) schedule_active <= 0; else if (start_a) schedule_active <= 1;",
         "    " + stage, "    " + guard,
         "    wire rce0 = a_v_sc && !a_g_sc, rce1 = a_v_sc && a_g_sc; wire [7:0] ra = {a_k_sc, a_gam_sc};",
         # monitors, written on histories only
         "    reg [4:0] p1 = 0, p2 = 0; always @(posedge ck) begin p2 <= p1; p1 <= sq; end",
         "    reg wv = 0, wb = 0; reg [7:0] wa = 0; always @(posedge ck) begin wv <= sc_v; wb <= sc_wa[8]; wa <= sc_wa[7:0]; end",
         "    reg msq = 0, mraw = 0;",
         "    always @(posedge ck or negedge rn_gd)",
         "        if (!rn_gd) begin msq <= 0; mraw <= 0; end",
         "        else begin if ((start_a || schedule_active) && p1 != p2) msq <= 1; if (wv && a_v_sc && a_g_sc == wb && ra == wa) mraw <= 1; end"]
    for g, ce, wd_ref in (("0", "!sc_wa[8]", ""), ("1", "sc_wa[8]", "")):
        pins = re.findall(r"u_sc" + g + r" \(.*?\n\s*\.w_ce_in\((\w+)\), \.w_addr_in\((\w+)\), \.wd_in\((\w+)\)", src)
        assert len(pins) == 1, pins
        dce, dad, dwd = pins[0]
        for side, c, adr, dat in (("r", f"sc_v && {ce}", "sc_wa[7:0]", "sc_d"), ("d", dce, dad, dwd)):
            s += [f"    reg [3:0] {side}m{g} = 0, {side}q{g};",
                  f"    wire {side}we{g} = {c}; wire [7:0] {side}wa{g} = {adr}; wire [3:0] {side}wd{g} = {dat};",
                  f"    always @(posedge ck) begin if (rce{g}) {side}q{g} <= (ra == S) ? {side}m{g} : other{g}; if ({side}we{g} && {side}wa{g} == S) {side}m{g} <= {side}wd{g}; end"]
        s += [f"    (* anyseq *) wire [3:0] other{g};"]
    s += ["    reg pw0 = 0, pw1 = 0; reg [7:0] pa = 0; always @(posedge ck) begin pw0 <= rwe0; pw1 <= rwe1; pa <= sc_wa[7:0]; end",
          # the leaf's read enables are 0 in reset (v_sc is a reset flop); read data left over from before a reset is not compared
          "    always @* assume(rn_gd || !a_v_sc);",
          "    reg primed0 = 0, primed1 = 0; always @(posedge ck) begin if (!rn_gd) begin primed0 <= 0; primed1 <= 0; end else begin if (rce0) primed0 <= 1; if (rce1) primed1 <= 1; end end",
          "    always @* begin",
          "        assert(sqg_hit == msq);",
          "        assert(rawg_hit == mraw);",
          "        if (rn_gd && primed0 && !rawg_hit) assert(rq0 == dq0);",
          "        if (rn_gd && primed1 && !rawg_hit) assert(rq1 == dq1);",
          "        // invariants",
          "        assert(sqg_s == p1); assert(sqg_mv == (p1 != p2));",
          "        assert(scw_v0 == pw0 && scw_v1 == pw1); assert(pw0 == (wv && !wb) && pw1 == (wv && wb));",
          "        if (pw0 || pw1) assert(scw_a == pa && pa == wa);",
          "        if (pw0 && pa == S) assert(rm0 == scw_d); else assert(rm0 == dm0);",
          "        if (pw1 && pa == S) assert(rm1 == scw_d); else assert(rm1 == dm1);",
          "    end", "endmodule"]
    return "\n".join(s) + "\n"


MUT = {"raw_wrong_bank": ("(a_v_sc && !a_g_sc && scw_v0)", "(a_v_sc && !a_g_sc && scw_v1)"),
       "raw_unstaged_addr": ("scw_a == {a_k_sc, a_gam_sc}", "sc_wa[7:0] == {a_k_sc, a_gam_sc}"),
       "raw_not_latched": ("rawg_hit <= rawg_hit | rawg_now", "rawg_hit <= rawg_hit"),
       "strap_no_start_term": ("(sqg_mv && (start_a || schedule_active))", "(sqg_mv && schedule_active)"),
       "strap_low_bits_only": ("sqg_mv <= sq != sqg_s", "sqg_mv <= sq[2:0] != sqg_s[2:0]")}


def run(w, text):
    w.mkdir(parents=True, exist_ok=True)
    (w / "vehicle.sv").write_text(text)
    cmd = (f"read_verilog -sv -formal {w}/vehicle.sv; prep -top vehicle -flatten; memory_map; async2sync; dffunmap; opt -fast; "
           "sat -tempinduct -prove-asserts -set-assumes -set-init-zero -maxsteps 12 -verify")
    r = subprocess.run([Y, "-q", "-l", str(w / "sat.log"), "-p", cmd], capture_output=True, text=True, timeout=1500)
    log = (w / "sat.log").read_text(errors="replace")
    proven = r.returncode == 0 and "Induction step proven" in log
    refuted = r.returncode != 0 and re.search(r"model found.*FAIL", log) is not None
    return proven, refuted, r


def main(argv):
    out = Path(argv[0]).resolve()
    src = LEAF.read_text()
    proven, _, r = run(out / "proof", vehicle(src))
    print(f"G proof strap + raw (induction): {'PROVEN' if proven else 'NOT PROVEN'}")
    if not proven:
        print(r.stderr[-2000:])
    ok = proven
    for name, (o, n) in MUT.items():
        assert src.count(o) == 1, o
        _, refuted, _ = run(out / name, vehicle(src.replace(o, n)))
        print(f"G mutant {name}: {'REFUTED' if refuted else 'MISSED'}")
        ok &= refuted
    print("G PROOFS", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
