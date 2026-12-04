#!/usr/bin/env python3
"""REDESIGN-LEAF 12-04: court + restage loop for a leaf whose lanes, moved out of the vn court, need deeper hi / ho / .. station
chains (t35: court REFUSED "hop 464 um > 405 on hi g_ln[10] with 3 stages").  A refusal "hop H um > 405 on CLASS INST with D
stages" adds one stage to that WHOLE link class (rows_s81_leaf_cs.py --add CLASS:1: a class is one knob for all lanes) and the
court is retried from the base plan, until it moves or MAX rounds pass.  Cycles added are PRICED, never silent: the report lists
{class: +n}; the die netlist LF_CS_<CLASS>_D restage and the lag consumers stay with stage_lfcs_netlist.py / the calendar.
  leaf_court_restage.py PLAN_IN PLAN_OUT REPORT --types T [--root TREE] [--max 6]   (row_gate form "script:<this>::{in} {out} {report} --types t35")"""
import argparse, json, re, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
RS = HERE / "rows_s81_leaf_cs.py"
LR = HERE / "leaf_resite.py"
HOP_RE = re.compile(r"REFUSED hop [\d.]+ um > [\d.]+ on (\w+) u_lf\.[\w.\[\]]+ with (\d+) stages")


def refused_class(result):
    """-> class name of a 'hop over reach' refusal, else None"""
    m = HOP_RE.search(result or "")
    return m[1] if m else None


def run(plan_in, plan_out, report, types, root=None, max_rounds=6, py=sys.executable):
    add, log = {}, []
    tn = types if types.startswith("ot_s81sl_") else "ot_s81sl_leaf__" + types
    with tempfile.TemporaryDirectory() as tmp:
        for rnd in range(max_rounds + 1):
            src = plan_in
            if add:
                src = f"{tmp}/staged.json"
                subprocess.run([py, "-I", str(RS), plan_in, src, f"{tmp}/rs.rep", "--type", tn] + sum((["--add", f"{c}:{n}"] for c, n in add.items()), []),
                               check=True, capture_output=True)
            cmd = [py, "-I", str(LR), "court", src, plan_out, f"{tmp}/court.rep", "--types", types] + (["--root", root] if root else [])
            p = subprocess.run(cmd, capture_output=True, text=True)
            rep = json.load(open(f"{tmp}/court.rep"))
            res = (rep[0] if rep else {}).get("result", "")
            log.append(dict(round=rnd, add=dict(add), result=res[:200]))
            if res.startswith("moved") or (res == "" and p.returncode == 0):
                out = dict(type=tn, result="moved", cycles_added=dict(add), rounds=log, court=rep)
                json.dump(out, open(report, "w"), indent=1)
                return 0
            c = refused_class(res)
            if c is None:
                break
            add[c] = add.get(c, 0) + 1
    json.dump(dict(type=tn, result="REFUSED " + log[-1]["result"], cycles_added=add, rounds=log), open(report, "w"), indent=1)
    return 2


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan_in"); ap.add_argument("plan_out"); ap.add_argument("report")
    ap.add_argument("--types", required=True); ap.add_argument("--root"); ap.add_argument("--max", type=int, default=6)
    a = ap.parse_args(argv)
    return run(a.plan_in, a.plan_out, a.report, a.types, a.root, a.max)


if __name__ == "__main__":
    sys.exit(main())
