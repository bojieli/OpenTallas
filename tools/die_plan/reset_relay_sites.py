#!/usr/bin/env python3
"""reset_relay_sites.py -- die reset / START relay stages on FREE BAY SITES for every wavefront leg over the hop reach.

Problem (DIE-QC2 12-22, plan da186eba837d with the 126 counted views): the reset wavefront follows the bound die top, and
two consumers (native59, tt_ctlm) then take coll_f4.rst_o_1 / rst_o_2 over 822 um against a 405 um hop.  The plan form
for such a leg exists (reset.die_relays {child: {parent, site, sites_um}}: registered ot_dp_rrelay stages, reset and
START ride the same stages, wf_plan prices +1 release cycle per stage), but reset_tree.plan_die_relays seats the stages
on the L path against hard boxes only.  Inside counted blocks a stage needs a real free site.

This tool
  1. lists EVERY wavefront leg (parent rst_o site -> child reset pin) and names those over the hop reach;
  2. seats the relay stages of each such leg on sites that are free in the type's bay map (ot_clock_bay_map/1), legal for
     die cells (die_trial.SiteMap), off the plan's START provider stages and off each other; every segment
     <= hop - margin when planned and <= hop when checked on the final sites;
  3. balances the depth: legs that leave the same parent get the same number of stages (two consumers fed by the two
     outputs of one collector stay released in the same cycle), and reports every part whose release cycle moves;
  4. writes the manifest (sites, depth, release before / after) and, with --plan-out, the plan with reset.die_relays set:
     the form die_trial route-netlist / kit read.  The solved parent and its output number are never changed.

  reset_relay_sites.py PLAN --bay-maps DIR --out DIR [--views DIR] [--bound-top TOP.sv] [--plan-out PLAN.json]
"""
import argparse
import bisect
import collections
import json
import math
import sys
from pathlib import Path

SPOT_W_UM, SPOT_H_UM = 4.32, 0.27       # one stage = the reset relay and the START relay side by side (2 x 2.16 um)
SEARCH_UM = 150.0                       # how far from its place on the L path a stage may be seated
STAGE_CLEAR_UM = 2.16                   # distance kept to a START provider stage / another relay stage


class RelayError(ValueError):
    pass


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def along_l(a, b, t):
    """point at Manhattan distance t from a on the L path a -> b (x leg first, as reset_tree._along_l)"""
    dx = abs(b[0] - a[0])
    if t <= dx:
        return (a[0] + math.copysign(t, b[0] - a[0]), a[1])
    return (b[0], a[1] + math.copysign(min(t - dx, abs(b[1] - a[1])), b[1] - a[1]))


def window_free(bay_map, x, y, width_nm):
    """True when the row y of a bay map (type frame, nm) is free over [x, x + width_nm]: every legal body position
    from x to x + width - body lies in ONE free range (BayMap.rows[y] = (orient, [[a, b], ...], starts))"""
    row = bay_map.rows.get(y)
    if row is None:
        return False
    _o, ranges, starts = row
    k = bisect.bisect_right(starts, x) - 1
    if k < 0:
        return False
    a, b = ranges[k]
    return (x - a) % bay_map.site == 0 and x + max(0, width_nm - bay_map.body[0]) <= b


def stages_needed(d, hop, step):
    """fewest stages for a leg of d um planned at `step` per segment (0 when the leg is within the hop)"""
    return 0 if d <= hop + 1e-6 else max(1, math.ceil(d / step - 1e-9) - 1)


def balance(legs):
    """{child: n} -> the same n (the largest) for every child of one parent part.  legs: {child: (parent, n)}"""
    top = collections.defaultdict(int)
    for _c, (q, n) in legs.items():
        top[q] = max(top[q], n)
    return {c: top[q] for c, (q, _n) in legs.items()}


def chain_sites(a, b, n, step, find, extra=0.0):
    """n stage sites a -> b: stage i is seated by find(target, ok) near its place on the L path, where ok(c) holds the
    segment from the previous site and the rest of the leg within `step` (+ extra) each.  None when a stage has no site."""
    L = man(a, b)
    out, prev = [], a
    for i in range(1, n + 1):
        left = n + 1 - i
        lim = step + extra

        def ok(c, prev=prev, left=left, lim=lim):
            return man(prev, c) <= lim + 1e-6 and man(c, b) <= left * lim + 1e-6
        c = find(along_l(a, b, L * i / (n + 1)), ok)
        if c is None:
            return None
        out.append(c)
        prev = c
    return out


def segments(a, sites, b):
    ch = [a] + list(sites) + [b]
    return [round(man(u, v), 3) for u, v in zip(ch, ch[1:])]


class Sites:
    """free relay spots of a die: bay maps per type (lazily loaded), SiteMap legality, taken rectangles"""

    def __init__(self, P, bay_dir, legal, keep_maps=8, load=None):
        self.P, self.dir, self.legal, self.keep = P, Path(bay_dir), legal, keep_maps
        self.maps, self.seen, self.taken = {}, {}, []
        self.load = load
        self.rects = collections.defaultdict(list)
        for pn, p in P.parts.items():
            w, h = P.types[p["type"]]["outline_um"]
            ox, oy = p["origin_um"]
            r = (ox, oy, ox + w, oy + h)
            for i in range(int(r[0] // 500), int(r[2] // 500) + 1):
                for j in range(int(r[1] // 500), int(r[3] // 500) + 1):
                    self.rects[i, j].append((pn, p["type"], r))

    def part_at(self, xy):
        for name, ty, r in self.rects.get((int(xy[0] // 500), int(xy[1] // 500)), ()):
            if r[0] <= xy[0] < r[2] and r[1] <= xy[1] < r[3]:
                return name, ty
        return None, None

    def bay_map(self, ty):
        if ty not in self.maps:
            f = self.dir / f"{ty}.json.gz"
            live = [k for k, v in self.maps.items() if v is not None]
            if len(live) >= self.keep and f.is_file():
                del self.maps[live[0]]
            if f.is_file():
                if self.load is None:
                    import clock_free_bays as CFB
                    self.load = lambda path: CFB.BayMap(CFB.load_json(str(path)), str(path))
                self.maps[ty] = self.load(f)
            else:
                self.maps[ty] = None
            self.seen[ty] = self.maps[ty] is not None
        return self.maps[ty]

    def take(self, rect):
        self.taken.append(tuple(rect))

    def clear(self, rect):
        g = STAGE_CLEAR_UM
        return not any(rect[0] < q[2] + g and q[0] < rect[2] + g and rect[1] < q[3] + g and q[1] < rect[3] + g
                       for q in self.taken)

    def spot(self, name, x, y):
        """die rect and centre of the relay spot whose type-frame lower-left is (x, y) nm in part `name`"""
        a = self.P.to_die(name, (x / 1000, y / 1000))
        b = self.P.to_die(name, ((x + SPOT_W_UM * 1000) / 1000, (y + SPOT_H_UM * 1000) / 1000))
        r = (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))
        return r, (round((r[0] + r[2]) / 2, 4), round((r[1] + r[3]) / 2, 4))

    def find(self, target, ok, search=SEARCH_UM):
        """the free spot nearest to `target` (die um) whose centre passes ok(): -> centre or None.  Looked for in the
        part under the target and, ring by ring, in the parts around it; a part without a bay map offers nothing."""
        best = None
        tried = set()
        for q in ring_points(target, search):
            name, ty = self.part_at(q)
            if name is None or name in tried:
                continue
            tried.add(name)
            m = self.bay_map(ty)
            if m is None:
                continue
            tx, ty_ = self.P.to_type(name, target)
            hit = {}

            def accept(x, y, name=name, m=m):
                if not window_free(m, x, y, int(round(SPOT_W_UM * 1000))):
                    return False
                r, c = self.spot(name, x, y)
                if not ok(c) or not self.clear(r):
                    return False
                if self.legal and not all(self.legal(p) for p in ((r[0], r[1]), (r[2], r[3]), (r[0], r[3]), (r[2], r[1]))):
                    return False
                hit[(x, y)] = (r, c)
                return True
            p = m.nearest(round(tx * 1000 - SPOT_W_UM * 500), round(ty_ * 1000 - SPOT_H_UM * 500), accept=accept,
                          max_um=search)
            if p is not None:
                r, c = hit[p]
                d = man(c, target)
                if best is None or d < best[0]:
                    best = (d, c, r, name, ty)
        if best is None:
            return None
        self.take(best[2])
        self.last = dict(part=best[3], type=best[4], rect_um=[round(v, 4) for v in best[2]], moved_um=round(best[0], 2))
        return best[1]


def ring_points(p, r_max, step=50.0):
    """p, then points around it out to r_max (to find the neighbouring parts of a target)"""
    yield p
    r = step
    while r <= r_max + 1e-9:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (.5, .5), (-.5, .5), (.5, -.5), (-.5, -.5)):
            yield (p[0] + r * dx, p[1] + r * dy)
        r += step


def all_legs(P, RT, sol):
    """every wavefront leg: [dict(part, parent, site, source, a, b, hop_um)] longest first"""
    rows = []
    for p, pr in sol["parent"].items():
        if pr is None:
            continue
        a, b = RT.wf_hop_ends(P, p, sol)
        k = sol["outs"][P.parts[pr[0]]["type"]].index(pr[1])
        rows.append(dict(part=p, type=P.parts[p]["type"], parent=pr[0], site=pr[1], source=f"{pr[0]}.rst_o_{k}",
                         a=[round(v, 4) for v in a], b=[round(v, 4) for v in b], hop_um=round(man(a, b), 3)))
    rows.sort(key=lambda r: (-r["hop_um"], r["part"]))
    return rows


def plan_legs(legs, hop, margin, sites, log=print):
    """seat the stages of every leg over `hop` -> (decl {child: {parent, site, sites_um}}, rows).  RelayError when a
    leg has no chain of free sites with up to 3 stages more than the fewest."""
    step = hop - margin
    over = [r for r in legs if r["hop_um"] > hop + 1e-6]
    want = balance({r["part"]: (r["parent"], stages_needed(r["hop_um"], hop, step)) for r in over})
    decl, rows = {}, []
    for q in sorted({r["parent"] for r in over}):
        group = [r for r in over if r["parent"] == q]
        n0 = max(want[r["part"]] for r in group)
        for n in range(n0, n0 + 4):
            mark = len(sites.taken)
            got = {}
            for r in sorted(group, key=lambda r: r["part"]):
                info = []

                def find(target, ok, info=info):
                    c = sites.find(target, ok)
                    if c is not None:
                        info.append(sites.last)
                    return c
                ch = chain_sites(tuple(r["a"]), tuple(r["b"]), n, step, find)
                if ch is None:
                    break
                got[r["part"]] = (ch, info)
            if len(got) == len(group):
                break
            del sites.taken[mark:]                      # this depth does not fit every leg of the parent: all again, one deeper
            log(f"parent {q}: no free chain with {n} stages for every leg, trying {n + 1}")
        else:
            raise RelayError(f"no chain of free relay sites for the legs of {q} ({[r['part'] for r in group]}) with "
                             f"{n0}..{n0 + 3} stages")
        for r in group:
            ch, info = got[r["part"]]
            seg = segments(tuple(r["a"]), ch, tuple(r["b"]))
            if max(seg) > hop + 1e-6:
                raise RelayError(f"{r['part']}: segment {max(seg)} um over the hop {hop} on the final sites")
            decl[r["part"]] = dict(parent=r["parent"], site=r["site"], sites_um=[list(c) for c in ch])
            rows.append(dict(part=r["part"], type=r["type"], parent=r["parent"], source=r["source"], direct_hop_um=r["hop_um"],
                             stages=len(ch), fewest_stages=stages_needed(r["hop_um"], hop, step), segments_um=seg,
                             max_segment_um=max(seg),
                             sites=[dict(stage=i + 1, xy_um=list(c), **inf) for i, (c, inf) in enumerate(zip(ch, info))]))
    return decl, rows


def run(a):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import schema as S
    import die_trial as DT
    import reset_tree as RT
    path = Path(a.plan)
    raw = S.load(path)
    P = S.Plan(raw, path)
    counted = {}
    if a.views:
        if not hasattr(DT, "install_counted_views"):
            raise RelayError("--views needs a die_trial with install_counted_views (PR #670)")
        view_ok, _refused = DT.closed_view_candidates(P, a.views)
        counted = DT.install_counted_views(P, view_ok, a.bound_top)
    old = dict(P.reset.get("die_relays") or {})
    P.reset["die_relays"] = {}                               # the legs as the solve gives them, no stage declared
    sol = RT.wf_solve(P)
    hop = RT.hop_um(P)
    legs = all_legs(P, RT, sol)
    over = [r for r in legs if r["hop_um"] > hop + 1e-6]
    print(f"legs {len(legs)}, over the {hop:g} um hop: {len(over)}", flush=True)
    for r in over:
        print(f"  OVER {r['part']} ({r['type']}) <- {r['source']}  {r['hop_um']} um", flush=True)
    W0 = RT.wf_plan(P)
    sites = Sites(P, a.bay_maps, DT.SiteMap(P).legal)
    prov = (((raw.get("clock") or {}).get("landing_network") or {}).get("start_tree") or {}).get("provider") or {}
    for n in prov.get("nodes", []):                          # START provider stages hold their sites
        sites.take(n["rect_um"])
    decl, rows = plan_legs(legs, hop, a.margin_um, sites)
    P.reset["die_relays"] = decl
    P.__dict__.get("_reset_tree_cache", {}).pop("wf_plan", None)
    W1 = RT.wf_plan(P)                                       # refuses a declaration that does not match the solve
    moved = {p: [W0["parts"][p]["release"], W1["parts"][p]["release"]] for p in W1["parts"]
             if W1["parts"][p]["release"] != W0["parts"][p]["release"]}
    bound_relays = None
    if a.bound_top:
        txt = Path(a.bound_top).read_text()
        bound_relays = {r["part"]: txt.count(f"u_rstw_rl_{''.join(c if c.isalnum() or c == '_' else '_' for c in r['part'])}_")
                        for r in rows}
    doc = dict(schema="ot_reset_relay_sites/1", plan=str(path), plan_form="reset.die_relays {child: {parent, site, sites_um}}",
               hop_um=hop, margin_um=a.margin_um, spot_um=[SPOT_W_UM, SPOT_H_UM], legs=len(legs),
               legs_over_hop=[{k: r[k] for k in ("part", "type", "source", "hop_um")} for r in over],
               longest_legs=[{k: r[k] for k in ("part", "source", "hop_um")} for r in legs[:10]],
               counted_view_types=len(counted), relay_legs=rows, die_relays=decl, die_relays_before=old,
               stages_total=sum(r["stages"] for r in rows),
               before=dict(unreachable=W0["unreachable"], max_release=W0["max_release"], long_hops=len(W0["long_hops"])),
               after=dict(unreachable=W1["unreachable"], max_release=W1["max_release"], long_hops=len(W1["long_hops"]),
                          max_die_hop_um=W1["max_die_hop_um"]),
               release_moved={p: dict(before=v[0], after=v[1], added=v[1] - v[0]) for p, v in sorted(moved.items())},
               bound_top_relay_stages=bound_relays, bay_maps_read=sorted(t for t, v in sites.seen.items() if v),
               types_without_bay_map=sorted(t for t, v in sites.seen.items() if not v),
               not_checked="die clock tree cells of the kit (not built yet) may want the same bays; the relay flops' clock "
                           "and PDN are a separate physical gate (reset_route.relay_lef)")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "reset_relay_sites.json").write_text(json.dumps(doc, indent=1) + "\n")
    if a.plan_out:
        raw.setdefault("reset", {})["die_relays"] = decl
        Path(a.plan_out).write_text(json.dumps(raw))
    for r in rows:
        print(f"RELAY {r['part']} <- {r['source']}: {r['direct_hop_um']} um -> {r['stages']} stages, segments {r['segments_um']}",
              flush=True)
        for s in r["sites"]:
            print(f"   stage {s['stage']} at {s['xy_um']} in {s['part']} ({s['type']}), {s['moved_um']} um from the path", flush=True)
    print(json.dumps(dict(after=doc["after"], release_moved=doc["release_moved"], bound_top_relay_stages=bound_relays)), flush=True)
    return 1 if W1["unreachable"] or W1["long_hops"] else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--bay-maps", required=True, help="directory of <type>.json.gz bay maps (ot_clock_bay_map/1)")
    ap.add_argument("--views", help="closed views of the kit (counted blocks): the wavefront uses their real reset outputs")
    ap.add_argument("--bound-top", help="bound die top: the wavefront follows its reset sources (with --views)")
    ap.add_argument("--margin-um", type=float, default=25.0, help="planning slack under the hop (reset_tree.MARGIN_UM)")
    ap.add_argument("--plan-out", help="write the plan with reset.die_relays set")
    ap.add_argument("--out", required=True)
    return run(ap.parse_args(argv))


if __name__ == "__main__":
    raise SystemExit(main())
