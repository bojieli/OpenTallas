#!/usr/bin/env python3
"""KV-HGRR: sequential equivalence of the PREHIT owner leaves (rows_kv_hgrr.transform) against the originals.
usage: prehit.py OUTDIR [--owner N]   per leaf and strap value (owner_id tied, N=2 lanes): temporal induction, all outputs equal.
PASS = every strap value proven and the one-stage-early mutant (compare dv[3]) refuted."""
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "tools/die_plan"))
import rows_kv_hgrr as R  # noqa: E402

Y = os.environ.get("YOSYS", str(Path.home() / ".local/opentallas-tools/yosys-0.68/bin/yosys"))


def wrapper(mod, head, oid, n):
    ins = [("read_v", n), ("read_addr", 11 * n), ("eso_v", 1), ("com", 16), ("esi", 64)]
    if not head:
        ins += [("prev_v", n), ("prev_addr", 11 * n), ("prev_data", 64 * n), ("prev_fault", 1)]
    outs = [("next_v", n), ("next_addr", 11 * n), ("response_v", n), ("response_addr", 11 * n),
            ("response_data", 64 * n), ("fault", 1), ("aso", 13)]
    d = ["module wrap(input wire ck, input wire rst_n, " + ", ".join(f"input wire [{w-1}:0] {p}" for p, w in ins) + ");"]
    for s in ("gold", "gate"):
        d += [f" wire [{w-1}:0] {s}_{p};" for p, w in outs]
        conns = [".ck(ck)", ".rst_n(rst_n)", f".owner_id(3'd{oid})"] + [f".{p}({p})" for p, _ in ins] + [f".{p}({s}_{p})" for p, _ in outs]
        d.append(f" {mod}_{s} #(.N({n})) u_{s}({', '.join(conns)});")
    d.append(" always @* begin")
    d += [f"  assert(gold_{p} == gate_{p});" for p, _ in outs]
    d += [" end", "endmodule"]
    return "\n".join(d) + "\n"


def prove(out, rel, oid, stage, n):
    src = (ROOT / rel).read_text()
    mod = re.search(r"^module\s+(\w+)", src, re.M).group(1)
    tag = f"{mod}_o{oid}_s{stage}"
    w = out / tag
    w.mkdir(parents=True, exist_ok=True)
    for s, text in (("gold", src), ("gate", R.transform(src, rel, stage))):
        (w / f"{s}.sv").write_text(re.sub(rf"^module\s+{mod}\b", f"module {mod}_{s}", text, count=1, flags=re.M))
    (w / "wrap.sv").write_text(wrapper(mod, mod.endswith("_head"), oid, n))
    cmd = (f"read_verilog -sv -formal {w}/gold.sv {w}/gate.sv {w}/wrap.sv; prep -top wrap -flatten; memory_map; opt -fast; "
           "async2sync; dffunmap; opt -fast; sat -tempinduct -prove-asserts -set-init-zero -maxsteps 20 -verify")
    r = subprocess.run([Y, "-q", "-l", str(w / "sat.log"), "-p", cmd], capture_output=True, text=True, timeout=1500)
    log = (w / "sat.log").read_text(errors="replace")
    return r.returncode == 0 and "Induction step proven" in log, r.returncode, log


def main(argv):
    out = Path(argv[0]).resolve()
    oids = [int(argv[argv.index("--owner") + 1])] if "--owner" in argv else list(range(8))
    n, ok = 2, True
    for rel in R.LEAVES:
        for oid in oids:
            good, rc, _ = prove(out, rel, oid, 4, n)
            print(f"{Path(rel).stem} owner={oid} proven={good} rc={rc}", flush=True)
            ok &= good
        good, rc, log = prove(out, rel, oids[-1], 3, n)
        refuted = not good and "model found" in log.lower()
        print(f"{Path(rel).stem} mutant(stage 3) refuted={refuted} rc={rc}", flush=True)
        ok &= refuted
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
