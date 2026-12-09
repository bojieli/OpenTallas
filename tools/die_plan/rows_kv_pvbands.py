#!/usr/bin/env python3
"""rows_kv_pvbands.py PLAN_IN PLAN_OUT REPORT [--types T,..] [--limit 405]   (KV-AREA-PVTILE 12-08)

Soft landing bands of the side-by-side PV types stand at their port face.  A ring's entry has no register before it, so the band must
be within --limit of its entry pin (collector_local_sources pin_xy_um), measured to the band's FAR corner (the contract's own
max_pin_to_band_hop_um).  A band over the limit moves to the legal place with the smallest such hop (same size; a band too long for the limit is reshaped
compact, and cut to 7 x its ring reserve only where the same area cannot meet the limit): off every macro
(landing_band_core), off the other bands, off the pair -> join register seats and the plan's fixed registers.  Rings that a hard
landing macro implements are the side-by-side row's own.  Both copies of the band record (landing_contract.bands and
collector_local_sources[].band) move together.  Every ring left over the limit is listed with the reason; rc 1 then (the plan is
still written).  Also reported per type: ft rings whose band is now over the limit from the first station after the ring."""
import argparse
import json
import math
import sys
from pathlib import Path

import rows_kv_pvjoinlink as J
import rows_kv_pvside as PV

STEP = 4.32
MX, MY = 8.64, 17.28          # band inset from the outline, as composed


def far_hop(r, p):
    return max(abs(x - p[0]) for x in (r[0], r[2])) + max(abs(y - p[1]) for y in (r[1], r[3]))


def near_hop(r, p):
    return max(r[0] - p[0], p[0] - r[2], 0.0) + max(r[1] - p[1], p[1] - r[3], 0.0)


def hit(a, b, gap=0.0):
    return a[0] < b[2] + gap and b[0] - gap < a[2] and a[1] < b[3] + gap and b[1] - gap < a[3]


PIN_HALO = 1.0


def pin_sites(t):
    """every die pin site of the type's landing contract (clock / ctl pins of every ring) and the entry point of every feed-through slot"""
    c = (t.get("clock") or {}).get("landing_contract") or {}
    pts = [tuple(q["xy_um"]) for q in c.get("pins") or [] if q.get("xy_um")]
    pts += [tuple(s["pin_xy_um"]) for s in c.get("collector_local_sources") or [] if s.get("pin_xy_um")]
    pts += [tuple(f["regs_um"][0]) for f in t.get("ft_slots") or [] if f.get("regs_um")]
    return sorted(set(pts))


def pin_hits(t, rect=None):
    """bands (name -> pin sites) that contain or touch a pin site (within PIN_HALO): a ring placed over its own pins makes the kit's
    landing placement fall back to a column fill over the whole band (PLACE-KV-PV 12-09, 3 h hang)"""
    c = (t.get("clock") or {}).get("landing_contract") or {}
    pts = pin_sites(t)
    out = {}
    macros = {h["inst"][3:] for h in t.get("hard_cores") or [] if h["inst"].startswith("cl_")}
    for name, b in (c.get("bands") or {}).items():
        r = b.get("rect_um")
        if not r or name in macros:               # a ring implemented by a hard landing macro has its pins on the macro's own edge
            continue
        hit_ = [p for p in pts if r[0] - PIN_HALO <= p[0] <= r[2] + PIN_HALO and r[1] - PIN_HALO <= p[1] <= r[3] + PIN_HALO]
        if hit_:
            out[name] = hit_[:4]
    return out


def fixed_points(t):
    """[x0, y0, x1, y1] of the plan-fixed registers: feed-through bit sites, station registers, relay sites"""
    out = []
    for f in t.get("ft_slots") or []:
        cw, ch = (f.get("bit_site_cell_um") or [1.404, 0.27])[:2]
        for st in f.get("bit_sites_um") or []:
            if st and isinstance(st[0], list):
                out.append((min(q[0] for q in st), min(q[1] for q in st), max(q[0] for q in st) + cw, max(q[1] for q in st) + ch))
        for q in (f.get("regs_um") or [])[1:]:
            out.append((q[0] - 0.7, q[1] - 0.2, q[0] + 0.7, q[1] + 0.2))
    for s in t.get("internal_stations") or []:
        for q in s.get("regs_um") or []:
            if isinstance(q, list) and len(q) >= 2:
                out.append((q[0] - 0.7, q[1] - 0.2, q[0] + 0.7, q[1] + 0.2))
    return out


_OFFS = []


def offsets():
    if not _OFFS:
        n = int(700 / (2 * STEP))
        _OFFS.extend(sorted(((i * 2 * STEP, j * 2 * STEP) for i in range(-n, n + 1) for j in range(-n, n + 1)),
                            key=lambda o: (abs(o[0]) + abs(o[1]), o)))
    return _OFFS


class Grid:
    """rects bucketed in 108 um cells, for overlap queries"""
    C = 108.0

    def __init__(self, rects):
        self.rects, self.cells = list(rects), {}
        for r in self.rects:
            for i in range(int(r[0] // self.C), int(r[2] // self.C) + 1):
                for j in range(int(r[1] // self.C), int(r[3] // self.C) + 1):
                    self.cells.setdefault((i, j), []).append(r)

    def hits(self, q):
        for i in range(int(q[0] // self.C), int(q[2] // self.C) + 1):
            for j in range(int(q[1] // self.C), int(q[3] // self.C) + 1):
                for r in self.cells.get((i, j), ()):
                    if hit(q, r):
                        return True
        return False


def place(w, h, pin, size, boxes, others, soft, nxt=None):
    """lower-left of the legal w x h band: smallest far-corner hop to pin, for a feed-through ring the smallest of the worse of that
    hop and the hop on to the first station (nxt).  boxes and others are never overlapped; soft obstacles are dropped only when no
    place clear of them exists.  -> (rect or None, soft obstacles overlapped)"""
    W, H = size
    if w > W - 2 * MX or h > H - 2 * MY:
        return None, False
    aim = pin if nxt is None else ((pin[0] + nxt[0]) / 2, (pin[1] + nxt[1]) / 2)
    ideal = (min(max(aim[0] - w / 2, MX), W - MX - w), min(max(aim[1] - h / 2, MY), H - MY - h))
    hard = Grid([(a - 0.54, b - 0.54, c + 0.54, d + 0.54) for a, b, c, d in boxes] + list(others))
    for avoid in (Grid(soft), Grid([])):
        best, stop = None, None
        for dx, dy in offsets():
            if stop is not None and abs(dx) + abs(dy) > stop:
                break
            x, y = ideal[0] + dx, ideal[1] + dy
            if x < MX or y < MY or x + w > W - MX or y + h > H - MY:
                continue
            q = (x, y, x + w, y + h)
            if hard.hits(q) or avoid.hits(q):
                continue
            d = far_hop(q, pin)
            score = (d if nxt is None else max(d, near_hop(q, nxt)), d)
            if best is None:
                stop = abs(dx) + abs(dy) + 120.0
            if best is None or score < best[0]:
                best = (score, q)
        if best:
            return best[1], not avoid.rects and bool(soft)
    return None, False


MAX_ASPECT = 8.0     # reshaped bands: long side <= 8 x short side (the composer's own vport rings run 3 to 10; a 1,097 x 112 slab is 9.8 and
                     # spans every pin of its face, so the pin faces it must reach across are covered; 8 keeps rings compact and legal)
MIN_USE = 2.0        # a reshaped band keeps >= 2 x its mapped ring reserve (composer band_use_max 0.5), or its old area when that was smaller


def aspect(r):
    return max((r[2] - r[0]) / (r[3] - r[1]), (r[3] - r[1]) / (r[2] - r[0]))


def shapes(b, limit, keep=True):
    """(w, h, why) to try for a band: as composed; then compact shapes of the same area; then, only where those cannot meet the limit,
    areas cut toward MIN_USE x the mapped reserve (never below it, never above the old area).  All reshaped bands: aspect <= MAX_ASPECT"""
    q = b["rect_um"]
    w, h = q[2] - q[0], q[3] - q[1]
    if keep:
        yield w, h, None
    area, res = w * h, float(b.get("area_reserve_um2") or 0)
    floor = min(area, MIN_USE * res) if res else area
    areas = [(area, "reshaped")]
    for m in (7.0, 4.0, MIN_USE):
        if res and m * res < area and m * res >= floor:
            areas.append((m * res, "area cut to %g x reserve" % m))
    for a, why in areas:
        for k in (1.0, 0.75, 0.55, 1.35, 0.4, 1.8):
            nh = max(MY, STEP * math.ceil((a / 2) ** 0.5 * k / STEP))
            nw = a / nh
            if nw / nh > MAX_ASPECT or nh / nw > MAX_ASPECT:
                continue
            yield nw, nh, why


def move_type(t, limit, seats=()):
    """-> record {rings, over_before, moved, reshaped, left: [(name, hop, reason)], soft_overlap, ft_ring_to_first_station_over}"""
    c = (t.get("clock") or {}).get("landing_contract") or {}
    bands = c.get("bands") or {}
    src = {s["name"]: s for s in c.get("collector_local_sources") or []}
    macros = {h["inst"][3:] for h in t.get("hard_cores") or [] if h["inst"].startswith("cl_")}
    boxes = [tuple(b) for b in PV.physical_boxes(t)]
    soft = [(x - 0.5, y - 0.5, x + 0.5, y + 0.5) for x, y in seats] + fixed_points(t)
    pinbox = [(x - PIN_HALO, y - PIN_HALO, x + PIN_HALO, y + PIN_HALO) for x, y in pin_sites(t)]
    on_pins = pin_hits(t)
    slab = {n for n, b in bands.items() if n not in macros and b.get("rect_um") and aspect(b["rect_um"]) > MAX_ASPECT + 1e-9}
    first = {str(f.get("name")) + "_i": f["regs_um"][1] for f in t.get("ft_slots") or [] if len(f.get("regs_um") or []) > 1}
    rec = dict(rings=0, over_before=0, moved=0, reshaped=[], left=[], soft_overlap=[], pin_overlap_before=len(on_pins),
               slabs_before=sorted(slab))
    todo = []
    for name, b in bands.items():
        s = src.get(name) or {}
        if name in macros or not b.get("rect_um"):
            continue
        if not s.get("pin_xy_um"):          # a monitor band: no ring entry pin; only its aspect is judged, around its own centre
            if name in slab:
                r0 = b["rect_um"]
                s = {"pin_xy_um": [(r0[0] + r0[2]) / 2, (r0[1] + r0[3]) / 2]}
                src[name] = dict(s, band=b, nopin=True)
                todo.append((0.0, name))
            continue
        rec["rings"] += 1
        d = far_hop(b["rect_um"], s["pin_xy_um"])
        ex = near_hop(b["rect_um"], first[name]) if name in first else 0.0
        if d > limit:
            rec["over_before"] += 1
        if d > limit or ex > limit or name in on_pins or name in slab:
            todo.append((d, name))
    for d, name in sorted(todo, reverse=True):
        b, pin = bands[name], src[name]["pin_xy_um"]
        nxt = first.get(name)
        old_ex = near_hop(b["rect_um"], nxt) if nxt else 0.0
        others = [tuple(o["rect_um"]) for n, o in bands.items() if n != name and o.get("rect_um") and n not in macros] + pinbox
        best = None                       # ((entry over, worse of entry / exit), rect, soft, why)
        for w, h, why in shapes(b, limit, keep=name not in slab):
            q, over_soft = place(w, h, pin, t["outline_um"], boxes, others, soft, nxt)
            if q is None:
                continue
            new = far_hop(q, pin)
            key = (max(new, limit), max(new, near_hop(q, nxt) if nxt else 0.0))
            if best is None or key < best[0]:
                best = (key, q, over_soft, why)
            if key[0] <= limit and key[1] <= limit:
                break
        if best is None or (best[0] >= (max(d, limit), max(d, old_ex)) and name not in on_pins and name not in slab):
            if d > limit or name in on_pins or name in slab:
                rec["left"].append((name, round(d, 1), "no legal place nearer than the present one" if name not in on_pins and name not in slab
                                    else "band holds pin site(s) %s and no legal place off them" % (on_pins[name][:2],)))
            continue
        _key, q, over_soft, why = best
        new = far_hop(q, pin)
        q = [round(v, 4) for v in q]
        for holder in (b, (src[name].get("band") or {})):
            if holder:
                holder["rect_um"] = list(q)
                if not src[name].get("nopin"):
                    holder["max_pin_to_band_hop_um"] = round(new, 3)
        rec["moved"] += 1
        if why:
            rec["reshaped"].append((name, why, [round(q[2] - q[0], 1), round(q[3] - q[1], 1)]))
        if over_soft:
            rec["soft_overlap"].append(name)
        if new > limit and not src[name].get("nopin"):
            rec["left"].append((name, round(new, 1), "nearest legal place"))
    rec["slabs_after"] = sorted(n for n, b in bands.items() if n not in macros and b.get("rect_um") and aspect(b["rect_um"]) > MAX_ASPECT + 1e-9)
    for n in rec["slabs_after"]:
        if not any(x[0] == n for x in rec["left"]):
            rec["left"].append((n, 0.0, "band aspect %.1f > %g" % (aspect(bands[n]["rect_um"]), MAX_ASPECT)))
    rec["pin_overlap_after"] = sorted(pin_hits(t))
    for n in rec["pin_overlap_after"]:
        if not any(x[0] == n for x in rec["left"]):
            rec["left"].append((n, 0.0, "band still holds a pin site"))
    rec["ft_ring_to_first_station_over"] = [(n, round(near_hop(bands[n]["rect_um"], q), 1)) for n, q in first.items()
                                            if n in bands and n not in macros and bands[n].get("rect_um")
                                            and near_hop(bands[n]["rect_um"], q) > limit]
    return rec


def join_seats(t, pins, d):
    """seat points of the pair -> join ranks (corner legs of rows_kv_pvjoinlink's check)"""
    boxes = PV.physical_boxes(t)
    out = []
    for h in t.get("hard_cores") or []:
        if J.JOIN not in h.get("module", ""):
            continue
        g = h["inst"].split("_g")[1].split("_")[0]
        jp = pins(h["inst"])
        for k in range(4):
            pp = pins(f"pvg{g}_p{k}")
            src = sorted(q for b, v in pp.items() if b.endswith("__ts") for q in v)
            dst = sorted(jp.get(f"ts{k}") or [])
            for i in range(0, len(dst), 4):
                a, b = src[i * len(src) // len(dst)], dst[i]
                out += [J.seat((a[0] + (b[0] - a[0]) * r / (d + 1), a[1] + (b[1] - a[1]) * r / (d + 1)), boxes) for r in range(1, d + 1)]
    return out


def main(argv=None):
    import os
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan_in"), ap.add_argument("plan_out"), ap.add_argument("report")
    ap.add_argument("--types")
    ap.add_argument("--plan-dir", help="directory of the files referenced beside the plan (pins files); default: PLAN_IN's")
    ap.add_argument("--repo", default=os.environ.get("OT_REPO_ROOT", "."))
    ap.add_argument("--tools", help="die_plan tools directory (default: this file's directory)")
    ap.add_argument("--limit", type=float, default=405.0)
    a = ap.parse_args(argv)
    if Path(a.plan_in).resolve() == Path(a.plan_out).resolve():
        raise SystemExit("PLAN_OUT must differ from PLAN_IN")
    sys.path.insert(0, str(Path(a.tools or Path(__file__).resolve().parent)))
    here = Path(a.plan_dir or Path(a.plan_in).resolve().parent).resolve()
    plan = json.loads(Path(a.plan_in).read_text())
    types = a.types.split(",") if a.types else [n for n, t in plan["partition_types"].items()
                                                if n.startswith("kv3_pv") and ((t.get("clock") or {}).get("landing_contract") or {}).get("bands")]
    miss = sorted({h["pins_file"] for n in types for h in plan["partition_types"][n].get("hard_cores") or []
                   if h.get("pins_file") and (J.JOIN in h.get("module", "") or h.get("module") == "kv3_pv_pair")
                   and not (here / h["pins_file"]).is_file()})
    if miss or not types:
        raise SystemExit(f"PVBANDS: no side-by-side type or pins file(s) missing under {here} (give --plan-dir): {miss}")
    import route_supply as RS
    RS.REF_DIRS[:] = [str(here)]
    repo = Path(a.repo).resolve()
    d = J.depth(plan)
    rep = {}
    for tn in types:
        t = plan["partition_types"][tn]
        H = {h["inst"]: h for h in t["hard_cores"]}

        def pins(inst, H=H):
            by = {}
            for bus, x, y in RS.core_pins(H[inst], here.parent, repo):
                by.setdefault(bus, []).append((x, y))
            if not by:
                raise SystemExit(f"PVBANDS: {tn} {inst}: no pins read")
            return by
        rep[tn] = move_type(t, a.limit, join_seats(t, pins, d))
        r = rep[tn]
        print("PVBANDS", tn, "rings", r["rings"], "over", r["over_before"], "moved", r["moved"], "left", len(r["left"]),
              "soft", len(r["soft_overlap"]), "ft-exit-over", len(r["ft_ring_to_first_station_over"]), flush=True)
    left = {n: r["left"] for n, r in rep.items() if r["left"]}
    Path(a.plan_out).write_text(json.dumps(plan, separators=(",", ":")) + "\n")
    Path(a.report).write_text(json.dumps(dict(row="KV-PV-BANDS", limit_um=a.limit, types=rep, left=left), indent=1) + "\n")
    print("PVBANDS types", len(rep), "rings", sum(r["rings"] for r in rep.values()), "over before",
          sum(r["over_before"] for r in rep.values()), "moved", sum(r["moved"] for r in rep.values()),
          "left over", sum(len(v) for v in left.values()), flush=True)
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main())
