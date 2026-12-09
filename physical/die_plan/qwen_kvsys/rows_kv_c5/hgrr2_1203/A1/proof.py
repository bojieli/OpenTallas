#!/usr/bin/env python3
"""KV-HGRR2 part A1 proofs (static-ID strap stages / bank copies and D-fed duplicate flops in qkd_astk_ep_s_e).
usage: proof.py OUTDIR [-j N] [--only NAME,...]
Merged form: gate = the merged leaf A1 + A2 + A3 (the committed leaves/ minus the checker G), gold = the same WITHOUT part A1.  SRAMs, adders and delay lines are
cut (yosys expose -evert: their inputs become compared outputs, their outputs shared free inputs).
 eq       unbounded induction (equiv_induct), strap = ANY constant value (a self-holding register), all other inputs free; the gold
          carries a shim that states what every new flop must equal (sq_p5/sq_p7 = sq, first_row/first_ja = first, eo_s = eo,
          start_a = qq[0], g_xa[].sc_rg = sc_rg, a_v/g/gam/k_sc = a_v/g/gam/k).
 dcopy    gate only, strap FREE (varying): the D-fed duplicates (xa select, start_a, u_sa SRAM copies) equal their originals.
 settle2  base case, strap varying until cycle T then constant, first start at T+2 (G=2): all outputs and exp_age equal from start+3.
mutants (must be REFUTED): varying_id (eq with a free strap), first_ja_dec, q7_xor, eo_plus1, sc_late, start_late, v_noclear, k_late,
          dcopy_sc_late, settle1 (first start one stage early, G=1).
PASS = every proof proven and every mutant refuted."""
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
Y = os.environ.get("YOSYS", str(Path.home() / ".local/opentallas-tools/yosys-0.68/bin/yosys"))
LEAF = "rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_ep_s_e.sv"
STAT = "rtl/qwen_sys/split_20261014/qkd_astk_static_leaves.sv"
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_leaves as B  # noqa: E402
LIBS = ["physical/qkd_astk_strip/macros/ot_sram_1r1w_256x128_m1_r2c2/ot_sram_1r1w_256x128_m1_r2c2.v",
        "physical/qkd_astk_strip/macros/ot_sram_1r1w_64x128_m1_r2c2/ot_sram_1r1w_64x128_m1_r2c2.v",
        "rtl/hdc/ot_hdc_delay.sv", "rtl/hdc/ot_hdc_fp32_add_lat_nr.sv"]
REAL = ["rtl/hdc/ot_hdc_prefix.sv"]
CUT = "t:*ot_sram_1r1w* t:*ot_hdc_delay* t:*ot_hdc_fp32_add_lat_nr*"


def sub(s, old, new, n=1):
    if s.count(old) != n:
        raise SystemExit(f"proof: expected {n} x {old!r}, found {s.count(old)}")
    return s.replace(old, new)


def top_of(s):
    """(text of the leaf module, the rest)"""
    i = s.index("\nendmodule") + len("\nendmodule")
    return s[:i], s[i:]


def tail(s, extra):
    a, b = top_of(s)
    return a[:-len("endmodule")] + extra + "\nendmodule" + b


def hold_sq(s):
    """the strap becomes an arbitrary constant: a register that only holds itself (paired gold / gate by name)"""
    s = sub(s, "    input wire [4:0] sq,", "    input wire [4:0] sq_pin,")
    return sub(s, "    wire [2:0] eo_e = sq[2:0];", "    reg [4:0] sq;  always @(posedge ck) sq <= sq;\n    wire [2:0] eo_e = sq[2:0];")


def shim(s):
    s = sub(s, "    reg          sc_rg;\n    always @(posedge ck) sc_rg <= a_g;", "    reg          sc_rg_g;\n    always @(posedge ck) sc_rg_g <= a_g;")
    s = sub(s, "wire [127:0] sc_rd = sc_rg ? sc_q1 : sc_q0;", "wire [127:0] sc_rd = sc_rg_g ? sc_q1 : sc_q0;")
    s = sub(s, "begin : g_xa\n", "begin : g_xa\n        wire sc_rg = sc_rg_g;\n")
    s = sub(s, "        reg [31:0] ja_q, jb_q;\n", "        reg [31:0] ja_q, jb_q;\n        wire first_ja = sq[2:0] == 3'd0;\n")
    return tail(s, "    wire [2:0] sq_p5 = sq[2:0];\n    wire first_row = sq[2:0] == 3'd0;\n    wire [2:0] sq_p7 = sq[2:0];\n"
                   "    wire [7:0] eo_s = eo;\n    wire start_a = qq[0];\n    wire a_v_sc = a_v, a_g_sc = a_g;\n    wire [3:0] a_gam_sc = a_gam, a_k_sc = a_k;")


MUT = {
    "first_ja_dec": ("always @(posedge ck) first_ja <= sq_p5 == 3'd0;", "always @(posedge ck) first_ja <= sq_p5 == 3'd1;"),
    "q7_xor": ("sq_q7 <= sq_p7;", "sq_q7 <= sq_p7 ^ 3'd1;"),
    "eo_plus1": ("eo_q <= eo_s;", "eo_q <= eo_s + 8'd1;"),
    "sc_late": ("always @(posedge ck) sc_rg <= a_g;", "always @(posedge ck) sc_rg <= a_g1;"),
    "start_late": ("else start_a <= qi[0];", "else start_a <= qq[0];"),
    "v_noclear": ("v_sc <= start ? 1'b0 : emit;", "v_sc <= emit;"),
    "k_late": ("k_sc <= kk; end", "k_sc <= k; end"),
}


def stubs(out, tag):
    """blackbox headers of the two SRAM macros (their behavioural memories are huge to elaborate and are cut anyway)"""
    t = []
    for rel in LIBS[:2]:
        src = (ROOT / rel).read_text()
        i = src.index("\nmodule ot_sram")
        t.append("(* blackbox *)" + src[i:src.index(");", i) + 2] + "\nendmodule\n")
    f = out / tag / "sram_stubs.sv"
    f.write_text("".join(t))
    return " ".join([str(f)] + [str(ROOT / x) for x in LIBS[2:]])


def read(out, tag, side, text, extra=""):
    f = out / tag / f"{side}.sv"
    f.write_text(text)
    libs = stubs(out, tag)
    real = " ".join(str(ROOT / x) for x in REAL + [STAT])
    return (f"read_verilog -sv -lib {libs}; read_verilog -sv -formal -DSYNTHESIS {f} {real}; hierarchy -check -top qkd_astk_ep_s_e; "
            f"proc; flatten; expose -evert {CUT}; memory_map; opt_clean; {extra}rename qkd_astk_ep_s_e {side}; design -stash {side}; ")


def run(out, tag, cmd, timeout=3000):
    log = out / tag / "yosys.log"
    r = subprocess.run([Y, "-q", "-l", str(log), "-p", cmd], capture_output=True, text=True, timeout=timeout)
    return r.returncode, log.read_text(errors="replace") + r.stderr


def eq(out, tag, gold, gate, mutant=None, free=False):
    (out / tag).mkdir(parents=True, exist_ok=True)
    if mutant:
        gate = sub(gate, *MUT[mutant])
    g = shim(gold)
    if not free:
        g, gate = hold_sq(g), hold_sq(gate)
    cmd = read(out, tag, "gold", g)
    cmd += read(out, tag, "gate", gate)
    cmd += ("design -copy-from gold -as gold gold; design -copy-from gate -as gate gate; equiv_make gold gate equiv; hierarchy -top equiv; "
            "async2sync; dffunmap; opt_clean; equiv_simple -seq 3; equiv_induct -seq 4; equiv_status -assert")
    rc, log = run(out, tag, cmd)
    m = re.findall(r"Found (\d+) \$equiv cells.*?\n.*?Of those cells (\d+) are proven and (\d+) are unproven", log, re.S)
    info = f"equiv cells={m[-1][0]} proven={m[-1][1]} unproven={m[-1][2]}" if m else ""
    ok = rc == 0
    refuted = rc != 0 and bool(m) and int(m[-1][2]) > 0
    return ok, refuted, info


def dcopy(out, tag, gate, mutant=None):
    (out / tag).mkdir(parents=True, exist_ok=True)
    if mutant:
        gate = sub(gate, *MUT[mutant])
    gate = sub(gate, "        always @(posedge ck) xa[66*gx + 1 +: 65]", "        always @* assert(sc_rg == f_sc);\n        always @(posedge ck) xa[66*gx + 1 +: 65]")
    gate = sub(gate, "    genvar gx;\n", "    reg f_sc;  always @(posedge ck) f_sc <= a_g;\n    genvar gx;\n")
    gate = tail(gate, "    always @* begin assert(rn_q4 == rn_q1); assert(start_a == qq[0]); assert(a_v_sc == a_v); assert(a_g_sc == a_g);"
                      " assert(a_gam_sc == a_gam); assert(a_k_sc == a_k); end")
    f = out / tag / "gate.sv"
    f.write_text(gate)
    libs = stubs(out, tag)
    real = " ".join(str(ROOT / x) for x in REAL + [STAT])
    cmd = (f"read_verilog -sv -lib {libs}; read_verilog -sv -formal -DSYNTHESIS {f} {real}; hierarchy -check -top qkd_astk_ep_s_e; proc; flatten; "
           f"expose -evert {CUT}; memory_map; async2sync; dffunmap; opt_clean; chformal -lower; sat -tempinduct -prove-asserts -set-init-zero -maxsteps 8 -verify")
    rc, log = run(out, tag, cmd)
    return rc == 0 and "Induction step proven" in log, rc != 0 and "model found" in log.lower(), ""


def drive(s, T, G):
    """base-case harness: strap free up to cycle T, held after; reset released at cycle 1; no start before T+G, a start at T+G"""
    st = T + G
    s = sub(s, "    input wire [4:0] sq,", "    input wire [4:0] sq_pin,")
    s = sub(s, "    input wire rst_n,", "    input wire rst_pin,\n    output wire [15:0] obs_exp,")
    s = sub(s, "    input wire [571:0] qi,", "    input wire [571:0] qi_pin,")
    d = (f"    reg [5:0] f_c;  always @(posedge ck) if (f_c != 6'd63) f_c <= f_c + 6'd1;\n"
         f"    reg [4:0] f_k;  always @(posedge ck) if (f_c == 6'd{T}) f_k <= sq_pin;\n"
         f"    wire [4:0] sq = (f_c <= 6'd{T}) ? sq_pin : f_k;\n"
         f"    wire rst_n = f_c >= 6'd1;\n"
         f"    wire f_q0 = (f_c < 6'd{st-1}) ? 1'b0 : (f_c == 6'd{st-1}) ? 1'b1 : qi_pin[0];\n"
         f"    wire [571:0] qi = {{qi_pin[571:1], f_q0}};\n    assign obs_exp = exp_age;\n"
         f"    wire [2:0] eo_e = sq[2:0];")
    return sub(s, "    wire [2:0] eo_e = sq[2:0];", d)


def settle(out, tag, gold, gate, G, T=2):
    (out / tag).mkdir(parents=True, exist_ok=True)
    start = T + G
    skip, depth = start + 3, start + 7
    cmd = read(out, tag, "gold", drive(gold, T, G)) + read(out, tag, "gate", drive(gate, T, G))
    cmd += ("design -copy-from gold -as gold gold; design -copy-from gate -as gate gate; miter -equiv -flatten gold gate miter; hierarchy -top miter; "
            f"async2sync; dffunmap; opt -fast; sat -seq {depth} -prove trigger 0 -prove-skip {skip} -set-init-zero -show-ports -verify")
    rc, log = run(out, tag, cmd, timeout=5400)
    return rc == 0 and "SUCCESS" in log, rc != 0 and "model found" in log.lower(), f"start cycle {start}, outputs + exp_age compared cycles {skip+1}..{depth}"


def main(argv):
    out = Path(argv[0]).resolve()
    jobs = int(argv[argv.index("-j") + 1]) if "-j" in argv else 4
    gold = B.build(("A2", "A3"))[LEAF]
    gate = B.build(("A1", "A2", "A3"))[LEAF]
    P = {"eq": lambda: eq(out, "eq", gold, gate), "dcopy": lambda: dcopy(out, "dcopy", gate),
         "settle2": lambda: settle(out, "settle2", gold, gate, 2)}
    M = {"varying_id": lambda: eq(out, "varying_id", gold, gate, free=True),
         "dcopy_sc_late": lambda: dcopy(out, "dcopy_sc_late", gate, "sc_late"),
         "settle1": lambda: settle(out, "settle1", gold, gate, 1)}
    for k in MUT:
        M[k] = (lambda k=k: eq(out, k, gold, gate, mutant=k))
    only = set(argv[argv.index("--only") + 1].split(",")) if "--only" in argv else None
    todo = [(k, f, False) for k, f in P.items()] + [(k, f, True) for k, f in M.items()]
    todo = [t for t in todo if not only or t[0] in only]
    with ThreadPoolExecutor(jobs) as ex:
        res = list(ex.map(lambda t: (t[0], t[2], t[1]()), todo))
    ok = True
    for name, is_mut, (good, refuted, info) in res:
        passed = refuted if is_mut else good
        ok &= passed
        print(f"{'mutant' if is_mut else 'proof '} {name:14s} {('REFUTED' if refuted else 'NOT-REFUTED') if is_mut else ('PROVEN' if good else 'FAILED')} {info}")
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
