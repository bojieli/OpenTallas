#!/usr/bin/env python3
"""Re-site grid+explicit ADDED clock taps that fail the tap radius under the current tools (DIE-S81-48 11-02).

Class: main e2a63cfee7d / 74080dbb823 (canonical placement-obstacle union for tap sites and reset relay planning) re-site
the reset relays of a plan built with older tools; a relay (a clocked flop, a tap sink since DIE-S81-39) can land just
beyond tap_radius_um of its nearest ADDED tap, so taps.grid_explicit_taps raises and every consumer of the plan (die
kit, type kits, G0) stops on that type.  Fix = move only the failing added tap, minimally, to a legal site from which
every sink it takes is within the radius (Manhattan minimax box in rotated u=x+y / v=x-y coordinates, nearest legal
point to the old site), re-validate the type with the SAME tools (relays are re-planned from the moved tap), iterate.
A type where no single-tap move closes is reported, never forced.

Explicit types (clock.tap_mode "explicit", DIE-S81-49 11-02): the same single-tap move on clock.taps against
taps.explicit_taps (every local tap budgeted, data/control sinks, keepouts and core taps kept clear); never an add.

Frozen reset contract (DIE-S81-49 11-02): a type that publishes a landing collector_tree (clock.landing_contract) keeps
its reset contract -- tap count and indices (rst_n_t<k> nodes the landing children / local sources name), depths,
tap_depth, entry/root, outs and core resets (GUARD_KEYS) -- or the candidate is rejected; so an ADDED tap (which
renumbers the reset outs / core-reset taps) is never taken on such a type, and a move is taken only when the relays it
re-sites keep that contract.  --sidecar SIDECAR republishes the re-solved relays (collector_tree) of every fixed type
into the plan and into the landed sidecar's collector.types[<type>].tree, only where the published tree equalled the
re-solved one before the fix (stale snapshots are refused, never refreshed).  Grid taps, tap names/order and every other type are
untouched; the delta is a list of (type, tap, old_xy, new_xy).

Covered taps (COVERED-TAP-1129, KV-SPLIT 11-29): a plan edit that adds a placement box (a hard core seated over a band,
a macro move) can cover an ADDED tap; taps.grid_explicit_sites then raises "violates outline/halo/tap spacing" for the
whole type, before any radius check, so the radius path above never runs.  --covered-from BEFORE.json (resite_covered)
moves every editable tap whose site is no longer legal, by the same rule: the sinks it served on BEFORE (the plan the
edit started from, where the tap rule still held), their minimax box candidates nearest the old site first, the first
site legal() accepts; then check() must pass.  A covered grid tap is never moved (ValueError).

    added_tap_recentre.py PLAN --out PLAN2 [--report R.json] [--types a,b] [--step 0.054] [--max-iter 4] [--add]
                          [--sidecar SIDECAR.json --sidecar-out SIDECAR2.json] [--covered-from BEFORE.json]
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import schema as S  # noqa: E402
import taps  # noqa: E402
import reset_tree as RT  # noqa: E402

GUARD_KEYS = ("root", "entry", "sync_stages", "depth", "own_depth", "tap_depth", "taps", "n_clock_taps",
              "n_reset_consumers", "local_reset_taps", "outs", "core_resets")


def _norm(o):
    """JSON-normal form (tuples -> lists, int keys -> str) for comparing a re-solved tree with a published one"""
    return json.loads(json.dumps(o, sort_keys=True))


def published_tree(raw, tn):
    return ((raw["partition_types"][tn].get("clock") or {}).get("landing_contract") or {}).get("collector_tree")


def reset_guard(P, raw, tn):
    """None when tn publishes no landing collector_tree or its re-solved reset tree keeps every GUARD_KEYS field of
    the published one; else the first field that changed (relay names / sites may change: --sidecar republishes them)"""
    pub = published_tree(raw, tn)
    if pub is None:
        return None
    new, pub = _norm(RT.for_type(P, tn)), _norm(pub)
    return next((k for k in GUARD_KEYS if pub.get(k) != new.get(k)), None)


def tree_matches(P, raw, tn):
    """the published collector_tree IS the reset tree the current tools solve for tn (relays included)"""
    pub = published_tree(raw, tn)
    return pub is not None and _norm(pub) == _norm(RT.for_type(P, tn))


def republish(P, raw, tn, side=None):
    """write tn's re-solved reset tree as its landing collector_tree (plan + sidecar collector.types[tn].tree, when that
    copy equals the published one); returns (relays before, relays after, relays whose (q, d, xy) changed)"""
    lc = raw["partition_types"][tn]["clock"]["landing_contract"]
    old = lc["collector_tree"]
    new = json.loads(json.dumps(RT.for_type(P, tn)))
    if side is not None:
        st = ((side.get("collector") or {}).get("types") or {}).get(tn)
        if st is not None:
            if _norm(st.get("tree")) != _norm(old):
                raise ValueError(f"{tn}: sidecar collector tree differs from the plan's published collector_tree")
            st["tree"] = new
    key = lambda r: (r.get("q"), r.get("d"), round(float(r["xy"][0]), 4), round(float(r["xy"][1]), 4))
    ko, kn = {key(r) for r in old["relays"]}, {key(r) for r in new["relays"]}
    lc["collector_tree"] = new
    import collector_reattach as _CRA          # C-COLLECTOR-SRC-REACH 11-29: sources follow the republished tree
    _CRA.repick_type(raw, tn)
    return len(old["relays"]), len(new["relays"]), len(kn - ko)


MODES = ("grid+explicit", "explicit")


def _mode(P, tn):
    return P.types[tn].get("clock", {}).get("tap_mode")


def check(P, tn):
    """None when the type's taps pass the kit rule of their mode, else the error text"""
    try:
        (taps.explicit_taps if _mode(P, tn) == "explicit" else taps.grid_explicit_taps)(P, tn)
        return None
    except ValueError as e:
        return str(e)


def _sites(P, tn):
    return taps.explicit_tap_sites(P, tn) if _mode(P, tn) == "explicit" else taps.grid_explicit_sites(P, tn)


def _n_fixed(P, tn):
    """leading taps the rule does not budget (the R4 grid of grid+explicit); explicit: every tap is budgeted"""
    return 0 if _mode(P, tn) == "explicit" else len(S._grid_taps(P, tn))


def _table(raw, P, tn):
    """the plan's editable tap rows: clock.added_taps (grid+explicit) or the local clock.taps (explicit)"""
    ck = raw["partition_types"][tn]["clock"]
    return ck["taps"] if _mode(P, tn) == "explicit" else ck["added_taps"]


def tap_sinks(P, tn):
    out = _sites(P, tn)
    ck = P.types[tn].get("clock", {})
    sinks = taps.sink_sites(P, tn)
    if not P.types[tn].get("hard") and _mode(P, tn) != "explicit":     # explicit_taps budgets data/control sinks only
        import reset_tree as RT
        sinks = sinks + [(float(r["xy"][0]), float(r["xy"][1]), 1.0) for r in RT.for_type(P, tn).get("relays", [])]
    cap = int(ck.get("tap_max_sinks", 1500))
    radius = float(ck.get("tap_radius_um", 200.))
    load, far, asg = taps.assign(out, sinks, cap, radius, max_distance_um=radius)
    return out, sinks, asg, load, far, radius


def _site_rows(P, tn):
    """(name, x, y) of every tap of tn as the plan rows give them (grid then added / the explicit table), WITHOUT the
    legality check of _sites (a covered tap makes taps.grid_explicit_sites raise for the whole type)"""
    ck = P.types[tn].get("clock", {})
    if _mode(P, tn) == "explicit":
        # explicit_tap_sites budgets and judges only the non-core rows (kind "core" rows are core clock pins that sit inside their
        # own core by construction): judging them here made every core tap look covered and resite_covered moved 15 of them
        # (kv3_pv_v3 12-22, V3-PLAN-REVIEW) up to 126 um off their clock pins whenever any other tap was covered
        return [(e["name"], float(e["xy"][0]), float(e["xy"][1])) for e in ck.get("taps") or [] if e.get("kind") != "core"]
    return ([(n, float(x), float(y)) for n, x, y in S._grid_taps(P, tn)]
            + [(e["name"], float(e["xy"][0]), float(e["xy"][1])) for e in ck.get("added_taps") or []])


def legal(P, tn, x, y, name):
    t = P.types[tn]
    w, h = t["outline_um"]
    clear = S.type_tap_clear(t)             # the clear taps.grid_explicit_sites / explicit_tap_sites apply (clock.tap_clear_um)
    eps = 1e-8
    from placement_obstacles import placement_boxes
    boxes = list(placement_boxes(t, halo=clear).values())
    try:
        rows = _sites(P, tn)
    except ValueError:                      # a covered tap elsewhere in the type: the plan rows, unchecked
        rows = _site_rows(P, tn)
    others = [(a, b) for n, a, b in rows if n != name]
    if _mode(P, tn) == "explicit":          # explicit_tap_sites also keeps clear of keepouts and core taps
        boxes += [(a - clear, b - clear, c + clear, d + clear) for a, b, c, d in t.get("clock", {}).get("keepouts_um", [])]
        others += [(x, y) for _, x, y, _ in S.core_taps(P, tn)]
    return (clear - eps <= x <= w - clear + eps and clear - eps <= y <= h - clear + eps
            and not any(abs(x - a) < clear - eps and abs(y - b) < clear - eps for a, b in others)
            and not any(a + eps < x < c - eps and b + eps < y < d - eps for a, b, c, d in boxes))


def candidates(pts, x0, y0, radius, step, margin=1.0):
    """legal-agnostic candidate points of the minimax box (radius - margin), nearest to (x0, y0) first"""
    R = radius - margin
    u = [p[0] + p[1] for p in pts]
    v = [p[0] - p[1] for p in pts]
    ulo, uhi, vlo, vhi = max(u) - R, min(u) + R, max(v) - R, min(v) + R
    if ulo > uhi or vlo > vhi:
        return []
    out = []
    n = int(__import__("os").environ.get("ATR_GRID", "24"))
    for i in range(n + 1):
        for j in range(n + 1):
            uu = ulo + (uhi - ulo) * i / n
            vv = vlo + (vhi - vlo) * j / n
            x, y = (uu + vv) / 2, (uu - vv) / 2
            x, y = round(round(x / step) * step, 4), round(round(y / step) * step, 4)
            out.append((abs(x - x0) + abs(y - y0), x, y))
    # also the clamp of the old point into the box
    uu = min(max(x0 + y0, ulo), uhi)
    vv = min(max(x0 - y0, vlo), vhi)
    x, y = (uu + vv) / 2, (uu - vv) / 2
    out.append((abs(x - x0) + abs(y - y0), round(round(x / step) * step, 4), round(round(y / step) * step, 4)))
    return sorted(set(out))


def covered(P, tn):
    """names of the editable taps (past _n_fixed) whose current site legal() refuses"""
    return [n for n, x, y in _site_rows(P, tn)[_n_fixed(P, tn):] if not legal(P, tn, x, y, n)]


def resite_covered(P_before, P, raw, tn, step=0.054):
    """COVERED-TAP-1129: move every editable tap of tn that the plan made illegal (P / raw: the edited plan, P built on raw)
    to the first legal() candidate of the minimax box of the sinks it served on P_before (tap_sinks there), nearest the
    old site first.  Grid taps never move: a covered grid tap raises ValueError, as does a covered tap with no legal
    candidate, or a type that fails check() afterwards.  -> list of moves (tap, old_xy, new_xy, move_um, sinks)."""
    if _mode(P, tn) not in MODES:
        return []
    rows = _site_rows(P, tn)
    ng = _n_fixed(P, tn)
    hit = [n for n, x, y in rows[:ng] if not legal(P, tn, x, y, n)]
    if hit:
        raise ValueError(f"{tn}: grid tap(s) {hit} covered (grid taps never move)")
    bad = covered(P, tn)
    if not bad:
        return []
    out, sinks, asg, _load, _far, radius = tap_sinks(P_before, tn)
    idx = {n: i for i, (n, _x, _y) in enumerate(out)}
    table = _table(raw, P, tn)
    maxc = int(__import__("os").environ.get("ATR_MAXC", "400"))
    moves = []
    for name in bad:
        ent = next(e for e in table if e["name"] == name)
        x0, y0 = map(float, ent["xy"])
        pts = [(sk[0], sk[1]) for sk, j in zip(sinks, asg) if j == idx.get(name)] or [(x0, y0)]
        for _d, x, y in candidates(pts, x0, y0, radius, step)[:maxc]:
            if legal(P, tn, x, y, name):
                ent["xy"] = [x, y]
                S_reset_cache(P)
                moves.append(dict(tap=name, old_xy=[x0, y0], new_xy=[x, y], move_um=round(abs(x - x0) + abs(y - y0), 3),
                                  sinks=len(pts), covered=True))
                break
        else:
            raise ValueError(f"{tn}: covered tap {name} has no legal site within radius {radius:g} of its {len(pts)} sinks")
    err = check(P, tn)
    if err is not None:
        raise ValueError(f"{tn}: after re-siting covered taps the tap rule fails: {err}")
    return moves


def fix_type(P, raw, tn, step, max_iter, add=False):
    rec = dict(type=tn, moves=[], before=check(P, tn),
               published_tree=published_tree(raw, tn) is not None, tree_matched_before=_matches_or_false(P, raw, tn))
    for _ in range(max_iter):
        err = check(P, tn)
        if err is None:
            break
        out, sinks, asg, load, far, radius = tap_sinks(P, tn)
        ng = _n_fixed(P, tn)
        bad = [i for i in range(ng, len(out)) if far[i] > radius + 1e-6]
        if not bad:
            rec["unfixable"] = f"error not a radius failure: {err}"
            break
        i = bad[0]
        name, x0, y0 = out[i]
        pts = [(s[0], s[1]) for s, j in zip(sinks, asg) if j == i]
        table = _table(raw, P, tn)
        ent = next(e for e in table if e["name"] == name)
        done = False
        for _, x, y in candidates(pts, x0, y0, radius, step)[:int(__import__("os").environ.get("ATR_MAXC", "400"))]:
            if not legal(P, tn, x, y, name):
                continue
            old = list(ent["xy"])
            ent["xy"] = [x, y]
            S_reset_cache(P)
            e2 = check(P, tn)
            g = reset_guard(P, raw, tn) if (e2 is None or name not in e2) else "radius"
            if g is not None and g != "radius":
                rec.setdefault("rejected_reset_contract", {}).setdefault(g, 0)
                rec["rejected_reset_contract"][g] += 1
            if g is None:
                rec["moves"].append(dict(tap=name, old_xy=old, new_xy=[x, y], move_um=round(abs(x - old[0]) + abs(y - old[1]), 3),
                                         sinks=len(pts), after=e2))
                done = True
                break
            ent["xy"] = old
            S_reset_cache(P)
        if not done and add and _mode(P, tn) == "grid+explicit":
            # no single move closes it (the tap's sinks span > 2 x radius): append ONE light tap at the legal site nearest
            # the out-of-radius sinks' minimax centre; it takes them by the nearest-tap rule, the old tap keeps the rest
            farp = [p for p in pts if abs(p[0] - x0) + abs(p[1] - y0) > radius - 1.0]
            nm = f"clk_t{len(out)}"
            cx = sum(p[0] for p in farp) / len(farp)
            cy = sum(p[1] for p in farp) / len(farp)
            for _, x, y in candidates(farp, cx, cy, radius, step)[:int(__import__("os").environ.get("ATR_MAXC", "400"))]:
                if not legal(P, tn, x, y, nm):
                    continue
                table.append(dict(name=nm, xy=[x, y]))
                S_reset_cache(P)
                e2 = check(P, tn)
                g = reset_guard(P, raw, tn) if (e2 is None or (name not in e2 and nm not in e2)) else "radius"
                if g is not None and g != "radius":
                    rec.setdefault("rejected_reset_contract", {}).setdefault(g, 0)
                    rec["rejected_reset_contract"][g] += 1
                if g is None:
                    rec["moves"].append(dict(tap=nm, old_xy=None, new_xy=[x, y], added=True, for_tap=name,
                                             sinks=len(farp), after=e2))
                    done = True
                    break
                table.pop()
                S_reset_cache(P)
        if not done:
            rec["unfixable"] = f"no legal single-tap move{' or one added tap' if add else ''} closes {name} ({err})"
            break
    rec["after"] = check(P, tn)
    return rec


def _matches_or_false(P, raw, tn):
    try:
        return tree_matches(P, raw, tn)
    except ValueError:                      # the reset tree cannot be solved while a tap is covered
        return False


def S_reset_cache(P):
    """drop the per-plan reset-tree memo and the taps per-type memo (both key on the plan object / type name), and the plan's for_type digest memo (reset_tree._xp_key).
    LIMIT: the digests are memoised for speed, so a plan whose raw is edited IN PLACE without a call to this function is still served the process cache entry of its
    state before the edit (result or covered-tap error); every in-place editor of a plan must call it."""
    P.__dict__.pop("_reset_tree_cache", None)
    # the process-wide for_type cache (reset_tree._XP_TREES) is keyed by digests memoised ON the plan; the taps / cores just edited are in those digests, so a stale memo served the
    # result (or the covered-tap error) of the plan before the edit (KV-PV-REBUILD 12-22: a tap moved off a core still raised "covered")
    P.__dict__.pop("_xp_digests", None)
    getattr(taps, "_CACHE", {}).clear()
    import reset_tree as RT
    getattr(RT, "_TAPS", {}).clear()      # reset_tree memoises the geometry-only tap read per (plan, type)


def dumps_like(raw, src):
    """write the plan in the format of its source: the repo plan format (pin_template.dumps) or plain indent 1"""
    import pin_template as PT
    try:
        if PT.dumps(json.loads(src)) == src:
            return PT.dumps(raw)
    except (KeyError, TypeError, AttributeError):
        pass
    return json.dumps(raw, indent=1) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--out", required=True)
    ap.add_argument("--report")
    ap.add_argument("--types")
    ap.add_argument("--step", type=float, default=0.054)
    ap.add_argument("--max-iter", type=int, default=4)
    ap.add_argument("--add", action="store_true", help="opt-in: when no single move closes a tap, append one light added tap")
    ap.add_argument("--sidecar", help="landed sidecar (clock_landing_table) whose collector trees are republished too")
    ap.add_argument("--sidecar-out", help="where the republished sidecar is written (required with --sidecar)")
    ap.add_argument("--covered-from", help="BEFORE plan (tap rule held there): re-site the taps the edit in PLAN covered (COVERED-TAP-1129)")
    a = ap.parse_args()
    if bool(a.sidecar) != bool(a.sidecar_out):
        ap.error("--sidecar and --sidecar-out go together")
    raw = S.load(a.plan)
    P = S.Plan(raw, a.plan)
    want = a.types.split(",") if a.types else sorted(P.types)
    recs = []
    P0 = S.Plan(S.load(a.covered_from), a.covered_from) if a.covered_from else None
    for tn in want:
        if _mode(P, tn) not in MODES:
            continue
        if P0 is not None and tn in P0.types and covered(P, tn):
            rec = dict(type=tn, covered=True, before="covered: " + ",".join(covered(P, tn)), published_tree=published_tree(raw, tn) is not None,
                       tree_matched_before=_matches_or_false(P, raw, tn))
            try:
                rec["moves"] = resite_covered(P0, P, raw, tn, a.step)
            except ValueError as e:
                rec.update(moves=[], unfixable=str(e))
            S_reset_cache(P)
            rec["after"] = check(P, tn)
            if rec["after"] is None and rec["published_tree"]:
                rec["reset_guard"] = reset_guard(P, raw, tn)
            recs.append(rec)
            continue
        if check(P, tn) is None:
            continue
        recs.append(fix_type(P, raw, tn, a.step, a.max_iter, add=a.add))
    side = json.loads(Path(a.sidecar).read_text()) if a.sidecar else None
    S_reset_cache(P)
    for r in recs:
        if r["after"] is None and r["moves"] and r["published_tree"]:
            # a covered-tap type is fixed once check() passes: the edit that covered the tap already changed the type, so
            # its collector_tree is the editor's to republish (hard_ring_seat / type_split rule); only noted here
            note = "tree" if r.get("covered") else "after"
            if not r["tree_matched_before"]:
                r[note] = "published collector_tree was stale before the fix: not republished"
                continue
            if side is None:
                r[note] = "reset relays re-sited: rerun with --sidecar to republish the collector_tree"
                continue
            r["republished"] = dict(zip(("relays_before", "relays_after", "relays_changed"), republish(P, raw, r["type"], side)))
    rep = dict(plan=a.plan, out=a.out, failing=len(recs), fixed=sum(1 for r in recs if r["after"] is None), types=recs)
    if side is not None:
        Path(a.sidecar_out).write_text(json.dumps(side, separators=(",", ":")))
    Path(a.out).write_text(dumps_like(raw, Path(a.plan).read_text()))
    if a.report:
        Path(a.report).write_text(json.dumps(rep, indent=1))
    print(json.dumps(dict(failing=rep["failing"], fixed=rep["fixed"],
                          moves=[(r["type"], m["tap"], m["old_xy"], m["new_xy"], m.get("move_um", "added")) for r in recs for m in r["moves"]],
                          republished={r["type"]: r["republished"] for r in recs if r.get("republished")},
                          unfixable=[(r["type"], r.get("unfixable") or r["after"]) for r in recs if r["after"] is not None],
                          tree_notes={r["type"]: r["tree"] for r in recs if r.get("tree")})))
    return 0 if rep["fixed"] == rep["failing"] else 1


if __name__ == "__main__":
    sys.exit(main())
