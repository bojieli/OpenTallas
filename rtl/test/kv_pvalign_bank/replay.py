"""Replay a selected bank half from each per-bind transport manifest.

The ctl-relative schedule aligns the unpiped bank at the original V depth.
Moving the header and command changes that schedule by their two deltas.
E stays at 1.0 throughout this test to isolate V. The late case delays take.
"""
import argparse
import concurrent.futures
import json
from pathlib import Path
import subprocess

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("binary", type=Path)
p.add_argument("manifests", nargs="+", type=Path)
args = p.parse_args()
cases = []
for f in args.manifests:
    rows = json.loads(f.read_text())
    for skew in (-73, 6):
        r = next(r for r in rows if r["vdh"] == skew)
        v = r["land_v"]
        c = r["asb_v"] + r["land_c"] - r["asb_c"] + r["land_h"] - r["asb_h"]
        assert v - c == skew
        target = max(v, c)
        for label, cmd, pad, bad in [
            ("bound", c, 0, 1), ("balanced", target, target-v, 0),
            ("one_cycle_mutant", target, target-v+1, 1),
        ]:
            cases.append((f.stem, label, r, v, cmd, pad, bad))

def run(case):
    name, label, r, v, c, pad, bad = case
    cmd = ["vvp", str(args.binary), f"+v={v}", f"+c={c}", f"+pad={pad}",
           f"+bad={bad}", f"+half={r['lo']//128}"]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    print(name, label, r["sink"], r["port"], r["source"], *cmd[2:], flush=True)
    print(proc.stdout, proc.stderr, flush=True)
    return proc.returncode

with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    raise SystemExit(int(any(list(pool.map(run, cases)))))
