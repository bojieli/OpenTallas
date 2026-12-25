#!/usr/bin/env python3
"""C5 LINEAGE, PLAN-SPECIFIC one-off (KV-AREA-C1 12-09, pushed from the private gate dir so the publishable arm runs from main): rows_kv_istcheck.py PLAN_IN PLAN_OUT REPORT [--allow FILE] [--reach 405]   (KV-AREA-C1; LAST row of the chain; changes nothing)
Counts the in-block station-chain hops (internal_stations: from_um -> regs_um -> to_um, Manhattan) over the reach, per type, into the
report and the gate log, so a clean G0 is never read without it.  Exit non-zero unless every type is 0 or named in --allow
(lines "type max_count  # reason").
Also counts, for all types: internal_stations whose bit_sites_um count differs from regs_um (fails if any), ft_slots that
ft_bit_sites.validate_slot refuses (fails if any; --tools DIR), and bit-site groups whose centre is nearer another stage's
register than their own (order; reported)."""
import argparse, json, sys
from pathlib import Path


def over(raw, reach):
    out = {}
    for tn, t in raw["partition_types"].items():
        d = []
        for s in t.get("internal_stations") or []:
            pts = [p for p in [s.get("from_um")] + list(s.get("regs_um") or []) + [s.get("to_um")] if p]
            d += [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(pts, pts[1:])]
        d = [x for x in d if x > reach + 1e-6]
        if d:
            out[tn] = dict(hops=len(d), worst_um=round(max(d), 1))
    return out


def bit_checks(raw, tools):
    man = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1])
    count, order, slot_bad = {}, {}, {}
    FB = None
    if tools:
        sys.path.insert(0, str(tools))
        import ft_bit_sites as FB
    for tn, t in raw["partition_types"].items():
        for key in ("internal_stations", "ft_slots"):
            for e in t.get(key) or []:
                b, regs = e.get("bit_sites_um"), e.get("regs_um")
                if key == "ft_slots" and FB is not None:
                    try:
                        FB.validate_slot(e)
                    except Exception as ex:  # noqa: BLE001
                        slot_bad.setdefault(tn, str(ex)[:120])
                if not b or not regs:
                    continue
                if key == "internal_stations" and len(b) != len(regs):
                    count[tn] = count.get(tn, 0) + 1
                    continue
                off = len(regs) - len(b)                  # ft slots list internal stages only (stations - 1)
                if off < 0:
                    continue
                for j, stage in enumerate(b):
                    c = [sum(p[0] for p in stage) / len(stage), sum(p[1] for p in stage) / len(stage)]
                    if man(c, regs[j + off]) > min(man(c, r) for r in regs) + 20.0:
                        order[tn] = order.get(tn, 0) + 1
                        break
    return count, order, slot_bad


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan_in"); ap.add_argument("plan_out"); ap.add_argument("report")
    ap.add_argument("--allow"); ap.add_argument("--tools"); ap.add_argument("--reach", type=float, default=405.0)
    a = ap.parse_args(argv)
    text = Path(a.plan_in).read_text()
    got = over(json.loads(text), a.reach)
    allow = {}
    if a.allow:
        for line in Path(a.allow).read_text().splitlines():
            f = line.split("#")[0].split()
            if f:
                allow[f[0]] = int(f[1])
    bad = {t: v for t, v in got.items() if v["hops"] > allow.get(t, 0)}
    total = sum(v["hops"] for v in got.values())
    bcount, border, slot_bad = bit_checks(json.loads(text), a.tools)
    bad.update({"bit_count:" + k: v for k, v in bcount.items()})
    bad.update({"ft_slot:" + k: v for k, v in slot_bad.items()})
    print("KV_BITCHECK internal_stations count mismatch %d %s | ft_slots refused %d %s | order suspects %d chains in %d types %s"
          % (sum(bcount.values()), json.dumps(bcount)[:300], len(slot_bad), json.dumps(slot_bad)[:300], sum(border.values()), len(border),
             json.dumps(border)[:300]), flush=True)
    Path(a.plan_out).write_text(text)
    Path(a.report).write_text(json.dumps(dict(station_hops_over_reach=total, types=got, allowed=allow, not_allowed=bad, violations=sorted(bad), bit_count_mismatch=bcount, ft_slots_refused=slot_bad, bit_order_suspects=border,
                                              intended_drops=[], tap_types=[]), indent=1) + "\n")
    print("KV_ISTCHECK station hops over %g um: %d in %d types; not allowed %d %s | all: %s"
          % (a.reach, total, len(got), len(bad), json.dumps(bad)[:600], json.dumps({t: v["hops"] for t, v in got.items()})[:900]), flush=True)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
