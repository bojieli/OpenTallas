#!/usr/bin/env python3
"""rows_kv_stretch_ist.py PLAN_IN PLAN_OUT REPORT [--types RE] [--reach 395]   (KV-AREA SYS-IO 12-08)

The x-only die stretch maps every internal_stations point but adds no station to a chain: a hop that crosses an inserted street
becomes longer than the reach (kv3_sys_c: 43 hops up to 1,482 um).  A chain whose bit_sites_um and regs_um
counts already differ is not touched and is listed in skipped_bit_site_mismatch.  This row puts evenly spaced ranks on every such hop of the
selected types (default kv3_sys_c).  The same count is added on every chain that crosses the same street (equal hop -> equal
count), so signals that cross together stay aligned.  Plan lane fixed_cycles and the latency table follow; no pin, outline,
macro or window moves."""
import argparse
import copy
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

REACH = 405.0
OFF_MACRO = 20.0


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def boxes(t):
    return [(c["origin_um"][0] - OFF_MACRO, c["origin_um"][1] - OFF_MACRO,
             c["origin_um"][0] + c["outline_um"][0] + OFF_MACRO, c["origin_um"][1] + c["outline_um"][1] + OFF_MACRO)
            for c in (t.get("contents") or []) + (t.get("hard_cores") or []) if c.get("origin_um") and c.get("outline_um")]


def legal(p, bx, outline):
    """nearest point (moved in y only first, then x) that is off every macro box and inside the outline"""
    ok = lambda q: 2 <= q[0] <= outline[0] - 2 and 2 <= q[1] <= outline[1] - 2 and \
        not any(a < q[0] < c and b < q[1] < d for a, b, c, d in bx)
    if ok(p):
        return p
    for r in range(5, 800, 5):
        for q in ((p[0], p[1] + r), (p[0], p[1] - r), (p[0] + r, p[1]), (p[0] - r, p[1])):
            if ok(q):
                return q
    raise ValueError(f"no legal station site near {p}")


def refit(entry, t, reach):
    """-> number of ranks added to this chain (regs_um and bit_sites_um edited in place)"""
    head = [entry["from_um"]] if entry.get("from_um") else []
    tail = [entry["to_um"]] if entry.get("to_um") else []
    regs = [list(r) for r in entry.get("regs_um") or []]
    pts = head + regs + tail
    bx, bits = boxes(t), entry.get("bit_sites_um")
    new_regs, new_bits, added = [], [], 0
    for i, p in enumerate(pts):
        j = i - len(head)                         # index into regs, when p is a station
        if i:
            q = pts[i - 1]
            hop = man(q, p)
            if hop > REACH:
                # evenly spaced ranks; a site pushed off a macro lengthens its hops, so add ranks until every hop fits
                for n in range(math.ceil(hop / reach) - 1, math.ceil(hop / reach) + 3):
                    seg = [legal((q[0] + k / (n + 1) * (p[0] - q[0]), q[1] + k / (n + 1) * (p[1] - q[1])), bx, t["outline_um"])
                           for k in range(1, n + 1)]
                    if all(man(u, v) <= REACH for u, v in zip([q] + seg, seg + [p])):
                        break
                for c in seg:
                    new_regs.append([round(c[0], 3), round(c[1], 3)])
                    if bits is not None:          # per-bit exact sites: shift the nearer station's bit sites by the same offset
                        ref = j if 0 <= j < len(regs) else max(0, min(len(regs) - 1, j - 1))
                        dx, dy = c[0] - regs[ref][0], c[1] - regs[ref][1]
                        new_bits.append([[round(s[0] + dx, 3), round(s[1] + dy, 3)] for s in bits[ref]])
                    added += 1
        if 0 <= j < len(regs):
            new_regs.append(regs[j])
            if bits is not None:
                new_bits.append(bits[j])
    if added:
        entry["regs_um"] = new_regs
        if bits is not None:
            entry["bit_sites_um"] = new_bits
        entry["note"] = (entry.get("note") or "") + f" | KV-STRETCH-IST: +{added} station(s) across the stretched street"
    return added


def max_hop(entry):
    pts = [p for p in [entry.get("from_um"), *(entry.get("regs_um") or []), entry.get("to_um")] if p]
    return max((man(a, b) for a, b in zip(pts, pts[1:])), default=0.0)


def apply(raw, select, reach=395.0):
    types = raw["partition_types"]
    sel = sorted(t for t in types if re.search(select, t))
    if not sel:
        raise ValueError(f"no type matches {select!r}")
    if any("KV-STRETCH-IST" in (e.get("note") or "") for t in sel for e in types[t].get("internal_stations") or []):
        raise ValueError("row applied twice")
    added, rows, skipped = {}, [], []
    for tn in sel:
        t = types[tn]
        for e in t.get("internal_stations") or []:
            if not e.get("conn", "").startswith("bus:"):
                continue
            before = max_hop(e)
            bank = e.get("bit_sites_um")
            if bank is not None and len(bank) != len(e.get("regs_um") or []):
                # an earlier row changed regs_um and not the per-bit sites: which bank belongs to which station is unknown, so the
                # chain is left exactly as it came (bind refuses it either way) and is listed for its owner
                if before > REACH:
                    skipped.append(dict(type=tn, bus=e["conn"][4:], regs=len(e["regs_um"]), bit_site_stages=len(bank),
                                        hop=round(before)))
                continue
            n = refit(e, t, reach)
            if not n:
                continue
            bus = e["conn"][4:]
            if (tn, bus) in added and added[tn, bus] != n:
                raise ValueError(f"{tn} {bus}: two chains of one bus need unequal additions {added[tn, bus]} / {n}")
            added[tn, bus] = n
            rows.append(dict(type=tn, bus=bus, added=n, stations=len(e["regs_um"]), hop_before=round(before),
                             hop_after=round(max_hop(e)), bits=e.get("bits")))
    parts = {p["name"]: p for p in raw["partitions"]}
    per_port = {}
    for port in raw["ports"]:
        s, d = parts.get(port["src"].get("part")), parts.get(port["dst"].get("part"))
        per_port[port["id"]] = (added.get((s["type"], port["src"]["bus"]), 0) if s else 0) + \
            (added.get((d["type"], port["dst"]["bus"]), 0) if d else 0)
    lat = (raw.get("latency") or {}).get("lanes") or {}
    lanes = []
    for lane in raw["lanes"]:
        vals = {per_port.get(p, 0) for p in lane.get("ports", [])}
        if vals <= {0}:
            continue
        k = max(vals)
        lane["fixed_cycles"] = int(lane.get("fixed_cycles", 0)) + k
        row = lat.get(lane["id"])
        if row:
            for key in ("cycles", "fixed", "natural"):
                if key in row:
                    row[key] += k
        lanes.append(dict(lane=lane["id"], added=k, unequal=len(vals) > 1))
    left = [(tn, e["conn"], round(max_hop(e))) for tn in sel for e in types[tn].get("internal_stations") or []
            if max_hop(e) > REACH]
    return raw, dict(row="KV-STRETCH-IST", types=sel, chains=len(rows), ranks_added=sum(r["added"] for r in rows),
                     added_hist=dict(Counter(r["added"] for r in rows)), over_reach_after=left, skipped_bit_site_mismatch=skipped, rows=rows, lanes=lanes,
                     pins_moved=0, outlines_changed=0)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan_in"), ap.add_argument("plan_out"), ap.add_argument("report")
    ap.add_argument("--types", default=r"^kv3_sys_c$"), ap.add_argument("--reach", type=float, default=395.0)
    a = ap.parse_args(argv)
    if Path(a.plan_out).resolve() == Path(a.plan_in).resolve():
        raise SystemExit("PLAN_OUT must differ from PLAN_IN")
    base = json.loads(Path(a.plan_in).read_text())
    raw, rep = apply(copy.deepcopy(base), a.types, a.reach)
    sys.path.insert(0, str(Path.cwd() / "tools" / "die_plan"))
    import rigid_refloor as RR
    import schema as SC
    mine = {k: dict(v) for k, v in raw["latency"]["lanes"].items()}
    raw["latency"]["lanes"] = copy.deepcopy(base["latency"]["lanes"])
    cyc = RR.relatency(raw, SC.Plan(copy.deepcopy(base)))
    rep["relatency"] = dict(lanes_changed=len(cyc), differ_from_increment=sorted(
        k for k, v in raw["latency"]["lanes"].items() if v.get("cycles") != mine.get(k, {}).get("cycles")))
    Path(a.plan_out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    print("KV_STRETCH_IST", json.dumps({k: v for k, v in rep.items() if k not in ("rows", "lanes")}), "lanes", len(rep["lanes"]))


if __name__ == "__main__":
    main()
