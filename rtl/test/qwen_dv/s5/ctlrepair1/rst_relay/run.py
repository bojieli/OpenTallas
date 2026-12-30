#!/usr/bin/env python3
"""Reset-entry bench of qfd_dv_s5_ctl_repair4: the synchronous relay (this tree) against the async-clear form: cycle-exact,
outputs and the third reset stage n_7703.
The reference is rebuilt from this file by restoring the two old flops; a red mutant removes one relay stage.
rst_n changes only between clock edges (registered wavefront relay); inputs are random every cycle; every output is
compared every cycle.  usage: run.py BUILD_DIR [cycles_per_round] [rounds]   (run from the repo root; needs iverilog)"""
import pathlib, re, subprocess, sys
S5 = pathlib.Path("rtl/qwen_dv/s5"); out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
NCYC = int(sys.argv[2]) if len(sys.argv) > 2 else 60
ROUNDS = int(sys.argv[3]) if len(sys.argv) > 3 else 48
src = (S5 / "qfd_dv_s5_ctl_repair4.sv").read_text()
NEW = (r"qfd_bmath_dff_p #(.ID(0)) u_2963(.C(n_2),.D(n_3),.Q(n_7704));",
       r"qfd_bmath_dff_p #(.ID(0)) u_2964(.C(n_2),.D(n_7704),.Q(n_7702));",
       ".D(n_rsg)")
OLD = (r"qfd_bmath_dff_pn0 #(.ID(0)) u_2963(.C(n_2),.D(1'b1),.Q(n_7704),.R(n_3));",
       r"qfd_bmath_dff_pn0 #(.ID(0)) u_2964(.C(n_2),.D(n_7704),.Q(n_7702),.R(n_3));",
       ".D(n_7702)")
assert src.count(NEW[0]) == 1 and src.count(NEW[1]) == 1 and src.count(NEW[2]) == 15, "source is not the relay form"
def variant(name, pairs):
    t = src
    for a, b in pairs:
        t = t.replace(a, b)
    t = re.sub(r"\bmodule qfd_dv_s5_ctl_repair4\b", "module " + name, t)
    (out / (name + ".sv")).write_text(t)
    return str(out / (name + ".sv"))
ref = variant("ctl_ref", zip(NEW, OLD))
mut = variant("ctl_mut", [(".D(n_rsg)", ".D(n_7702)")])      # red: the third-stage gate removed (assertion 2 cycles late)
mut2 = variant("ctl_mut2", [("assign n_rsg = n_7702 & n_7704 & n_3;", "assign n_rsg = n_7702 & n_3;")])   # red: s1 term missing
ins, outs = [], []
for d, w, n in re.findall(r"(?m)^(input|output) wire \[(\d+):0\] (\w+);", src):
    (ins if d == "input" else outs).append((n, int(w) + 1))
assert ins and outs
def tb(dut):
    L = ["`timescale 1ns/1ps", "module tb;", " reg ck=0; reg rst_n=0; always #5 ck=~ck;"]
    for n, w in ins:
        if n not in ("ck", "rst_n"):
            L.append(f" reg [{w-1}:0] {n}=0;")
    for n, w in outs:
        L.append(f" wire [{w-1}:0] a_{n}, b_{n};")
    for inst, mod, p in (("u_a", "ctl_ref", "a_"), ("u_b", dut, "b_")):
        con = [f".{n}({n})" for n, w in ins] + [f".{n}({p}{n})" for n, w in outs]
        L.append(f" {mod} {inst}({','.join(con)});")
    drv = []
    for n, w in ins:
        if n not in ("ck", "rst_n"):
            drv.append(f"  {n} = {{{', '.join(['$random(seed)'] * ((w + 31) // 32))}}};")
    cmpx = " || ".join(f"(a_{n} !== b_{n})" for n, w in outs)
    cat_a = ",".join("a_" + n for n, w in outs)
    nbits = sum(w for n, w in outs)
    L += [f" integer seed=1, ka=0, kr=-1, curlen=8, high=0, cyc=0, bad_run=0, bad_assert=0, worst=0, toggles=0, i, r, len;",
          f" reg [{nbits-1}:0] last=0;",
          " task drive; begin", *drv, " end endtask",
          " task step(input lvl); begin",
          "  @(negedge ck);",
          "  cyc=cyc+1;",
          "  if (lvl) begin high=high+1; end else begin high=0; end",
          f"  if (cyc>8) begin if (^{{{cat_a}}} !== 1'bx && {{{cat_a}}} != last) toggles=toggles+1; last={{{cat_a}}};",
          f"   if ({cmpx} || (u_a.n_7703 !== u_b.n_7703)) $display(\"MM len %0d after_assert %0d after_release %0d\", curlen, ka, kr);",
          "   end",
          "  rst_n=lvl; drive;",
          "  if (!lvl) begin kr=-1; ka=ka+1; end else begin kr=kr+1; ka=ka+1; end",
          " end endtask",
          " initial begin",
          "  for(i=0;i<8;i=i+1) step(0);",
          f"  for(i=0;i<{NCYC};i=i+1) step(1);",
          f"  for(r=0;r<{ROUNDS};r=r+1) begin len=LMIN+(r%8); curlen=len; ka=0; for(i=0;i<len;i=i+1) step(0); for(i=0;i<{NCYC};i=i+1) step(1); end",
          "  $display(\"RESULT cycles %0d output_changes %0d mismatch_outside_window %0d mismatch_in_window %0d last_offset %0d\", cyc, toggles, bad_run, bad_assert, worst);",
          "  $finish; end", "endmodule"]
    return "\n".join(L) + "\n"
files = [str(S5 / "qfd_dv_s5_ctl_repair4_helpers.sv"), "rtl/qwen_dv/mu/qfd_dv_amax_mu.sv", str(S5 / "qfd_dv_s5_leaves.sv")]
for extra in sys.argv[4:]:
    files.append(extra)
rc = 0
for tag, dut, lmin, win in (("relay", "qfd_dv_s5_ctl_repair4", 1, 2), ("red-mutant", "ctl_mut", 1, 2), ("red-no-s1", "ctl_mut2", 1, 2)):
    t = out / f"tb_{dut}.sv"
    t.write_text(tb(dut).replace("WIN", str(win)).replace("LMIN", str(lmin)))
    exe = out / f"{dut}.vvp"
    srcs = [str(t), ref, str(S5 / "qfd_dv_s5_ctl_repair4.sv") if dut == "qfd_dv_s5_ctl_repair4" else (mut if dut == "ctl_mut" else mut2)] + files
    c = subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", str(exe)] + srcs, capture_output=True, text=True)
    if c.returncode:
        print(tag, "COMPILE FAIL", c.stderr[-1500:]); sys.exit(2)
    res = subprocess.run(["vvp", "-n", str(exe)], capture_output=True, text=True).stdout
    mm = [tuple(map(int, x)) for x in re.findall(r"MM len (\d+) after_assert (\d+) after_release (-?\d+)", res)]
    off = sorted(set(k for _, k, _ in mm))
    rel = sorted(set(k for _, _, k in mm))
    ok = (not mm) if tag == "relay" else bool(mm)          # the relay must be cycle-exact
    rc |= 0 if ok else 1
    print(tag, "PASS" if ok else "FAIL", "| mismatches", len(mm), "| offsets after assert", off[:20], "| after release", rel[:20], "| pulse lengths", sorted(set(x[0] for x in mm)), "|", next((x for x in res.splitlines() if x.startswith("RESULT")), "")[:120], flush=True)
sys.exit(rc)
