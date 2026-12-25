#!/usr/bin/env python3
"""regen_pg.py VIEW.lef CORE_self.json OUT.lef: replace each POWER / GROUND PIN's port rects with the producer core DB's BTerm shapes of the same class
(signals, OBS, size untouched)."""
import json, re, sys
src, selfj, out = sys.argv[1:4]
c = json.load(open(selfj)); x0, y0 = c["die"][0], c["die"][1]
ox = oy = 0.0
text = open(src).read()
m = re.search(r"^\s*ORIGIN\s+(-?[\d.]+)\s+(-?[\d.]+)", text, re.M)
if m: ox, oy = float(m.group(1)), float(m.group(2))
rects = {}
for n, t in c["bterms"].items():
    if t["use"] in ("POWER", "GROUND"):
        rects.setdefault(t["use"], []).extend(t["rects"])
def port(use, ind):
    s, last = [], None
    for l, a, b, cc, d in sorted(rects[use]):
        if l != last: s.append("%sLAYER %s ;" % (ind, l)); last = l
        s.append("%s  RECT %g %g %g %g ;" % (ind, round(a - x0 - ox, 4), round(b - y0 - oy, 4), round(cc - x0 - ox, 4), round(d - y0 - oy, 4)))
    return s
lines, i, res, done = text.split("\n"), 0, [], {}
while i < len(lines):
    s = lines[i].split()
    if s[:1] == ["PIN"] and len(s) > 1:
        name = s[1]; j = i
        while lines[j].split()[:2] != ["END", name]: j += 1
        block = lines[i:j + 1]
        use = next((q.split()[1] for q in block if q.split()[:1] == ["USE"]), "SIGNAL")
        if use in ("POWER", "GROUND"):
            if use in done: raise SystemExit("two %s pins in the view: %s, %s" % (use, done[use], name))
            done[use] = name
            head = [q for q in block[:next(k for k, q in enumerate(block) if q.strip() == "PORT")]]
            block = head + ["    PORT"] + port(use, "      ") + ["    END", block[-1]]
        res += block; i = j + 1
    else:
        res.append(lines[i]); i += 1
if set(done) != {"POWER", "GROUND"}: raise SystemExit("PG pins not found: %s" % done)
open(out, "w").write("\n".join(res))
print("REGEN_PG", out, {u: len(v) for u, v in rects.items()})
