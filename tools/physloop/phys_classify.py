#!/usr/bin/env python3
"""phys_classify.py (PHYSLOOP/CORE): a kit's OWN measured reports -> phys_request.json (physloop.request.v1).

    phys_classify.py local --die D --type T --kit DIR --out DIR [--run-dir DIR] [--shapes PROBE.txt] [--verdicts TSV...]
    phys_classify.py run   --die D --type T --kit DIR --host H --out DIR [same options]    (from the hub; read-only on the kit)

Sensor: GRT = last "Final congestion report" of the GRT log + run/reports/*/*/base/congestion.rpt; DRC = newest
5_route_drc.rpt + the route log.  No estimate: a hot spot exists only where the router reported one.  Classes and rules:
CONG-DIEWIDE / -MACROEDGE / -PINFACE / -CHANNEL, DRC-ROUTER-ABORT / -SEAM / -PG / -VIEW-PIN / -MASS / -RESIDUAL; anything
the files do not show is UNCLASSIFIED with the reason.  No OpenROAD.  --shapes takes the output of shape_probe.py (ODB shapes
under the markers) and overrides the placement-only guess.  Exit 0 (also with zero requests), 2 no usable report.
"""
import argparse
import collections
import glob
import json
import os
import re
import shlex
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (HERE, os.path.join(HERE, "..", "geom"), os.path.join(HERE, "..", "die_region_drt")):
    sys.path.insert(0, _p)
import physio as P  # noqa: E402
import kitgeom as KG  # noqa: E402
import hotspot_census as HC  # noqa: E402  (parse_cong, clusters, gcell_pitch)
import drc_classify as DC  # noqa: E402  (iter_report)
import registry as R  # noqa: E402

GRT_PASS = 500            # the fleet's existing GRT rule
DIEWIDE_FRAC = 0.25       # INTERFACE: > 25 % of gcells over
CHANNEL_MAX_UM = 120.0    # a gap wider than this between its bounding objects is open area, not a channel
STRIP_UM = 25.0           # a hot spot this close to a pin-bearing face is that face's strip
FACE_PINS = 32            # ... if the face carries at least this many pins along the hot spot
RESIDUAL_MAX = 50
MASS_MIN = 1000
SEAM_UM = 0.5             # macros closer than this abut
NEAR_UM = 0.5             # a marker this close to a macro boundary is at its pins / view
MAX_REGIONS = 24
BUNDLE = ("tools/physloop/registry.py", "tools/physloop/actions.json", "tools/physloop/phys_classify.py", "tools/physloop/physio.py", "tools/physloop/kitgeom.py",
          "tools/geom/hotspot_census.py", "tools/die_region_drt/drc_classify.py")


# ------------------------------------------------------------------------------------------------ discovery
def _glob(roots, *pats):
    out = []
    for r in roots:
        for p in pats:
            out += glob.glob(os.path.join(r, p))
    return [p for p in out if os.path.isfile(p)]


def newest(paths):
    return max(paths, key=lambda p: (os.path.getmtime(p), p)) if paths else ""


def find_files(kit, run_dir=""):
    roots = [d for d in (run_dir, kit) if d]
    f = {}
    logs = "run/logs/*/*/base/"
    reps = "run/reports/*/*/base/"
    for key, pats in (("grt_log", (logs + "5_1_grt.log", logs + "5_1_grt.tmp.log")),
                      ("route_log", (logs + "5_2_route.log", logs + "5_2_route.tmp.log")), ("flat_log", ("5_2_route.log", "drt.log"))):
        f[key] = ""
        for r in roots:
            c = _glob([r], *pats)
            if c:
                f[key] = newest(c)
                break
    f["route_log"] = f["route_log"] or f.pop("flat_log")
    f["run_logs"] = _glob(roots, "run_grt.log", "run_route.log", "run_place.log")
    f["cong"] = ""
    for r in roots:
        c = _glob([r], reps + "congestion.rpt")
        if c:
            f["cong"] = newest(c)
            break
    f["drc"], f["drc_iter"] = "", None
    for r in roots:
        final = _glob([r], reps + "5_route_drc.rpt") or _glob([r], "5_route_drc.rpt", "drt_drc.rpt")
        its = _glob([r], reps + "5_route_drc.rpt-*.rpt")
        if final:
            f["drc"] = newest(final)
        if its:
            best = max(its, key=lambda p: (os.path.getmtime(p), p))
            # an unfinished re-route leaves iteration reports newer than the last final one
            if not f["drc"] or os.path.getmtime(best) > os.path.getmtime(f["drc"]) + 60:
                f["drc"] = best
                m = re.search(r"rpt-(\d+)\.rpt$", best)
                f["drc_iter"] = int(m.group(1)) if m else None
        if f["drc"]:
            break
    return f


def _lines(path, rx):
    out = []
    try:
        with open(path, errors="replace") as fh:
            for ln in fh:
                if rx.search(ln):
                    out.append(ln.rstrip("\n"))
    except OSError:
        pass
    return out


# ------------------------------------------------------------------------------------------------ GRT
GRT_ROW = re.compile(r"^(M\d+|Total)\s+(\d+)\s+(\d+)\s+([\d.]+)%\s+(\d+)\s*/\s*(\d+)\s*/\s*(\d+)\s*$")


def grt_summary(path):
    """the LAST final congestion table of a log -> dict or None"""
    last, cur = None, None
    try:
        fh = open(path, errors="replace")
    except OSError:
        return None
    with fh:
        for ln in fh:
            if "Final congestion report" in ln:
                cur = {"by_layer": {}}
                continue
            if cur is None:
                continue
            m = GRT_ROW.match(ln.strip())
            if m:
                name, res, dem, use, h, v, tot = m.groups()
                if name == "Total":
                    cur.update(total=int(tot), h=int(h), v=int(v), use_pct=float(use))
                    last, cur = cur, None
                else:
                    cur["by_layer"][name] = {"resource": int(res), "demand": int(dem), "use_pct": float(use), "max_h": int(h),
                                             "max_v": int(v), "overflow": int(tot)}
    return last


def grt_read(files):
    for p in [files["grt_log"]] + sorted(files["run_logs"], key=os.path.getmtime, reverse=True):
        if not p:
            continue
        s = grt_summary(p)
        if s:
            s["log"] = p
            return s
    return None


# ------------------------------------------------------------------------------------------------ geometry of a hot spot
def _inbox(b, x, y, r=0.0):
    return b[0] - r <= x <= b[2] + r and b[1] - r <= y <= b[3] + r


def short(name):
    return name if len(name) <= 80 else "..." + name[-77:]


def gap_around(cx, cy, bbox, geo, axis):
    """nearest macro (or outline) on each side of (cx, cy) along axis -> (width, [name_lo, name_hi], lo, hi) or None when
    neither side is a macro"""
    die = geo["die"]
    i, j = (0, 1) if axis == "x" else (1, 0)
    c, across = (cx, cy) if axis == "x" else (cy, cx)
    lo, hi, nlo, nhi = die[i], die[i + 2], "(outline)", "(outline)"
    for m in geo["macros"]:
        b = m["bbox"]
        if not (b[j] <= across <= b[j + 2]):
            continue
        if b[i + 2] <= c and b[i + 2] >= lo:
            lo, nlo = b[i + 2], m["name"]
        if b[i] >= c and b[i] <= hi:
            hi, nhi = b[i], m["name"]
    if nlo == "(outline)" and nhi == "(outline)":
        return None
    return hi - lo, [nlo, nhi], lo, hi


def face_strip(pts, bbox, geo):
    """the pin-bearing face whose strip holds most of the hot spot's overflow -> (share, face, pins along it) or None"""
    tot = float(sum(p[2] for p in pts)) or 1.0
    best = None
    for f in geo["faces"]:
        along = 1 if f["face"] in "WE" else 0
        lo, hi = bbox[along] - 10.0, bbox[along + 2] + 10.0
        n = sum(1 for c in f["pins"] if lo <= c <= hi)
        if n < FACE_PINS:
            continue
        inward = f["owner"] == "(block)"
        ov = 0
        for x, y, v in pts:
            c, a = (x, y) if along == 1 else (y, x)
            d = c - f["line"]
            # outward distance from a macro face; inward distance from the block's own face
            if f["face"] in "WS":
                d = d if inward else -d
            else:
                d = -d if inward else d
            if -1.0 <= d <= STRIP_UM and f["pins"][0] - 10.0 <= a <= f["pins"][-1] + 10.0:
                ov += v
        share = ov / tot
        if share >= 0.5 and (best is None or (share, n) > (best[0], best[2])):
            best = (share, f, n)
    return best


def classify_spot(spot, geo):
    """-> (class, region dict, extra evidence)"""
    bbox, pts = spot["bbox"], spot["pts"]
    tot = float(sum(p[2] for p in pts)) or 1.0
    region = {"bbox_um": [round(v, 3) for v in bbox], "between": [], "width_um": 0}
    if not geo["die"]:
        return P.UNCLASSIFIED, region, {"why": "no outline in the kit (config.mk DIE_AREA)"}
    boxes = [m["bbox"] for m in geo["macros"]]
    over = sum(v for x, y, v in pts if any(_inbox(b, x, y) for b in boxes)) / tot
    edge = sum(v for x, y, v in pts if any(_inbox(b, x, y, 3.0) for b in boxes) and not any(_inbox(b, x, y) for b in boxes)) / tot
    cx = sum(x * v for x, _, v in pts) / tot
    cy = sum(y * v for _, y, v in pts) / tot
    ex = {"ov_on_macro": round(over, 3), "ov_macro_edge3um": round(edge, 3), "ov_open": round(max(0.0, 1.0 - over - edge), 3),
          "centroid_um": [round(cx, 2), round(cy, 2)]}
    near = sorted((m for m in geo["macros"] if HC._ov(m["bbox"], HC._grow(bbox, 3.0)) > 0),
                  key=lambda m: -HC._ov(m["bbox"], HC._grow(bbox, 3.0)))
    ex["objects"] = [{"inst": m["name"], "master": m["master"], "bbox_um": list(m["bbox"])} for m in near[:4]]
    gaps = []
    for axis in "xy":
        g = gap_around(cx, cy, bbox, geo, axis)
        if g:
            gaps.append((g[0], axis, g))
    gaps.sort(key=lambda t: t[0])
    if over >= 0.5:
        region["between"] = [short(m["name"]) for m in near[:2]]
        return "CONG-MACROEDGE", region, ex
    face = face_strip(pts, bbox, geo)
    if face:
        share, f, n = face
        other = "(open)"
        axis = "x" if f["face"] in "WE" else "y"
        for w, a, g in gaps:
            if a == axis:
                other = [x for x in g[1] if x != f["owner"]]
                other = other[0] if other else g[1][0]
                region["width_um"] = round(w, 2)
                region["axis"] = a
        region["between"] = [short(f["owner"]), short(other)]
        ex["pin_face"] = {"owner": f["owner"], "face": f["face"], "pins_along": n, "ov_share_in_strip": round(share, 3)}
        return "CONG-PINFACE", region, ex
    if gaps and gaps[0][0] <= CHANNEL_MAX_UM:
        w, axis, g = gaps[0]
        region.update(between=[short(x) for x in g[1]], width_um=round(w, 2), axis=axis)
        return "CONG-CHANNEL", region, ex
    if edge >= 0.3 or over >= 0.3:
        region["between"] = [short(m["name"]) for m in near[:2]]
        return "CONG-MACROEDGE", region, ex
    if gaps:
        ex["nearest_gap_um"] = round(gaps[0][0], 1)
    ex["why"] = "open area: no macro face, pin strip or channel <= %d um around the hot spot" % CHANNEL_MAX_UM
    return P.UNCLASSIFIED, region, ex


def merge_spots(clusters):
    """H and V clusters over the same area are one hot spot"""
    spots = []
    for c in clusters:
        for s in spots:
            if HC._ov(s["bbox"], HC._grow(c["bbox"], 2.0)) > 0.5 * max(1e-9, HC._area(HC._grow(c["bbox"], 2.0))):
                s["bbox"] = (min(s["bbox"][0], c["bbox"][0]), min(s["bbox"][1], c["bbox"][1]),
                             max(s["bbox"][2], c["bbox"][2]), max(s["bbox"][3], c["bbox"][3]))
                s["pts"] += c["pts"]
                s[c["d"]] += c["ov"]
                s["ov"] += c["ov"]
                break
        else:
            spots.append({"bbox": c["bbox"], "pts": list(c["pts"]), "H": c["ov"] if c["d"] == "H" else 0,
                          "V": c["ov"] if c["d"] == "V" else 0, "ov": c["ov"]})
    spots.sort(key=lambda s: -s["ov"])
    return spots


def top_nets(markers, bbox, n=12):
    c = collections.Counter()
    for m in markers:
        if _inbox(bbox, (m["x0"] + m["x1"]) / 2, (m["y0"] + m["y1"]) / 2):
            c.update(m["nets"])
    hier = HC.hier_counts(c)
    named = [(k, v) for k, v in c.most_common() if not re.fullmatch(r"(net\d+|_\d+_)", k)]
    return [k.replace("\\", "") for k, _ in named[:n]], hier.most_common(5), len(c)


def cong_requests(req, files, summary, geo):
    markers = HC.parse_cong(files["cong"]) if files["cong"] else []
    if not markers:
        P.add_request(req, P.UNCLASSIFIED, {"bbox_um": [], "between": [], "width_um": 0},
                      {"overflow": summary["total"], "share": 1.0, "why": "no congestion report (per-gcell markers) in the kit"})
        return
    msum = sum(m["ov"] for m in markers) or 1
    gx, gy = HC.gcell_pitch(markers)
    hot = len({(int(round(m["x0"] / gx)), int(round(m["y0"] / gy))) for m in markers})
    frac = 0.0
    if geo["die"]:
        frac = hot / max(1.0, HC._area(geo["die"]) / (gx * gy))
    # the router's report is capped (about 20000 markers): then only part of the logged overflow can be placed on the die
    located = round(min(1.0, msum / max(1, summary["total"])), 3)
    req["sensor"].update(gcells_over=hot, gcells_over_frac=round(frac, 4), gcell_um=[round(gx, 3), round(gy, 3)],
                         marker_overflow=msum, markers_capped=located < 0.9, map_located_share=located)
    if frac > DIEWIDE_FRAC:
        nets, hier, n_nets = top_nets(markers, geo["die"])
        P.add_request(req, "CONG-DIEWIDE", {"bbox_um": list(geo["die"]), "between": [], "width_um": 0},
                      {"overflow": summary["total"], "share": 1.0, "gcells_over_frac": round(frac, 3), "top_nets": nets, "top_hier": hier, "n_nets": n_nets,
                       "layers": {k: v["overflow"] for k, v in summary["by_layer"].items() if v["overflow"]}})
        return
    clusters, _ = HC.clusters(markers)
    spots = merge_spots(clusters)
    req["sensor"]["spots_total"] = len(spots)
    covered = 0
    for s in spots[:MAX_REGIONS]:
        cls, region, ex = classify_spot(s, geo)
        nets, hier, n_nets = top_nets(markers, s["bbox"])
        covered += s["ov"]
        zero = sum(m["ov"] for m in markers if m["cap"] <= 0 and _inbox(s["bbox"], (m["x0"] + m["x1"]) / 2, (m["y0"] + m["y1"]) / 2))
        ev = {"overflow": s["ov"], "share": round(s["ov"] / msum, 3), "h": s["H"], "v": s["V"],
              "ov_zero_capacity": round(min(1.0, zero / max(1, s["ov"])), 3),
              "layers": {k: v["overflow"] for k, v in summary["by_layer"].items() if v["overflow"]},
              "layers_scope": "block total (the GRT markers carry no layer)", "top_nets": nets, "top_hier": hier, "n_nets": n_nets}
        ev.update(ex)
        P.add_request(req, cls, region, ev)
    req["sensor"]["spots_share_covered"] = round(covered / msum, 3)
    if not spots:
        P.add_request(req, P.UNCLASSIFIED, {"bbox_um": [], "between": [], "width_um": 0},
                      {"overflow": summary["total"], "share": 1.0, "why": "overflow is scattered: no cluster >= 50 or 1 %"})


# ------------------------------------------------------------------------------------------------ DRC
def route_log_facts(files):
    f = {"counts": [], "errors": [], "stop": "", "done": False, "partial": None}
    logs = [files["route_log"]] if files["route_log"] else [p for p in files["run_logs"] if p.endswith("run_route.log")]
    rx = re.compile(r"DRT-0199|\[ERROR|^Error:|OT_DRT_NO_PROGRESS|DRT-0198|% with \d+ violations")
    for p in logs:
        for ln in _lines(p, rx):
            m = re.search(r"DRT-0199\]\s+Number of violations = (\d+)", ln)
            part = None if m else re.search(r"% with (\d+) violations", ln)
            if m:
                f["counts"].append(int(m.group(1)))
                f["partial"] = None
            elif part:                       # inside an iteration that never ended
                f["partial"] = int(part.group(1))
            elif "DRT-0198" in ln:
                f["done"] = True
            elif "OT_DRT_NO_PROGRESS" in ln:
                f["stop"] = ln.strip()[:300]
            else:
                m = re.search(r"\[ERROR ([A-Z]+-\d+)\]\s*(.*)", ln)
                if m and not any(e["code"] == m.group(1) for e in f["errors"]):
                    f["errors"].append({"code": m.group(1), "text": m.group(2)[:400]})
        f["log"] = p
    return f


def abutments(macros):
    """[(axis, line, lo, hi, a, b)] where two macros touch"""
    out = []
    for i, a in enumerate(macros):
        for b in macros[i + 1:]:
            A, B = a["bbox"], b["bbox"]
            for k, j in ((0, 1), (1, 0)):
                lo, hi = max(A[j], B[j]), min(A[j + 2], B[j + 2])
                if hi - lo < 1.0:
                    continue
                for p, q, na, nb in ((A, B, a, b), (B, A, b, a)):
                    if -0.01 <= q[k] - p[k + 2] <= SEAM_UM:
                        out.append(("x" if k == 0 else "y", (p[k + 2] + q[k]) / 2, lo, hi, na["name"], nb["name"]))
    return out


def marker_class(vtype, srcs, box, layer, geo, seams, macro_names):
    """placement + report only -> class or '' (no signature)"""
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    for axis, line, lo, hi, a, b in seams:
        c, along = (cx, cy) if axis == "x" else (cy, cx)
        if abs(c - line) <= SEAM_UM and lo - SEAM_UM <= along <= hi + SEAM_UM:
            return "DRC-SEAM"
    nets = [KG.norm(n) for k, n in srcs if k == "net"]
    if any(n in DC.PG_NETS for n in nets) and (any(n not in DC.PG_NETS for n in nets) or len(srcs) > len(nets)):
        return "DRC-PG"
    # "Rect Only" is a landing-shape rule, not a wire against an abstract's obstruction or pin stub
    if vtype.startswith("Rect"):
        return ""
    insts = [KG.norm(n) for k, n in srcs if k == "inst"]
    if any(i in macro_names for i in insts):
        return "DRC-VIEW-PIN"
    for m in geo["macros"]:
        b = m["bbox"]
        if _inbox(b, cx, cy, NEAR_UM) and not _inbox((b[0] + NEAR_UM, b[1] + NEAR_UM, b[2] - NEAR_UM, b[3] - NEAR_UM), cx, cy):
            return "DRC-VIEW-PIN"
    return ""


def parse_shapes(path):
    """shape_probe.py output -> [{"rule", "layer", "bbox", "lines": [...]}]"""
    out, cur = [], None
    for ln in open(path, errors="replace"):
        s = ln.rstrip("\n")
        if s.startswith("### CLASS"):
            rule = s[len("### CLASS "):].split(" net:")[0].split(" inst:")[0]
            cur = None
        elif s.lstrip().startswith("MARKER"):
            m = re.search(r"MARKER (.*?) bbox \('?([-\d.]+)'?, '?([-\d.]+)'?, '?([-\d.]+)'?, '?([-\d.]+)'?\) (\S+)", s)
            if m:
                cur = {"srcs": m.group(1), "bbox": tuple(float(m.group(i)) for i in range(2, 6)), "layer": m.group(6), "lines": []}
                out.append(cur)
        elif cur is not None and s.startswith(" "):
            cur["lines"].append(" ".join(s.split())[:220])
    return out


def shape_class(sh):
    """what the ODB shows under a marker -> class or ''"""
    L = sh["lines"]
    nets = sum(1 for x in L if x.startswith("NET "))
    blocks = {x.split()[1] for x in L if x.startswith("ITERM ") and x.endswith("BLOCK")}
    if any(x.startswith("SWIRE ") for x in L):
        return "DRC-PG"
    if nets >= 2 and len(blocks) >= 2:
        pins = [x for x in L if x.startswith("IPIN ")]
        if len({x.split()[1].rsplit("/", 1)[0] for x in pins}) >= 2:
            return "DRC-SEAM"
    if any(x.startswith("MACRO-AT ") for x in L) or (blocks and any(x.startswith(("OBS ", "IPIN ")) for x in L)):
        if any(x.startswith(("OBS ", "IPIN ")) for x in L):
            return "DRC-VIEW-PIN"
    return ""


def boxes_cluster(items, gap=25.0):
    """items [(box, payload)] -> [[payload...], bbox] groups"""
    groups = []
    for box, it in sorted(items, key=lambda t: (t[0][0], t[0][1])):
        for g in groups:
            b = g["bbox"]
            if box[0] <= b[2] + gap and box[2] >= b[0] - gap and box[1] <= b[3] + gap and box[3] >= b[1] - gap:
                g["bbox"] = (min(b[0], box[0]), min(b[1], box[1]), max(b[2], box[2]), max(b[3], box[3]))
                g["items"].append(it)
                break
        else:
            groups.append({"bbox": box, "items": [it]})
    return sorted(groups, key=lambda g: -len(g["items"]))


def falling(counts):
    """is the router still making progress: the last count is below 90 % of the best of the earlier ones"""
    c = [v for i, v in enumerate(counts) if i == 0 or v != counts[i - 1]]
    return len(c) >= 4 and c[-1] < 0.9 * min(c[:-3])


def drc_requests(req, files, facts, geo, shapes):
    seams = abutments(geo["macros"])
    markers = list(DC.iter_report(files["drc"])) if files["drc"] else []
    macro_names = {m["name"] for m in geo["macros"]}
    macro_names |= KG.hard_instances(req["kit"]["dir"], {n for m in markers for k, n in m[1] if k == "inst"} - macro_names)
    sensor = req["sensor"]
    sensor.update(markers_total=len(markers), by_rule=dict(collections.Counter("%s %s" % (m[0], m[3]) for m in markers).most_common(20)),
                  drc_report_iter=files["drc_iter"], iteration_counts=facts["counts"][-12:], stop=facts["stop"],
                  last_count=facts["partial"] if facts["partial"] is not None else facts["counts"][-1] if facts["counts"] else None, seams=len(seams))
    abort = [e for e in facts["errors"] if e["code"].startswith("DRT-")]
    if abort and not facts["stop"]:
        e = abort[0]
        box = []
        m = re.search(r"routeBox \(\s*(-?\d+)\s+(-?\d+)\s*\)\s*\(\s*(-?\d+)\s+(-?\d+)", e["text"])
        if m:
            box = [int(v) / 1000.0 for v in m.groups()]
        net = re.search(r"of net (\S+)", e["text"])
        P.add_request(req, "DRC-ROUTER-ABORT", {"bbox_um": box, "between": [], "width_um": 0},
                      {"error": e["code"], "text": e["text"], "top_nets": [net.group(1)] if net else [],
                       "log": facts.get("log", ""), "markers": []})
        return
    if not markers:
        n = sensor["last_count"]
        if n is not None and n >= MASS_MIN:
            ev = {"count": n, "share": 1.0, "markers": [], "falling": falling(facts["counts"]), "grt_overflow": sensor["overflow_total"]}
            if sensor["overflow_total"] > GRT_PASS:
                P.add_request(req, "DRC-MASS", {"bbox_um": [], "between": [], "width_um": 0}, ev)
            else:
                ev["why"] = ("route log counts %d violations, no DRC report was written, and GRT overflow %d is within the rule: "
                             "neither markers nor a congestion map to place them" % (n, sensor["overflow_total"]))
                P.add_request(req, P.UNCLASSIFIED, {"bbox_um": [], "between": [], "width_um": 0}, ev)
            return
        if n == 0 or (n is None and not files["drc"]) or (files["drc"] and files["drc_iter"] is None and facts["done"]):
            if n:
                P.add_request(req, P.UNCLASSIFIED, {"bbox_um": [], "between": [], "width_um": 0},
                              {"why": "route log counts %d violations but no DRC report holds them" % n, "markers": []})
            return
        P.add_request(req, P.UNCLASSIFIED, {"bbox_um": [], "between": [], "width_um": 0},
                      {"why": "no markers in the DRC report; last log count %s" % n, "markers": []})
        return
    # a final report with violations can be older than the router's last count
    total = len(markers)
    shape_by = {}
    for sh in shapes:
        c = shape_class(sh)
        if c:
            shape_by[(sh["layer"], tuple(round(v, 3) for v in sh["bbox"]))] = (c, sh)
    shape_src = {}
    for sh in shapes:
        c = shape_class(sh)
        if c:
            shape_src.setdefault((sh["layer"], re.sub(r"\d+", "#", sh["srcs"])), c)
    by_class = collections.defaultdict(list)
    rest = []
    for vtype, srcs, box, layer in markers:
        key = (layer, tuple(round(v, 3) for v in box))
        srctxt = " ".join("%s:%s" % s for s in srcs)
        sh = shape_by.get(key)
        cls = sh[0] if sh else shape_src.get((layer, re.sub(r"\d+", "#", srctxt)), "")
        cls = cls or marker_class(vtype, srcs, box, layer, geo, seams, macro_names)
        item = {"rule": vtype, "layer": layer, "bbox_um": list(box), "srcs": srctxt[:300], "shapes": sh[1]["lines"][:12] if sh else []}
        if cls:
            by_class[cls].append(item)
        else:
            rest.append(item)
    if rest:
        if total <= RESIDUAL_MAX:
            by_class["DRC-RESIDUAL"] = rest
        elif total >= MASS_MIN and len(rest) >= 0.5 * total:
            by_class["DRC-MASS"] = rest
        else:
            by_class[P.UNCLASSIFIED] = rest
    for cls, items in sorted(by_class.items(), key=lambda kv: -len(kv[1])):
        if cls in ("DRC-MASS", P.UNCLASSIFIED):
            groups = [{"bbox": (min(i["bbox_um"][0] for i in items), min(i["bbox_um"][1] for i in items),
                                max(i["bbox_um"][2] for i in items), max(i["bbox_um"][3] for i in items)), "items": items}]
        else:
            groups = boxes_cluster([(tuple(i["bbox_um"]), i) for i in items])
        extra = len(groups) - 8
        if extra > 0:
            rest_items = [i for g in groups[7:] for i in g["items"]]
            groups = groups[:7] + [{"bbox": (min(i["bbox_um"][0] for i in rest_items), min(i["bbox_um"][1] for i in rest_items),
                                             max(i["bbox_um"][2] for i in rest_items), max(i["bbox_um"][3] for i in rest_items)),
                                    "items": rest_items, "n_spots": extra + 1}]
        for g in groups:
            it = g["items"]
            between = []
            cx, cy = (g["bbox"][0] + g["bbox"][2]) / 2, (g["bbox"][1] + g["bbox"][3]) / 2
            if cls == "DRC-SEAM":
                for axis, line, lo, hi, a, b in seams:
                    f = it[0]["bbox_um"]
                    c = (f[0] + f[2]) / 2 if axis == "x" else (f[1] + f[3]) / 2
                    if abs(c - line) <= SEAM_UM:
                        between = [short(a), short(b)]
                        break
            elif cls == "DRC-VIEW-PIN":
                between = sorted({short(m["name"]) for i in it[:20] for m in geo["macros"]
                                  if _inbox(m["bbox"], i["bbox_um"][0], i["bbox_um"][1], 1.0)})[:3]
            nets = collections.Counter(n for i in it for n in re.findall(r"net:(\S+)", i["srcs"]))
            ev = {"count": len(it), "total": total, "share": round(len(it) / total, 3), "top_nets": [n for n, _ in nets.most_common(10)],
                  "nets": len(nets), "rules": dict(collections.Counter("%s %s" % (i["rule"], i["layer"]) for i in it).most_common(8)),
                  "shapes_probed": bool(shapes), "markers": it[:10]}
            if g.get("n_spots"):
                ev["spots_merged"] = g["n_spots"]
            if cls == "DRC-MASS":
                ev["falling"] = falling(facts["counts"])
            if cls == P.UNCLASSIFIED:
                ev["why"] = "%d markers with no seam / PG / macro-view signature, total %d between residual (%d) and mass (%d)" % (
                    len(it), total, RESIDUAL_MAX, MASS_MIN)
            P.add_request(req, cls, {"bbox_um": [round(v, 3) for v in g["bbox"]], "between": between, "width_um": 0}, ev)


# ------------------------------------------------------------------------------------------------ one kit
def pick_sensor(files, facts, grt):
    """what failed, from what the kit actually reached"""
    if files["drc"] or facts["counts"] or facts["partial"] is not None or any(e["code"].startswith("DRT-") for e in facts["errors"]):
        # a route older than the GRT log is from an earlier attempt
        rl, gl = facts.get("log", ""), (grt or {}).get("log", "")
        if rl and gl and grt["total"] > GRT_PASS and os.path.getmtime(gl) > os.path.getmtime(rl) + 60:
            return "grt"
        return "drt"
    return "grt" if grt else ""


def classify(die, type_id, kit, run_dir="", shapes_file="", plan="", iter_=0, sensor_kind="auto"):
    files = find_files(kit, run_dir)
    facts = route_log_facts(files)
    grt = grt_read(files)
    kind = pick_sensor(files, facts, grt) if sensor_kind == "auto" else sensor_kind
    if not kind:
        raise P.PhysError("no GRT congestion table, DRC report or route log under %s" % kit)
    geo = KG.load(kit)
    sensor = P.new_sensor(kind)
    if grt:
        sensor.update(overflow_total=grt["total"], overflow_h=grt["h"], overflow_v=grt["v"], use_pct=grt["use_pct"], by_layer=grt["by_layer"])
    for p in ([grt and grt["log"], files["cong"]] + ([files["drc"], facts.get("log")] if kind == "drt" else [])):
        if p:
            sensor["reports"].append({"path": p, "sha": P.sha_file(p)})
    sensor["geometry"] = {"source": geo["source"], "macros": len(geo["macros"]), "die_um": list(geo["die"] or [])}
    db = ""
    stage = "route" if kind == "drt" else "grt"
    res = glob.glob(os.path.join(run_dir or kit, "run/results/*/*/base"))
    if res:
        for n in (("6_final.odb", "5_route.odb", "5_2_route.odb", "5_1_grt.odb") if kind == "drt" else ("5_1_grt.odb", "4_cts.odb", "3_place.odb")):
            c = os.path.join(res[0], n)
            if os.path.isfile(c) and os.path.getsize(c):
                db = c
                break
    req = P.new_request(die, type_id, P.new_kit(kit, stage=stage, db=db), sensor, plan=plan, iter_=iter_)
    if kind == "drt":
        drc_requests(req, files, facts, geo, parse_shapes(shapes_file) if shapes_file else [])
        mass = any(q["class"] == "DRC-MASS" for q in req["requests"])
        # thousands of markers: not a DRC problem, the congestion map of the same kit is the sensor
        if mass and grt and files["cong"]:
            cong_requests(req, files, grt, geo)
    elif grt["total"] > GRT_PASS:
        cong_requests(req, files, grt, geo)
    return req


# ------------------------------------------------------------------------------------------------ CONG-ARCH verdicts
def load_verdicts(paths, type_id):
    """CONG-ARCH census rows (their format) of one type: FLOORPLAN | INHERENT per hot box"""
    out = []
    for p in paths:
        try:
            rows = [ln.rstrip("\n").split("\t") for ln in open(p, errors="replace") if ln.strip() and not ln.startswith("#")]
        except OSError:
            continue
        if not rows or "class" not in rows[0] or "type" not in rows[0]:
            continue
        for r in rows[1:]:
            d = dict(zip(rows[0], r))
            if d.get("type") == type_id and d.get("class") in ("FLOORPLAN", "INHERENT", "NOT-CONGESTION"):
                nums = [float(v) for v in re.findall(r"\d+(?:\.\d+)?", d.get("hot_box", ""))[:4]]
                box = None
                if len(nums) == 4:      # "(x0-x1,y0-y1)" is the census form
                    box = (nums[0], nums[2], nums[1], nums[3]) if re.search(r"\d\s*-\s*\d", d["hot_box"]) else tuple(nums)
                out.append({"verdict": d["class"], "box": box, "cause_kind": d.get("cause_kind", ""), "bits": d.get("bits_B", ""),
                            "tracks": d.get("tracks_avail", ""), "R": d.get("R", ""), "evidence": d.get("evidence", ""), "source": p})
    return out


def apply_verdicts(req, verdicts):
    cong = [q for q in req["requests"] if q["class"] in P.CONG_CLASSES or (q["class"] == P.UNCLASSIFIED and req["sensor"]["kind"] == "grt")]
    for q in cong:
        b = q["region"].get("bbox_um") or []
        hit = [v for v in verdicts if v["box"] and len(b) == 4 and HC._ov(HC._grow(v["box"], 10.0), b) > 0]
        if not hit and len(verdicts) == 1 and not verdicts[0]["box"]:
            hit = verdicts
        if hit:
            q["evidence"]["congarch"] = {k: v for k, v in hit[0].items() if k != "box"}


# ------------------------------------------------------------------------------------------------ remote run
def scratch_of(host):
    return "/srv/opentallas-scratch%d/claude/PHYSLOOP/core/tool" % (3 if host == "epyc2" else 2)


def run_remote(a, tools_root=None):
    """copy the stdlib tool bundle to the kit host, classify there (read-only on the kit), bring phys_request.json back"""
    root = tools_root or os.path.dirname(os.path.dirname(HERE))
    ssh = ["ssh", "-o", "ControlPath=none", "-o", "ConnectTimeout=10", a.host]
    base = scratch_of(a.host)
    sha = P.sha_obj([P.sha_file(os.path.join(root, f)) for f in BUNDLE])
    dest = "%s/%s" % (base, sha)
    key = P.sha_obj([a.die, a.type, a.kit, a.run_dir])
    out = "%s/out/%s" % (base, key)
    tar = subprocess.Popen(["tar", "-C", root, "-cf", "-"] + list(BUNDLE), stdout=subprocess.PIPE)
    tmp = "%s/.tmp-%s-$$" % (base, sha)
    subprocess.run(ssh + ["mkdir -p %s %s && if [ -d %s ]; then cat >/dev/null; else mkdir %s && tar -C %s -xf - && { mv -T %s %s 2>/dev/null || true; }; fi; "
                          "test -f %s/tools/physloop/phys_classify.py" % (base, out, dest, tmp, tmp, tmp, dest, dest)],
                   stdin=tar.stdout, check=True, timeout=120)
    tar.wait()
    cmd = ["nice", "-n", "5", "python3", "-B", "%s/tools/physloop/phys_classify.py" % dest, "local", "--die", a.die, "--type", a.type,
           "--kit", a.kit, "--out", out, "--iter", str(a.iter), "--host-name", a.host, "--plan", a.plan]
    if a.sensor != "auto":
        cmd += ["--sensor", a.sensor]
    if a.run_dir:
        cmd += ["--run-dir", a.run_dir]
    if a.shapes:
        cmd += ["--shapes", a.shapes]
    r = subprocess.run(ssh + [" ".join(shlex.quote(c) for c in cmd)], capture_output=True, text=True, timeout=900)
    if r.returncode:
        raise P.PhysError("classify on %s rc %d: %s" % (a.host, r.returncode, (r.stderr or r.stdout).strip()[-400:]))
    got = subprocess.run(ssh + ["cat %s/%s" % (shlex.quote(out), P.REQUEST_FILE)], capture_output=True, text=True, check=True, timeout=120)
    return P.check_request(json.loads(got.stdout))


def summary_line(req):
    c = collections.Counter(q["class"] for q in req["requests"])
    s = req["sensor"]
    return "%s %s sensor=%s overflow=%s markers=%s requests=%s" % (
        req["die"], req["type"], s["kind"], s["overflow_total"], s["markers_total"],
        ",".join("%s=%d" % kv for kv in c.most_common()) or "none")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("local", "run"))
    ap.add_argument("--die", required=True)
    ap.add_argument("--type", required=True)
    ap.add_argument("--kit", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--host", default="")
    ap.add_argument("--host-name", default="")
    ap.add_argument("--run-dir", default="")
    ap.add_argument("--shapes", default="")
    ap.add_argument("--verdicts", nargs="*", default=[])
    ap.add_argument("--sensor", default="auto", choices=("auto", "grt", "drt"))
    ap.add_argument("--plan", default="")
    ap.add_argument("--iter", type=int, default=0)
    a = ap.parse_args(argv)
    try:
        if a.cmd == "run":
            if not a.host:
                ap.error("run needs --host")
            req = run_remote(a)
        else:
            req = classify(a.die, a.type, a.kit.rstrip("/"), a.run_dir, a.shapes, a.plan, a.iter, a.sensor)
            if a.host_name:
                req["kit"]["host"] = a.host_name
        apply_verdicts(req, load_verdicts(a.verdicts, a.type))
        R.fill_actions(req)
    except (P.PhysError, subprocess.SubprocessError, ValueError) as e:
        print("phys_classify: %s" % e, file=sys.stderr)
        return 2
    os.makedirs(a.out, exist_ok=True)
    P.write_json(req, os.path.join(a.out, P.REQUEST_FILE))
    print(summary_line(req))
    return 0


if __name__ == "__main__":
    sys.exit(main())
