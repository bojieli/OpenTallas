#!/usr/bin/env python3
"""S81-VP-NRREP lockstep bench (see s81_vp_nrrep_overlay.py): ot_s81sl_vp with NRREP 1 against NRREP 0 from the same patched source,
same random inputs on every port (the s81_vp_xswpre_lockstep.py bench: every opcode incl. NORMR = 7, row writes, ext reads, random
resets), every output compared at every edge with !== .  Mutant: copy B decodes the select from the WRONG stage (dv, dop: one edge
late) -> must FAIL.  Coverage: NORMR completions (nr_done edges) and n_go edges must both be > 20.

  python3 -I s81_vp_nrrep_lockstep.py ROOT OUT [--vp FILE] [--seeds N] [--cycles N] [--defs D1,D2]
ROOT = a source tree with the vp deps; --vp = the vp source to test (default ROOT's; SELREP / NRREP are applied when missing).
Needs verilator 5.050 (~/.local/opentallas-tools); run under ot-run."""
import argparse
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s81_vp_nrrep_overlay as N        # noqa: E402
import s81_vp_selrep_overlay as SEL     # noqa: E402
import s81_vp_xswpre_lockstep as LS     # noqa: E402

IFDEF = "`ifdef " + N.DEF + " 1 `else 0 `endif"


def forms(src):
    """-> {form: (dut source, reference module text)}"""
    ref = src.replace(IFDEF, "0")
    ref = re.sub(r"^module ot_s81sl_vp #\(", "module ot_s81sl_vp_ref #(", ref, flags=re.M)
    ref = ref[ref.index("module ot_s81sl_vp_ref #("):]
    ref = ref[:ref.index("\nendmodule") + len("\nendmodule\n")]
    new = src.replace(IFDEF, "1")
    mut = new.replace("nq <= {8{dv1 && dop1 == OP_NORMR}}", "nq <= {8{dv && dop == OP_NORMR}}")
    assert new != src and mut != new
    return dict(move=(new, ref), mutant=(mut, ref))


def tb(pts, sr):
    t = LS.tb(pts, sr)
    a = "      if (x_qv_a === 1'b1) nxq = nxq + 1;"
    assert a in t
    t = t.replace(a, a + "\n      if (u_a.nr_done === 1'b1) nnr = nnr + 1;\n      if (n_go_a === 1'b1) ngo = ngo + 1;")
    t = t.replace("integer seed = 1, cycles = 20000, i, err = 0, nxq = 0, npost = 0;",
                  "integer seed = 1, cycles = 20000, i, err = 0, nxq = 0, npost = 0, nnr = 0, ngo = 0;")
    t = t.replace("$display(\"LOCKSTEP err %0d xqv %0d post_odd %0d cycles %0d\", err, nxq, npost, cycles);",
                  "$display(\"LOCKSTEP err %0d normr %0d n_go %0d cycles %0d\", err, nnr, ngo, cycles);")
    assert "normr %0d" in t and "nnr = nnr + 1" in t and "nnr = 0" in t
    return t


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("root"); ap.add_argument("out")
    ap.add_argument("--vp"); ap.add_argument("--seeds", type=int, default=3); ap.add_argument("--cycles", type=int, default=20000)
    ap.add_argument("--defs", default="OT_S81SL_VP_SELREP,OT_S81SL_VP_SRAMREG")
    a = ap.parse_args(argv)
    root, out = Path(a.root).resolve(), Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    src = Path(a.vp).read_text() if a.vp else (root / N.REL).read_text()
    if SEL.TAG not in src:
        src = SEL.patch(src)
    if N.TAG not in src:
        src = N.patch(src)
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
            print(f"NRREP_LOCKSTEP {form} BUILD FAIL\n{(r.stdout + r.stderr)[-3000:]}")
            return 2
        for seed in range(1, (a.seeds if form == "move" else 1) + 1):
            r = subprocess.run(["obj/Vtb", f"+SEED={seed}", f"+CYC={a.cycles}"], cwd=d, capture_output=True, text=True)
            (d / f"seed{seed}.log").write_text(r.stdout + r.stderr)
            m = re.search(r"LOCKSTEP err (\d+) normr (\d+) n_go (\d+)", r.stdout)
            print(f"NRREP_LOCKSTEP {form} seed {seed}: {m.group(0) if m else r.stdout[-500:]}")
            ok = bool(m) and (int(m.group(1)) == 0) == (form == "move") and int(m.group(2)) > 20 and int(m.group(3)) > 20
            rc |= 0 if ok else 1
    print("NRREP_LOCKSTEP", "PASS" if rc == 0 else "FAIL")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
