#!/usr/bin/env python3
"""C5 LINEAGE, PLAN-SPECIFIC one-off (KV-AREA-C1 12-09, pushed from the private gate dir so the publishable arm runs from main): rows_kv_spotcheck.py PLAN_IN PLAN_OUT REPORT [--allow FILE]   (KV-AREA-C1, COORD 12-08; changes nothing)
Per type: die clock / reset spots reserved inside the block (clock.reserved_sites_um[].stack_um rects, clock.die_islands_um, die reset
relay rects reset.die_relays[].rect_um through the instance) that overlap a hard core or a placed macro body (landing macros are hard
cores).  Overlaps with soft landing BANDS are counted separately and do not fail (every reserved stack of the plan of record lies in one).
Exit non-zero unless every type is 0 or named in --allow ("type max_count # reason").  --count PLAN... prints counts only."""
import argparse, json, sys
from pathlib import Path


def bodies(t):
    out = []
    for key, tag in (("hard_cores", "core"), ("contents", "macro")):
        for c in t.get(key) or []:
            o, s = c.get("origin_um"), c.get("outline_um")
            if o and s:
                out.append((o[0], o[1], o[0] + s[0], o[1] + s[1], tag))
    for b in (((t.get("clock") or {}).get("landing_contract") or {}).get("bands") or {}).values():
        r = b.get("rect_um") if isinstance(b, dict) else None
        if r:
            out.append((r[0], r[1], r[2], r[3], "landing"))
    return out


def hits(r, bx):
    return [t for a, b, c, d, t in bx if r[0] < c - 1e-3 and a < r[2] - 1e-3 and r[1] < d - 1e-3 and b < r[3] - 1e-3]


def die_relay_rects(raw):
    rel = (raw.get("reset") or {}).get("die_relays") or {}
    rows = rel.values() if isinstance(rel, dict) else rel
    out = []

    def walk(o):
        if isinstance(o, dict):
            r = o.get("rect_um")
            if r and len(r) == 4:
                out.append(r)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(list(rows))
    return out


def count(raw):
    pt = raw["partition_types"]
    relays = die_relay_rects(raw)
    inside = {}
    for p in raw["partitions"]:
        t = pt[p["type"]]
        w, h = t["outline_um"]
        x0, y0 = p["origin_um"]
        o = p.get("orient", "R0")
        for r in relays:
            a, b, c, d = r[0] - x0, r[1] - y0, r[2] - x0, r[3] - y0
            if c <= 0 or d <= 0 or a >= w or b >= h:
                continue
            if o in ("MY", "R180"):
                a, c = w - c, w - a
            if o in ("MX", "R180"):
                b, d = h - d, h - b
            inside.setdefault(p["type"], []).append([a, b, c, d])
    res = {}
    for tn, t in pt.items():
        ck = t.get("clock") or {}
        bx = bodies(t)
        spots = {"stack": [r for s in ck.get("reserved_sites_um") or [] if isinstance(s, dict) for r in s.get("stack_um") or []],
                 "island": list(ck.get("die_islands_um") or []), "die_relay": inside.get(tn, [])}
        c = {}
        for k, L in spots.items():
            n = [hits(r, bx) for r in L]
            band = sum("landing" in h for h in n)
            if band:
                c[k + "_on_band"] = band
            bad = [h for h in n if "core" in h or "macro" in h]
            if bad:
                c[k] = len(bad)
                for tag in ("core", "macro"):
                    m = sum(tag in h for h in bad)
                    if m:
                        c[k + "_on_" + tag] = m
            c[k + "_total"] = len(L)
        c["overlapping"] = sum(c.get(k, 0) for k in spots)
        res[tn] = c
    return res


def summary(res):
    bad = {t: c["overlapping"] for t, c in res.items() if c["overlapping"]}
    on = {k: sum(c.get(k, 0) for c in res.values()) for k in ("stack", "island", "die_relay", "stack_on_band", "island_on_band")}
    return bad, on


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+"); ap.add_argument("--allow"); ap.add_argument("--count", action="store_true"); ap.add_argument("--write-allow")
    a = ap.parse_args(argv)
    if a.write_allow:
        bad, _ = summary(count(json.loads(Path(a.paths[0]).read_text())))
        Path(a.write_allow).write_text("".join("%s %d   # inherited: same count on %s\n" % (t, n, Path(a.paths[0]).name) for t, n in sorted(bad.items())))
        print("KV_SPOTCHECK allow-list", len(bad), "types", sum(bad.values()), "spots")
        return 0
    if a.count:
        for f in a.paths:
            bad, on = summary(count(json.loads(Path(f).read_text())))
            print("KV_SPOTCHECK", Path(f).name, "overlapping spots", sum(bad.values()), "in", len(bad), "types", on, "| worst", sorted(bad.items(), key=lambda z: -z[1])[:6])
        return 0
    pin, pout, report = a.paths[:3]
    text = Path(pin).read_text()
    res = count(json.loads(text))
    bad, on = summary(res)
    allow = {}
    if a.allow:
        for line in Path(a.allow).read_text().splitlines():
            f = line.split("#")[0].split()
            if f:
                allow[f[0]] = int(f[1])
    over = {t: n for t, n in bad.items() if n > allow.get(t, 0)}
    Path(pout).write_text(text)
    Path(report).write_text(json.dumps(dict(per_type=res, overlapping=bad, kinds=on, allowed=allow, not_allowed=over, violations=sorted(over),
                                            intended_drops=[], tap_types=[]), indent=1) + "\n")
    print("KV_SPOTCHECK overlapping spots %d in %d types %s | not allowed %d %s" % (sum(bad.values()), len(bad), on, len(over), json.dumps(over)[:700]), flush=True)
    return 1 if over else 0


if __name__ == "__main__":
    sys.exit(main())
