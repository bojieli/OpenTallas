#!/usr/bin/env python3
"""KV-HGRR2 part A3 proofs.  usage: run_proof.py OUTDIR [--sim-only | --formal-only]
Merged form: new = the merged leaf A1 + A2 + A3 (the committed ../leaves/ minus the checker G), base = the same WITHOUT part A3.
P1 (sim miter, Verilator): the base leaf against the A3 leaf, real SRAM models and FP adders: tb_a3_miter.sv.  Mutants must FAIL.
P2 (temporal induction, yosys): the score write stage, its RTL extracted from the A3 leaf text, against the base write path, each with
    the SRAM's read / write semantics on one symbolic word, under the leaf contract 'a word written is not read on the next edge'.
    Mutants (must be refuted): address not delayed with the data; the contract dropped.
"""
import os, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
LEAF = "rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_ep_s_e.sv"
SRC = ["rtl/qwen_sys/split_20261014/qkd_astk_static_leaves.sv", "rtl/hdc/ot_hdc_delay.sv", "rtl/hdc/ot_hdc_fp32_add_lat.sv",
       "rtl/hdc/ot_hdc_fp32_add_lat_nr.sv", "rtl/hdc/ot_hdc_prefix.sv", "rtl/hdc/ot_hdc_fastfp.sv", "rtl/hdc/ot_hdc_fp32_mul_lat.sv",
       "physical/qkd_astk_strip/macros/ot_sram_1r1w_256x128_m1_r2c2/ot_sram_1r1w_256x128_m1_r2c2.v",
       "physical/qkd_astk_strip/macros/ot_sram_1r1w_64x128_m1_r2c2/ot_sram_1r1w_64x128_m1_r2c2.v"]
V = os.environ.get("VERILATOR", str(Path.home() / ".local/opentallas-tools/verilator-5.050/bin/verilator"))
sys.path.insert(0, str(HERE.parent))
import build_leaves as B  # noqa: E402
Y = os.environ.get("YOSYS", str(Path.home() / ".local/opentallas-tools/yosys-0.68/bin/yosys"))

def sub1(s, old, new):
    assert s.count(old) >= 1, old
    return s.replace(old, new)

SIM_MUTANTS = {   # name -> edits on the A3 leaf
    "mut_addr_not_delayed": [(".w_addr_in(scw_a)", ".w_addr_in(sc_wa[7:0])")],
    "mut_erow_copy_late": [("rqw_q[9:1] <= ri[9:1];", "rqw_q[9:1] <= rq[9:1];")],
    "mut_fault_unstaged": [("f | se_fq;", "f | se_f;")],
}

def ref_modules(text):
    """rename every module the base leaf file defines (the leaf and the sequencer copies it carries) so both sides link"""
    for m in re.findall(r"^module\s+(\w+)", text, re.M):
        text = re.sub(rf"\b{m}\b", m + "_ref", text)
    return text

def sim(out, base, new):
    res = {}
    jobs = [("sqv5", new, 5), ("sqv0", new, 0), ("sqv3", new, 3)]
    for name, edits in SIM_MUTANTS.items():
        t = new
        for o, n in edits:
            t = sub1(t, o, n)
        jobs.append((name, t, 5))
    for tag, text, sqv in jobs:
        d = out / tag; d.mkdir(parents=True, exist_ok=True)
        (d / "dut.sv").write_text(text)
        (d / "ref.sv").write_text(ref_modules(base))
        cmd = [V, "--binary", "-j", "4", "--timing", "-Wno-fatal", "-Wno-lint", "-Wno-style", "-Wno-MULTIDRIVEN", "--top-module", "tb_a3_miter",
               f"-GSQV={sqv}", "-Mdir", str(d / "obj"), "-o", "Vtb", str(HERE / "tb_a3_miter.sv"), str(d / "ref.sv"), str(d / "dut.sv")]
        cmd += [str(ROOT / s) for s in SRC]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode:
            print(f"P1 {tag}: BUILD_FAIL\n{r.stderr[-3000:]}"); res[tag] = False; continue
        log = subprocess.run([str(d / "obj/Vtb")], capture_output=True, text=True).stdout
        (out / f"{tag}.log").write_text(log)
        mut = tag.startswith("mut_")
        good = bool(re.search(r"^FAIL" if mut else r"^PASS", log, re.M))
        res[tag] = good
        print(f"P1 {tag}: {'CAUGHT' if mut and good else 'MISSED' if mut else 'PASS' if good else 'FAIL'}")
        for ln in log.splitlines():
            if ln.startswith(("COUNT", "PASS", "FAIL", "MISMATCH")):
                print("   ", ln)
    return all(res.values())

def formal_vehicle(new, mutant):
    a = new.index("// HGRR2-A3 (1) begin"); b = new.index("// HGRR2-A3 (1) end")
    stage = new[a:b]
    pins = re.findall(r"u_sc([01]) \(.*?\n\s*\.w_ce_in\(([^()]*(?:\([^()]*\))?[^()]*)\), \.w_addr_in\(([^()]*)\), \.wd_in\((\w+)\)", new)
    assert len(pins) == 2, pins
    w = {k: (ce, ad, wd) for k, ce, ad, wd in pins}
    if mutant == "addr_not_delayed":
        w = {k: (ce, "sc_wa[7:0]", wd) for k, (ce, ad, wd) in w.items()}
    contract = "" if mutant == "no_contract" else """
    always @* begin assume(!(pw0 && rce0 && pa == ra)); assume(!(pw1 && rce1 && pa == ra)); end"""
    s = ["module vehicle(input wire ck, input wire sc_v, input wire [8:0] sc_wa, input wire [3:0] sc_d,",
         "    input wire rce0, input wire rce1, input wire [7:0] ra, input wire [7:0] S);",
         "    always @($global_clock) assume(S == $past(S));",
         "    " + stage.replace("[127:0] scw_d", "[3:0] scw_d")]
    for g in "01":
        ce, ad, wd = w[g]
        ref_ce = "sc_v && !sc_wa[8]" if g == "0" else "sc_v && sc_wa[8]"
        for side, c, adr, dat in (("r", ref_ce, "sc_wa[7:0]", "sc_d"), ("d", ce, ad, wd)):
            # ot_sram_1r1w: read-before-write; one symbolic word S tracked, every other word reads as the same free value on both sides
            s += [f"    reg [3:0] {side}m{g}, {side}q{g};",
                  f"    wire {side}we{g} = {c}; wire [7:0] {side}wa{g} = {adr}; wire [3:0] {side}wd{g} = {dat};",
                  f"    always @(posedge ck) begin if (rce{g}) {side}q{g} <= (ra == S) ? {side}m{g} : other{g}; if ({side}we{g} && {side}wa{g} == S) {side}m{g} <= {side}wd{g}; end"]
        s += [f"    (* anyseq *) wire [3:0] other{g};"]
    s += ["    reg pw0 = 0, pw1 = 0; reg [7:0] pa;                 // the base write of the last edge",
          "    always @(posedge ck) begin pw0 <= rwe0; pw1 <= rwe1; pa <= rwa0; end",
          "    reg past = 0; always @(posedge ck) past <= 1'b1;", contract,
          "    reg primed0 = 0, primed1 = 0, seen = 0; always @(posedge ck) begin seen <= 1'b1; if (rce0) primed0 <= 1'b1; if (rce1) primed1 <= 1'b1; end"]
    s += ["    always @* begin",
          "        if (primed0) assert(rq0 == dq0);   // rd_out of u_sc0 equal on every cycle",
          "        if (primed1) assert(rq1 == dq1);",
          "        if (seen) begin                    // inductive invariant: the staged side is the base side one edge late",
          "            assert(scw_v0 == pw0 && scw_v1 == pw1);",
          "            if (pw0 || pw1) assert(scw_a == pa);"]
    for g in "01":
        s += [f"            if (pw{g} && pa == S) assert(rm{g} == scw_d); else assert(rm{g} == dm{g});"]
    s += ["        end", "    end", "    initial begin rm0 = 0; dm0 = 0; rm1 = 0; dm1 = 0; end", "endmodule"]
    return "\n".join(s) + "\n"

def formal(out, new):
    ok = True
    for tag, mutant in (("proof", None), ("mut_addr_not_delayed", "addr_not_delayed"), ("mut_no_contract", "no_contract")):
        d = out / ("formal_" + tag); d.mkdir(parents=True, exist_ok=True)
        t = formal_vehicle(new, mutant).replace("    always @($global_clock) assume(S == $past(S));\n", "")
        t = t.replace("input wire [7:0] S);", "input wire [7:0] S_in);\n    (* anyconst *) wire [7:0] S;")
        (d / "vehicle.sv").write_text(t)
        cmd = (f"read_verilog -sv -formal {d}/vehicle.sv; prep -top vehicle -flatten; async2sync; dffunmap; opt -fast; "
               "sat -tempinduct -prove-asserts -set-assumes -set-init-zero -maxsteps 12 -verify")
        r = subprocess.run([Y, "-q", "-l", str(d / "sat.log"), "-p", cmd], capture_output=True, text=True, timeout=900)
        log = (d / "sat.log").read_text(errors="replace")
        proven = r.returncode == 0 and "Induction step proven" in log
        good = proven if mutant is None else (not proven and ("model found" in log.lower() or "FAIL" in log))
        ok &= good
        print(f"P2 {tag}: {('PROVEN' if proven else 'NOT PROVEN') if mutant is None else ('REFUTED' if good else 'MISSED')} rc={r.returncode}")
    return ok

def main(argv):
    out = Path(argv[0]).resolve(); out.mkdir(parents=True, exist_ok=True)
    new = B.build(("A1", "A2", "A3"))[LEAF]
    base = B.build(("A1", "A2"))[LEAF]
    assert base != new, "base equals the patched leaf"
    ok = True
    if "--sim-only" not in argv:
        ok &= formal(out, new)
    if "--formal-only" not in argv:
        ok &= sim(out, base, new)
    print("A3 PROOFS", "PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
