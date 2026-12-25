#!/usr/bin/env python3
"""leaf_refloor.py -- LEAF-REFLOOR (12-05): size a leaf tile outline from a target core-to-core gap, and re-site its hard cores.

Measured cause (S81-LEAF-REP t75): the 16 lane cores + 11 content cores of an S81 leaf stand 8.6 .. 25 um apart, the outline
(1555.2 x 1278.72 um) leaves ~70 um of room in x, so a larger gap cannot be bought by moving macros inside the die.  This tool
turns a target minimum gap G (or per-pair gaps, e.g. from CAP-MODEL) into the smallest outline that keeps the current relative
arrangement, and the new macro origins.  Generic (any partition type with hard_cores), default off: it only writes files you
name; it never edits a plan in place.

  solve  --plan PLAN|--cores JSON --type T --gap G [--pair-gaps JSON] [--lock-w W] [--lock-h H] [--mode keep|compact]
         [--edge-right E --edge-top E] [--json OUT]         Pareto of (W,H) over the axis bias + chosen solution
  fit    same options, locks W / H to the CURRENT outline: does G fit without growth in this mode?   (exit 1 when not)
  survey --plan PLAN --gap G [--types RE] [--json OUT]       every leaf type of a die plan solved at G + per-stack die-level price estimate
  rows   SOLUTION.json                                      the leaf_grow / leaf_resite command lines that carry it into a plan
  kit    SOLUTION.json KITDIR [--dry]                       carry it into a PRIVATE kit copy (probe form, see apply_kit)
  check  SOLUTION.json [--gap G]                            re-measure every pair gap / margin of the solution (exit 1 on a miss)
  kitcheck SOLUTION.json KITDIR                             re-check a refloored kit's final bytes (exit 1 == the printed FAIL)

Model.  Boxes (x, y, w, h) from plan hard_cores (origin_um, outline_um; the orientations used by S81 leaves keep w x h).
Every pair gets ONE separation axis from its current geometry (the axis with the larger current signed gap, plus a bias that
the sweep varies); a separation edge a->b forces coord_b >= coord_a + size_a + gap_ab.  Longest path per axis over the original
coordinates (mode keep: cores only move toward +x / +y, so every record that stays anchored at the SW / W / S faces stays valid)
or over the SW margins (mode compact).  W_new / H_new = max(old outline, far edge of the last core + the old right / top margin).
Growth is therefore on the E and N sides: pins on the W and S faces keep their coordinates, pins on the E / N faces follow the
face (see rows: the die plan must move the E / N neighbours; that is rigid_refloor.py's price)."""
import argparse, json, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import leaf_refloor_fixed as LF

LATTICE = 4.32                       # placement lattice (leaf_grow.LATTICE / hub_repack.G)


def up(v, q=LATTICE):
    return math.ceil(v / q - 1e-9) * q


def load_cores(plan=None, cores=None, typ=None):
    if cores:
        d = json.load(open(cores))
    else:
        p = json.load(open(plan))
        t = p["partition_types"][typ]
        d = {"type": typ, "outline_um": t["outline_um"],
             "cores": [{"inst": h["inst"], "x": h["origin_um"][0], "y": h["origin_um"][1], "w": h["outline_um"][0],
                        "h": h["outline_um"][1], "orient": h.get("orient", "R0")} for h in t["hard_cores"]]}
    for c in d["cores"]:
        if c.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90"):
            c["w"], c["h"] = c["h"], c["w"]
    return d


def role(inst):
    """short role of a core instance: u_lf.u_vn.u_a -> vn_a ; u_lf.u_vp.g_ln[3].u_l -> ln3 ; u_lf.u_vq -> vq"""
    m = re.search(r"g_ln\[(\d+)\]|g_ln_(\d+)_u", inst)
    if m:
        return "ln" + (m.group(1) or m.group(2))
    s = re.sub(r"^.*?u_lf1?\.|^.*?u_lf1?_", "", inst)
    return re.sub(r"^u_", "", s).replace(".u_", "_").replace("_u_", "_")


def pair_gap(G, pg, a, b):
    """target gap of a pair: G, raised by the first matching pair-gap rule ("ve_m|ve_s": 60, "ln*|vq": 80, "*|*": ..)"""
    ra, rb = role(a["inst"]), role(b["inst"])
    g = G
    for k, v in (pg or {}).items():
        l, r = k.split("|")
        f = lambda pat, x: re.fullmatch(pat.replace("*", ".*"), x) is not None
        if (f(l, ra) and f(r, rb)) or (f(l, rb) and f(r, ra)):
            g = max(g, float(v))
    return g


def gaps(cores):
    out = []
    for i, a in enumerate(cores):
        for b in cores[i + 1:]:
            dx = max(b["x"] - (a["x"] + a["w"]), a["x"] - (b["x"] + b["w"]))
            dy = max(b["y"] - (a["y"] + a["h"]), a["y"] - (b["y"] + b["h"]))
            d = (dx * dx + dy * dy) ** .5 if dx > 0 and dy > 0 else max(dx, dy)
            out.append((d, a["inst"], b["inst"]))
    return sorted(out)


def solve_bias(d, G, pg, bias, mode="keep", edge=(0.0, 0.0)):
    """one constraint-graph solution for axis bias (um added to the x gap when choosing the axis).  -> dict"""
    C = [dict(c) for c in d["cores"]]
    n = len(C)
    W0, H0 = d["outline_um"]
    ex = {0: [], 1: []}                      # edges per axis: (a, b, gap)
    for i in range(n):
        for j in range(i + 1, n):
            a, b = C[i], C[j]
            sx = max(b["x"] - (a["x"] + a["w"]), a["x"] - (b["x"] + b["w"]))
            sy = max(b["y"] - (a["y"] + a["h"]), a["y"] - (b["y"] + b["h"]))
            ax = 0 if sx + bias >= sy else 1
            lo, hi = (i, j) if (a["x"] + a["w"] / 2 <= b["x"] + b["w"] / 2 if ax == 0 else a["y"] + a["h"] / 2 <= b["y"] + b["h"] / 2) else (j, i)
            ex[ax].append((lo, hi, pair_gap(G, pg, a, b)))
    xmin = min(c["x"] for c in C); ymin = min(c["y"] for c in C)
    for ax, (k, sz) in enumerate((("x", "w"), ("y", "h"))):
        order = sorted(range(n), key=lambda i: C[i][k] + C[i][sz] / 2)
        pos = {i: k_ for k_, i in enumerate(order)}
        pre = {i: [] for i in range(n)}
        for lo, hi, g in ex[ax]:
            pre[hi].append((lo, g))
        base = xmin if ax == 0 else ymin
        new = {}
        for i in order:
            v = C[i][k] if mode == "keep" else base
            for lo, g in pre[i]:
                v = max(v, new[lo] + C[lo][sz] + g)
            o = C[i][k]
            ph = o % LATTICE
            new[i] = round(ph + up(v - ph), 4)
        for i in range(n):
            C[i]["n" + k] = new[i]
    # right / top margin of the source layout
    mr = W0 - max(c["x"] + c["w"] for c in C); mt = H0 - max(c["y"] + c["h"] for c in C)
    mr = max(mr, edge[0]); mt = max(mt, edge[1])
    W = max(W0, up(max(c["nx"] + c["w"] for c in C) + mr)); H = max(H0, up(max(c["ny"] + c["h"] for c in C) + mt))
    return dict(bias=bias, W=W, H=H, cores=C)


def grid_snap(sol):
    """cores keep their lattice phase: a move is a whole number of lattice steps (up)"""
    for c in sol["cores"]:
        for k in "xy":
            c["d" + k] = round(c["n" + k] - c[k], 4)
            c["n" + k] = round(c["n" + k], 4)
    return sol


def pareto(d, G, pg, mode, edge, biases=None):
    biases = biases or [b for b in range(-1500, 1501, 50)]
    sols = [grid_snap(solve_bias(d, G, pg, b, mode, edge)) for b in biases]
    # re-measure after snapping (snap only moves up, so a gap never shrinks)
    best = {}
    for s in sols:
        k = (round(s["W"], 2), round(s["H"], 2))
        best.setdefault(k, s)
    front = []
    for k, s in sorted(best.items()):
        if not any(o["W"] <= s["W"] and o["H"] <= s["H"] and (o["W"], o["H"]) != (s["W"], s["H"]) for o in best.values()):
            front.append(s)
    return front


def choose(front, d, lock_w=None, lock_h=None):
    ok = [s for s in front if (lock_w is None or s["W"] <= lock_w + 1e-6) and (lock_h is None or s["H"] <= lock_h + 1e-6)]
    if not ok:
        return None
    return min(ok, key=lambda s: (s["W"] * s["H"], s["W"]))


def mk_solution(d, s, G, pg, mode):
    W0, H0 = d["outline_um"]
    cs = [dict(inst=c["inst"], x=c["x"], y=c["y"], w=c["w"], h=c["h"], nx=c["nx"], ny=c["ny"], dx=c["dx"], dy=c["dy"]) for c in s["cores"]]
    ng = gaps([dict(inst=c["inst"], x=c["nx"], y=c["ny"], w=c["w"], h=c["h"]) for c in cs])
    return {"schema": "opentallas.leaf_refloor.v1", "type": d.get("type"), "gap_um": G, "pair_gaps": pg or {}, "mode": mode,
            "outline_old_um": [W0, H0], "outline_um": [s["W"], s["H"]], "bias_um": s["bias"],
            "dW": round(s["W"] - W0, 4), "dH": round(s["H"] - H0, 4), "area_ratio": round(s["W"] * s["H"] / (W0 * H0), 4),
            "moved": sum(1 for c in cs if c["dx"] or c["dy"]), "min_gap_old": round(gaps(d["cores"])[0][0], 2),
            "min_gap_new": round(ng[0][0], 2), "tightest_new": [[round(g, 2), a, b] for g, a, b in ng[:6]], "cores": cs}


def cmd_solve(a):
    d = load_cores(a.plan, a.cores, a.type)
    pg = json.load(open(a.pair_gaps)) if a.pair_gaps else None
    front = pareto(d, a.gap, pg, a.mode, (a.edge_right, a.edge_top))
    sel = choose(front, d, a.lock_w, a.lock_h)
    out = {"front": [[s["W"], s["H"], s["bias"]] for s in front]}
    print("type", d.get("type"), "outline", d["outline_um"], "G", a.gap, "mode", a.mode, "min gap now", round(gaps(d["cores"])[0][0], 2))
    for s in front:
        print("  front W %.2f H %.2f area x%.2f bias %d" % (s["W"], s["H"], s["W"] * s["H"] / (d["outline_um"][0] * d["outline_um"][1]), s["bias"]))
    if sel is None:
        print("NO SOLUTION within lock-w/lock-h"); out["solution"] = None
    else:
        sol = mk_solution(d, sel, a.gap, pg, a.mode); out["solution"] = sol
        print("CHOSEN W %.2f H %.2f (dW %.2f dH %.2f) area x%.2f moved %d min gap %.2f" % (sol["outline_um"][0], sol["outline_um"][1], sol["dW"], sol["dH"], sol["area_ratio"], sol["moved"], sol["min_gap_new"]))
        if a.sol:
            json.dump(sol, open(a.sol, "w"), indent=1)
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)
    return 0 if sel else 1


def cmd_check(a):
    s = json.load(open(a.solution)); G = a.gap if a.gap is not None else s["gap_um"]; pg = s.get("pair_gaps")
    C = [dict(inst=c["inst"], x=c["nx"], y=c["ny"], w=c["w"], h=c["h"]) for c in s["cores"]]
    W, H = s["outline_um"]; bad = []
    for i, x in enumerate(C):
        if x["x"] < 0 or x["y"] < 0 or x["x"] + x["w"] > W + 1e-6 or x["y"] + x["h"] > H + 1e-6:
            bad.append(("outside", x["inst"]))
        for y in C[i + 1:]:
            dx = max(y["x"] - (x["x"] + x["w"]), x["x"] - (y["x"] + y["w"])); dy = max(y["y"] - (x["y"] + x["h"]), x["y"] - (y["y"] + y["h"]))
            d = (dx * dx + dy * dy) ** .5 if dx > 0 and dy > 0 else max(dx, dy)
            need = pair_gap(G, pg, x, y)
            # a Euclidean diagonal gap >= need is legal; rect separation along one axis needs the axis gap
            if max(dx, dy) < need - 1e-6 and not (dx > 0 and dy > 0 and d >= need):
                bad.append(("gap %.2f < %.2f" % (max(dx, dy), need), x["inst"], y["inst"]))
    print("check:", "OK" if not bad else "%d violation(s)" % len(bad))
    for b in bad[:20]:
        print("  ", *b)
    return 1 if bad else 0


def cmd_rows(a):
    s = json.load(open(a.solution)); t = s["type"]; tn = t.split("__")[-1] if t else "T"
    W0, H0 = s["outline_old_um"]; W, H = s["outline_um"]
    mv = []
    for c in s["cores"]:
        if c["dx"] or c["dy"]:
            mv.append("--move %s:%s:%.4f,%.4f" % (tn, c["inst"], c["dx"], c["dy"]))
    print("# 1. outline growth on the E / N side (cores stay; leaf_grow grows the W side, so grow with the E-side form):")
    print("#    W %.2f -> %.2f (+%.2f)  H %.2f -> %.2f (+%.2f); pin-anchored items on the W / S faces keep coordinates, E / N face items follow" % (W0, W, W - W0, H0, H, H - H0))
    print("# 2. rigid core moves (leaf_resite.py move re-sites lane clock/landing, hi/ho banks, relay/station/clock START, ft sites under new boxes):")
    print("python3 -I tools/die_plan/leaf_resite.py move PLAN PLAN_OUT REPORT " + " ".join(mv) + " --reach")
    print("# 3. die level price (neighbours move / re-pin seams): python3 -I tools/die_plan/rigid_refloor.py price PLAN SPEC.json  with SPEC:")
    print(json.dumps({"schema": "opentallas.rigid_refloor.v1", "parts": {"<partition of %s>" % t: {"rect_um": ["x0", "y0", "x0+%.2f" % W, "y0+%.2f" % H]}}}))
    return 0


def tcl_fix(v):
    return ("%.4f" % v).rstrip("0").rstrip(".")


def apply_kit(sol, K, dry=False, log=None):
    """PRIVATE kit probe form (leaf_refloor kit): rewrites, in a copy of a generated kit, only what carries the outline / the cores
    (everything is listed in the log; the kit's own flow re-derives the PDN, tracks, rows from DIE_AREA / CORE_AREA):
      config.mk DIE_AREA / CORE_AREA (+ dW, dH on the far corner), macro_place.tcl origins, io.tcl (E-face pins +dW in x, N-face pins +dH in y,
      per-core clock tap pins (core_taps.txt) ride with their core), istations.tcl soft CS banks of moved lane cores (proportional ride, as
      S81-LEAF-REP apply.py), ft_bit_sites.tcl (sites on the E / N face line follow the face)."""
    log = log if log is not None else []
    W0, H0 = sol["outline_old_um"]; W, H = sol["outline_um"]; dW, dH = W - W0, H - H0
    pending = {}
    rd = lambda f: pending[f] if f in pending else open(os.path.join(K, f)).read()     # noqa: E731
    exists = lambda f: f in pending or os.path.exists(os.path.join(K, f))               # noqa: E731

    def wr(f, s):
        pending[f] = s
    # config.mk
    s = rd("config.mk")
    m = re.search(r"^export DIE_AREA = 0 0 ([\d.]+) ([\d.]+)", s, re.M); c = re.search(r"^export CORE_AREA = ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)", s, re.M)
    assert m and abs(float(m.group(1)) - (W0 + 0.0)) < 0.5, "kit DIE_AREA %s != plan outline %s" % (m and m.groups(), (W0, H0))
    s = s.replace(m.group(0), "export DIE_AREA = 0 0 %s %s" % (tcl_fix(W), tcl_fix(H)))
    s = s.replace(c.group(0), "export CORE_AREA = %s %s %s %s" % (c.group(1), c.group(2), tcl_fix(float(c.group(3)) + dW), tcl_fix(float(c.group(4)) + dH)))
    log.append("config.mk DIE_AREA 0 0 %s %s CORE_AREA far corner +(%.3f,%.3f)" % (tcl_fix(W), tcl_fix(H), dW, dH)); wr("config.mk", s)
    # macro_place.tcl: plan inst u_lf.u_vn.u_a -> kit name u_bound.u_u_lf1_u_vn_u_a (matched by the flattened tail)
    s = rd("macro_place.tcl"); names = re.findall(r"-macro_name \{(\S+)\}", s); mv = {}
    for c in sol["cores"]:
        if not (c["dx"] or c["dy"]):
            continue
        tail = c["inst"].replace("].", "_").replace("[", "_").replace("]", "").replace(".", "_")
        tail = re.sub(r"^u_lf_", "", tail)
        cand = [x for x in names if x.endswith("_" + tail) or x.endswith("." + tail)]
        assert len(cand) == 1, "macro %s not unique in macro_place.tcl (%s)" % (c["inst"], cand)
        mv[cand[0]] = (c["dx"], c["dy"])
        # keep the plan name too, core_taps.txt names the cores by the kit name
    n = 0
    for inst, (dx, dy) in mv.items():
        pat = r"(-macro_name \{%s\} -location )\{([\d.]+) ([\d.]+)\}" % re.escape(inst)
        s, k = re.subn(pat, lambda q, dx=dx, dy=dy: "%s{%.4f %.4f}" % (q.group(1), float(q.group(2)) + dx, float(q.group(3)) + dy), s)
        n += k
    log.append("macro_place.tcl %d macros moved" % n); wr("macro_place.tcl", s)
    # io.tcl
    io = rd("io.tcl"); cnt = {"E": 0, "N": 0, "T": 0}
    taps = {}
    if os.path.exists(os.path.join(K, "core_taps.txt")):
        for l in rd("core_taps.txt").splitlines():
            p = l.split()
            if len(p) > 2 and p[1] in mv:
                taps[p[0]] = mv[p[1]]

    def pin(q):
        name = q.group(2).strip("{}"); x, y = float(q.group(4)), float(q.group(5))
        if name in taps:
            cnt["T"] += 1; x += taps[name][0]; y += taps[name][1]
        else:
            if dW and x >= W0 - 0.5:
                x += dW; cnt["E"] += 1
            if dH and y >= H0 - 0.5:
                y += dH; cnt["N"] += 1
        return "%s{%.4f %.4f}" % (q.group(1), x, y)
    io = re.sub(r"(place_pin -pin_name (\{[^}]*\}|\S+) -layer (\w+) -location )\{([\d.]+) ([\d.]+)\}", pin, io)
    log.append("io.tcl pins: %d E-face (+x), %d N-face (+y), %d core clock taps ride with their core" % (cnt["E"], cnt["N"], cnt["T"])); wr("io.tcl", io)
    kit_istations(K, mv, rd, wr, log)
    try:                       # macro boxes as the kit places them (snapped): old = the file on disk, new = the rewritten text; no silent fallback
        lcores = LF.cores_of(sol, rd("macro_place.tcl"), open(os.path.join(K, "macro_place.tcl")).read(), (0.0, 0.0))
        mcores = LF.cores_of(sol, rd("macro_place.tcl"), open(os.path.join(K, "macro_place.tcl")).read(), LF.MARGIN)
    except ValueError as e:
        raise RuntimeError("leaf_refloor kit refused, nothing written: %s" % e)
    kit_landing(K, sol, rd, wr, log, lcores, mcores)
    # ft_bit_sites.tcl: sites on the E / N face line follow the face
    if os.path.exists(os.path.join(K, "ft_bit_sites.tcl")):
        fs = rd("ft_bit_sites.tcl"); cnt = [0, 0]

        def ft(q):
            x, y = float(q.group(2)), float(q.group(3))
            if dW and x >= W0 - 12:
                x += dW; cnt[0] += 1
            if dH and y >= H0 - 12:
                y += dH; cnt[1] += 1
            return "%s{%s %s}" % (q.group(1), tcl_fix(x), tcl_fix(y))
        fs = re.sub(r"(dict set ff_bit_sites \{[^}]*\} )\{([\d.]+) ([\d.]+)\}", ft, fs)
        log.append("ft_bit_sites.tcl: %d sites follow the E face, %d the N face" % tuple(cnt))
    # fixed records (ft_bit_sites / istations) under a moved macro: relocate rigid groups, or refuse the whole step
    bad = LF.kit_relocate(sol, W, H, rd, exists, wr, log, rd0=lambda f: open(os.path.join(K, f)).read())
    if bad:
        raise RuntimeError("leaf_refloor kit refused, nothing written: %d problem(s): %s" % (len(bad), bad[:10]))
    if not dry:
        for f, txt in pending.items():       # validate everything first, write only now
            pth = os.path.join(K, f)
            if not os.path.exists(pth + ".orig") and os.path.exists(pth):
                open(pth + ".orig", "w").write(open(pth).read())
            open(pth, "w").write(txt)
    return mv


KIT_FILES = ("ft_bit_sites.tcl", "istations.tcl", "config.mk", "macro_place.tcl", "landing_placement.tcl")
KITCHECK_GATES = ("input_errors", "stranded")        # the ONLY keys of a scan result that decide the verdict
# record_overlaps / outside_core / max_hop_um are advisory: real kits carry pre-existing record overlaps and out-of-core cells
# (relocate_groups scores them against their own before-counts), so a non-zero value there is not by itself a defect.
# landing_placement.tcl rectangles are not judged here at all -- see LF.scan for why the final kit cannot distinguish a band that
# rode correctly from one left stranded, and why that gate lives in apply_kit instead.


def kitcheck_verdict(r):
    """(fail?, [(gate, value)]) -- the ONE decision behind both the printed label and the exit code of kitcheck."""
    bad = [(k, r.get(k)) for k in KITCHECK_GATES if r.get(k)]
    return bool(bad), bad


def kitcheck_label(r):
    """the label line's verdict, which therefore always names every gate that is set"""
    fail, bad = kitcheck_verdict(r)
    return "LEAF_REFLOOR_KITCHECK %s%s" % ("FAIL" if fail else "PASS", (" [%s]" % ", ".join(
        "%s=%s" % (k, len(v) if isinstance(v, (list, dict)) else v) for k, v in bad)) if bad else "")


def cmd_kitcheck(a):
    """kitcheck SOLUTION KIT: exit 1 when a fixed record (ft_bit_sites / istations cell box) overlaps a MOVED macro's new footprint,
    or when an input the verdict rests on was missing, unreadable or empty.  The printed label is derived from the same
    kitcheck_verdict() call as the exit code, so the two can never disagree."""
    sol = json.load(open(a.solution))
    texts, errs = {}, []
    for f in KIT_FILES:
        p = os.path.join(a.kit, f)
        if not os.path.exists(p):
            continue
        try:
            with open(p) as fh:
                texts[f] = fh.read()
        except OSError as e:
            errs.append("%s: unreadable (%s)" % (f, e))
    r = LF.scan(sol, sol["outline_um"][0], sol["outline_um"][1], texts)
    r["input_errors"] = errs + list(r.get("input_errors") or [])
    print(kitcheck_label(r), "stranded", r["stranded"], r["by_file"], "| read", r["sizes"],
          "| advisory record_overlaps", r["rec_overlaps"], "outside_core", r["outside_core"], "max_hop_um", r["max_hop_um"], r["examples"])
    for e in r["input_errors"]:
        print("  input:", e)
    return 1 if kitcheck_verdict(r)[0] else 0


def tcl_split(s):
    """top-level elements of a tcl list body (brace groups or words)"""
    out = []; i = 0; n = len(s)
    while i < n:
        c = s[i]
        if c.isspace():
            i += 1; continue
        if c == "{":
            d = 1; j = i + 1
            while d:
                if s[j] == "{" and s[j - 1] != "\\": d += 1
                elif s[j] == "}" and s[j - 1] != "\\": d -= 1
                j += 1
            out.append(s[i + 1:j - 1]); i = j
        else:
            j = i
            while j < n and not s[j].isspace(): j += 1
            out.append(s[i:j]); i = j
    return out


def kit_istations(K, mvkit, rd, wr, log):
    """istations.tcl soft CS banks of a moved lane: stage k of n rides f x (core delta): hi f=(k+1)/n, ho f=(n-k)/n (S81-LEAF-REP apply.py),
    sites snapped to the 0.054 x 0.27 site grid.  Other banks stay (the kit legaliser seats them)."""
    if not os.path.exists(os.path.join(K, "istations.tcl")):
        return
    import collections
    L = rd("istations.tcl").split("\n")
    lanes = {int(m.group(1)): d for i, d in mvkit.items() for m in [re.search(r"g_ln_(\d+)_u", i)] if m}
    li = [i for i, l in enumerate(L) if l.startswith("is_soft_cs_banks ")]
    if not li or not lanes:
        return
    li = li[0]; ents = tcl_split(tcl_split(L[li])[1]); nst = collections.Counter(); parsed = []
    for e in ents:
        m = re.match(r"\{?g_u_lf\d_u_vp_g_ln_(\d+)_u_cst_(h[io])_gd_s_(\d+)_u", e)
        parsed.append((e, m))
        if m:
            nst[(int(m.group(1)), m.group(2))] = max(nst[(int(m.group(1)), m.group(2))], int(m.group(3)) + 1)
    body = L[li]; ns = 0
    for e, m in parsed:
        if not m or int(m.group(1)) not in lanes:
            continue
        ln, d, k = int(m.group(1)), m.group(2), int(m.group(3)); n = nst[(ln, d)]
        f = (k + 1) / n if d == "hi" else (n - k) / n
        dx, dy = lanes[ln]; sx = round(f * dx / 0.054) * 0.054; sy = round(f * dy / 0.27) * 0.27
        sites = tcl_split(e)[2]
        new = re.sub(r"\{([\d.]+) ([\d.]+)\}", lambda q: "{%s %s}" % (tcl_fix(float(q.group(1)) + sx), tcl_fix(float(q.group(2)) + sy)), sites)
        e2 = e.replace(sites, new, 1); assert e in body and e2 != e
        body = body.replace(e, e2, 1); ns += 1
    L[li] = body; wr("istations.tcl", "\n".join(L))
    log.append("istations.tcl: %d soft CS bank stages of %d moved lanes ride" % (ns, len(lanes)))


FACE_STRIP = 120.0       # kit records within this of the E / N face are face-anchored (landing bands, reset taps) and follow it


def kit_landing(K, sol, rd, wr, log, lcores=None, mcores=None):
    """landing_placement.tcl rectangles that stand beside a moved core (original box + 3 um) ride with it"""
    if not os.path.exists(os.path.join(K, "landing_placement.tcl")):
        return
    W0, H0 = sol["outline_old_um"]; dW = sol["outline_um"][0] - W0; dH = sol["outline_um"][1] - H0
    s = rd("landing_placement.tcl"); boxes = [(c["x"] - 3, c["y"] - 3, c["x"] + c["w"] + 3, c["y"] + c["h"] + 3, c["dx"], c["dy"]) for c in sol["cores"] if c["dx"] or c["dy"]]
    n = [0, 0, 0, 0]; strand = []
    lcores = lcores if lcores is not None else LF.cores_of(sol)
    mcores = mcores if mcores is not None else lcores

    def move(a):
        """-> (new rect, kind): inside a moved core's box + 3 um: rides with it; E / N face strip: follows the face; W / S face strip: stays; else rides with the nearest macro"""
        for x0, y0, x1, y1, dx, dy in boxes:
            if a[0] >= x0 and a[2] <= x1 and a[1] >= y0 and a[3] <= y1:
                return [a[0] + dx, a[1] + dy, a[2] + dx, a[3] + dy], 0
        fx = dW if (dW and a[2] >= W0 - FACE_STRIP) else 0.0
        fy = dH if (dH and a[3] >= H0 - FACE_STRIP) else 0.0
        if fx or fy:
            return [a[0] + fx, a[1] + fy, a[2] + fx, a[3] + fy], 1
        # A fixed face keeps its clear bands, even when the nearest macro moves toward it.
        fixed_face = (a[0] < FACE_STRIP or a[1] < FACE_STRIP or
                      (not dW and a[2] >= W0 - FACE_STRIP) or
                      (not dH and a[3] >= H0 - FACE_STRIP))
        if fixed_face and not LF.rect_stranded(a, a, mcores):
            return list(a), 3
        dx, dy = LF.ride_of(a, lcores)
        # If the fixed band is now blocked, move only as far as the die allows.
        # check() still rejects a band left under the moving macro.
        if fixed_face:
            dx = max(-a[0], min(dx, W0 + dW - a[2]))
            dy = max(-a[1], min(dy, H0 + dH - a[3]))
        return [a[0] + dx, a[1] + dy, a[2] + dx, a[3] + dy], 2

    def check(new, old, what):
        if LF.rect_stranded(new, old, mcores):
            strand.append("%s %s" % (what, [round(v, 3) for v in new]))

    def rect(q):
        a = [float(q.group(i)) for i in (2, 3, 4, 5)]
        b, kind = move(a)
        check(b, a, "landing_placement.tcl")
        if b == a:
            return q.group(0)
        n[kind] += 1                                  # (a rect that stays never gets here)
        return "%s{%.5f %.5f %.5f %.5f}" % (q.group(1), b[0], b[1], b[2], b[3])
    s = re.sub(r"(\s)\{([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)\}", rect, s)
    log.append("landing_placement.tcl: %d rectangle(s) beside a moved core ride with it, %d in the E / N face strip follow the face, %d ride with their nearest macro"
               % (n[0], n[1], n[2])); wr("landing_placement.tcl", s)
    # landing_contract.json bands (rect_um) and reset_taps.tcl N / E face points follow the face too
    if os.path.exists(os.path.join(K, "landing_contract.json")):
        c = json.loads(rd("landing_contract.json")); k = [0]

        def walk(o):
            if isinstance(o, dict):
                for key, v in o.items():
                    if key == "rect_um" and isinstance(v, list) and len(v) == 4:
                        b, kind = move([float(t) for t in v])
                        check(b, [float(t) for t in v], "landing_contract.json")
                        if b != [float(t) for t in v]:
                            o[key] = [round(t, 4) for t in b]; k[0] += 1
                    else:
                        walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(c); wr("landing_contract.json", json.dumps(c, indent=1)); log.append("landing_contract.json: %d band rect(s) ride / follow the face" % k[0])
    if strand:
        raise RuntimeError("leaf_refloor kit refused, nothing written: %d landing rect(s) still overlap a moved macro: %s" % (len(strand), strand[:8]))
    if os.path.exists(os.path.join(K, "reset_taps.tcl")):
        t = rd("reset_taps.tcl"); m = [0]

        def pt(q):
            x, y = float(q.group(1)), float(q.group(2))
            if dW and x >= W0 - FACE_STRIP: x += dW; m[0] += 1
            if dH and y >= H0 - FACE_STRIP: y += dH; m[0] += 1
            return "{%s %s}" % (tcl_fix(x), tcl_fix(y))
        wr("reset_taps.tcl", re.sub(r"\{([\d.]+) ([\d.]+)\}", pt, t)); log.append("reset_taps.tcl: %d coordinate(s) follow the face" % m[0])



def cmd_survey(a):
    """every leaf type of a die plan solved at G, grouped by slice stack (partition name s_<k>N_*): the die-level price estimate.
    Model: a stack is a column of tiles stacked in y (stack height = sum of tile heights, stack width = widest tile); stacks stand side
    by side in x.  die dW ~ sum over the stacks of one die row of the widest-tile growth, die dH ~ the tallest stack growth."""
    import collections
    p = json.load(open(a.plan)); pt = p["partition_types"]; rx = re.compile(a.types); pg = json.load(open(a.pair_gaps)) if a.pair_gaps else None
    res = {}; rows = []
    for part in p["partitions"]:
        t = part["type"]
        if not rx.search(t) or not pt[t].get("hard_cores"):
            continue
        if t not in res:
            d = load_cores(None, None, None) if False else {"type": t, "outline_um": pt[t]["outline_um"], "cores": [
                {"inst": h["inst"], "x": h["origin_um"][0], "y": h["origin_um"][1], "w": h["outline_um"][0], "h": h["outline_um"][1], "orient": h.get("orient", "R0")} for h in pt[t]["hard_cores"]]}
            for c in d["cores"]:
                if c["orient"] in ("R90", "R270", "MXR90", "MYR90"):
                    c["w"], c["h"] = c["h"], c["w"]
            fr = pareto(d, a.gap, pg, a.mode, (0.0, 0.0), biases=list(range(-1500, 1501, 100)))
            sel = choose(fr, d, None, None)
            res[t] = (d["outline_um"], [sel["W"], sel["H"]], gaps(d["cores"])[0][0])
        rows.append((part["name"], t, part["origin_um"], res[t]))
    stacks = collections.defaultdict(list)
    for n, t, o, (old, new, g0) in rows:
        stacks[re.match(r"(s_\d+[NS])_", n).group(1) if re.match(r"(s_\d+[NS])_", n) else n].append((n, t, old, new))
    tot_old = sum(r[3][0][0] * r[3][0][1] for r in rows); tot_new = sum(r[3][1][0] * r[3][1][1] for r in rows)
    out = {"gap_um": a.gap, "leaf_tiles": len(rows), "types": len(res), "leaf_area_old_mm2": round(tot_old / 1e6, 2), "leaf_area_new_mm2": round(tot_new / 1e6, 2),
           "die_um": p["die"]["outline_um"], "stacks": {}}
    wsum = 0.0; hmax = 0.0
    for k, v in sorted(stacks.items()):
        dw = max(n[0] - o[0] for _, _, o, n in v); dh = sum(n[1] - o[1] for _, _, o, n in v)
        out["stacks"][k] = {"tiles": len(v), "max_dW": round(dw, 2), "sum_dH": round(dh, 2)}
        wsum += dw; hmax = max(hmax, dh)
    out["sum_stack_maxdW_um"] = round(wsum, 1); out["max_stack_sumdH_um"] = round(hmax, 1)
    out["growth_ratios"] = {"W_mean": round(sum(r[3][1][0] / r[3][0][0] for r in rows) / len(rows), 3), "H_mean": round(sum(r[3][1][1] / r[3][0][1] for r in rows) / len(rows), 3),
                            "W_max": round(max(r[3][1][0] / r[3][0][0] for r in rows), 3), "H_max": round(max(r[3][1][1] / r[3][0][1] for r in rows), 3)}
    out["per_type"] = {t: {"old": v[0], "new": v[1], "min_gap_now": round(v[2], 2)} for t, v in sorted(res.items())}
    print("survey G %.0f: %d leaf tiles / %d types; leaf area %.1f -> %.1f mm2 (x%.2f); die %s mm2 %.1f" % (a.gap, len(rows), len(res), tot_old / 1e6, tot_new / 1e6, tot_new / tot_old, p["die"]["outline_um"], p["die"]["outline_um"][0] * p["die"]["outline_um"][1] / 1e6))
    print("  stacks %d: sum of stack max dW %.0f um, tallest stack sum dH %.0f um; ratios %s" % (len(stacks), wsum, hmax, out["growth_ratios"]))
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)
    return 0


def cmd_kit(a):
    sol = json.load(open(a.solution)); log = []
    apply_kit(sol, a.kit, a.dry, log)
    print("\n".join(log))
    if not a.dry:
        open(os.path.join(a.kit, "leaf_refloor.log"), "w").write("\n".join(log) + "\n")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0]); sp = ap.add_subparsers(dest="cmd", required=True)
    for nm in ("solve", "fit"):
        p = sp.add_parser(nm); p.add_argument("--plan"); p.add_argument("--cores"); p.add_argument("--type"); p.add_argument("--gap", type=float, required=True)
        p.add_argument("--pair-gaps"); p.add_argument("--lock-w", type=float); p.add_argument("--lock-h", type=float); p.add_argument("--mode", default="keep", choices=["keep", "compact"])
        p.add_argument("--edge-right", type=float, default=0.0); p.add_argument("--edge-top", type=float, default=0.0); p.add_argument("--json"); p.add_argument("--sol")
    p = sp.add_parser("survey"); p.add_argument("--plan", required=True); p.add_argument("--gap", type=float, required=True); p.add_argument("--types", default=r"ot_s81sl_leaf__")
    p.add_argument("--pair-gaps"); p.add_argument("--mode", default="keep", choices=["keep", "compact"]); p.add_argument("--json")
    p = sp.add_parser("rows"); p.add_argument("solution")
    p = sp.add_parser("kit"); p.add_argument("solution"); p.add_argument("kit"); p.add_argument("--dry", action="store_true")
    p = sp.add_parser("check"); p.add_argument("solution"); p.add_argument("--gap", type=float)
    p = sp.add_parser("kitcheck"); p.add_argument("solution"); p.add_argument("kit")
    a = ap.parse_args(argv)
    if a.cmd == "fit":
        d = load_cores(a.plan, a.cores, a.type)
        a.lock_w, a.lock_h = d["outline_um"]
        return cmd_solve(a)
    return {"solve": cmd_solve, "rows": cmd_rows, "kit": cmd_kit, "survey": cmd_survey, "check": cmd_check, "kitcheck": cmd_kitcheck}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
