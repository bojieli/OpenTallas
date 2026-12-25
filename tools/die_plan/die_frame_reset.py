#!/usr/bin/env python3
"""die_frame_reset.py (COL-DIEFRAME 2026-12-06): the reset / landing / tap-window side of a die-frame stretch, so a stretched plan
comes out without the PRE classes DERIVEDNAME, LANDREMAP-BIND, LANDREMAP-NOREMAP and TAPOFF-MISSING.  Called by
die_frame_stretch.apply (and usable on its own:  die_frame_reset.py OLD_PLAN NEW_PLAN OUT --report R.json  with a NEW plan whose
type coordinates were moved by an identity map, i.e. an outline-only event).

A stretch moves cores, taps and ft slots; the generated reset wavefront is then re-solved by every reader with other relay
counts, depths and names (rst_rl_<k> is build order).  Three things name that solve literally:
  1. landing references of a type (clock.landing_reader_start / landing_writer_start / landing_local_resets, the collector egress
     node, ...: every rst_rl_<k> string under clock, collector_tree excluded) and its clock.reset_tree_anchor;
  2. reset.die_relays (parent / site of the die wavefront);
  3. clock.tap_window / tap offset per_port_ps rows of the re-derived taps.
resite():   per changed type, every referenced relay name keeps its PLACE: old site (the old anchor record, else the old solve-time
            snapshot, else the old tree) -> through the type map of the stretch -> the relay of the NEW tree at that place: the same
            depth nearest within the anchor tolerance (class 'same_depth'), else the nearest relay of any depth (class 'resited':
            the landing branch is re-sited, its release edge moves; latency is derived last, OWNER 12-06).  Ported relays are
            never picked.  The anchor is re-recorded on the NEW tree (reset_anchor.record), so the bind keeps every name.
die_relays(): reach_relay_plan.reset_relays on the stretched die (drop + re-plan).
tap_rows():   tap_offset_cover.fill on the changed types."""
import argparse, json, os, re, sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

NAME = re.compile(r"^rst_rl_\d+$")
SKIP = ("collector_tree", "reset_tree_anchor")


def ref_slots(t):
    """[(container, key, plan path)] of every rst_rl_<k> string under the type's clock section (plan_gate_pre.landing_reset_refs walk)"""
    out = []
    try:
        import plan_gate_pre as PG
        skip = set(getattr(PG, "LR_SKIP", SKIP)) | set(SKIP)
    except Exception:                                    # noqa: BLE001  (a tool tree without the checker)
        skip = set(SKIP)

    def walk(o, path):
        items = o.items() if isinstance(o, dict) else enumerate(o) if isinstance(o, list) else ()
        for k, v in items:
            if k in skip:
                continue
            if isinstance(v, str) and NAME.match(v):
                out.append((o, k, f"{path}/{k}"))
            else:
                walk(v, f"{path}/{k}")
    walk(t.get("clock") or {}, "clock")
    return out


def _d(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def pick(depth, site, relays, tol, ported=()):
    """-> (relay, class) for one old (depth, mapped site) on the new tree's relays [{q, depth, xy}]"""
    cands = [r for r in relays if r["q"] not in ported and NAME.match(r["q"])]
    if not cands:
        return None, "unresolved"
    same = [r for r in cands if int(r["depth"]) == int(depth)]
    if same:
        b = min(same, key=lambda r: (_d(r["xy"], site), r["q"]))
        if _d(b["xy"], site) <= tol + 1e-6:
            return b, "same_depth"
    b = min(cands, key=lambda r: (_d(r["xy"], site), abs(int(r["depth"]) - int(depth)), r["q"]))
    return b, "resited"


def old_sites(t_old, names, old_tree_fn):
    """{name: (depth, xy)} in the OLD type frame: anchor record, else solve-time snapshot, else the old tree"""
    ck = t_old.get("clock") or {}
    out = {}
    anc = (ck.get("reset_tree_anchor") or {}).get("relays") or {}
    for n in names:
        if n in anc:
            out[n] = (int(anc[n]["depth"]), list(anc[n]["xy"]))
    rest = [n for n in names if n not in out]
    if rest:
        ct = (ck.get("landing_contract") or {}).get("collector_tree")
        rel = ct.get("relays") if isinstance(ct, dict) else None
        by = {r["q"]: r for r in rel} if rel and all(isinstance(r, dict) and {"q", "depth", "xy"} <= set(r) for r in rel) else {}
        if not all(n in by for n in rest):
            by = {r["q"]: r for r in old_tree_fn()["relays"]}
        for n in rest:
            if n in by:
                out[n] = (int(by[n]["depth"]), list(by[n]["xy"]))
    return out


def resite(old_raw, new_raw, maps, plan_path, root):
    """landing references + anchors of every type in maps ({type: point map old type frame -> new type frame}).  -> report"""
    import schema as S
    import reset_tree as RT
    import reset_anchor as RA
    Pn = S.Plan(new_raw, plan_path)
    if not RT.wavefront(Pn):
        return {"skipped": "reset.release is not 'wavefront'"}
    Po = None
    rep = {"types": {}, "classes": Counter(), "errors": []}
    for tn in sorted(maps):
        t_new, t_old = new_raw["partition_types"][tn], old_raw["partition_types"][tn]
        slots = ref_slots(t_new)
        if not slots:
            continue
        names = sorted({c[k] for c, k, _ in slots})

        def old_tree():
            nonlocal Po
            if Po is None:
                Po = S.Plan(old_raw, plan_path)
            return RT.for_type(Po, tn)
        try:
            src = old_sites(t_old, names, old_tree)
            tree = RT.for_type(Pn, tn)
            ported = RA.ported(tree)
            tol = float(((t_old.get("clock") or {}).get("reset_tree_anchor") or {}).get("tol_um") or RT.relay_um(Pn, tn))
            by = {r["q"]: r for r in tree["relays"]}
            ren, cls = {}, Counter()
            for n in names:
                if n not in src:
                    cls["unresolved"] += 1
                    continue
                d, xy = src[n]
                site = maps[tn](xy)[:2]
                if n in by and int(by[n]["depth"]) == d and _d(by[n]["xy"], site) <= 1e-3 and n not in ported:
                    cls["kept"] += 1
                    continue
                r, c = pick(d, site, tree["relays"], tol, ported)
                cls[c] += 1
                if r is not None:
                    ren[n] = (r["q"], c, int(r["depth"]) - d, round(_d(r["xy"], site), 1), d, int(r["depth"]))
            depth_changed = []
            for c, k, path in slots:
                if c[k] in ren:
                    v = ren[c[k]]
                    if v[2]:                 # the release cycle of this branch moves: listed per reference, never silent
                        depth_changed.append({"path": path, "old": c[k], "new": v[0], "old_depth": v[4], "new_depth": v[5], "off_um": v[3]})
                    c[k] = v[0]
            if (t_new.get("clock") or {}).get("reset_tree_anchor") is not None or RA.refs(t_new):
                t_new["clock"]["reset_tree_anchor"] = RA.record(t_new, tree, root, tol)
            rep["types"][tn] = {"refs": len(slots), "names": len(names), "classes": dict(cls),
                                "resited": [[n, v[0], v[2], v[3]] for n, v in sorted(ren.items()) if v[1] == "resited"],
                                "depth_changed": depth_changed,
                                "unresolved": [n for n in names if n not in src]}
            rep["classes"].update(cls)
            rep["depth_changed_refs"] = rep.get("depth_changed_refs", 0) + len(depth_changed)
            if rep["types"][tn]["unresolved"]:
                rep.setdefault("unresolved_types", []).append(tn)
        except Exception as exc:                          # noqa: BLE001  one type must not stop the die
            rep["errors"].append(f"{tn}: {type(exc).__name__}: {str(exc)[:300]}")
    rep["classes"] = dict(rep["classes"])
    return rep


def die_relays(new_raw, plan_path):
    import schema as S
    import reset_tree as RT
    import reach_relay_plan as RR
    P = S.Plan(new_raw, plan_path)
    if not RT.wavefront(P):
        return {"skipped": "reset.release is not 'wavefront'"}
    new_raw.get("reset", {}).pop("die_relays", None)
    P = S.Plan(new_raw, plan_path)
    r = RR.reset_relays(P, new_raw)
    return {k: v for k, v in r.items() if k not in ("rows", "long_hops_after")}


def tap_rows(new_raw, plan_path, types):
    import tap_offset_cover as TC
    rx = "^(?:" + "|".join(re.escape(t) for t in sorted(types)) + ")$" if types else None
    rows = TC.fill(new_raw, plan_path=plan_path, types=rx, form="all")
    return {"rows": len(rows), "types": len({r.get("type") for r in rows if isinstance(r, dict)})}


def post(old_raw, new_raw, maps, plan_path, root, steps=("resite", "die_relays", "tap_rows")):
    """all three, each in its own try: a failing step is reported, never silent.  -> report"""
    rep = {}
    if root:                 # REPO-ROOT-1123: repo-relative plan inputs (core pin tables, sink bins) resolve in the plan tree, not the tool tree
        os.environ["OT_REPO_ROOT"] = str(Path(root).resolve())
    for name, fn in (("resite", lambda: resite(old_raw, new_raw, maps, plan_path, root)),
                     ("die_relays", lambda: die_relays(new_raw, plan_path)),
                     ("tap_rows", lambda: tap_rows(new_raw, plan_path, list(maps)))):
        if name not in steps:
            continue
        try:
            rep[name] = fn()
        except Exception as exc:                          # noqa: BLE001
            rep[name] = {"error": f"{type(exc).__name__}: {str(exc)[:500]}"}
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("old"); ap.add_argument("new"); ap.add_argument("out")
    ap.add_argument("--types", help="regex (default: every type whose dict differs between OLD and NEW)")
    ap.add_argument("--repo-root")
    ap.add_argument("--report")
    a = ap.parse_args(argv)
    old, new = json.load(open(a.old)), json.load(open(a.new))
    rx = re.compile(a.types) if a.types else None
    maps = {tn: (lambda q: q) for tn, t in new["partition_types"].items()
            if tn in old["partition_types"] and (rx.search(tn) if rx else t != old["partition_types"][tn])}
    root = a.repo_root or str(Path(a.new).resolve().parents[3])
    rep = post(old, new, maps, a.new, root)
    with open(a.out, "x") as f:
        json.dump(new, f, separators=(",", ":")); f.write("\n")
    if a.report:
        json.dump(rep, open(a.report, "w"), indent=1)
    print(json.dumps({k: ({x: y for x, y in v.items() if x != "types"} if isinstance(v, dict) else v) for k, v in rep.items()}))


if __name__ == "__main__":
    main()
