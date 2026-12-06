#!/usr/bin/env python3 -I
"""Test (GRT-CAL 12-06): ms_append.py --basis estimate|extracted tags the line; no --basis = unchanged; bad value refused."""
import os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__))
d = tempfile.mkdtemp(); f = os.path.join(d, "M.md")
env = dict(os.environ, MS_FILE=f)
run = lambda *a: subprocess.run([sys.executable, "-I", os.path.join(H, "ms_append.py"), *a], env=env, capture_output=True, text=True)
assert run("L1", "plain | 1 | h:p").returncode == 0
assert run("--basis", "estimate", "L2", "est | 2 | h:p").returncode == 0
assert run("L3", "ext | 3 | h:p", "--basis", "extracted").returncode == 0
r = run("--basis", "bogus", "L4", "x"); assert r.returncode != 0 and "estimate|extracted" in r.stderr
L = open(f).read().splitlines()
assert len(L) == 3 and "[BASIS" not in L[0]
assert "| L2 | [BASIS: GRT-ESTIMATE (optimistic, NOT extracted)] est" in L[1]
assert "| L3 | [BASIS: EXTRACTED] ext" in L[2]
print("TEST PASS")
