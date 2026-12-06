#!/usr/bin/env python3
"""S81-VP-NPX lockstep bench (see s81_vp_npx_overlay.py): ot_s81sl_vp with the NPX stage against the same source without it, same
random inputs on every port (the s81_vp_xswpre_lockstep.py stimulus: every opcode, row writes, ext reads, random resets).  Compared
at every edge with !== : n_go / n_pre / m_v / m_q / m_b / m_i of the NPX copy against the reference ONE CLOCK EARLIER (bench delay
registers; n_go / m_v cleared with the reference's rs_o like the stage), every other output in the SAME cycle.  Mutant: the stage
loads n_pre from q1r instead of the inner register -> must FAIL.  Coverage: n_go edges and NORMR completions > 20.

  python3 -I s81_vp_npx_lockstep.py ROOT OUT [--vp FILE] [--seeds N] [--cycles N] [--defs D1,D2]
Needs verilator 5.050 (~/.local/opentallas-tools); run under ot-run."""
import argparse
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s81_vp_npx_overlay as X          # noqa: E402
import s81_vp_nrrep_overlay as N        # noqa: E402
import s81_vp_selrep_overlay as SEL     # noqa: E402
import s81_vp_xswpre_lockstep as LS     # noqa: E402

LATE = {"n_go": "", "m_v": "", "n_pre": "[127:0]", "m_q": "", "m_b": "", "m_i": "[7:0]"}


def forms(src):
    ref = X.resolve(src, False)
    ref = re.sub(r"^module ot_s81sl_vp #\(", "module ot_s81sl_vp_ref #(", ref, flags=re.M)
    ref = ref[ref.index("module ot_s81sl_vp_ref #("):]
    ref = ref[:ref.index("\nendmodule") + len("\nendmodule\n")]
    new = X.resolve(src, True)
    mut = new.replace("n_pre <= n_pre_i;", "n_pre <= q1r;")
    assert new != X.resolve(src, False) and mut != new and "`ifdef " + X.DEF not in new + ref
    return dict(move=(new, ref), mutant=(mut, ref))


def tb(pts, sr):
    t = LS.tb(pts, sr)
    decl = "".join("  reg %s %s_d;\n" % (w, n) for n, w in LATE.items())
    decl += ("  always @(posedge clk or negedge u_a.rs_o) if (!u_a.rs_o) begin n_go_d <= 1'b0; m_v_d <= 1'b0; end else begin n_go_d <= n_go_a; m_v_d <= m_v_a; end\n"
             "  always @(posedge clk) begin n_pre_d <= n_pre_a; m_q_d <= m_q_a; m_b_d <= m_b_a; m_i_d <= m_i_a; end\n"
             "  integer nnr = 0, ngo = 0;\n")
    a = "  initial begin\n"
    assert t.count(a) == 1
    t = t.replace(a, decl + a)
    for n in LATE:
        old = f"if ({n}_a !== {n}_b)"
        assert t.count(old) == 1, n
        t = t.replace(old, f"if ({n}_d !== {n}_b)")
    a = "      if (x_qv_a === 1'b1) nxq = nxq + 1;"
    assert a in t
    t = t.replace(a, a + "\n      if (u_a.nr_done === 1'b1) nnr = nnr + 1;\n      if (n_go_b === 1'b1) ngo = ngo + 1;")
    t = t.replace("$display(\"LOCKSTEP err %0d xqv %0d post_odd %0d cycles %0d\", err, nxq, npost, cycles);",
                  "$display(\"LOCKSTEP err %0d normr %0d n_go %0d cycles %0d\", err, nnr, ngo, cycles);")
    assert "normr %0d" in t
    return t


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("root"); ap.add_argument("out")
    ap.add_argument("--vp"); ap.add_argument("--seeds", type=int, default=3); ap.add_argument("--cycles", type=int, default=20000)
    ap.add_argument("--defs", default="OT_S81SL_VP_SELREP,OT_S81SL_VP_NRREP,OT_S81SL_VP_SRAMREG,OT_S81SL_VP_CFX,OT_S81SL_VP_XSWPRE,OT_S81SL_VP_XRB")
    a = ap.parse_args(argv)
    root, out = Path(a.root).resolve(), Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    src = Path(a.vp).read_text() if a.vp else (root / X.REL).read_text()
    for M in (SEL, N, X):
        if M.TAG not in src:
            src = M.patch(src)
    rc = 0
    for form, (dut, ref) in forms(src).items():
        d = out / form
        d.mkdir(exist_ok=True)
        (d / "vp.sv").write_text(dut); (d / "vp_ref.sv").write_text(ref); (d / "tb.sv").write_text(tb(LS.ports(src), 1))
        files = [str(root / f) for f in LS.RTL] + ["vp.sv", "vp_ref.sv", "tb.sv"]
        v = Path.home() / ".local/opentallas-tools/verilator-5.050/bin/verilator"
        cmd = [str(v), "--binary", "--timing", "-O1", "-fno-dfg", "--unroll-count", "4", "-Wno-fatal", "-Wno-WIDTH", "--top-module", "tb",
               "-Mdir", "obj", "-j", "8", "-CFLAGS", "-O1", *["-D" + x for x in a.defs.split(",") if x], *files]
        r = subprocess.run(cmd, cwd=d, capture_output=True, text=True)
        (d / "build.log").write_text(r.stdout + r.stderr)
        if r.returncode:
            print(f"NPX_LOCKSTEP {form} BUILD FAIL\n{(r.stdout + r.stderr)[-3000:]}")
            return 2
        for seed in range(1, (a.seeds if form == "move" else 1) + 1):
            r = subprocess.run(["obj/Vtb", f"+SEED={seed}", f"+CYC={a.cycles}"], cwd=d, capture_output=True, text=True)
            (d / f"seed{seed}.log").write_text(r.stdout + r.stderr)
            m = re.search(r"LOCKSTEP err (\d+) normr (\d+) n_go (\d+)", r.stdout)
            print(f"NPX_LOCKSTEP {form} seed {seed}: {m.group(0) if m else r.stdout[-500:]}")
            ok = bool(m) and (int(m.group(1)) == 0) == (form == "move") and int(m.group(2)) > 20 and int(m.group(3)) > 20
            rc |= 0 if ok else 1
    print("NPX_LOCKSTEP", "PASS" if rc == 0 else "FAIL")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
