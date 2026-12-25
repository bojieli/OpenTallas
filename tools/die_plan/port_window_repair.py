#!/usr/bin/env python3
"""port_window_repair.py PLAN OUT --routed FILE [--json REPORT] [--tools DIR]   (plan in -> plan out)

Repairs the G0 / schema error  "port P: src type geometry X != dst type geometry Y in the die frame"  (an abutting pair whose two
type-bus windows land on different die positions).  Per conflicting port:
  * exactly one end's type is ROUTED  -> the UNROUTED type's bus window moves so its die-frame window equals the routed end's;
  * neither routed -> the end whose new window is free of the type's other buses on that face (same face, overlapping layers) and
                      inside the outline, and that fits every placed instance (below), is moved; src is tried first only if it
                      has fewer instances, else dst;
  * both routed -> the pair is NAMED (BOTH_ROUTED), nothing is touched;
  * face / layers / order / window width differ -> NAMED (SHAPE), nothing is touched (a shift cannot fix it).
The move edits the TYPE (partition_types[T].buses[b].window_um, its pin_um list, or the ft slot in_/out_window_um), so it applies
to every instance of T.  A candidate move is accepted only if, after it, no port that touches (T, bus) on ANY instance has a geometry
conflict it did not have before (the moved window must fit all instances); otherwise it is reverted and the pair is NAMED (INSTANCES).
Finally schema.validate(raw) must give ZERO errors (no baseline); the exit code is 0 only then.
--routed FILE: one routed type name per line ('#' comments).  Mandatory: which types are routed is not in the plan.
Exit 0 = plan out written and validate() clean; 1 = pairs named / validate errors (plan out is still written, nothing hidden); 2 = usage.
Never touches a type listed in --routed.  Never edits a bind record.  Read-only on PLAN.
"""
import argparse, copy, json, sys
from pathlib import Path

EPS = 1e-6


def load_schema(tools):
    sys.path.insert(0, str(Path(tools).resolve()))
    sys.path.insert(1, str(Path(tools).resolve().parent / "autopilot"))
    import schema
    return schema

def find_decl(t, bus):
    for b in t.get("buses", []):
        if b["name"] == bus and "window_um" in b and "face" in b:
            return ("bus", b, "window_um", "face")
    for s in t.get("ft_slots", []):
        for sfx, fk, wk in (("_i", "in_face", "in_window_um"), ("_o", "out_face", "out_window_um")):
            if bus == s["name"] + sfx and wk in s:
                return ("slot", s, wk, fk)
    return None


def _geo(t, cont, fk, p):
    w, h = t["outline_um"]; o = p.get("orient", "R0"); tf = cont[fk]
    if tf in "EW":
        return p["origin_um"][1], h, o in ("MX", "R180")
    return p["origin_um"][0], w, o in ("MY", "R180")


def die_lo(raw, part, bus, t, pname):
    kind, cont, wk, fk = find_decl(t, bus)
    a, b = cont[wk]
    base, ext, flip = _geo(t, cont, fk, pname[part])
    return base + (ext - b if flip else a)


def type_win_for(raw, part, bus, t, tgt_lo):
    pname = {p["name"]: p for p in raw["partitions"]} if not hasattr(type_win_for, "_c") or type_win_for._c[0] is not raw else type_win_for._c[1]
    type_win_for._c = (raw, pname)
    kind, cont, wk, fk = find_decl(t, bus)
    a, b = cont[wk]; wd = b - a
    base, ext, flip = _geo(t, cont, fk, pname[part])
    lo = (ext - (tgt_lo - base) - wd) if flip else (tgt_lo - base)
    return [round(lo, 6), round(lo + wd, 6)]


def all_windows(t, face, lay):
    out = []
    for b in t.get("buses", []):
        if b.get("face") == face and "window_um" in b and (set(b.get("layers") or []) & lay):
            out.append((b["name"], b, "window_um"))
    for s_ in t.get("ft_slots", []):
        for sfx, fk, wk, lk in (("_i", "in_face", "in_window_um", "in_layers"), ("_o", "out_face", "out_window_um", "out_layers")):
            if wk in s_ and s_.get(fk) == face and (set(s_.get(lk, s_.get("layers")) or []) & lay):
                out.append((s_["name"] + sfx, s_, wk))
    return out


WIDE_GAP_NM = 72   # PIN-GAP rules_wide (pin_gap_rules.py d236cb41): wide wire (narrow side >= 25 nm M4/M5, >= 33 nm M6/M7) needs 72 nm edge to edge
WIDE_LAYERS = {"M4", "M5", "M6", "M7"}


def _wins(t):
    out = []
    for b in t.get("buses", []):
        if "window_um" in b:
            out.append((b["name"], b.get("face"), set(b.get("layers") or []), b["window_um"]))
    for s_ in t.get("ft_slots", []):
        for sfx, fk, wk, lk in (("_i", "in_face", "in_window_um", "in_layers"), ("_o", "out_face", "out_window_um", "out_layers")):
            if wk in s_:
                out.append((s_["name"] + sfx, s_.get(fk), set(s_.get(lk, s_.get("layers")) or []), s_[wk]))
    return out


def _gaps(t):
    w = _wins(t); g = {}
    for i in range(len(w)):
        for j in range(i + 1, len(w)):
            a, b = w[i], w[j]
            if a[1] != b[1] or not (a[2] & b[2] & WIDE_LAYERS):
                continue
            g[(a[0], b[0])] = max(b[3][0] - a[3][1], a[3][0] - b[3][1]) * 1000.0
    return g


def pin_gap_refuse(raw, snapT):
    """Refuse a move that creates or narrows an edge-to-edge gap below 72 nm between two bus windows (M4-M7, all treated as wide) on one face.
    WINDOW level only: the pins inside a window are not checked (the scan of PIN-GAP, PR 1108, decides that)."""
    for tn, old_t in snapT.items():
        go, gn = _gaps(old_t), _gaps(raw["partition_types"][tn])
        for k, v in gn.items():
            if v < WIDE_GAP_NM - 1e-6 and v < go.get(k, 1e9) - 1e-3:   # 1e-6 nm: float noise of um coordinates must not turn an exact 72 nm gap into a refusal
                return f"{tn}.{k[0]}/{k[1]} window gap {v:.1f} nm < {WIDE_GAP_NM} nm (PIN-GAP wide rule)"
    return None


def move_tx(raw, P, S, part, bus, tgt_lo, routed, push, X):
    """transaction on raw IN PLACE (undo on failure): window (part,bus) -> die lo tgt_lo; overlapped neighbours of PUSH types are pushed
    along the edge (order/spacing kept); every port touching a moved window gets its partner end re-aligned (moved too; routed => refuse).
    -> list of moved dicts, or reason string (raw restored)."""
    ptype, by_end, pname = X["ptype"], X["by_end"], X["pname"]
    snapT, snapP = {}, {}
    def snap(tn):
        if tn not in snapT:
            snapT[tn] = copy.deepcopy(raw["partition_types"][tn])
    def revert():
        for tn, v in snapT.items():
            t = raw["partition_types"][tn]; t.clear(); t.update(v)
        for pid, (pr, w) in snapP.items():
            if w is None: pr.pop("window_um", None)
            else: pr["window_um"] = w
    moved = {}
    queue = [(part, bus, tgt_lo)]
    steps = 0
    while queue:
        steps += 1
        if steps > 400:
            revert(); return "too many cascading moves"
        pt, bs, lo_die = queue.pop(0)
        tn = ptype[pt]
        if tn in routed:
            revert(); return f"{tn}.{bs} is routed and would have to move"
        t = raw["partition_types"][tn]
        d = find_decl(t, bs)
        if d is None:
            revert(); return f"{tn}.{bs} has no window"
        kind, cont, wk, fk = d
        new = type_win_for(raw, pt, bs, t, lo_die)
        old = list(cont[wk])
        if (tn, bs) in moved:
            if abs(moved[(tn, bs)][1][0] - new[0]) > 1e-3:
                revert(); return f"{tn}.{bs} needs two different windows"
            continue
        if abs(old[0] - new[0]) < 1e-6:
            continue
        w_, h_ = t["outline_um"]; ext = h_ if cont[fk] in "EW" else w_
        if new[0] < -1e-6 or new[1] > ext + 1e-6:
            revert(); return f"{tn}.{bs} new window {new} outside outline extent {ext}"
        snap(tn)
        dt = new[0] - old[0]
        cont[wk] = new
        if kind == "bus" and isinstance(cont.get("pin_um"), list):
            cont["pin_um"] = [round(v + dt, 6) if isinstance(v, (int, float)) else v for v in cont["pin_um"]]
        moved[(tn, bs)] = (old, new)
        lay = set(cont.get("layers") or cont.get("in_layers") or cont.get("out_layers") or [])
        nb = [(n, c, k2) for (n, c, k2) in all_windows(t, cont[fk], lay) if n != bs]
        oc = (old[0] + old[1]) / 2
        above = sorted([x for x in nb if (x[1][x[2]][0] + x[1][x[2]][1]) / 2 > oc], key=lambda x: x[1][x[2]][0])
        below = sorted([x for x in nb if (x[1][x[2]][0] + x[1][x[2]][1]) / 2 <= oc], key=lambda x: -x[1][x[2]][1])
        inst = X["insts"][tn][0]
        for grp, sgn in ((above, 1), (below, -1)):
            if not grp:
                continue
            prev_old = old[1] if sgn == 1 else old[0]
            cursor = new[1] if sgn == 1 else new[0]
            for (n, c, k2) in grp:
                lo_o, hi_o = c[k2]
                gap = max(0.0, (lo_o - prev_old) if sgn == 1 else (prev_old - hi_o))
                if (tn, n) in moved:
                    prev_old = hi_o if sgn == 1 else lo_o; cursor = c[k2][1] if sgn == 1 else c[k2][0]; continue
                if sgn == 1:
                    want = cursor + gap
                    if lo_o >= want - 1e-6: break
                    nw = [round(want, 6), round(want + (hi_o - lo_o), 6)]; prev_old = hi_o; cursor = nw[1]
                else:
                    want = cursor - gap
                    if hi_o <= want + 1e-6: break
                    nw = [round(want - (hi_o - lo_o), 6), round(want, 6)]; prev_old = lo_o; cursor = nw[0]
                if tn not in push:
                    revert(); return f"{tn}.{bs} new window overlaps {n} and {tn} is not a push type"
                saved = list(c[k2]); c[k2] = nw
                lo_n = die_lo(raw, inst, n, t, pname)
                c[k2] = saved
                queue.append((inst, n, lo_n))
        for i2 in X["insts"][tn]:
            for (pr, side) in by_end.get((i2, bs), []):
                oth = "dst" if side == "src" else "src"
                my_lo = die_lo(raw, i2, bs, t, pname)
                if "window_um" in pr:
                    if pr["id"] not in snapP: snapP[pr["id"]] = (pr, list(pr["window_um"]))
                    wd = pr["window_um"][1] - pr["window_um"][0]
                    pr["window_um"] = [round(my_lo, 6), round(my_lo + wd, 6)]
                op, ob = pr[oth]["part"], pr[oth]["bus"]
                if op == S.DIE_PART:
                    revert(); return f"port {pr['id']} ends at the die pad"
                ot = raw["partition_types"][ptype[op]]
                if find_decl(ot, ob) is None:
                    continue
                if abs(die_lo(raw, op, ob, ot, pname) - my_lo) > 1e-3:
                    queue.append((op, ob, my_lo))
    bad = pin_gap_refuse(raw, snapT)
    if bad:
        revert(); return bad
    return [dict(type=k[0], bus=k[1], old=v[0], new=v[1]) for k, v in moved.items()], revert


def run(raw, routed, S, push=frozenset()):
    report = dict(fixed=[], named=[])
    P = S.Plan(raw)
    P.types = raw["partition_types"]               # edits made in place are what the geometry readers see
    ptype = {p["name"]: p["type"] for p in raw["partitions"]}
    pname = {p["name"]: p for p in raw["partitions"]}
    insts = {}
    for n, tn in ptype.items(): insts.setdefault(tn, []).append(n)
    by_end = {}
    for pr in raw["ports"]:
        for side in ("src", "dst"):
            by_end.setdefault((pr[side]["part"], pr[side]["bus"]), []).append((pr, side))
    X = dict(ptype=ptype, by_end=by_end, pname=pname, insts=insts)
    bad = lambda: {q["id"] for q in raw["ports"] if S.port_geom_conflicts(P, q)}
    before = bad()
    for pr in [q for q in raw["ports"] if q["id"] in before]:
        if not S.port_geom_conflicts(P, pr):
            continue
        sp, dp = pr["src"]["part"], pr["dst"]["part"]
        if S.DIE_PART in (sp, dp):
            report["named"].append(dict(port=pr["id"], why="SHAPE", detail="die-pad end")); continue
        ts, td = ptype[sp], ptype[dp]
        g = dict(S.port_geom_decls(P, pr))
        ga, gb, gp = g.get("src type"), g.get("dst type"), g.get("port")
        if ga is None and gb is None:
            report["named"].append(dict(port=pr["id"], why="SHAPE", detail="no end declares a type window")); continue
        shapes = [x for x in (ga, gb, gp) if x]
        if len({(x[0], tuple(x[2]), x[3], round(x[1][1] - x[1][0], 2)) for x in shapes}) > 1:
            report["named"].append(dict(port=pr["id"], why="SHAPE", src=[ts] + ([ga[0], ga[2], ga[3], round(ga[1][1]-ga[1][0], 3)] if ga else ["-"]),
                                        dst=[td] + ([gb[0], gb[2], gb[3], round(gb[1][1]-gb[1][0], 3)] if gb else ["-"]))); continue
        rs, rd = ts in routed, td in routed
        if rs and rd and ga and gb and abs(ga[1][0] - gb[1][0]) > 1e-3:
            report["named"].append(dict(port=pr["id"], why="BOTH_ROUTED", src=ts, dst=td, src_window=ga[1], dst_window=gb[1])); continue
        # target die lo: the routed end, else the port's own window, else the src end
        if rs and ga: T = ga[1][0]
        elif rd and gb: T = gb[1][0]
        elif gp: T = gp[1][0]
        else: T = (ga or gb)[1][0]
        need = [(side, pr[side]["part"], pr[side]["bus"], g_[1][0]) for side, g_ in (("src", ga), ("dst", gb))
                if g_ is not None and abs(g_[1][0] - T) > 1e-3]
        cur_bad = bad()
        reverts, moved_all, why, ok = [], [], [], True
        for side, mv, bus, curlo in need:
            res = move_tx(raw, P, S, mv, bus, T, routed, push, X)
            if isinstance(res, str):
                why.append(f"{side}:{ptype[mv]}.{bus}: {res}"); ok = False; break
            moved, rv = res; reverts.append(rv); moved_all += moved
        port_old = None
        if ok and gp is not None and abs(gp[1][0] - T) > 1e-3:
            port_old = list(pr["window_um"]); wd = port_old[1] - port_old[0]
            pr["window_um"] = [round(T, 6), round(T + wd, 6)]
        if ok:
            after = bad()
            if (after - cur_bad) or pr["id"] in after:
                ok = False; why.append(f"new/remaining conflicts {sorted(after - cur_bad)[:5]}{' target still off' if pr['id'] in after else ''}")
        if not ok:
            if port_old is not None: pr["window_um"] = port_old
            for rv in reversed(reverts): rv()
            report["named"].append(dict(port=pr["id"], why="NOT_MOVABLE", tried=why, src=ts, dst=td)); continue
        report["fixed"].append(dict(port=pr["id"], moved_type=",".join(sorted({m["type"] for m in moved_all})) or "(port window only)", bus=",".join(sorted({m["bus"] for m in moved_all})),
                                    mode="PUSH" if len(moved_all) > 1 else "DIRECT", moved=moved_all, port_window_updated=port_old is not None,
                                    die_delta_um=round(T - ((ga or gb)[1][0]), 6), type_delta_um=0, instances=0, also_fixed=sorted(cur_bad - after - {pr["id"]})[:20]))
    return raw, report


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("plan"); ap.add_argument("out"); ap.add_argument("--routed", required=True)
    ap.add_argument("--push-types", default="", help="comma list of OPEN types whose neighbour windows may be pushed along the edge");
    ap.add_argument("--json"); ap.add_argument("--tools", default=str(Path(__file__).resolve().parent))
    a = ap.parse_args(argv)
    if Path(a.out).exists():
        print("refuse: out exists", a.out); return 2
    routed = {l.split("#")[0].split()[0] for l in open(a.routed) if l.split("#")[0].split()}
    S = load_schema(a.tools)
    raw = json.load(open(a.plan))
    push = {x for x in a.push_types.split(",") if x}
    out, rep = run(raw, routed, S, push)
    errs = S.validate(out)
    rep["validate_errors"] = errs[:50]; rep["validate_error_count"] = len(errs)
    rep["routed_types_given"] = len(routed)
    json.dump(out, open(a.out, "w"), separators=(",", ":"))
    if a.json:
        json.dump(rep, open(a.json, "w"), indent=1)
    print(f"FIXED {len(rep['fixed'])}  NAMED {len(rep['named'])}  validate errors {len(errs)}")
    for f in rep["fixed"]: print("  FIXED", f["port"], f["moved_type"], f["bus"], *(["PUSH", len(f["moved"]), "windows"] if f.get("mode") == "PUSH" else ["die", f["die_delta_um"], "type", f["type_delta_um"], "instances", f["instances"]]), f["also_fixed"])
    for n in rep["named"]: print("  NAMED", n)
    for e in errs[:10]: print("  VALIDATE", e[:300])
    ok = not rep["named"] and not errs
    print("PASS" if ok else "FAIL", "port_window_repair")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
