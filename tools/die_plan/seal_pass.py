#!/usr/bin/env python3
"""SEAL-PASS (S81-SVC-PLAN 12-22): the die-level rows that rigid_refloor does not write when partitions move / the die grows.

    python3 -I tools/die_plan/seal_pass.py rows PLAN_IN PLAN_OUT --dx DX --dy DY [--cut-x X] [--cut-y Y] [--report R] [--dry]
    python3 -I tools/die_plan/seal_pass.py phy  PLAN_IN BASE_PLAN PLAN_OUT [--report R] [--dry] [--overwrite]

  rows  (was seal_rows.py): die.outline_um [W, H] -> [W+dx, H+dy]; die.channels[] reason 'seal ring' (east ring x0, x1 += dx,
        north ring y0, y1 += dy, a ring that spans the die x1 += dx, side rings stop at the north ring) and 'die-corner ...'
        keepouts (shifted by dx when x0 >= cut-x, by dy when y0 >= cut-y; defaults cut-x = W/2, cut-y = H/2 (a rule of thumb: the east half moves in x, the north half in y; a cut east of a keep-out, or growth on the west / south side, needs an explicit cut-x / cut-y): only the keep-outs on the GROWN
        side move, in x and in y.  The plan-side seal_rows.py default was cut-x 0 / no y move: pass --cut-x 0 for that).  INPUT CONTRACT: the
        plan's die.outline_um is still the BASE die (--base-outline, default the 33aebeb7 die): an already-grown plan is
        REFUSED (rc 3) so the growth cannot be applied twice.  A ring it cannot classify is left alone and listed UNCLASSIFIED.
  phy   (was seal_phy_rows.py): rows written in DIE coordinates and keyed to a host partition move by the host's displacement
        (origin_um in PLAN_IN minus BASE_PLAN):
          die.io[]          rect_um, bump_exclude_um[]                         (host = entry 'part')
          die.pg.domains[]  rect_um, phy_macro_um, esd_um[], core_strip_um[], bumps.rect_um, bumps.exclude_um[],
                            bumps.origin_um, core_band_bumps.rects_um[], core_band_bumps.exclude_um[],
                            core_band_bumps.origin_um                          (host = the 'part' of every io entry in domain['io'])
        The lattice origins are die-frame POINTS and move with their rects (a lattice left behind loses 24 % of the core bumps
        and gets the wrong phase); the report carries the lattice site count before / after per domain and a changed count
        is refused.  Any other coordinate-bearing key under an io entry / domain (a key of die_frame_stretch POINT_KEYS /
        RECT_KEYS, any key ending _um that holds numbers in a list, 2-number points included) is UNCLASSIFIED: nothing is
        written (rc 4).
        Refused (rc 3, nothing written): a row that already differs from BASE (never applied twice, whole io entry and whole
        domain compared), an io entry or domain of BASE missing in PLAN_IN, a BASE whose io rows are not inside their host
        partition (a stale / already-grown base whose rows were never shifted: the check.py die_io rule), a result row outside
        its host or the die, a lattice whose site count changed.
        Unclassified (rc 4): a host that is missing, a host whose type or type outline differs from BASE (a straddler: the
        origin stays and the partition grows) unless --allow-straddle HOST and every io rect stays inside the grown host (rows then stay
        put, reported as straddle_unmoved), a shifted io rect outside its shifted host, a domain whose io hosts disagree, an unknown coordinate key.
        The shift rounds the shifted row to 4 decimals (as seal_phy_rows.py did).  A displacement that is not a multiple of a
        domain grid pitch is reported under 'warnings' (grid[].offset_um is die frame and is not moved).

NOT handled by either pass (the report's not_handled lists those present in the plan; the G0 result is the check): die.channels
other than seal rings / corner keepouts and every channel rect after rows move, reset.keep_outs, pads, die.pg.bumps.fields and
every other die.pg key, clock landing rows, hop-over / station-spacing / content-outside rows (rigid_refloor reports those),
a partition that is cut by the move (straddler: refused above).

Opt-in pass of rigid_refloor: spec "seal_pass": {"rows": true | {"dx":, "dy":, "cut_x":, "cut_y":}, "phy": true}.  dx / dy default to
spec die_outline_um minus the base outline; the base is the plan handed to rigid_refloor, so the outline-reset contract holds
by construction.  Both functions are pure (they deep-copy), deterministic, and change only the keys listed above."""
import argparse
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_frame_stretch as DFS  # noqa: E402  (the shared POINT_KEYS / RECT_KEYS / LENGTH_KEYS tables)

RING = 103.68
EPS = 0.01
DISP_EPS = 1e-6
BASE_OUTLINE = [33030.72, 25980.48]

# handled coordinate keys of one pg domain / one io entry: (path, kind); kind 'rect' | 'point' | 'rects' | 'points'
IO_HANDLED = (("rect_um", "rect"), ("bump_exclude_um", "rects"))
DOMAIN_HANDLED = (("rect_um", "rect"), ("phy_macro_um", "rect"), ("esd_um", "rects"), ("core_strip_um", "rects"),
                  (("bumps", "rect_um"), "rect"), (("bumps", "exclude_um"), "rects"), (("bumps", "origin_um"), "point"),
                  (("core_band_bumps", "rects_um"), "rects"), (("core_band_bumps", "exclude_um"), "rects"),
                  (("core_band_bumps", "origin_um"), "point"))


def _key(path):
    return path if isinstance(path, str) else path[-1]


def _tuple(path):
    return (path,) if isinstance(path, str) else tuple(path)


def near(a, b):
    return abs(a - b) <= EPS


def isnum(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def is_rect(v):
    return isinstance(v, list) and len(v) == 4 and all(isnum(x) for x in v)


def is_point(v):
    return isinstance(v, list) and len(v) == 2 and all(isnum(x) for x in v)


# --------------------------------------------------------------------------------------------------------------------
# rows (seal_rows.py, behaviour kept)

def _not_handled(plan):
    """die-row classes neither pass moves, listed when present in this plan"""
    die = plan.get("die") or {}
    out = []
    n_ch = sum(1 for c in die.get("channels", []) if "reason" in c
               and not (c["reason"] == "seal ring" or c["reason"].startswith("die-corner")))
    if n_ch:
        out.append({"class": "die.channels other than seal ring / die-corner", "count": n_ch})
    pg = die.get("pg") or {}
    if (pg.get("bumps") or {}).get("fields"):
        out.append({"class": "die.pg.bumps.fields", "count": len(pg["bumps"]["fields"])})
    if (plan.get("reset") or {}).get("keep_outs"):
        out.append({"class": "reset.keep_outs", "count": len(plan["reset"]["keep_outs"])})
    if any(e.get("kind") == "pad" or e.get("kind") == "die_root_pad" for e in die.get("io", [])):
        out.append({"class": "die.io pad / die_root_pad rows are shifted only as io entries of a moved host (pad_port rows not read)"})
    out.append({"class": "clock landing rows, hop-over / station-spacing / content-outside rows: see rigid_refloor report"})
    return out


def seal_rows(plan, dx=0.0, dy=0.0, cut_x=None, cut_y=None, base_outline=None, allow_input_outline=False):
    """-> (rc, plan_out or None, report).  rc 3: input outline is not the base outline."""
    p = copy.deepcopy(plan)
    die = p["die"]
    W, H = die["outline_um"]
    bo = BASE_OUTLINE if base_outline is None else list(base_outline)
    if not allow_input_outline and (not near(W, bo[0]) or not near(H, bo[1])):
        rep = {"refused": "input die.outline_um %s differs from the base outline %s: the plan is already grown (a rigid_refloor spec "
                          "with die_outline_um?); applying dx/dy again would double the growth" % ([W, H], bo)}
        return 3, None, rep
    # corner keep-outs follow the GROWN side by default: x0 >= W/2 moves with dx, y0 >= H/2 moves with dy (an explicit cut overrides)
    cx = W / 2 if cut_x is None else cut_x
    cy = H / 2 if cut_y is None else cut_y
    rep = {"before_outline": [W, H], "after_outline": [round(W + dx, 4), round(H + dy, 4)], "moved": [], "unclassified": [],
           "untouched": []}
    for i, ch in enumerate(die.get("channels", [])):
        r = ch.get("rect_um")
        why = ch.get("reason", "")
        if not r:
            continue
        x0, y0, x1, y1 = r
        if why == "seal ring":
            east = near(x1, W) and x0 > W / 2
            north = near(y1, H) and y0 > H / 2
            full_x = near(x0, 0.0) and near(x1, W)
            west = near(x0, 0.0) and x1 < W / 2
            south = near(y0, 0.0) and y1 < H / 2
            nx0, ny0, nx1, ny1 = x0, y0, x1, y1
            if east:
                nx0 += dx
                nx1 += dx
            if full_x:
                nx1 += dx
            if north:
                ny0 += dy
                ny1 += dy
            if (east or west) and near(y1, H - RING):
                ny1 += dy                                   # side rings stop at the north ring
            if not (east or north or full_x or west or south):
                rep["unclassified"].append({"index": i, "rect_um": r, "why": why})
                continue
            new = [round(nx0, 4), round(ny0, 4), round(nx1, 4), round(ny1, 4)]
        elif why.startswith("die-corner"):
            nx0, ny0, nx1, ny1 = x0, y0, x1, y1
            if x0 >= cx - EPS and dx:
                nx0 += dx
                nx1 += dx
            if y0 >= cy - EPS and dy:
                ny0 += dy
                ny1 += dy
            new = [round(nx0, 4), round(ny0, 4), round(nx1, 4), round(ny1, 4)]
        else:
            rep["untouched"].append(i)
            continue
        if new != r:
            rep["moved"].append({"index": i, "reason": why[:60], "old": r, "new": new})
            ch["rect_um"] = new
        else:
            rep["untouched"].append(i)
    die["outline_um"] = rep["after_outline"]
    rep["not_handled"] = _not_handled(p)
    return 0, p, rep


# --------------------------------------------------------------------------------------------------------------------
# phy rows (seal_phy_rows.py + review F1-F5)

def shift_rect(r, d):
    return [round(r[0] + d[0], 4), round(r[1] + d[1], 4), round(r[2] + d[0], 4), round(r[3] + d[1], 4)]


def shift_point(v, d):
    return [round(v[0] + d[0], 4), round(v[1] + d[1], 4)]


def _get(o, path):
    for k in _tuple(path):
        if not isinstance(o, dict) or k not in o:
            return None
        o = o[k]
    return o


def _put(o, path, v):
    t = _tuple(path)
    for k in t[:-1]:
        o = o[k]
    o[t[-1]] = v


def _coord_like(key, val):
    """a key that carries die coordinates: a table key, or any *_um key holding a list of numbers (points included)"""
    if key in DFS.LENGTH_KEYS:
        return False
    if not (key in DFS.POINT_KEYS or key in DFS.RECT_KEYS or key.endswith("_um")):
        return False

    def nums(v):
        return isinstance(v, list) and bool(v) and (all(isnum(x) for x in v) or all(nums(x) for x in v))
    return nums(val)


def _coord_paths(o, path=()):
    """every coordinate-bearing key under o: path tuples (list-valued keys stop the descent)"""
    out = []
    if isinstance(o, dict):
        for k, v in o.items():
            if _coord_like(k, v):
                out.append(path + (k,))
            elif isinstance(v, (dict, list)):
                out += _coord_paths(v, path + (k,))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            out += _coord_paths(v, path + (i,))
    return out


def _handled(entry, table):
    """-> (shift jobs [(path, kind)], unknown coordinate paths).  Handled keys the entry lacks are skipped."""
    known = {_tuple(p) for p, _ in table}
    jobs = [(p, k) for p, k in table if _get(entry, p) is not None]
    unknown = [q for q in _coord_paths(entry) if q not in known]
    return jobs, unknown


def _apply(entry, jobs, d):
    for p, kind in jobs:
        v = _get(entry, p)
        if kind == "rect":
            ok = is_rect(v)
            new = shift_rect(v, d) if ok else None
        elif kind == "point":
            ok = is_point(v)
            new = shift_point(v, d) if ok else None
        else:
            ok = isinstance(v, list) and all(is_rect(r) for r in v)
            new = [shift_rect(r, d) for r in v] if ok else None
        if not ok:
            raise ValueError("handled key %s has an unexpected shape" % (p,))
        _put(entry, p, new)


def _shapes_ok(entry, jobs):
    for p, kind in jobs:
        v = _get(entry, p)
        if kind == "rect" and not is_rect(v):
            return False
        if kind == "point" and not is_point(v):
            return False
        if kind == "rects" and not (isinstance(v, list) and all(is_rect(r) for r in v)):
            return False
    return True


def lattice_sites(origin, counts, pitch, rects, exclude=()):
    """sites of a die.pg lattice inside rects and outside exclude (die_trial.band_core_bumps rule, 1e-6 slack on the edges)"""
    n = 0
    t = 1e-6
    for i in range(counts[0]):
        for j in range(counts[1]):
            x, y = origin[0] + i * pitch, origin[1] + j * pitch
            if not any(r[0] - t <= x <= r[2] + t and r[1] - t <= y <= r[3] + t for r in rects):
                continue
            if any(r[0] - t <= x <= r[2] + t and r[1] - t <= y <= r[3] + t for r in exclude):
                continue
            n += 1
    return n


def domain_lattices(dom):
    """{'core_band_bumps': sites, 'bumps': sites} for the lattices the domain declares (origin + counts)"""
    out = {}
    cb = dom.get("core_band_bumps")
    if cb and is_point(cb.get("origin_um")) and cb.get("counts") and cb.get("rects_um"):
        out["core_band_bumps"] = lattice_sites(cb["origin_um"], cb["counts"], cb["pitch_um"], cb["rects_um"], cb.get("exclude_um") or [])
    b = dom.get("bumps") or {}
    if is_point(b.get("origin_um")) and b.get("counts") and is_rect(b.get("rect_um")):
        out["bumps"] = lattice_sites(b["origin_um"], b["counts"], b["pitch_um"], [b["rect_um"]], b.get("exclude_um") or [])
    return out


def _prect(plan, name):
    for q in plan["partitions"]:
        if q["name"] == name:
            w, h = plan["partition_types"][q["type"]]["outline_um"]
            x, y = q["origin_um"]
            return [x, y, x + w, y + h]
    return None


def _inside(r, host, tol=1e-3):
    return r[0] >= host[0] - tol and r[1] >= host[1] - tol and r[2] <= host[2] + tol and r[3] <= host[3] + tol


def _bbox(rs):
    return [min(r[0] for r in rs), min(r[1] for r in rs), max(r[2] for r in rs), max(r[3] for r in rs)]


def _io_rects(e):
    return [e["rect_um"]] + list(e.get("bump_exclude_um") or [])


def _io(plan):
    return (plan.get("die") or {}).get("io") or []


def _doms(plan):
    return ((plan.get("die") or {}).get("pg") or {}).get("domains") or []


def seal_phy(plan, base, allow_straddle=()):
    """-> (rc, plan_out or None, report).  rc 0 done, 3 refused, 4 unclassified.
    allow_straddle: hosts a cut passes through (origin kept, outline grown): their rows stay in place, only when every io rect is
    still inside the grown host; reported as straddle_unmoved (COORD ruling)."""
    allow = set(allow_straddle)
    p = copy.deepcopy(plan)
    rep = {"outline_base": base["die"].get("outline_um"), "outline_in": plan["die"].get("outline_um"),
           "moved_io": [], "moved_domains": [], "unclassified": [], "untouched": [], "refused": [], "warnings": [], "checks": [], "straddle_unmoved": [],
           "core_band_sites": {}, "not_handled": _not_handled(plan)}
    org_p = {x["name"]: x["origin_um"] for x in p["partitions"]}
    org_b = {x["name"]: x["origin_um"] for x in base["partitions"]}
    typ_p = {x["name"]: x["type"] for x in p["partitions"]}
    typ_b = {x["name"]: x["type"] for x in base["partitions"]}
    delta = {n: (round(org_p[n][0] - org_b[n][0], 4), round(org_p[n][1] - org_b[n][1], 4)) for n in org_p if n in org_b}
    straddler = set()
    for n in delta:
        sz_p = p["partition_types"][typ_p[n]]["outline_um"]
        sz_b = base["partition_types"][typ_b[n]]["outline_um"]
        if typ_p[n] != typ_b[n] or list(sz_p) != list(sz_b):
            straddler.add(n)
    base_io = {x["name"]: x for x in _io(base)}
    base_dom = {x["name"]: x for x in _doms(base)}
    io_host = {x["name"]: x.get("part") for x in _io(p)}
    # a stale / already-grown base: its io rows must lie in their host partition (check.py die_io rule)
    for be in _io(base):
        host = _prect(base, be.get("part"))
        if host is None or not _inside(be["rect_um"], host):
            rep["refused"].append({"io": be["name"], "why": "BASE row is not inside its host partition %r: the base is not a "
                                   "clean pre-shift plan (already grown / rows never shifted)" % be.get("part")})
    for n in base_io:
        if n not in io_host:
            rep["refused"].append({"io": n, "why": "io entry of BASE missing in PLAN_IN"})
    for n in base_dom:
        if n not in {x["name"] for x in _doms(p)}:
            rep["refused"].append({"domain": n, "why": "domain of BASE missing in PLAN_IN"})
    for bdm in _doms(base):
        hr = [_prect(base, h) for h in {x.get("part") for x in _io(base) if x["name"] in bdm.get("io", [])}]
        if is_rect(bdm.get("rect_um")) and (None in hr or not hr or not _inside(bdm["rect_um"], _bbox(hr))):
            rep["refused"].append({"domain": bdm["name"], "why": "BASE domain rect %s is not inside its host partition(s): the base is not a "
                                   "clean pre-shift plan (already grown / rows never shifted)" % (bdm.get("rect_um"),)})
    io_jobs = {}
    for e in _io(p):
        n = e["name"]
        host = e.get("part")
        d = delta.get(host)
        be = base_io.get(n)
        if be is None or e != be:
            rep["refused"].append({"io": n, "why": "io entry differs from BASE or not in BASE (already shifted? the whole entry is compared)"})
            continue
        if d is None:
            rep["unclassified"].append({"io": n, "why": "host partition %r missing in plan or base" % host})
            continue
        if host in straddler:
            hp_ = _prect(p, host)
            if host in allow and abs(d[0]) < DISP_EPS and abs(d[1]) < DISP_EPS and all(_inside(r, hp_) for r in _io_rects(e)):
                rep["straddle_unmoved"].append({"io": n, "host": host, "host_rect": hp_})
                continue
            rep["unclassified"].append({"io": n, "why": "host %r changed type / outline between BASE and PLAN_IN (straddler: "
                                        "origin kept, partition grown): its rows cannot be classified (--allow-straddle %s keeps them "
                                        "in place when they stay inside the grown host)" % (host, host)})
            continue
        jobs, unknown = _handled(e, IO_HANDLED)
        if unknown:
            rep["unclassified"].append({"io": n, "why": "coordinate keys not handled: %s" % sorted(".".join(map(str, q)) for q in unknown)})
            continue
        if not _shapes_ok(e, jobs):
            rep["unclassified"].append({"io": n, "why": "handled key with an unexpected shape"})
            continue
        if abs(d[0]) < DISP_EPS and abs(d[1]) < DISP_EPS:
            rep["untouched"].append(n)
            continue
        rep["moved_io"].append({"io": n, "host": host, "delta": list(d), "old": e["rect_um"], "new": shift_rect(e["rect_um"], d)})
        io_jobs[n] = (jobs, d)
    dom_jobs = {}
    for dom in _doms(p):
        n = dom["name"]
        bd = base_dom.get(n)
        if bd is None or bd != dom:
            rep["refused"].append({"domain": n, "why": "domain differs from BASE or not in BASE (already shifted? the whole domain is compared)"})
            continue
        hosts = {io_host.get(i) for i in dom.get("io", [])}
        ds = {delta.get(h) for h in hosts}
        if None in ds or len(ds) != 1:
            rep["unclassified"].append({"domain": n, "why": "hosts %s displacements %s" % (sorted(map(str, hosts)), sorted(map(str, ds)))})
            continue
        if hosts & straddler and (hosts & straddler) <= allow and all(abs(c) < DISP_EPS for h in hosts for c in delta[h]) \
                and all(_inside(r, _prect(p, e["part"])) for e in _io(p) if e["name"] in dom.get("io", []) for r in _io_rects(e)):
            rep["straddle_unmoved"].append({"domain": n, "hosts": sorted(hosts & straddler)})
            continue
        if hosts & straddler:
            rep["unclassified"].append({"domain": n, "why": "host %s changed type / outline (straddler)" % sorted(hosts & straddler)})
            continue
        d = next(iter(ds))
        jobs, unknown = _handled(dom, DOMAIN_HANDLED)
        if unknown:
            rep["unclassified"].append({"domain": n, "why": "coordinate keys not handled: %s" % sorted(".".join(map(str, q)) for q in unknown)})
            continue
        if not _shapes_ok(dom, jobs):
            rep["unclassified"].append({"domain": n, "why": "handled key with an unexpected shape"})
            continue
        if abs(d[0]) < DISP_EPS and abs(d[1]) < DISP_EPS:
            rep["untouched"].append(n)
            continue
        for g in dom.get("grid") or []:
            pt = g.get("pitch_um")
            if pt and any(abs(c / pt - round(c / pt)) > 1e-6 for c in d if abs(c) > DISP_EPS):
                rep["warnings"].append({"domain": n, "why": "displacement %s is not a multiple of grid pitch %s (grid offset_um is die frame, not moved)" % (list(d), pt)})
        rep["moved_domains"].append({"domain": n, "delta": list(d), "rects": len(jobs), "phy_macro_old": dom.get("phy_macro_um"),
                                     "phy_macro_new": shift_rect(dom["phy_macro_um"], d) if is_rect(dom.get("phy_macro_um")) else None})
        dom_jobs[n] = (jobs, d)
    if rep["refused"] or rep["unclassified"]:
        return (3 if rep["refused"] else 4), None, rep
    for e in _io(p):
        if e["name"] in io_jobs:
            _apply(e, *io_jobs[e["name"]])
    W, H = p["die"]["outline_um"]
    for dom in _doms(p):
        n = dom["name"]
        before = domain_lattices(dom)
        if n in dom_jobs:
            _apply(dom, *dom_jobs[n])
        after = domain_lattices(dom)
        if before:
            rep["core_band_sites"][n] = {"before": before, "after": after}
        if n in dom_jobs and is_point((dom.get("core_band_bumps") or {}).get("origin_um")):
            cb0, cb1 = {x["name"]: x for x in _doms(plan)}[n]["core_band_bumps"], dom["core_band_bumps"]
            off0 = [round(cb0["origin_um"][i] - cb0["rects_um"][0][i], 4) for i in (0, 1)]
            off1 = [round(cb1["origin_um"][i] - cb1["rects_um"][0][i], 4) for i in (0, 1)]
            rep["checks"].append({"domain": n, "core_band_bumps origin-rect offset before/after": [off0, off1], "unchanged": off0 == off1})
            if off0 != off1:
                rep["refused"].append({"domain": n, "why": "core_band_bumps origin/rect offset changed"})
        if before != after:
            rep["refused"].append({"domain": n, "why": "lattice site count changed %s -> %s" % (before, after)})
    for e in _io(p):
        host = _prect(p, e["part"])
        for r in _io_rects(e):
            if not _inside(r, host):
                rep["unclassified"].append({"io": e["name"], "why": "shifted rect %s is not inside the shifted host %s" % (r, e["part"])})
                break
        if not (-1e-3 <= e["rect_um"][0] and -1e-3 <= e["rect_um"][1] and e["rect_um"][2] <= W + 1e-3 and e["rect_um"][3] <= H + 1e-3):
            rep["refused"].append({"io": e["name"], "why": "result rect outside the die outline %s" % ([W, H],)})
    for dom in _doms(p):
        r_ = dom.get("rect_um")
        if is_rect(r_) and not (-1e-3 <= r_[0] and -1e-3 <= r_[1] and r_[2] <= W + 1e-3 and r_[3] <= H + 1e-3):
            rep["refused"].append({"domain": dom["name"], "why": "result domain rect %s outside the die outline %s" % (r_, [W, H])})
    if rep["refused"]:
        return 3, None, rep
    if rep["unclassified"]:
        return 4, None, rep
    return 0, p, rep


def run_spec(base, new, opts):
    """the rigid_refloor opt-in pass: spec "seal_pass".  base = the plan handed to rigid_refloor, new = its result.
    -> (plan, report); report['blocking'] lists what refused (the plan is then the input, unchanged by that part)."""
    rep = {"blocking": []}
    cur = new
    ro = opts.get("rows")
    if ro is not None and ro is not False:           # {} = defaults
        o = ro if isinstance(ro, dict) else {}
        bo, no = base["die"]["outline_um"], new["die"]["outline_um"]
        dx, dy = float(o.get("dx", no[0] - bo[0])), float(o.get("dy", no[1] - bo[1]))
        tmp = copy.deepcopy(cur)
        tmp["die"]["outline_um"] = list(bo)              # the outline-reset contract: rows see the BASE die
        try:
            cx_, cy_ = [None if o.get(k) is None else float(o[k]) for k in ("cut_x", "cut_y")]
        except (TypeError, ValueError):
            rep["blocking"].append("SEAL-PASS rows: cut_x / cut_y must be numbers, got %r / %r" % (o.get("cut_x"), o.get("cut_y")))
            return cur, rep
        rc, out, r = seal_rows(tmp, dx, dy, cx_, cy_, base_outline=bo)
        rep["rows"] = r
        if rc:
            rep["blocking"].append("SEAL-PASS rows refused: %s" % r["refused"])
        elif abs(out["die"]["outline_um"][0] - no[0]) > EPS or abs(out["die"]["outline_um"][1] - no[1]) > EPS:
            rep["blocking"].append("SEAL-PASS rows: base + (dx, dy) = %s != spec die_outline_um %s" % (out["die"]["outline_um"], no))
        else:
            cur = out
        rep["blocking"] += ["SEAL-PASS rows UNCLASSIFIED ch%d %s" % (u["index"], u["why"]) for u in r.get("unclassified", [])]
    if opts.get("phy"):
        rc, out, r = seal_phy(cur, base, opts.get("allow_straddle") or ())
        rep["phy"] = r
        if rc:
            rep["blocking"] += ["SEAL-PASS phy rc %d: %s" % (rc, x) for x in r["refused"] + r["unclassified"]]
        else:
            cur = out
    return cur, rep


# --------------------------------------------------------------------------------------------------------------------
# CLI

def _print(rep, rc, kind):
    if kind == "rows":
        print(json.dumps({k: (len(v) if isinstance(v, list) and k not in ("before_outline", "after_outline") else v) for k, v in rep.items()}))
        for m in rep.get("moved", []):
            print("  ch%d %s %s -> %s" % (m["index"], m["reason"], m["old"], m["new"]))
        for u in rep.get("unclassified", []):
            print("  UNCLASSIFIED ch%d %s %s" % (u["index"], u["rect_um"], u["why"]))
        return
    print(json.dumps({k: len(v) for k, v in rep.items() if isinstance(v, (list, dict))}), "rc", rc)
    for m in rep["moved_io"]:
        print("  io %s host %s d %s" % (m["io"], m["host"], m["delta"]))
    for m in rep["moved_domains"]:
        print("  pg %s d %s rects %d" % (m["domain"], m["delta"], m["rects"]))
    for k in ("refused", "unclassified", "warnings"):
        for u in rep[k]:
            print("  %s %s" % (k.upper(), u))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("rows")
    r.add_argument("plan_in")
    r.add_argument("plan_out")
    r.add_argument("--dx", type=float, default=0.0)
    r.add_argument("--dy", type=float, default=0.0)
    r.add_argument("--cut-x", type=float, default=None)
    r.add_argument("--cut-y", type=float, default=None)
    r.add_argument("--report")
    r.add_argument("--dry", action="store_true")
    r.add_argument("--base-outline", type=float, nargs=2, default=BASE_OUTLINE, metavar=("W", "H"))
    r.add_argument("--allow-input-outline", action="store_true")
    r.add_argument("--overwrite", action="store_true", help="replace an existing PLAN_OUT (refused rc 3 by default, as in phy)")
    q = sub.add_parser("phy")
    q.add_argument("plan_in")
    q.add_argument("base_plan")
    q.add_argument("plan_out")
    q.add_argument("--report")
    q.add_argument("--dry", action="store_true")
    q.add_argument("--overwrite", action="store_true", help="replace an existing PLAN_OUT (refused rc 3 by default: a stale output must not survive a refused run)")
    q.add_argument("--allow-straddle", default="", help="comma list of host partitions a cut passes through (origin kept, outline grown): rows left unmoved when inside the grown host")
    a = ap.parse_args(argv)
    if Path(a.plan_out).exists() and not a.dry:
        if not a.overwrite:
            print("REFUSED: %s exists (use --overwrite); a stale output must not sit next to a refused run" % a.plan_out, file=sys.stderr)
            return 3
        Path(a.plan_out).unlink()                     # a refused run below must not leave the old output behind
    if a.cmd == "rows":
        plan = json.load(open(a.plan_in))
        rc, out, rep = seal_rows(plan, a.dx, a.dy, a.cut_x, a.cut_y, a.base_outline, a.allow_input_outline)
        if rc:
            print("REFUSED:", rep["refused"], file=sys.stderr)
            return rc
        if not a.dry:
            json.dump(out, open(a.plan_out, "w"))
        if a.report:
            json.dump(rep, open(a.report, "w"), indent=1)
        _print(rep, rc, "rows")
        return 0
    plan, base = json.load(open(a.plan_in)), json.load(open(a.base_plan))
    rc, out, rep = seal_phy(plan, base, {x for x in a.allow_straddle.split(",") if x})
    if rc == 0 and not a.dry:
        json.dump(out, open(a.plan_out, "w"))
    if a.report:
        json.dump(rep, open(a.report, "w"), indent=1)
    _print(rep, rc, "phy")
    return rc


if __name__ == "__main__":
    sys.exit(main())
