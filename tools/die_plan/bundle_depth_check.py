#!/usr/bin/env python3
"""BUNDLE-DEPTH (COORD 11-20, FABLE-FIX-S81-SLICEC): the ports of one valid / data bundle carry ONE relay depth.

plan_j3b / D8i gave dsdv_slice_c1x_C t9 / t10 xr.eg_v D1, eg_c D1, eg_d D2 and dsdv_slice_iq_C t1 cap.cfg_d D1, cfg_v D2:
the 810-um step fell between the pins of one bundle, so the data landed one cycle after its valid.  The strict bind and
LATCHECK both passed it (LATCHECK prices die lanes, not type-internal core-to-core links).  relay_depth.py (main 1889edd4e1e)
now aligns the bundles it generates; this check stops any plan row set that still splits one.

Rule: partition_types[T].relay_depth rows of one (inst, side) whose ports share a stem and end in a bundle suffix
(<stem>_v / _d / _c / _a / _m / _s / _sv / _si: valid, data, control, address, mask, select, the xrt / egg port families)
must carry one D (the largest D over the bit runs of a port).  An unequal set is a FUNCTIONAL error at bind --strict.
Limit of check(): a port with NO row (D 0) next to a port with a row is not visible in the plan alone.

PAIR-DEPTH 12-25 (S81 gunit__t1: g_d D1 with g_v at 0): check_bound() reads the bound RTL too, so it sees ports WITHOUT a row.
Per (source core, sink core) every traced port bit must carry the same ADDED cycles, except the streams that relay_depth.py names
in PAIR_STREAMS and its fixed-latency read loops.  Added cycles: the u_y_xd_* stages on the path when the bound text carries any,
else the plan's rows (a bind from before the rows).  Stages of the unit RTL itself are never counted: they are its design.
Signals of different source cores with different added cycles at one sink are listed as joins: this tool cannot tell whether the
sink uses them together, so they need reading.  A type whose cores or paths could not be traced is `unchecked`, never clean.

    python3 -I bundle_depth_check.py PLAN.json                                       (exit 1 on any unequal bundle)
    python3 -I bundle_depth_check.py PLAN.json --bound DIR [--repo R] [--types RE] [--out REPORT.json]
                                                    (exit 1 on any unequal pair, 3 when a type could not be checked)
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

BUNDLE_PORT = re.compile(r"^(?P<stem>.+?)_(?P<sfx>v|d|c|a|m|s|sv|si)$")


def check(plan):
    """-> list of error strings, one per unequal bundle"""
    errors = []
    for tn, t in sorted((plan.get("partition_types") or {}).items()):
        groups = defaultdict(dict)
        for r in t.get("relay_depth") or []:
            m = BUNDLE_PORT.match(str(r.get("port", "")))
            if not m:
                continue
            key = (r.get("inst"), r.get("side", "source"), m["stem"])
            groups[key][r["port"]] = max(groups[key].get(r["port"], 0), int(r.get("D", 0)))
        for (inst, side, stem), ports in sorted(groups.items()):
            if len(set(ports.values())) > 1:
                desc = ", ".join(f"{p} D{d}" for p, d in sorted(ports.items()))
                errors.append(f"BUNDLE-DEPTH {tn}: {inst} {side} bundle {stem}_*: {desc} -- one valid / data bundle at unequal "
                              f"relay depth lands data and valid on different cycles (functional); give every port the "
                              f"largest D ({max(ports.values())})")
    return errors


def gate(plan):
    """bind --strict hook -> (errors, summary); always blocking: an unequal bundle is functionally wrong data"""
    errors = check(plan)
    return errors, dict(gate="BLOCKING", errors=len(errors), list=errors[:50])


def _norm(s):
    return re.sub(r"_+", "_", re.sub(r"[^A-Za-z0-9_]", "_", s or "")).strip("_")


def _covers(row, lo, hi):
    """parts of bit range [lo, hi] a row stages -> [(lo, hi)]"""
    b = row.get("bits")
    if not b:
        return [(lo, hi)]
    a, z = max(lo, b[0]), min(hi, b[1])
    return [(a, z)] if a <= z else []


def check_bound(plan, tn, text, repo=None):
    """-> dict(type, status clean | hit | unchecked, errors, joins, notes): equal added cycles per core pair in the bound RTL"""
    import core_conns_from_bind as CC
    import relay_depth as RD
    t = plan["partition_types"][tn]
    res = CC.trace(plan, tn, text, repo)
    hcs = {h["inst"]: h for h in t.get("hard_cores", [])}
    staged = "u_y_xd_" in text
    sink_rows, out_rows = defaultdict(list), {}
    for r in t.get("relay_depth") or []:
        if r.get("side") == "sink":
            sink_rows[(_norm(r["inst"]), r.get("port", "i"))].append(r)
        else:
            out_rows[(_norm(r["inst"]), r.get("port", "o"))] = int(r["D"])
    leaves = {c: {_norm(c), _norm(c.split(".", 1)[-1])} | {_norm(i[2:] if i.startswith("u_") else i) for i in res["core_insts"].get(c, [])}
              for c in hcs}
    used = set()

    def added(p, src_core, src_port):
        """-> {(lo, hi): added cycles} over the path's bit ranges"""
        if staged:
            n = sum(1 for v in p["via"] if v.startswith("u_y_xd_"))
            return {tuple(r): n for r in p["bit_ranges"]}
        base = 0
        for v in p["via"]:
            k = (_norm(v[2:] if v.startswith("u_") else v), "o")
            if k in out_rows:
                base += out_rows[k]
                used.add(k)
        for n in leaves[src_core]:
            if (n, src_port) in out_rows:
                base += out_rows[(n, src_port)]
                used.add((n, src_port))
        out = {}
        for lo, hi in p["bit_ranges"]:
            left = [(lo, hi)]
            for n in leaves[p["core"]]:
                for r in sink_rows.get((n, p["port"]), []):
                    used.add((n, p["port"]))
                    for a, z in _covers(r, lo, hi):
                        out[(a, z)] = base + int(r["D"])
                        left = [q for x, y in left for q in ((x, min(y, a - 1)), (max(x, z + 1), y)) if q[0] <= q[1]]
            for q in left:
                out[q] = base
        return out

    errors = []
    pairs, sinks, n = defaultdict(list), defaultdict(lambda: defaultdict(set)), 0
    for p in res["paths"]:
        if p["dir"] != "in" or "partner" not in p:
            continue
        src, _, sport = p["partner"].rpartition(".")
        if src not in hcs or p["core"] not in hcs:
            continue
        ms, mk = hcs[src].get("module", ""), hcs[p["core"]].get("module", "")
        if RD._is_read_loop(ms, sport, mk, p["port"]):
            late = sorted(set(added(p, src, sport).values()) - {0})
            if late:
                errors.append(f"FIXED-SLOT {tn}: {src}.{sport} -> {p['core']}.{p['port']} +{'/'.join(map(str, late))} -- the receiver takes "
                              f"this wire at a fixed internal latency (relay_depth.READ_LOOP): any added stage is wrong")
            n += 1
            continue
        n += 1
        st = RD.pair_stream(ms, mk, p["port"])
        for bits, d in added(p, src, sport).items():
            pairs[(src, p["core"], st)].append((p["port"], bits, d))
            sinks[p["core"]][src].add((p["port"], d, st))
    joins, notes = [], []
    for (src, snk, _st), links in sorted(pairs.items()):
        if len({d for _p, _b, d in links}) > 1:
            per = defaultdict(set)
            for port, _b, d in links:
                per[port].add(d)
            errors.append(f"PAIR-DEPTH {tn}: {src} -> {snk}: " + ", ".join(f"{q} +{'/'.join(map(str, sorted(v)))}" for q, v in sorted(per.items()))
                          + " -- ports of one core pair at unequal added cycles (functional); give every port the largest, or name an "
                            "independent stream in relay_depth.PAIR_STREAMS with its reason")
    for snk, srcs in sorted(sinks.items()):
        if len(srcs) > 1 and len({d for v in srcs.values() for _p, d, _s in v}) > 1:
            joins.append(dict(sink=snk, module=hcs[snk].get("module"), sources={
                s: {q: sorted({d for q2, d, _s in v if q2 == q}) for q in sorted({x[0] for x in v})} for s, v in sorted(srcs.items())}))
    rowkeys = set(sink_rows) | set(out_rows)
    if res.get("unresolved_cores"):
        notes.append(f"cores not found in the bound RTL: {res['unresolved_cores'][:6]}")
    if res.get("unresolved"):
        notes.append(f"{len(res['unresolved'])} unresolved bits / ports, first {res['unresolved'][0]}")
    if rowkeys and not staged and rowkeys - used:
        notes.append(f"{len(rowkeys - used)} row target(s) on no traced core-to-core path: {sorted(rowkeys - used)[:6]}")
    if len(hcs) > 1 and not n:
        notes.append("no core-to-core path traced")
    status = "hit" if errors else "unchecked" if notes else "clean"
    return dict(type=tn, status=status, counted="u_y_xd stages" if staged else "plan rows", paths=n, errors=errors, joins=joins, notes=notes)


def main(argv=None):
    ap = argparse.ArgumentParser(description="equal relay depth per bundle (plan) and per core pair (bound RTL)")
    ap.add_argument("plan")
    ap.add_argument("--bound", help="directory of the bound RTL: also check every core pair, ports without a row included")
    ap.add_argument("--repo")
    ap.add_argument("--types", default="")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    plan = json.loads(Path(a.plan).read_text())
    errors, reports = check(plan), []
    for e in errors:
        print(e)
    print(f"BUNDLE_DEPTH unequal {len(errors)}")
    if a.bound:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from bound_modfile import bound_file
        for tn, t in sorted(plan["partition_types"].items()):
            if not re.search(a.types, tn) or not t.get("relay_depth"):
                continue
            f = bound_file(a.bound, tn, t)
            reports.append(check_bound(plan, tn, f.read_text(), a.repo) if f.is_file() else
                           dict(type=tn, status="unchecked", errors=[], joins=[], notes=[f"no bound module {f}"]))
            r = reports[-1]
            for line in r["errors"] + [f"  note {r['type']}: {x}" for x in r["notes"]]:
                print(line)
            print(f"PAIR_DEPTH {tn} {r['status']} errors {len(r['errors'])} joins {len(r['joins'])}")
        if a.out:
            Path(a.out).write_text(json.dumps(reports, indent=1) + "\n")
        if not reports:
            print("PAIR_DEPTH no type with relay_depth rows selected")
    if errors or any(r["errors"] for r in reports):
        return 1
    return 3 if any(r["status"] == "unchecked" for r in reports) else 0


if __name__ == "__main__":
    sys.exit(main())
