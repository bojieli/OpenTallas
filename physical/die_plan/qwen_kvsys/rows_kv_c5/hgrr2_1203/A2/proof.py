#!/usr/bin/env python3
"""KV-HGRR2 part A2: sequential equivalence of the compute-one-cycle-early registers against the ORIGINAL leaves.
usage: proof.py OUTDIR [ep|owner|all]
Merged form: gate = the merged leaves A1 + A2 + A3 (the committed ../leaves/ minus the checker G).  ep gold = the merged leaf WITHOUT part A2 (build_leaves.py: A1 + A3);
owner gold = main's original owner leaves (pre-PREHIT: PREHIT + A2 together).
ep    : qkd_astk_ep_s_e (items 1-4).  SRAMs, the row delay and the 4 FP adder chains are cut identically in both sides (their
        inputs are compared, their outputs are shared free inputs).  Every register of the original is exposed and compared,
        the new registers are tied to the original expressions by invariants proven in the same temporal induction.
        sq is the static die strap: one free 5-bit value held for the whole trace (all 32 values at once).  All else free.
owner : both er-owner leaves (item 5, on top of PREHIT), method of hgrr_1203/eq/prehit.py: owner_id tied per value 0..7, N = 2
        and 4; reset asserted in the first cycle (owner_q settles); all outputs equal.
Every mutant must be REFUTED (counterexample found)."""
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_leaves as B  # noqa: E402
LEAVES = Path(__file__).resolve().parents[1] / "leaves"
Y = os.environ.get("YOSYS", str(Path.home() / ".local/opentallas-tools/yosys-0.68/bin/yosys"))
EP = "rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_ep_s_e.sv"
LIBS = ["rtl/qwen_sys/split_20261014/qkd_astk_static_leaves.sv", "rtl/hdc/ot_hdc_prefix.sv"]
OWN = ["rtl/qwen_sys/split_20261014/qkd_astk_er_owner_st.sv", "rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_er_owner_st_head.sv"]


def sub(s, old, new, count=1):
    if s.count(old) != count:
        raise ValueError(f"expected {count} of {old!r}, found {s.count(old)}")
    return s.replace(old, new)


def yosys(w, cmd, timeout=3000):
    r = subprocess.run([Y, "-q", "-l", str(w / "y.log"), "-p", cmd], capture_output=True, text=True, timeout=timeout)
    return r.returncode, (w / "y.log").read_text(errors="replace"), r.stderr


# ---- ep ----------------------------------------------------------------------------------------------------------------
SRAMS = {"u_sc0": 128, "u_sc1": 128, "u_e0": 128, "u_e1": 128, "u_e2": 128, "u_e3": 128}
STEPS, SEQ, SKIP = 8, 9, 3  # the induction step closes at length 1; base case = cycles 4..9 (SKIP: sq_q4 powers up
                            # to the strap at edge 1, bpos_q follows at edge 2, bp_q / jb_q at edge 3 -- all before any start)
SPORTS = ["r_ce_in", "r_addr_in", "w_ce_in", "w_addr_in", "wd_in", "w_mask_in", "rr_en", "rr_addr", "cr_en", "cr_sel"]


def cut(src):
    ports = []
    for inst, width in SRAMS.items():
        m = re.search(r"ot_sram_\w+ " + inst + r" \((.*?)\);", src, re.S)
        conn = dict(re.findall(r"\.(\w+)\(((?:[^()]|\((?:[^()]|\([^()]*\))*\))*)\)", m.group(1)))
        parts = ", ".join(conn[p] for p in SPORTS)
        new = f"assign {conn['rd_out']} = cut_{inst}_rd;\n"
        for i, p in enumerate(SPORTS):
            new += f"    assign cut_{inst}_i{i} = {conn[p]};\n"
            ports.append(f"output wire [255:0] cut_{inst}_i{i}")
        ports.append(f"input wire [{width - 1}:0] cut_{inst}_rd")
        src = src[:m.start()] + new + src[m.end():]
    m = re.search(r"ot_hdc_delay #\(.*?\) u_row \(.*?\);", src, re.S)
    src = src[:m.start()] + "assign cut_row_i = {rn_q10, row_m, tag_q};\n    assign jd = cut_row_q;\n" + src[m.end():]
    ports += ["output wire [521:0] cut_row_i", "input wire [520:0] cut_row_q"]
    m = re.search(r"ot_hdc_fp32_add_lat_nr #\(.*?\) u_chain \(.*?\);", src, re.S)
    src = src[:m.start()] + ("assign cut_ch_i[66*h +: 66] = {rn_q11, jv_q, ja_q, jb_q};\n"
                             "        assign sum[32*h +: 32] = cut_sum[32*h +: 32];\n"
                             "        assign err = cut_err[2*h +: 2];\n        assign sv_[h] = cut_vo[h];\n") + src[m.end():]
    ports += ["output wire [263:0] cut_ch_i", "input wire [127:0] cut_sum", "input wire [7:0] cut_err", "input wire [3:0] cut_vo"]
    return sub(src, "    input wire [135:0] xe\n);", "    input wire [135:0] xe,\n    " + ",\n    ".join(ports) + "\n);")


INV = """
    // proof only
    reg [2:0] jq; always @(posedge ck) jq <= so_q[3:1];
    wire a2p_bpos = {1'b0, b_k, S4, b_gam, Q4} < T;
    always @* begin
        assert(sq_q4 == sq);
        assert(bpos_q == a2p_bpos);
        assert(g_ch[0].bpos_q == a2p_bpos); assert(g_ch[1].bpos_q == a2p_bpos);
        assert(g_ch[2].bpos_q == a2p_bpos); assert(g_ch[3].bpos_q == a2p_bpos);
        assert(trig_q == (schedule_active && schedule_age == exp_age - 16'd1));
        assert(loud_q == (stl != 8'd0)); assert(loud_me_q == (stl != 8'd0));
        assert(jsel_q == (8'd1 << jq));
    end
"""

EP_MUTANTS = {
    "bpos_one_stage_late(b_gam/b_k)": ("{1'b0, a2_k_d, S4, a2_gam_d, Q4} < qi[14:1]", "{1'b0, b_k, S4, b_gam, Q4} < qi[14:1]"),
    "bpos_old_T(qq)": ("{1'b0, a2_k_d, S4, a2_gam_d, Q4} < qi[14:1]", "{1'b0, a2_k_d, S4, a2_gam_d, Q4} < T"),
    "trig_no_start_term": ("trig_q <= start_a ? a2_trig_start : a2_trig_run;", "trig_q <= start_a ? 1'b0 : a2_trig_run;"),
    "trig_run_through_start": ("trig_q <= start_a ? a2_trig_start : a2_trig_run;", "trig_q <= a2_trig_run;"),
    "trig_one_stage_late": ("trig_q <= start_a ? a2_trig_start : a2_trig_run;",
                            "trig_q <= schedule_active && schedule_age == exp_age - 16'd1;"),
    "trig_no_wrap_case": ("(schedule_age == 16'hffff) ? (exp_age == 16'd0) : ", ""),
    "quiet_no_start_clear": ("a2_loud_d = start ? (8'(DT + 16) != 8'd0) : (stl[7:1] != 7'd0);", "a2_loud_d = stl[7:1] != 7'd0;"),
    "quiet_one_stage_late": ("a2_loud_d = start ? (8'(DT + 16) != 8'd0) : (stl[7:1] != 7'd0);", "a2_loud_d = stl != 8'd0;"),
    "jsel_one_stage_late": ("jsel_q <= 8'd1 << so_q[3:1];", "jsel_q <= 8'd1 << a2p_jq1;"),
}


STATIC_SQ = """    // proof only: the die strap holds one value
    reg [4:0] a2p_sq; reg a2p_st = 0; always @(posedge ck) begin a2p_sq <= sq; a2p_st <= 1'b1; end
    always @* assume(!a2p_st || sq == a2p_sq);
"""

# not reachable in a short bounded trace (age 0xffff needs 65535 cycles; u_sb first moves DT = 121 cycles after a trigger):
# these two run the proof's own induction step (all invariants) and must fail it
STEP_MUTANTS = ("trig_no_wrap_case", "bpos_one_stage_late(b_gam/b_k)")


def ep_sides(w, orig, gate_src, inv, static_sq=True):
    gold = cut(orig)
    gate = cut(gate_src)
    if "a2p_jq1" in gate:
        gate = sub(gate, "    reg  [63:0]  e_rdq;\n", "    reg  [63:0]  e_rdq;\n    reg  [2:0]   a2p_jq1; always @(posedge ck) a2p_jq1 <= so_q[3:1];\n")
    shadow = INV if inv else "\n    (* keep *) reg [2:0] jq; always @(posedge ck) jq <= so_q[3:1];\n"
    if static_sq:
        shadow += STATIC_SQ
    gate = sub(gate, "`ifdef KVD_AKDBG\n    always", shadow + "`ifdef KVD_AKDBG\n    always")
    (w / "gold.sv").write_text(gold)
    (w / "gate.sv").write_text(gate)
    libs = " ".join(str(ROOT / x) for x in LIBS)
    base = lambda s: f"read_verilog -sv -formal {libs} {w}/{s}.sv; hierarchy -top qkd_astk_ep_s_e; proc; flatten; opt_clean"
    rc, log, err = yosys(w, base("gold") + f"; select -write {w}/ff.txt t:$dff t:$adff %u t:$dffe %u t:$adffe %u t:$sdff %u t:$aldff %u %co1:+[Q] w:* %i")
    if rc:
        raise RuntimeError(err[-3000:])
    regs = sorted({x.split("/", 1)[1] for x in (w / "ff.txt").read_text().split()})
    (w / "regs.txt").write_text("\n".join(regs) + "\n")
    sel = " ".join("w:" + r.replace("[", "?").replace("]", "?") for r in regs)
    for s in ("gold", "gate"):
        rc, log, err = yosys(w, base(s) + f"; cd qkd_astk_ep_s_e; expose {sel}; cd ..; memory_map; async2sync; dffunmap; opt_clean; "
                                          f"rename qkd_astk_ep_s_e {s}; write_rtlil {w}/{s}.il")
        if rc:
            raise RuntimeError(err[-3000:])
    return regs


def ep_run(w, mode):
    """mode: 'step' = induction step from an arbitrary state; 'base' = base case (bounded trace) from the zero state"""
    w2 = w / mode
    w2.mkdir(exist_ok=True)
    ys = f"read_rtlil {w}/gold.il; read_rtlil {w}/gate.il; miter -equiv -make_assert -flatten gold gate m; hierarchy -top m; "
    ys += "async2sync; dffunmap; opt -fast; stat; "
    ys += {"step": f"sat -tempinduct -tempinduct-inductonly -prove-asserts -set-assumes -maxsteps {STEPS} -verify m",
           "base": f"sat -seq {SEQ} -prove-asserts -set-assumes -set-init-zero -prove-skip {SKIP} -verify m"}[mode]
    return yosys(w2, ys)


def ep(out):
    orig = B.build(("A1", "A3"))[EP]
    new = B.build(("A1", "A2", "A3"))[EP]
    w = out / "ep"
    w.mkdir(parents=True, exist_ok=True)
    regs = ep_sides(w, orig, new, True)
    print(f"ep: {len(regs)} original registers exposed and compared", flush=True)
    rc, log, err = ep_run(w, "step")
    ok = rc == 0 and "Induction step proven" in log
    print(f"ep induction step (static sq, all 32 values; every other input free): proven={ok} rc={rc}", flush=True)
    if not ok:
        print(err[-2000:])
    rc, log, err = ep_run(w, "base")
    good = rc == 0 and "no model found: SUCCESS" in log
    print(f"ep base case from the zero state, cycles {SKIP + 1}..{SEQ} (covers the induction length): proven={good} rc={rc}", flush=True)
    if not good:
        print(err[-2000:])
    ok &= good
    muts = dict(EP_MUTANTS)
    muts["strap_varying(sq free)"] = None
    for i, (name, m) in enumerate(muts.items()):
        d = out / f"ep_mut{i}"
        d.mkdir(parents=True, exist_ok=True)
        step = name in STEP_MUTANTS
        ep_sides(d, orig, new if m is None else sub(new, m[0], m[1]), step, m is not None)
        rc, log, err = ep_run(d, "step" if step else "base")
        refuted = rc != 0 and re.search(r"Induction step failed" if step else r"model found.*FAIL", log) is not None
        print(f"ep mutant {name} ({'induction step, same command as the proof' if step else 'counterexample trace from zero state'}): "
              f"refuted={refuted} rc={rc}", flush=True)
        ok &= refuted
    return ok


# ---- owner -------------------------------------------------------------------------------------------------------------
OWN_MUTANTS = {
    "hit0_one_stage_late": ("hit0_q[k]<=read_v[k] && read_addr[11*k+3+:3]==owner_q;", "hit0_q[k]<=dv[0][k] && da[0][11*k+3+:3]==owner_q;"),
    "hit2_one_stage_early": ("hit2_q[k]<=dv[1][k] && da[1][11*k+3+:3]==owner_q;", "hit2_q[k]<=dv[0][k] && da[0][11*k+3+:3]==owner_q;"),
    "hit2_one_stage_late": ("hit2_q[k]<=dv[1][k] && da[1][11*k+3+:3]==owner_q;", "hit2_q[k]<=dv[2][k] && da[2][11*k+3+:3]==owner_q;"),
}


def own_run(w, rel, orig, new, oid, n, steps, varying=False):
    w.mkdir(parents=True, exist_ok=True)
    mod = re.search(r"^module\s+(\w+)", new, re.M).group(1)
    head = mod.endswith("_head")
    ins = [("read_v", n), ("read_addr", 11 * n), ("eso_v", 1), ("com", 16), ("esi", 64)]
    if not head:
        ins += [("prev_v", n), ("prev_addr", 11 * n), ("prev_data", 64 * n), ("prev_fault", 1)]
    if varying:
        ins += [("owner_id", 3)]
    outs = [("next_v", n), ("next_addr", 11 * n), ("response_v", n), ("response_addr", 11 * n),
            ("response_data", 64 * n), ("fault", 1), ("aso", 13)]
    d = ["module wrap(input wire ck, input wire rst_n, " + ", ".join(f"input wire [{x-1}:0] {p}" for p, x in ins) + ");",
         " reg st = 0; always @(posedge ck) st <= 1;", " always @* assume(st || !rst_n);"]
    for s in ("gold", "gate"):
        d += [f" wire [{x-1}:0] {s}_{p};" for p, x in outs]
        conns = [".ck(ck)", ".rst_n(rst_n)"] + ([] if varying else [f".owner_id(3'd{oid})"])
        conns += [f".{p}({p})" for p, _ in ins] + [f".{p}({s}_{p})" for p, _ in outs]
        d.append(f" {mod}_{s} #(.N({n})) u_{s}({', '.join(conns)});")
    d.append(" always @* begin")
    d += [f"  assert(gold_{p} == gate_{p});" for p, _ in outs]
    d += [" end", "endmodule"]
    (w / "wrap.sv").write_text("\n".join(d) + "\n")
    for s, text in (("gold", orig), ("gate", new)):
        (w / f"{s}.sv").write_text(re.sub(rf"^module\s+{mod}\b", f"module {mod}_{s}", text, count=1, flags=re.M))
    return yosys(w, f"read_verilog -sv -formal {w}/gold.sv {w}/gate.sv {w}/wrap.sv; prep -top wrap -flatten; memory_map; opt -fast; "
                    f"async2sync; dffunmap; opt -fast; sat -tempinduct -prove-asserts -set-assumes -set-init-zero -maxsteps {steps} -verify")


def owner(out):
    ok = True
    for rel in OWN:
        stem = Path(rel).stem
        orig = (ROOT / rel).read_text()
        new = (LEAVES / Path(rel).name).read_text()
        for n in (2, 4):
            for oid in range(8):
                rc, log, err = own_run(out / f"{stem}_n{n}_o{oid}", rel, orig, new, oid, n, 20)
                good = rc == 0 and "Induction step proven" in log
                print(f"{stem} N={n} owner={oid} proven={good} rc={rc}", flush=True)
                ok &= good
        muts = dict(OWN_MUTANTS)
        muts["strap_varying(owner_id free)"] = None
        for i, (name, m) in enumerate(muts.items()):
            rc, log, err = own_run(out / f"{stem}_mut{i}", rel, orig, new if m is None else sub(new, m[0], m[1]), 7, 2, 20, m is None)
            refuted = rc != 0 and re.search(r"model found.*FAIL", log) is not None
            print(f"{stem} mutant {name}: refuted={refuted} rc={rc}", flush=True)
            ok &= refuted
    return ok


def main(argv):
    out = Path(argv[0]).resolve()
    what = argv[-1] if argv[-1] in ("ep", "owner") else "all"
    ok = True
    if what in ("owner", "all"):
        ok &= owner(out)
    if what in ("ep", "all"):
        ok &= ep(out)
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
