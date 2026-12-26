#!/usr/bin/env python3
"""libtreecheck.py LIB [LIB ...] [--tsv]: does a block library time its input pins with the block's own clock tree?  Read-only.  (KV-PV-S2 12-25)

Class: the model was written while one real clock (typically a forwarded clock, fclk) was still IDEAL (corners.tcl before TOOL-CLANDLIB propagated only "clk").
The library then still states the tree of that clock (max_clock_tree_path) and its clock->output arcs are right, but every setup/hold arc related to it lacks the tree:
hold too small and setup too large by the tree.  Per clock pin:  T = smallest and largest max_clock_tree_path value, H = largest hold value, S = smallest setup value of all pins.
  SUSPECT   T_max >= 30 ps, at least 4 hold arcs, H < 0.25 x T_min and S > -0.25 x T_min    -> no input arc carries the tree
  OK        at least one input arc carries it (H or -S reaches a quarter of the tree)
  NO-DATA   no tree stated, small tree, or too few arcs: cannot be judged from the file
SUSPECT is not a proof: a block whose inputs are all padded by about its own tree looks the same.  Proof = a fresh model of the same database with every clock propagated.
Exit 1 when a clock is SUSPECT."""
import re, sys
G = re.compile(r'\s*(\w+)\s*\(\s*"?([^")]*)"?\s*\)\s*\{'); N = re.compile(r'-?\d+\.?\d*(?:[eE][-+]?\d+)?')
def scan(p):
    tree, hold, setup, st = {}, {}, {}, []; pin = rel = tt = None; val = False
    for l in open(p, errors="replace"):
        m = G.match(l)
        if m:
            st.append(m[1])
            if m[1] in ("pin", "bus"): pin = m[2]
            elif m[1] == "timing": rel, tt = "", ""
            continue
        s = l.strip()
        if s.startswith("related_pin"): rel = s.split('"')[1]
        elif s.startswith("timing_type"): tt = s.split(":")[1].strip(' ;"')
        elif st and st[-1] in ("cell_rise", "cell_fall", "rise_constraint", "fall_constraint") and (s.startswith("values") or val):
            val = not s.endswith(";"); v = [float(x) for x in N.findall(s)]
            if tt == "max_clock_tree_path": tree.setdefault(rel or pin, []).extend(v)
            elif tt.startswith("hold_"): hold.setdefault(rel, []).extend(v)
            elif tt.startswith("setup_"): setup.setdefault(rel, []).extend(v)
        for _ in range(s.count("}")):
            if st: st.pop()
    return tree, hold, setup
bad = 0
for p in [a for a in sys.argv[1:] if not a.startswith("--")]:
    tree, hold, setup = scan(p)
    for ck in sorted(set(hold) | set(setup)):
        t, h, s = tree.get(ck, []), hold.get(ck, []), setup.get(ck, [])
        if not t or max(t) < 30 or len(h) < 4 or not s: v = "NO-DATA"
        else: v = "SUSPECT" if max(h) < .25 * min(t) and min(s) > -.25 * min(t) else "OK"
        bad |= v == "SUSPECT"
        print("\t".join([v, p, ck, "tree %s" % ("%.1f..%.1f" % (min(t), max(t)) if t else "-"), "hold %s n %d" % ("%.1f..%.1f" % (min(h), max(h)) if h else "-", len(h)), "setup %s" % ("%.1f..%.1f" % (min(s), max(s)) if s else "-")]))
sys.exit(1 if bad else 0)
