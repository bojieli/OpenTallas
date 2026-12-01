#!/usr/bin/env python3
"""S81-VP-XSWPRE lockstep bench (see s81_vp_xswpre_overlay.py): two copies of ot_s81sl_vp from the patched source, one
with the move (XSWPRE 1) and one without, driven by the same random inputs (all ports, including row writes, ext reads and
random commands of every opcode); every output is compared at every edge with !== .  Mutant: the pre-register select of
copy B inverted -> must FAIL.  Coverage printed: x_qv edges, POST steps with dodd 1.

  python3 -I s81_vp_xswpre_lockstep.py ROOT OUT [--seeds N] [--cycles N] [--selrep] [--sr 0|1]
Needs verilator 5.050 (~/.local/opentallas-tools); run under ot-run.
"""
import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s81_vp_xswpre_overlay as X  # noqa: E402

RTL = ["rtl/hdc/ot_hdc_fastfp.sv", "rtl/hdc/ot_hdc_fp32_f12.sv", "rtl/hdc/ot_hdc_prefix.sv", "rtl/hdc/ot_hdc_delay.sv",
       "rtl/hdc/v41x/ot_dsrom_su_add6.sv", "rtl/hdc/v41x/ot_dsrom_su_hcpost.sv", "rtl/hdc/v41x/ot_dsrom_su_hcpost_lane_pr.sv",
       "rtl/lib/ot_rst_relay.sv", "physical/asap7_memory_macros_v2/ot_sram_1r1w_512x128_m4_r0c0/ot_sram_1r1w_512x128_m4_r0c0.v"]


def ports(src):
    head = src[src.index("module ot_s81sl_vp #("):]
    head = head[head.index(") (\n") + 4:head.index("\n);")]
    out = []
    for ln in head.split("\n"):
        ln = ln.split("//")[0]
        d = None
        for part in ln.split(","):
            part = part.strip()
            if not part:
                continue
            m = re.match(r"(input|output)\s+(?:wire|reg)?\s*(\[[^\]]+\])?\s*(\w+)$", part)
            if m:
                d = (m.group(1), m.group(2) or "")
                out.append((d[0], d[1], m.group(3)))
            else:
                m = re.match(r"(\[[^\]]+\])?\s*(\w+)$", part)
                assert m and d, part
                out.append((d[0], m.group(1) or d[1], m.group(2)))
    return out


def tb(pts, sr):
    ins = [(w, n) for d, w, n in pts if d == "input" and n not in ("clk", "rst_n")]
    outs = [(w, n) for d, w, n in pts if d == "output"]
    L = ["`timescale 1ps/1ps", "module tb;", "  reg clk = 0, rst_n = 0;", "  always #5 clk = ~clk;",
         "  integer seed = 1, cycles = 20000, i, err = 0, nxq = 0, npost = 0;"]
    for w, n in ins:
        L.append(f"  reg {w} {n} = 0;")
    for w, n in outs:
        L.append(f"  wire {w} {n}_a, {n}_b;")
    for s, mod in (("a", "ot_s81sl_vp_ref"), ("b", "ot_s81sl_vp")):
        con = ", ".join([".clk(clk)", ".rst_n(rst_n)"] + [f".{n}({n})" for _, n in ins] + [f".{n}({n}_{s})" for _, n in outs])
        L.append(f"  {mod} #(.SR({sr})) u_{s} ({con});")
    L.append("  initial begin\n    if ($value$plusargs(\"SEED=%d\", seed)) ; if ($value$plusargs(\"CYC=%d\", cycles)) ;\n"
             "    i = $urandom(seed);\n    repeat (8) @(negedge clk); rst_n = 1; repeat (8) @(negedge clk);\n"
             "    for (i = 0; i < cycles; i = i + 1) begin\n      @(negedge clk);")
    for w, n in ins:
        if not w:
            L.append(f"      {n} = ($urandom % 4 == 0);")
        else:
            hi, lo = w.strip("[]").split(":")
            width = int(hi) - int(lo) + 1
            L.append(f"      {n} = {{{(width + 31) // 32}{{$urandom}}}};" if width <= 32 else
                     f"      {n} = {{" + ", ".join(["$urandom"] * ((width + 31) // 32)) + "};")
    # commands: valid opcodes, short lengths; SRAM addresses folded into 32 rows so reads hit written data
    L.append("      c_v = ($urandom % 6 == 0); c_d[3:0] = 1 + $urandom % 7; c_d[31:24] = 1 + $urandom % 8;\n"
             "      c_d[13:4] = $urandom % 32; c_d[23:14] = $urandom % 32; sw_a = $urandom % 32; x_ra = $urandom % 32;\n"
             "      x_wa = $urandom % 32; x_rv = ($urandom % 3 == 0); x_wv = ($urandom % 5 == 0); sw_v = ($urandom % 3 == 0);\n"
             "      if ($urandom % 2000 == 0) rst_n = 0; else rst_n = 1;")
    L.append("      @(posedge clk); #1;")
    for _, n in outs:
        L.append(f"      if ({n}_a !== {n}_b) begin err = err + 1; if (err < 8) $display(\"MISMATCH {n} edge %0d\", i); end")
    L.append("      if (x_qv_a === 1'b1) nxq = nxq + 1;\n      if (u_a.dv === 1'b1 && u_a.dop === 4'd2 && u_a.dodd === 1'b1) npost = npost + 1;")
    L.append("    end\n    $display(\"LOCKSTEP err %0d xqv %0d post_odd %0d cycles %0d\", err, nxq, npost, cycles); $finish;\n  end\nendmodule")
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("root")
    ap.add_argument("out")
    ap.add_argument("--seeds", type=int, default=3)
    ap.add_argument("--cycles", type=int, default=20000)
    ap.add_argument("--selrep", action="store_true")
    ap.add_argument("--sr", type=int, default=1)
    a = ap.parse_args(argv)
    root, out = Path(a.root).resolve(), Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    src = (root / X.REL).read_text()
    if X.TAG not in src:
        src = X.patch(src)
    rc = 0
    for form in ("move", "mutant"):
        d = out / form
        d.mkdir(exist_ok=True)
        new = src.replace("`ifdef " + X.DEF + " 1 `else 0 `endif", "1")
        if form == "mutant":
            new = new.replace("r <= s ? xqp_a[", "r <= !s ? xqp_a[")
        assert new != src
        ref = src.replace("`ifdef " + X.DEF + " 1 `else 0 `endif", "0")
        ref = re.sub(r"^module ot_s81sl_vp #\(", "module ot_s81sl_vp_ref #(", ref, flags=re.M)
        ref_mod = ref[ref.index("module ot_s81sl_vp_ref #("):]
        ref_mod = ref_mod[:ref_mod.index("\nendmodule") + len("\nendmodule\n")]
        pre = ref[:ref.index("module ot_s81sl_vp_ref #(")]
        pre = pre[:pre.rfind("`ifdef OT_S81SL_VP_CFX\n")] if False else ""
        (d / "vp.sv").write_text(new)
        (d / "vp_ref.sv").write_text(ref_mod)
        (d / "tb.sv").write_text(tb(ports(src), a.sr))
        files = [str(root / f) for f in RTL] + ["vp.sv", "vp_ref.sv", "tb.sv"]
        v = Path.home() / ".local/opentallas-tools/verilator-5.050/bin/verilator"
        defs = ["-DOT_S81SL_VP_SELREP"] if a.selrep else []
        cmd = [str(v), "--binary", "--timing", "-O1", "-fno-dfg", "--unroll-count", "4", "-Wno-fatal", "-Wno-WIDTH",
               "--top-module", "tb", "-Mdir", "obj", "-j", "8", "-CFLAGS", "-O1", *defs, *files]
        r = subprocess.run(cmd, cwd=d, capture_output=True, text=True)
        (d / "build.log").write_text(r.stdout + r.stderr)
        if r.returncode:
            print(f"XSWPRE_LOCKSTEP {form} BUILD FAIL\n{(r.stdout + r.stderr)[-3000:]}")
            return 2
        for seed in range(1, (a.seeds if form == "move" else 1) + 1):
            r = subprocess.run(["obj/Vtb", f"+SEED={seed}", f"+CYC={a.cycles}"], cwd=d, capture_output=True, text=True)
            (d / f"seed{seed}.log").write_text(r.stdout + r.stderr)
            m = re.search(r"LOCKSTEP err (\d+) xqv (\d+) post_odd (\d+)", r.stdout)
            print(f"XSWPRE_LOCKSTEP {form} seed {seed}: {m.group(0) if m else r.stdout[-500:]}")
            ok = bool(m) and (int(m.group(1)) == 0) == (form == "move") and int(m.group(2)) > 100 and int(m.group(3)) > 0
            rc |= 0 if ok else 1
    print("XSWPRE_LOCKSTEP", "PASS" if rc == 0 else "FAIL")
    return rc


if __name__ == "__main__":
    sys.exit(main())
