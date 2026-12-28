#!/usr/bin/env python3
"""CLKPIN-MOVES 12-26 (KV-HUB-HGI, DIE-KV): how far the tools move a forwarded / PHY-edge clock input (clock.edge_clocks) away from the place the plan names, and
whether the two clock pins of a lane face each other across the seam.

moves()  one row per edge clock input: planned = tap_um of the plan FILE (P.raw), placed = the pin io.tcl gets (gen_phys.edge_clock_pins: after the plan loader's
         landing_contract.separate_pins and after the free-track snap).  The kit record (budget.json clock.edge_clocks) carries both.
         > WARN_UM: warning.  > STOP_UM: the kit is not generated, because the neighbour's clock wire ends at the planned place.
lanes()  report only: clock and start pins of every die port paired BY LANE (fclk_out_<src bus> with fclk_in_<dst bus>, cland_fstart_* likewise), with the distance along
         the seam.  The nearest output is not always the right one, so pins are never paired by distance.

  clock_input_pins.py PLAN.json [--lanes OUT.tsv] [--moves OUT.tsv]"""
import argparse
import json
import sys

WARN_UM, STOP_UM = 0.5, 10.0
PAIRS = (("clock", "fclk_out_", "fclk_in_"), ("start", "cland_fstart_out_", "cland_fstart_in_"))


def moves(P, tn):
    """[{port, planned, placed, move_um}] of the edge clock inputs of type tn; move_um = the larger of the two axes"""
    import gen_phys
    raw = {e["port"]: e["tap_um"] for e in (((P.raw["partition_types"].get(tn) or {}).get("clock") or {}).get("edge_clocks") or [])}
    out = []
    for port, x, y, _m in gen_phys.edge_clock_pins(P, tn):
        q = raw.get(port)
        if q is None:                      # an input a loader step added: there is no place in the plan file to compare with
            q = next(e["tap_um"] for e in P.types[tn]["clock"]["edge_clocks"] if e["port"] == port)
        out.append(dict(port=port, planned=[float(q[0]), float(q[1])], placed=[x, y], move_um=round(max(abs(x - q[0]), abs(y - q[1])), 4)))
    return out


def gate(P, tn, say=None):
    """moves() of the type for the kit record; prints the warnings and raises ValueError above STOP_UM"""
    say = say or (lambda s: print(s, file=sys.stderr))
    rows = moves(P, tn)
    txt = lambda r: f"{r['port']} planned {r['planned'][0]:g},{r['planned'][1]:g} placed {r['placed'][0]:g},{r['placed'][1]:g} ({r['move_um']:g} um)"
    bad = [r for r in rows if r["move_um"] > STOP_UM]
    for r in rows:
        if WARN_UM < r["move_um"] <= STOP_UM:
            say(f"CLOCK-PIN-MOVE WARNING {tn}: {txt(r)}")
    if bad:
        raise ValueError(f"{tn}: clock input more than {STOP_UM:g} um from its place in the plan, the neighbour's clock wire would miss it: " + "; ".join(map(txt, bad)))
    return rows


def _die(raw, part, xy):
    w, h = raw["partition_types"][part["type"]]["outline_um"][:2]
    o, (x, y) = part.get("orient", "R0"), xy
    if o not in ("R0", "MX", "MY", "R180"):
        raise ValueError(f"{part['name']}: orientation {o}")
    return part["origin_um"][0] + (w - x if o in ("MY", "R180") else x), part["origin_um"][1] + (h - y if o in ("MX", "R180") else y)


def lanes(P):
    """-> (rows, counts): one row per die port and pin kind that has both pins, with the distance along the seam between the pins the kits place"""
    import gen_phys
    import landing_contract as LC
    raw, parts = P.raw, {p["name"]: p for p in P.raw["partitions"]}
    pins = {}
    for tn in {p["type"] for p in parts.values()}:
        d = {}
        for p in (((P.types[tn].get("clock") or {}).get("landing_contract") or {}).get("pins") or []):
            if p.get("layer") and p.get("xy_um"):
                d[p["name"]] = LC._placed_pin(P, P.types[tn], p, tn=tn)[1]
        d.update({n: (x, y) for n, x, y, _m in gen_phys.edge_clock_pins(P, tn)})
        pins[tn] = d
    rows, n, seen = [], dict(pairs=0, one_side_only=0, no_pins=0), set()
    for port in raw.get("ports") or []:
        s, d = port["src"], port["dst"]
        k = (s["part"], s["bus"], d["part"], d["bus"])
        if s["part"] not in parts or d["part"] not in parts or k in seen:
            continue
        seen.add(k)
        for kind, o, i in PAIRS:
            a, b = pins[parts[s["part"]]["type"]].get(o + s["bus"]), pins[parts[d["part"]]["type"]].get(i + d["bus"])
            if a is None or b is None:
                n["no_pins" if a is None and b is None else "one_side_only"] += 1
                continue
            A, B = _die(raw, parts[s["part"]], a), _die(raw, parts[d["part"]], b)
            ax = 0 if str(port.get("face", ""))[:1] in ("N", "S") else 1
            n["pairs"] += 1
            rows.append(dict(kind=kind, src=s["part"], out=o + s["bus"], dst=d["part"], inp=i + d["bus"], along_um=round(abs(A[ax] - B[ax]), 4),
                             across_um=round(abs(A[1 - ax] - B[1 - ax]), 4)))
    rows.sort(key=lambda r: (-r["along_um"], r["src"], r["out"]))
    return rows, n


def _tsv(path, rows, cols):
    with open(path, "w") as f:
        f.write("\t".join(cols) + "\n")
        for r in rows:
            f.write("\t".join(str(r[c]) for c in cols) + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan"); ap.add_argument("--lanes"); ap.add_argument("--moves")
    a = ap.parse_args(argv)
    import schema as S
    P = S.Plan(json.load(open(a.plan)), a.plan)
    mv = [dict(type=tn, **r) for tn in sorted(P.types) for r in moves(P, tn)]
    mv.sort(key=lambda r: (-r["move_um"], r["type"], r["port"]))
    ln, n = lanes(P)
    if a.moves:
        _tsv(a.moves, mv, ("type", "port", "planned", "placed", "move_um"))
    if a.lanes:
        _tsv(a.lanes, ln, ("kind", "src", "out", "dst", "inp", "along_um", "across_um"))
    over = lambda v: sum(r["move_um"] > v for r in mv)
    print(f"CLOCK-PIN-MOVES {len(mv)} clock inputs, {over(WARN_UM)} moved > {WARN_UM} um, {over(STOP_UM)} > {STOP_UM} um"
          + (f"; largest {mv[0]['type']}.{mv[0]['port']} {mv[0]['move_um']} um" if mv else ""))
    print(f"CLOCK-PIN-LANES (report only) {n['pairs']} pairs, {sum(r['along_um'] > WARN_UM for r in ln)} more than {WARN_UM} um apart along the seam, "
          f"{n['one_side_only']} with a pin on one side only" + (f"; largest {ln[0]['src']}.{ln[0]['out']} - {ln[0]['dst']}.{ln[0]['inp']} {ln[0]['along_um']} um" if ln else ""))
    return 1 if over(STOP_UM) else 0


if __name__ == "__main__":
    sys.exit(main())
