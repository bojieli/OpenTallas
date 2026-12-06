#!/usr/bin/env python3 -I
"""Test: 40 concurrent appenders x 25 lines; missing-newline repair; guard restore + harvest + UTC conversion."""
import os, subprocess, sys, tempfile, shutil
H = os.path.dirname(os.path.abspath(__file__))
d = tempfile.mkdtemp(); f = os.path.join(d, "MILESTONES.md"); posts = os.path.join(d, "posts"); os.mkdir(posts)
env = dict(os.environ, MS_FILE=f, MS_POSTS=posts, MS_STATE=os.path.join(d, "seen.txt"))
open(f, "w").write("header\nunterminated last line")           # no trailing newline
procs = [subprocess.Popen([sys.executable, "-I", os.path.join(H, "ms_append.py"), "L%02d" % i, "|".join("x%d-%d" % (i, j) * 20 for j in range(1))], env=env) for i in range(40)]
code = """
import sys; sys.path.insert(0, %r); from ms_append import append_line
import os
for j in range(25): append_line(%r, 'W%%d | line %%d %%s' %% (os.getpid(), j, 'y'*300))
""" % (H, f)
procs += [subprocess.Popen([sys.executable, "-I", "-c", code], env=env) for _ in range(40)]
assert all(p.wait() == 0 for p in procs)
L = open(f).read().split("\n")
assert L[-1] == "" and L[0] == "header" and L[1] == "unterminated last line", L[:3]
body = [l for l in L[2:-1]]
assert len(body) == 40 + 40 * 25, len(body)
assert sum(l.startswith("W") and l.endswith("y" * 300) for l in body) == 1000     # no torn or glued lines
assert sum(" | L" in l for l in body) == 40
# guard: seed, lose a line, harvest a Codex-style post line
g = os.path.join(H, "ms_guard.py")
open(os.path.join(posts, "CODEX2-X.md"), "w").write("2026-12-06T02:15:01+00:00 MILESTONE CODEX2-X | HEAD tiles 287 -> 0 measured on the real deck replay, long enough body\n")
r = subprocess.run([sys.executable, "-I", g], env=env, capture_output=True, text=True); print(r.stdout)
assert "harvested 1" in r.stdout and "2026-12-05 18:15 PST | CODEX2-X |" in open(f).read()
r = subprocess.run([sys.executable, "-I", g], env=env, capture_output=True, text=True); assert "harvested 0" in r.stdout and "restored 0" in r.stdout
open(f, "w").write("\n".join(L[:30]) + "\n")                   # clobber: drop most lines
r = subprocess.run([sys.executable, "-I", g], env=env, capture_output=True, text=True); print(r.stdout[-200:])
assert len(open(f).read().splitlines()) >= 1000, "restore failed"
assert "2026-12-05 18:15 PST | CODEX2-X |" in open(f).read()
shutil.rmtree(d); print("TEST PASS")
