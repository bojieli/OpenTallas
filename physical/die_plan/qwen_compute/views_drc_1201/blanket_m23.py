#!/usr/bin/env python3
"""blanket_m23.py IN.lef OUT.lef: replace the M2 and M3 OBS of a block view with one full-outline rect each (abstract_exact
guardrail 1: M1-M3 stay blanket).  PINs, SIZE and every other OBS layer unchanged."""
import re, sys
lines = open(sys.argv[1]).read().split("\n")
w, h = next((float(m[1]), float(m[2])) for m in (re.match(r"\s*SIZE\s+([\d.]+)\s+BY\s+([\d.]+)", l) for l in lines) if m)
out, obs, drop, done = [], False, False, []
for l in lines:
    s = l.split()
    if s == ["OBS"]:
        obs = True
    elif obs and s[:1] == ["END"]:
        obs = drop = False
    elif obs and s[:1] == ["LAYER"]:
        drop = s[1] in ("M2", "M3")
        if drop:
            out += [l, "     RECT  0 0 %g %g ;" % (w, h)]
            done.append(s[1])
            continue
    if not drop:
        out.append(l)
if sorted(done) != ["M2", "M3"]:
    raise SystemExit("M2/M3 OBS blocks: %s" % done)
open(sys.argv[2], "w").write("\n".join(out))
