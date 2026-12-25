#!/usr/bin/env python3
"""passes_verdict.py [--legacy-done] [--require-own] OUT.tsv PASS1_DIR PASS2_DIR [PASS3_DIR ...]
Each dir holds c.rpt and check.log of one bare drt::check_drc run (chk.sh) on the SAME metal:
pass 1 = database as built; pass 2 = private copy with the gcell origin moved by half a window (regrid2.py START=1995 at step 570, CLEAR=1);
pass 3, needed only while UNDECIDED markers remain = origin moved by a quarter window (START=997). Three such passes always decide every marker:
a spot can be near an x line of one pass and a y line of one other pass, never of all three.
Verdict per marker, no person judges:
  REAL      reported by a pass in which it lies farther than TOL nm from that pass's load-box lines (full context),
            or its box is longer than 1000 nm (such a box crosses lines in every pass and is never dismissed)
            or it is a min-cut marker (rule name "Minimum Cut"; never dismissed)
  ARTEFACT  within TOL nm of a load-box line of every pass that reports it AND some other pass whose lines are at least CLEAR nm away
            (200 nm; 1100 nm for spacing and cut rules on M8, M9, Pad, whose rule distances reach 1000 nm)
            has no marker on that layer within NEAR nm of it
  UNDECIDED anything else: run the next pass
Load-box lines: gcell start + 7k*step -2000 and +2000 (TritonRoute.cpp getDRCMarkers, MTSAFEDIST).
Exit 0 = pass 1 has no REAL and no UNDECIDED marker; 1 = it has; 2 = ANOMALY: a marker off its own lines is missing in another pass
(that would be a hidden or non-deterministic violation: stop and report); 3 = input not usable, or the passes did not load the same metal
(the DRT-0033 loaded-shape counts of every pass must equal those of pass 1; otherwise no marker is dismissed, all stay UNDECIDED).
COMPLETENESS (hard condition, exit 3 before any verdict): a pass that lost entries would turn a real marker into an ARTEFACT (it looks like
"seen near a line in the other passes, absent in a clear pass"), so every pass dir must prove it is whole: done.txt "rc=0 markers=N ... rpt_md5=M"
written by chk.sh after the run, own=K the checker's own in-memory count (equal to N when present; --require-own makes it mandatory), N = entries in c.rpt, M = md5 of c.rpt, the last entry of c.rpt complete (ends with its bbox line), the grid line in
check.log. The checker's own count (own=, from the tool's in-memory marker category, not from c.rpt) is mandatory: without it no marker may be dismissed, a verdict with ARTEFACT exits 3. --legacy-done (old dirs without own=/rpt_md5) judges on rc and N only and has the same rule: never ARTEFACT.
Analysis only: this changes no count and no classifier."""
import re, sys, json, hashlib
TOL, CLEAR, CLEAR_HI, NEAR, MT, LONG = 60, 200, 1100, 100, 2000, 1000
HI = ("M8", "M9", "Pad", "V8", "V9")
MINCUT = re.compile(r"min(imum)?\s*-?\s*cut", re.I)  # drt names the rule "Minimum Cut" (frConstraint.cc): never dismissed
LOCAL = ("Min Step", "Min Width", "Min Area", "Rect Only")  # rules that look at one shape only
def clear(m): return CLEAR_HI if (m[1] in HI and m[0] not in LOCAL) else CLEAR
LEGACY = "--legacy-done" in sys.argv[1:3]; REQ_OWN = not LEGACY   # the checker's own count is mandatory; --require-own is accepted and ignored
UNPROVEN = []   # passes whose completeness no independent number proves (own=-1 or --legacy-done): they may not dismiss anything
sys.argv = [a for i, a in enumerate(sys.argv) if not (i in (1, 2) and a in ("--legacy-done", "--require-own"))]
def whole(d):
    """None if the pass dir proves a complete run, else the reason."""
    try: dn = open(d + "/done.txt").read(); rpt = open(d + "/c.rpt", "rb").read()
    except OSError as e: return "no done.txt or c.rpt (%s)" % e
    m = re.match(r"rc=(\d+) markers=(\d+) ", dn)
    if not m: return "done.txt unreadable"
    if m.group(1) != "0": return "done.txt rc=%s" % m.group(1)
    n = rpt.count(b"violation type:")
    if int(m.group(2)) != n: return "done.txt markers=%s but c.rpt has %d entries" % (m.group(2), n)
    h = re.search(r"rpt_md5=(\w+)", dn)
    if h and h.group(1) != hashlib.md5(rpt).hexdigest(): return "c.rpt changed after done.txt (md5)"
    if not h and not LEGACY: return "done.txt has no rpt_md5 (pre-hardening run; --legacy-done to accept the weaker check)"
    if re.search(rb"no space left|enospc|disk full|disk quota|write error", open(d + "/check.log", "rb").read(), re.I): return "disk-full trace in check.log"
    if n and not re.search(rb"bbox = \([^\n]*\) - \([^\n]*\) on Layer \S+\s*$", rpt): return "last entry of c.rpt is cut"
    o = re.search(r" own=(-?\d+)", dn)
    if o and int(o.group(1)) < 0: return "own=%s: the tool left no marker category DRC (a finished check_drc always does, also with 0 markers: measured)" % o.group(1)
    if o and int(o.group(1)) != n: return "the checker's own count is %s, c.rpt has %d entries" % (o.group(1), n)
    if REQ_OWN and not o: return "done.txt has no own= (the checker's own marker count): completeness not provable (--legacy-done: judge, but never ARTEFACT)"
    if not o: UNPROVEN.append(d)
    return None
def load(d):
    w = whole(d)
    if w: print("pass not complete:", d, "-", w); sys.exit(3)
    try: lg = open(d + "/check.log").read(); open(d + "/c.rpt").close()
    except OSError as e: print("input not usable:", e); sys.exit(3)
    lg = lg; gx = re.search(r"GCELLGRID X (-?\d+) DO (\d+) STEP (\d+)", lg); gy = re.search(r"GCELLGRID Y (-?\d+) DO (\d+) STEP (\d+)", lg)
    if not gx or not gy: print("no grid line in", d); sys.exit(3)
    M = {}
    for blk in open(d + "/c.rpt").read().split("violation type:")[1:]:
        m = re.search(r"bbox = \(\s*([-\d.]+), ([-\d.]+)\s*\) - \(\s*([-\d.]+), ([-\d.]+)\s*\) on Layer (\S+)", blk); s = re.search(r"srcs:(.*)", blk)
        M[(blk.split("\n")[0].strip(), m.group(5), tuple(round(float(v) * 1000) for v in m.groups()[:4]))] = " ".join(sorted(s.group(1).split())) if s else ""
    return (int(gx.group(1)), int(gx.group(3)), int(gy.group(1)), int(gy.group(3))), M, re.findall(r"DRT-0033\] (.*shape region query size = \d+)", lg)
def d1(lo, hi, s, st):
    per = 7 * st; best = 10 ** 9
    for L in (s + MT, s - MT):
        if (lo - L) // per != (hi - L) // per: return 0
        best = min(best, min(min((v - L) % per, per - (v - L) % per) for v in (lo, hi)))
    return best
def dist(b, g): return min(d1(b[0], b[2], g[0], g[1]), d1(b[1], b[3], g[2], g[3]))
def near(m, M):
    b = m[2]
    return any(k[1] == m[1] and k[2][0] <= b[2] + NEAR and k[2][2] >= b[0] - NEAR and k[2][1] <= b[3] + NEAR and k[2][3] >= b[1] - NEAR for k in M)
if len(sys.argv) < 4: sys.exit(__doc__)
P = [load(d) for d in sys.argv[2:]]; SHAPES = [p[2] for p in P]; P = [p[:2] for p in P]
# same-metal proof: every pass must log the same loaded-shape counts per layer (DRT-0033) as pass 1; if not, nothing is dismissed
SAME = bool(SHAPES[0]) and all(x == SHAPES[0] for x in SHAPES)
if not SAME: print("SAME-METAL CHECK FAILED: loaded-shape counts (DRT-0033) missing or different between the passes:", [len(x) for x in SHAPES], [i + 1 for i, x in enumerate(SHAPES) if x != SHAPES[0]])
rows = []; cnt = {}; anomaly = 0; seen = set()
for i, (g, M) in enumerate(P):
    for m, src in sorted(M.items()):
        ds = [dist(m[2], q[0]) for q in P]; has = [m in q[1] for q in P]
        if ds[i] > TOL and not all(has): anomaly += 1; v = "ANOMALY"
        elif any(h and d > TOL for h, d in zip(has, ds)) or max(m[2][2] - m[2][0], m[2][3] - m[2][1]) > LONG or MINCUT.search(m[0]): v = "REAL"
        elif any((not h) and d >= clear(m) and not near(m, q[1]) for h, d, q in zip(has, ds, P)): v = "ARTEFACT"
        else: v = "UNDECIDED"
        if v == "ARTEFACT" and not SAME: v = "UNDECIDED"
        if m in seen: continue
        seen.add(m); cnt[(i + 1, v)] = cnt.get((i + 1, v), 0) + 1
        rows.append((i + 1, v, m[0], m[1], "%d,%d,%d,%d" % m[2], ";".join(map(str, ds)), "".join("Y" if h else "-" for h in has), src))
if UNPROVEN and any(k[1] == "ARTEFACT" for k in cnt):
    print("ARTEFACT not proven: no independent count (own=) for", UNPROVEN, "- nothing is dismissed, exit 3"); sys.exit(3)
with open(sys.argv[1], "w") as f:
    f.write("first_pass\tverdict\trule\tlayer\tbox_nm\tnm_to_lines_per_pass\treported_per_pass\tsources\n")
    for r in rows: f.write("\t".join(map(str, r)) + "\n")
real1 = [r for r in rows if r[0] == 1 and r[1] in ("REAL", "UNDECIDED")]
print(json.dumps({"grids": [p[0] for p in P], "markers": [len(p[1]) for p in P], "verdicts": {"first seen in pass %d: %s" % k: v for k, v in sorted(cnt.items())},
                  "anomaly": anomaly, "same_metal": SAME, "pass1_real": sum(1 for r in real1 if r[1] == "REAL"), "pass1_undecided": sum(1 for r in real1 if r[1] == "UNDECIDED"),
                  "pass1_real_or_undecided": [r[1:7] for r in real1][:300]}))
sys.exit(3 if not SAME else 2 if anomaly else (1 if real1 else 0))
