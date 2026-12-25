#!/usr/bin/env python3
"""kv_arm_taps.py BASE_PLAN PLAN_IN PLAN_OUT REPORT [--types T1,T2]   (KV-REFLOW 12-11; cwd = the launch / view tree, tools/die_plan on its path)

Tap names after a grown-die plan.  die_frame_stretch re-derives the taps of the cut types, but a density type keeps clock.added_taps by NAME and
the density base (taps._density_base) of the new geometry has another count, so PRE fails TAPNAME (added_taps must be clk_t<base>..), TAPNAME-RETAP
(stale clk_t references) and TAPOFF (missing rows / the grid unsolvable).  Three steps, each the existing tool, none hand-set:
  1. tapname: rename the added taps of each density type to clk_t<base+i> (and every reference, whole type subtree + die tap_offset / tap_window rows),
     the rule of KV-AREA-HUB edgem/tapname.py;
  2. retap.repoint(BASE_PLAN, plan): every tap reference whose name is no longer a tap goes to the tap nearest its old site; tap_offset rows follow;
  3. (before 2) a density-type legalizer: an added tap that violates outline / halo / tap spacing moves to the nearest legal site (schema.tap_clear), the rule of die_frame_stretch.legalize_added_taps with the taps a density type really has; then tap_offset_cover.fill.
Run after reflow_kv and before kv_arm_fix (the START release is read from the reset tree the taps define)."""
import json, os, re, sys
from pathlib import Path

NAME = re.compile(r"^clk_t\d+$")


def ren(o, m):
    """rename strings equal to a key of m and dict keys equal to one, everywhere (all at once, no chaining)"""
    if isinstance(o, dict):
        return {(m.get(k, k) if isinstance(k, str) else k): ren(v, m) for k, v in o.items()}
    if isinstance(o, list):
        return [ren(v, m) for v in o]
    if isinstance(o, str) and o in m:
        return m[o]
    return o


def flagged_types(findings):
    """type names named by FAIL/WARN TAPNAME, TAPNAME-RETAP, TAPOFF-MISSING, TAPOFF-UNCHECKED lines"""
    out = []
    for f in findings:
        m = re.search(r"(?:TAPNAME-RETAP|TAPNAME|TAPOFF-MISSING|TAPOFF-UNCHECKED) (\S+?):", str(f))
        if m and m.group(1) not in out:
            out.append(m.group(1))
    return out


def tapname_map(added, base_count):
    """{old name: clk_t<base+i>} for the added taps of a density type (only the names that change)"""
    new = ["clk_t%d" % (base_count + i) for i in range(len(added))]
    return {o["name"]: n for o, n in zip(added, new) if o["name"] != n}


def legalize_added(added, w, h, clear, taken, boxes, tap_clear, eps=1e-8):
    """added: [{name, xy}] in order (modified in place); an added tap the outline / halo / tap spacing no longer leaves legal moves to
    tap_clear(x, y, taken) (the nearest legal site).  -> [[name, old xy, new xy]].  `taken` grows with every kept / moved tap."""
    out = []
    taken = list(taken)
    for p in added:
        x, y = map(float, p["xy"])
        ok = (clear - eps <= x <= w - clear + eps and clear - eps <= y <= h - clear + eps
              and not any(abs(x - a) < clear - eps and abs(y - b) < clear - eps for a, b in taken)
              and not any(a + eps < x < c - eps and b + eps < y < d - eps for a, b, c, d in boxes))
        if not ok:
            nx, ny = tap_clear(x, y, taken)
            out.append([p["name"], [x, y], [round(nx, 6), round(ny, 6)]])
            p["xy"] = [round(nx, 6), round(ny, 6)]; x, y = p["xy"]
        taken.append((x, y))
    return out


def main(argv=None):
    a = argv or sys.argv[1:]
    base_path, plan_in, plan_out, report = a[:4]
    sel = a[a.index("--types") + 1].split(",") if "--types" in a else None
    sys.path.insert(0, str(Path.cwd() / "tools" / "die_plan"))
    os.environ.setdefault("OT_REPO_ROOT", str(Path.cwd()))
    os.environ["OT_PLAN_ROOT"] = os.pathsep.join(x for x in (str(Path(base_path).resolve().parent), os.environ.get("OT_PLAN_ROOT", "")) if x)
    import schema as S, taps, retap, tap_offset_cover as TC
    if "--auto" in a:                       # the types PRE's own tap classes flag on this plan (no hand-made list per arm)
        import plan_gate_pre as G
        found = list(G.check_tapname(plan_in, tree=str(Path.cwd()))) + list(G.check_tapoff(plan_in))
        sel = flagged_types(found)
        print("AUTO types", sel, flush=True)
        if not sel:
            Path(plan_out).write_text(Path(plan_in).read_text()); Path(report).write_text("{}\n"); print("kv_arm_taps: nothing flagged"); return 0
    from placement_obstacles import placement_boxes
    raw = json.loads(Path(plan_in).read_text())
    rep = {"tapname": {}, "retap": {}, "recentre": {}}
    P = S.Plan(raw, Path(plan_in))
    for tn in sorted(raw["partition_types"]):                                  # 1 tapname
        if sel and tn not in sel:
            continue
        t = raw["partition_types"][tn]; ck = t.get("clock") or {}
        if ck.get("tap_mode") != "density" or not ck.get("added_taps"):
            continue
        try:
            nb = len(taps._density_base(P, tn, True))
        except Exception as e:
            rep["tapname"][tn] = "skipped: %s" % str(e)[:120]
            continue
        m = tapname_map(ck["added_taps"], nb)
        if not m:
            continue
        raw["partition_types"][tn] = ren(t, m)
        for tab in ("tap_offset", "tap_window"):
            pp = ((raw.get("clock") or {}).get(tab) or {}).get("per_port_ps")
            if isinstance(pp, dict) and isinstance(pp.get(tn), dict):
                pp[tn] = ren(pp[tn], m)
        rep["tapname"][tn] = dict(base=nb, renamed=len(m))
        print("TAPNAME", tn, rep["tapname"][tn], flush=True)
    P = S.Plan(raw, Path(plan_in))                                              # 2 legalize (before the retap: it needs a solvable grid)
    for tn in sorted(raw["partition_types"]):
        t = raw["partition_types"][tn]; ck = t.get("clock") or {}
        if ck.get("tap_mode") != "density" or not ck.get("added_taps") or (sel and tn not in sel):
            continue
        clear = S.type_tap_clear(t); w, h = t["outline_um"]
        boxes = list(placement_boxes(t, halo=clear).values()) + [(x0 - clear, y0 - clear, x1 + clear, y1 + clear) for x0, y0, x1, y1 in ck.get("keepouts_um", [])]
        taken = [(x, y) for _, x, y, _ in S.core_taps(P, tn)] + [(x, y) for _, x, y, _, _ in taps._density_base(P, tn, True)]
        moved = legalize_added(ck["added_taps"], w, h, clear, taken, boxes, lambda x, y, tk: S.tap_clear(t, x, y, tk, strict=True))
        if moved:
            rep["recentre"][tn] = moved
            for row in moved:
                print("LEGALIZE", tn, row, flush=True)
    old_raw = json.loads(Path(base_path).read_text())                          # 3 retap against the bound base
    rep["retap"] = dict(retap.repoint(old_raw, raw, base_path, plan_in, types=sel) or {})
    print("RETAP types", sorted(rep["retap"]), flush=True)
    TC.fill(raw, plan_in)
    Path(plan_out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    Path(report).write_text(json.dumps(rep, indent=1, default=str) + "\n")
    print("kv_arm_taps done")
    return 0


if __name__ == "__main__":
    sys.exit(main())
