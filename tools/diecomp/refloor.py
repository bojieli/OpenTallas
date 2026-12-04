"""Generic re-floor for a one-cut type split: contain each side's content in its own x range of the unsplit type frame,
before type_split.py cuts it.  Everything die-specific is an input (the split spec); the cut position is an argument.

    refloor.py refloor SPEC.json PLAN.json OUT.json [--cut X]      # the re-floored unsplit plan
    refloor.py typesplit-spec SPEC.json REFLOORED.json OUT.json --sidecar S --plan-dir D [--cut X]
                                                                   # the type_split.py spec

Spec (diecomp.split.v0): type, partition, cut_um, keep{prefixes (literal instance prefixes of the side that stays at the
origin), shift_um}, move{prefixes, keep_from_um (content at or beyond this x stays where it is)}, stations{...},
feedthrough[...], type_split{...}.  A geometric item belongs to the side whose named content is nearer; an item with an
instance name belongs by literal prefix (never a regex).  The output is a FIRST containment: overlaps are removed by
split_pieces.py after the cut."""
import argparse
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

SCHEMA = "diecomp.split.v0"


class RefloorError(ValueError):
    pass


def r6(v):
    return round(v, 6)


def under(name, prefixes):
    return any(name.startswith(p) for p in prefixes)


def length(v, cut):
    """a spec coordinate: a number, or {"cut": offset} relative to the cut"""
    return r6(cut + v["cut"]) if isinstance(v, dict) else v


def point(v, cut):
    return [length(v[0], cut), length(v[1], cut)]


def refloor(spec, plan, cut=None):
    """-> (new plan, report)"""
    if spec.get("schema") != SCHEMA:
        raise RefloorError(f"split spec schema {spec.get('schema')!r}")
    C = float(cut if cut is not None else spec["cut_um"])
    j = copy.deepcopy(plan)
    tn = spec["type"]
    t, base = j["partition_types"][tn], plan["partition_types"][tn]
    W, H = base["outline_um"]
    DX, F = spec["keep"]["shift_um"], spec["move"]["keep_from_um"]
    over = spec["keep"].get("shift_overrides", {})          # {literal prefix: shift}: e.g. the rg0 pair keeps a W channel
    tapsplit = spec["keep"].get("core_tap_split")           # {y_mid, upper_shift}: core taps of the upper pair follow it

    def shift_of(inst):
        return next((v for k, v in over.items() if inst.startswith(k)), DX)
    keep_pfx = tuple(spec["keep"]["prefixes"])
    c, lc = t["clock"], t["clock"]["landing_contract"]

    def hx(x):                                   # moving side: [0, F) squeezed into [cut, F), the far band stays
        return x if x >= F else r6(C + 4.32 + x * (F - C - 4.32) / F)

    def rx(x):                                   # staying side: rigid shift, held inside [0, cut]
        return r6(min(max(x - DX, 8.64), C - 8.64))

    def pt(p):
        p[0] = hx(p[0])

    def rect(r, keep):
        w, h = r[2] - r[0], r[3] - r[1]
        if keep:
            a = r6(min(max(r[0] - DX, 2.16), C - 2.16 - w))
            r[0], r[2] = a, r6(a + w)
            return
        if r[0] >= F and r[2] <= W:
            return
        nw = min(w, 60.0)
        nh = h * w / nw
        cx = (r[0] + r[2]) / 2
        a = min(max(hx(cx) - nw / 2, C + 2.16), W - 2.16 - nw)
        y0 = min(max((r[1] + r[3]) / 2 - nh / 2, 2.16), H - 2.16 - nh)
        r[0], r[1], r[2], r[3] = r6(a), r6(y0), r6(a + nw), r6(y0 + nh)

    def content(keep):
        out = [g["rect_um"] for g in base["clock"]["landing_contract"]["native_stage_groups"]["groups"]
               if under(g["prefix"], keep_pfx) == keep]
        out += [[h["origin_um"][0], h["origin_um"][1], h["origin_um"][0] + h["outline_um"][0],
                 h["origin_um"][1] + h["outline_um"][1]] for h in base["hard_cores"] if under(h["inst"], keep_pfx) == keep]
        if not out:
            raise RefloorError(f"{tn}: no content on the {'staying' if keep else 'moving'} side")
        return out
    KR, MR = content(True), content(False)

    def dist(p, rs):
        return min(max(r[0] - p[0], 0, p[0] - r[2]) + max(r[1] - p[1], 0, p[1] - r[3]) for r in rs)

    for h in t["hard_cores"]:
        o = h["origin_um"]
        if under(h["inst"], keep_pfx):
            o[0] = r6(o[0] - shift_of(h["inst"]))
        else:
            o[0] = r6(min(max(hx(o[0]), C + 4.32), W - 4.32 - h["outline_um"][0]))
    for g in lc["native_stage_groups"]["groups"]:
        rect(g["rect_um"], under(g["prefix"], keep_pfx))
    for v in t["relay_sites"].values():
        pt(v)
    for k in ("start_capture_um", "tap_um"):
        pt(c[k])
    for p in c["sink_sites_um"] + c.get("reach_fix_sinks", []) + t["reset"].get("local_taps_um", []):
        pt(p)
    for s in t["count_straps"]:
        for p in s["sites_um"]:
            pt(p)
    for s in t["id_straps"]:
        for p in s.get("sites_um", []):
            pt(p)
    for e in t.get("reset_start_raw_exports", []):
        pt(e["xy_um"])
    for r in c["reserved_sites_um"]:             # die geometry: only a rect straddling the cut moves
        q = r["rect_um"]
        if q[0] < C < q[2]:
            d = C - 0.27 - q[2]
            q[0], q[2] = r6(q[0] + d), r6(q[2] + d)
            st = r.get("stack_um") or []
            for s in ([st] if st and isinstance(st[0], (int, float)) else st):
                s[0], s[2] = r6(s[0] + d), r6(s[2] + d)
    stay = tuple("_" + b for b in spec["stations"]["kept_buses"])
    for row in c.get("landing_local_resets", []):
        cons = row.get("consumers") or []
        if any(x.endswith(stay) for x in cons) or spec["stations"]["kept_consumer"] in cons:
            continue
        row["xy_um"][0] = hx(row["xy_um"][0])
    # clock taps: on their side, distinct, off hard cores
    CL = 8.64
    boxes = [(h["origin_um"][0] - CL, h["origin_um"][1] - CL, h["origin_um"][0] + h["outline_um"][0] + CL,
              h["origin_um"][1] + h["outline_um"][1] + CL) for h in t["hard_cores"]]
    taken = []

    def legal(x, y, lo, hi):
        return (lo + CL <= x <= hi - CL and CL <= y <= H - CL
                and not any(abs(x - a) < CL and abs(y - b) < CL for a, b in taken)
                and not any(a < x < cc and b < y < d for a, b, cc, d in boxes))

    def settle(x, y, lo, hi):
        for k in range(0, 400):
            d = k * 2.16
            for dx, dy in ((0, d), (0, -d), (d, 0), (-d, 0), (d, d), (-d, d), (d, -d), (-d, -d)):
                if legal(x + dx, y + dy, lo, hi):
                    return r6(x + dx), r6(y + dy)
        raise RefloorError(f"{tn}: no legal tap site near {x},{y}")
    core = [tp for tp in c["taps"] if tp.get("kind") == "core"]
    taken += [tuple(tp["xy"]) for tp in core]
    for tp in c["taps"]:
        if tp.get("kind") == "core":
            continue
        keep = dist(tp["xy"], KR) < dist(tp["xy"], MR)
        x = rx(tp["xy"][0]) if keep else hx(tp["xy"][0])
        tp["xy"] = list(settle(x, tp["xy"][1], 0.0 if keep else C, C if keep else W))
        taken.append(tuple(tp["xy"]))
    for tp in core:
        if tapsplit and tp["xy"][1] > tapsplit["y_mid"]:
            tp["xy"][0] = r6(tp["xy"][0] - tapsplit["upper_shift"])
        else:
            tp["xy"][0] = rx(tp["xy"][0])
    # station chains: spec-given rows, rows that shift with the staying side, and new feed-through chains
    ist = t["internal_stations"]
    by_conn = {x["conn"]: x for x in ist}
    for bus, row in spec["stations"]["set"].items():
        q = by_conn["bus:" + bus]
        for k, v in row.items():
            q[k] = [point(p, C) for p in v] if k == "regs_um" else point(v, C)
    for bus, k in spec["stations"]["shift"]:
        q = by_conn["bus:" + bus]
        q[k] = [r6(q[k][0] - DX), q[k][1]]
    hub = next(x for x in t["contents"] if x["inst"] == spec["move"]["leaf_instance"])
    buses = {b["name"]: b for b in t["buses"]}
    for ft in spec["feedthrough"]:
        port, bn = ft["port"], ft["bus"]
        if hub["bind"].pop(port, None) != "bus:" + bn:
            raise RefloorError(f"{tn}: {spec['move']['leaf_instance']}.{port} is not bound to bus:{bn}")
        b = buses[bn]
        leaf = f"{spec['move']['leaf_instance']}.{port}"
        b["leaf"] = leaf
        y = round(sum(b["window_um"]) / 2, 3)
        pa, pb = [0.0, y], [r6(C + ft["end_past_cut_um"]), y]
        regs = [[x, y] for x in ft["regs_x_um"]]
        q = dict(bits=b["width"], conn="bus:" + bn, regs_um=regs, note=ft["note"])
        if b["dir"] == "in":
            q.update(from_um=pa, to_um=pb, launch="face:W", capture=leaf)
        else:
            q.update(from_um=pb, to_um=pa, regs_um=regs[::-1], launch=leaf, capture="face:W")
        ist.append(q)
    old = {x["conn"]: len(x["regs_um"]) for x in base["internal_stations"]}
    ports = {p["id"]: p for p in j["ports"]}
    lanes = []
    for x in ist:
        bn = x["conn"][4:]
        dn = len(x["regs_um"]) - old.get(x["conn"], 0)
        if not dn:
            continue
        mine = {i for i, p in ports.items()
                if any(p[e]["part"] == spec["partition"] and p[e]["bus"] == bn for e in ("src", "dst"))}
        hit = [ln for ln in j["lanes"] if mine & set(ln["ports"])]
        if len(hit) != 1:
            raise RefloorError(f"{tn}: bus {bn} maps to {len(hit)} lanes")
        f0 = int(hit[0].get("fixed_cycles", 0))
        hit[0]["fixed_cycles"] = f0 + dn
        lanes.append((bn, hit[0]["id"], f0, f0 + dn))
    return j, dict(cut_um=C, lanes_fixed=lanes)


def typesplit_spec(spec, plan_path, sidecar, plan_dir, cut=None, rows=None):
    C = float(cut if cut is not None else spec["cut_um"])
    ts = copy.deepcopy(spec["type_split"])
    if rows:                                    # option rows own what sits where below the type's top contents
        ts["contents"] = {spec["type"]: rows["type_split_contents"][spec["type"]]}
        ts["net_drivers"] = {spec["type"]: {**ts["net_drivers"][spec["type"]], **rows["type_split_net_drivers"]}}
    return dict(plan=str(plan_path), sidecar=str(sidecar), plan_dir=str(plan_dir), cuts_um=[C], **ts)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cmd", choices=("refloor", "typesplit-spec"))
    ap.add_argument("spec")
    ap.add_argument("plan")
    ap.add_argument("out")
    ap.add_argument("--cut", type=float)
    ap.add_argument("--sidecar")
    ap.add_argument("--plan-dir")
    ap.add_argument("--rows", help="option rows file (option_rows.py), also applied by `refloor` before the re-floor")
    a = ap.parse_args(argv)
    spec = json.loads(Path(a.spec).read_text())
    try:
        if a.cmd == "refloor":
            base = json.loads(Path(a.plan).read_text())
            if a.rows:
                import option_rows as OR
                base, rrep = OR.apply_rows(base, json.loads(Path(a.rows).read_text()))
            new, rep = refloor(spec, base, a.cut)
            if a.rows:
                rep["rows"] = rrep
            Path(a.out).write_text(json.dumps(new, indent=1))
            print(json.dumps(rep))
        else:
            rows = json.loads(Path(a.rows).read_text()) if a.rows else None
            Path(a.out).write_text(json.dumps(typesplit_spec(spec, a.plan, a.sidecar, a.plan_dir, a.cut, rows), indent=1))
    except RefloorError as exc:
        print("refloor FAIL:", exc)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
