#!/usr/bin/env python3
"""Plan row: spread the soft credit-store (clock.soft_reg_banks) FF seats of S81 leaf types so that they make no pile.

  leaf_softcs_row.py row IN OUT REPORT --types RE          re-seat the banks of the matching types in a die plan
  leaf_softcs_row.py kit KIT --plan PLAN --type T          write a row's seats into a generated kit (istations.tcl) before placement

Why: the seats are placed FIRM, so no placement knob can move them; the planned seats stack ~10,000 flops in a 60-70 um column in front
of lane pin faces (PD-AUDIT2, S81 leaf t61; 69 leaf types).  Every bank is re-seated on one shared sparse comb (default 2.16 x 1.08 um
slots: at most 3 x 5 = 15 flops per 5 x 5 um) at the free slots nearest its old centre.  Slots keep off hard cores (plus a pin-face
halo), off the other explicit FF footprints, relay sites and landing rectangles; where there is no x room the search goes on in y by
itself.  Physical only: ids, globs, bit counts and latency are unchanged (the die schedule is derived from the as-built netlist).
"""
import argparse
import heapq
import json
import math
import re
import sys
from pathlib import Path

SITE_X, ROW_Y, CORE_MARGIN = 0.054, 0.27, 4.32
GATE_BIN = 5.7              # station_plan_gate's flop bin
STATION_LIMIT = 36.0        # FAIR-COMB: a bank is re-weighted when its station drift is over this (leaf_resite.DRIFT is 40)


def _boxes_in(obj, key="rect_um"):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == key and isinstance(v, list) and len(v) == 4 and all(isinstance(x, (int, float)) for x in v):
                yield tuple(v)
            else:
                yield from _boxes_in(v, key)
    elif isinstance(obj, list):
        for v in obj:
            yield from _boxes_in(v, key)


def obstacles(t, halo=10.0):
    out = []
    for c in t.get("hard_cores") or []:
        (x, y), (w, h) = c["origin_um"], c["outline_um"]
        out.append((x - halo, y - halo, x + w + halo, y + h + halo))
    for e in t.get("internal_stations") or []:
        cw, ch = e.get("bit_site_cell_um") or e.get("cell_um") or (1.08, 0.27)
        for key in ("bit_sites_um", "face_bit_sites_um"):
            for p in e.get(key) or []:
                if isinstance(p, list) and len(p) == 2 and isinstance(p[0], (int, float)):
                    out.append((p[0], p[1], p[0] + cw, p[1] + ch))
    for p in (t.get("relay_sites") or {}).values():
        out.append((p[0] - 1.0, p[1] - 0.5, p[0] + 2.0, p[1] + 0.8))
    out.extend(_boxes_in(t.get("clock") or {}))
    return out


class Slots:
    """the shared comb: free (i, j) slots of pitch (px, py) from the core origin"""

    def __init__(self, outline, boxes, cell, px, py):
        self.px, self.py = px, py
        self.nx = int((outline[0] - 2 * CORE_MARGIN - cell[0]) // px) + 1
        self.ny = int((outline[1] - 2 * CORE_MARGIN - cell[1]) // py) + 1
        self.used = bytearray(self.nx * self.ny)
        for x0, y0, x1, y1 in boxes:
            i0 = max(0, int(math.floor((x0 - cell[0] - CORE_MARGIN) / px)) + 1)
            i1 = min(self.nx - 1, int(math.ceil((x1 - CORE_MARGIN) / px)) - 1)
            j0 = max(0, int(math.floor((y0 - cell[1] - CORE_MARGIN) / py)) + 1)
            j1 = min(self.ny - 1, int(math.ceil((y1 - CORE_MARGIN) / py)) - 1)
            for j in range(j0, j1 + 1):
                for i in range(i0, i1 + 1):
                    self.used[j * self.nx + i] = 1

    def cap_bins(self, others, cap):
        """--cap: block slots so that no gate bin holds more than `cap` flops, counting the other seated flops of the type"""
        other, mine = {}, {}
        for x, y in others:
            k = (int(x // GATE_BIN), int(y // GATE_BIN))
            other[k] = other.get(k, 0) + 1
        for j in range(self.ny):
            for i in range(self.nx):
                x, y = self.xy(i, j)
                k = (int(x // GATE_BIN), int(y // GATE_BIN))
                if k in other and not self.used[j * self.nx + i]:
                    mine[k] = mine.get(k, 0) + 1
                    if other[k] + mine[k] > cap:
                        self.used[j * self.nx + i] = 1

    def xy(self, i, j):
        return (round(CORE_MARGIN + i * self.px, 3), round(CORE_MARGIN + j * self.py, 3))

    def flood(self, cx, cy):
        """FAIR-COMB: yield the free slots in order of Manhattan distance from (cx, cy), one at a time; the caller marks each slot
        it keeps used at once (a slot another bank took meanwhile is skipped when it is popped)"""
        ci = min(self.nx - 1, max(0, int(round((cx - CORE_MARGIN) / self.px))))
        cj = min(self.ny - 1, max(0, int(round((cy - CORE_MARGIN) / self.py))))
        seen, heap = {(ci, cj)}, [(0.0, ci, cj)]
        while heap:
            _, i, j = heapq.heappop(heap)
            if not self.used[j * self.nx + i]:
                yield i, j
                if not self.used[j * self.nx + i]:       # the caller did not keep it: offer it once more later
                    pass
            for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= a < self.nx and 0 <= b < self.ny and (a, b) not in seen:
                    seen.add((a, b))
                    heapq.heappush(heap, (abs(a - ci) * self.px + abs(b - cj) * self.py, a, b))

    def take(self, cx, cy, n):
        """n free slots in order of Manhattan distance from (cx, cy); None when the block is full"""
        ci = min(self.nx - 1, max(0, int(round((cx - CORE_MARGIN) / self.px))))
        cj = min(self.ny - 1, max(0, int(round((cy - CORE_MARGIN) / self.py))))
        seen, heap, got = {(ci, cj)}, [(0.0, ci, cj)], []
        while heap and len(got) < n:
            _, i, j = heapq.heappop(heap)
            if not self.used[j * self.nx + i]:
                self.used[j * self.nx + i] = 1
                got.append(self.xy(i, j))
            for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= a < self.nx and 0 <= b < self.ny and (a, b) not in seen:
                    seen.add((a, b))
                    heapq.heappush(heap, (abs(a - ci) * self.px + abs(b - cj) * self.py, a, b))
        return got if len(got) == n else None


def densest(points, bin_um=5.0):
    c = {}
    for x, y in points:
        k = (int(x // bin_um), int(y // bin_um))
        c[k] = c.get(k, 0) + 1
    return max(c.values(), default=0)


def other_flops(plan, tn):
    """the seats the station gate counts for this type besides the soft banks (bus ranks, ft slots)"""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import station_plan_gate as G
    t = plan["partition_types"][tn]
    return [q for name, _, nodes, kinds, _ in G.chains(t, G.K.rank_line_cfg(plan.get("budgets"), tn))
            for seat, kind in zip(nodes[1:-1], kinds)
            if kind not in ("face", "banked") and not name.startswith("soft:") for q in seat]


def reseat(t, px=2.16, py=1.08, halo=10.0, fair=False, others=(), cap=0):
    """re-seat the type's soft banks in place -> report dict (or None when the type has none)"""
    banks = (t.get("clock") or {}).get("soft_reg_banks") or []
    if not banks:
        return None
    for v, step in ((px, SITE_X), (py, ROW_Y)):
        if abs(v / step - round(v / step)) > 1e-6:
            raise ValueError("softcs: pitch is not a multiple of the site / row")
    cell = (max(b["bit_site_cell_um"][0] for b in banks), max(b["bit_site_cell_um"][1] for b in banks))
    if px < cell[0] + SITE_X or py < cell[1]:
        raise ValueError("softcs: pitch smaller than the bank cell")
    old = [p for b in banks for p in b["bit_sites_um"]]
    boxes = obstacles(t, halo)
    slots = Slots(t["outline_um"], boxes, cell, px, py)
    if cap:
        slots.cap_bins(others, cap)
    far = total = 0.0
    if fair:
        # FAIR-COMB (PLACE-S81-LEAF 12-10): the greedy pass gives the first bank the whole nearest ring, so later banks of a pile are
        # pushed far from their station (centroid drift > 40 um = bank_stale).  Here every bank takes `weight` slots per round from its
        # own nearest-first flood (weight 1 first), so the banks of a pile grow evenly around their old centres.  fair=N > 1: up to N-1
        # more passes; a bank whose station drift (leaf_resite.bank_drift) is over STATION_LIMIT after a pass gets 2 more slots per round in the next (seating such banks first was measured worse: t72 13 / t36 10 stale vs 2 / 3).
        orig = {b["id"]: [list(p) for p in b["bit_sites_um"]] for b in banks}
        order_b = sorted(banks, key=lambda b: (-len(b["bit_sites_um"]), b["id"]))
        weight = {b["id"]: 1 for b in banks}
        base_used = bytes(slots.used)
        rep = None
        for it in range(max(1, int(fair))):
            slots.used = bytearray(base_used)
            fl, got, cen = {}, {}, {}
            for b in order_b:
                s0 = orig[b["id"]]
                cen[b["id"]] = (sum(p[0] for p in s0) / len(s0), sum(p[1] for p in s0) / len(s0))
                fl[b["id"]] = slots.flood(*cen[b["id"]])
                got[b["id"]] = []
            todo = list(order_b)
            while todo:
                nxt = []
                for b in todo:
                    for _ in range(weight[b["id"]]):
                        if len(got[b["id"]]) >= len(orig[b["id"]]):
                            break
                        for i, j in fl[b["id"]]:
                            slots.used[j * slots.nx + i] = 1
                            got[b["id"]].append(slots.xy(i, j))
                            break
                        else:
                            raise ValueError("softcs: no free slot left for bank " + b["id"])
                    if len(got[b["id"]]) < len(orig[b["id"]]):
                        nxt.append(b)
                todo = nxt
            far = total = shift = 0.0
            for b in order_b:
                s0 = orig[b["id"]]
                order = sorted(range(len(s0)), key=lambda k: (s0[k][0], s0[k][1]))
                new = [None] * len(s0)
                for k, q in zip(order, sorted(got[b["id"]])):
                    new[k] = [q[0], q[1]]
                d = [abs(a[0] - o[0]) + abs(a[1] - o[1]) for a, o in zip(new, s0)]
                far, total = max(far, max(d)), total + sum(d)
                ncx, ncy = sum(p[0] for p in new) / len(new), sum(p[1] for p in new) / len(new)
                shift = max(shift, abs(ncx - cen[b["id"]][0]) + abs(ncy - cen[b["id"]][1]))
                b["bit_sites_um"] = new
            newall = [p for b in banks for p in b["bit_sites_um"]]
            rep = dict(banks=len(banks), flops=len(newall), max_per_5um_bin_before=densest(old), max_per_5um_bin_after=densest(newall),
                       mean_move_um=round(total / len(newall), 1), max_move_um=round(far, 1), max_centroid_shift_um=round(shift, 1),
                       pitch_um=[px, py], halo_um=halo, fair=int(fair), passes=it + 1)
            if int(fair) <= 1:
                break
            try:
                import leaf_resite as LRS
                drift = LRS.bank_drift(t)
            except Exception as e:      # noqa: BLE001 - no station model available: one pass only
                rep["note"] = "no station drift (%s)" % type(e).__name__
                break
            bad = [k for k, v in drift.items() if v > STATION_LIMIT]
            rep["stale_after_pass"] = len(bad)
            if not bad:
                break
            for k in bad:
                weight[k] = weight[k] + 2
        return rep
    for b in sorted(banks, key=lambda b: (-len(b["bit_sites_um"]), b["id"])):
        s = b["bit_sites_um"]
        cx, cy = sum(p[0] for p in s) / len(s), sum(p[1] for p in s) / len(s)
        got = slots.take(cx, cy, len(s))
        if got is None:
            raise ValueError("softcs: no free slot left for bank " + b["id"])
        # keep the bit order: the k-th seat of the old column order takes the k-th of the new one
        order = sorted(range(len(s)), key=lambda k: (s[k][0], s[k][1]))
        new = [None] * len(s)
        for k, q in zip(order, sorted(got)):
            new[k] = [q[0], q[1]]
        d = [abs(a[0] - o[0]) + abs(a[1] - o[1]) for a, o in zip(new, s)]
        far, total = max(far, max(d)), total + sum(d)
        b["bit_sites_um"] = new
    new = [p for b in banks for p in b["bit_sites_um"]]
    return dict(banks=len(banks), flops=len(new), max_per_5um_bin_before=densest(old), max_per_5um_bin_after=densest(new),
                mean_move_um=round(total / len(new), 1), max_move_um=round(far, 1), pitch_um=[px, py], halo_um=halo)


def kit_rewrite(kit, t):
    """replace the is_soft_cs_banks line of kit/istations.tcl with the type's seats (same ids, same counts)"""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import soft_cs_placement
    path = Path(kit) / "istations.tcl"
    lines = path.read_text().split("\n")
    idx = [i for i, l in enumerate(lines) if l.startswith("is_soft_cs_banks {{")]
    if len(idx) != 1:
        raise ValueError("softcs: kit has %d is_soft_cs_banks calls" % len(idx))
    banks = {b["id"]: b for b in t["clock"]["soft_reg_banks"]}
    seen = []

    def sub(m):
        b = banks.get(m[1])
        if b is None:
            raise ValueError("softcs: kit bank not in the plan: " + m[1])
        if len(m[3].split("} {")) != len(b["bit_sites_um"]):
            raise ValueError("softcs: seat count differs for " + m[1])
        seen.append(m[1])
        return "{{%s} {%s} {%s} " % (m[1], m[2], " ".join("{%.9g %.9g}" % tuple(p) for p in b["bit_sites_um"]))

    lines[idx[0]] = re.sub(r"\{\{([^{}]+)\} \{([^{}]+)\} \{((?:\{[0-9.]+ [0-9.]+\} ?)+)\} ", sub, lines[idx[0]])
    if len(seen) != len(banks):
        raise ValueError("softcs: rewrote %d of %d banks" % (len(seen), len(banks)))
    st = path.stat()
    path.unlink()          # kits hardlink: never write through
    path.write_text("\n".join(lines))
    import os
    os.utime(path, (st.st_atime, st.st_mtime))
    return len(seen)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("row")
    r.add_argument("inp")
    r.add_argument("out")
    r.add_argument("report")
    r.add_argument("--types", required=True)
    k = sub.add_parser("kit")
    k.add_argument("kit")
    k.add_argument("--plan", required=True)
    k.add_argument("--type", required=True)
    for p in (r, k):
        p.add_argument("--x-pitch", type=float, default=2.16)
        p.add_argument("--y-pitch", type=float, default=1.08)
        p.add_argument("--halo", type=float, default=10.0)
        p.add_argument("--fair", type=int, default=0, nargs="?", const=1, help="round-robin comb (every bank grows evenly around its own centre); N > 1 = up to N passes, banks over the station limit get more slots per round")
        p.add_argument("--cap", type=int, default=0, help="most flops per 5.7 um station-gate bin, counting bus ranks and ft slots (0 = off)")
    a = ap.parse_args(argv)
    if a.cmd == "kit":
        plan = json.loads(Path(a.plan).read_text())
        t = plan["partition_types"][a.type]
        rep = reseat(t, a.x_pitch, a.y_pitch, a.halo, a.fair, other_flops(plan, a.type) if a.cap else (), a.cap)
        if rep is None:
            print("softcs", a.type, "no soft banks")
            return 0
        rep["kit_banks"] = kit_rewrite(a.kit, t)
        print("softcs", a.type, json.dumps(rep))
        return 0
    plan = json.loads(Path(a.inp).read_text())
    out = {}
    for name, t in plan["partition_types"].items():
        if re.search(a.types, name):
            rep = reseat(t, a.x_pitch, a.y_pitch, a.halo, a.fair, other_flops(plan, name) if a.cap else (), a.cap)
            if rep:
                out[name] = rep
    if not out:
        raise SystemExit("softcs: no matching type has soft banks")
    Path(a.out).write_text(json.dumps(plan, indent=1) + "\n")
    Path(a.report).write_text(json.dumps(out, indent=1) + "\n")
    print("softcs row:", len(out), "types; worst bin after", max(v["max_per_5um_bin_after"] for v in out.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
