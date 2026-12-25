#!/usr/bin/env python3
"""C5 LINEAGE, PLAN-SPECIFIC one-off (KV-AREA-C1 12-09, pushed from the private gate dir so the publishable arm runs from main): rows_kv_hgxy.py IN OUT REPORT --cuts HG_WIDEN.json [--hg-cuts HG_WIDEN.json] [--cuts-for REGEX=HG_WIDEN.json ...] [--asbuilt A.json] [--no-reset-post] [--no-refit]
(HG-WIDEN-PLAN 12-06)  Grow every KV hg slot in x AND y by the block kit's own cut map ([cut, add] pairs, type frame: a point at v moves
by the sum of the adds of cuts <= v).  This is NOT a second stretch mechanism: die_frame_stretch.apply moves the die (one monotone step
map per axis); only its step solver is replaced by the explicit steps built here from the kit cuts of every hg instance (through its
orient).  Rows / columns shared with other partitions stretch them too; a type whose instances are cut differently is split.
--cuts is the default for every hg type, --cuts-for overrides by type regex (kv3_hg has its own y cuts).
--family REGEX (repeatable; PV-WIDEN 12-06) grows further families in the SAME die step map, each with its own --cuts-for file
(e.g. --family '^kv3_pv' --cuts-for '^kv3_pv=PV_WIDEN.json': the PV pair / join y gaps); --only-family drops the hg default."""
import json, os, re, sys
from pathlib import Path

# KV-AREA-C1 private copy of rows_kv_hgxy.py (rt 405611d6c212): die_cuts merges overlapping bands (kv3_pv_v1n spans
# the pv + pve columns) into the union of the die cuts; refused only when two partitions cut their common range differently.
HERE = Path(os.environ.get("OT_KVS_TOOLS") or Path(__file__).resolve().parent)
sys.path.insert(0, str(HERE))
import die_frame_stretch as DF

# KV-AREA-C1 REACHFIX 12-08: coordinate keys die_frame_stretch's walker does not know, so they stayed at their pre-stretch x inside
# stretched types (G0 saw 4 export relay legs 975-1893 um; die_islands_um / reserved stack_um / reset sites were silent).  All
# occur only under partition_types, as points or rects.
DF.POINT_KEYS |= {"export_relay_xy_um", "status_pins_xy_um", "reset_sites_um", "start_sites_um", "leaf_um", "collector_root_xy"}
DF.RECT_KEYS |= {"stack_um", "die_islands_um", "freg_rect_um", "keepout_um"}
# (c4) the published collector tree's root / start_in / outs and clock.reach_fix_sinks [x, y, w] were also left in the old frame: the
# reset contract then read "collector root moved" on stretched types.  All point data, partition types only.
DF.POINT_KEYS |= {"root", "outs", "start_in", "reach_fix_sinks", "site_um"}   # (c5) reg_leaf_split[].copies[].site_um

HG_DEFAULT = r"^kv3_hg(_|$)"
HG = HG_DEFAULT
GRID = 8.64


def keep_site_sizes(old_types, new_types):
    """a small site rect (reserved stack_um, die island) with a corner on each side of a cut is not a band: keep its size, anchored on
    its mapped type-frame low corner (type frame, so mirrored copies agree).  -> number of rects restored"""
    n = 0

    def go(a, b, hit):
        nonlocal n
        if isinstance(a, dict) and isinstance(b, dict):
            for k, v in a.items():
                if k in b:
                    go(v, b[k], hit or k in ("stack_um", "die_islands_um", "freg_rect_um"))
        elif isinstance(a, list) and isinstance(b, list):
            if hit and len(a) == 4 == len(b) and all(DF.isnum(x) for x in a + b):
                w, h = a[2] - a[0], a[3] - a[1]
                if abs((b[2] - b[0]) - w) > 1e-3 or abs((b[3] - b[1]) - h) > 1e-3:
                    b[2], b[3] = round(b[0] + w, 6), round(b[1] + h, 6)
                    n += 1
            else:
                for x, y in zip(a, b):
                    go(x, y, hit)
    for tn, t in new_types.items():
        if tn in old_types:
            go(old_types[tn], t, False)
    return n


def map_sink_bins(types, maps, plan_path, root):
    """clock.sink_bins_file (placed register inventory, type frame) is an external input die_frame_stretch does not move: write a copy
    with every bin centre through the type map beside the plan and point the type at it.  -> {type: bins moved}"""
    import taps
    done = {}
    out_rel = Path("physical/die_plan/qwen_kvsys/plan_of_record/sink_bins_kvarea")
    for tn, f in sorted((tn, (types[tn].get("clock") or {}).get("sink_bins_file")) for tn in maps):
        if not f:
            continue
        doc = json.loads(taps.input_path(f, Path(plan_path).parent if plan_path else None).read_text())
        rows, n = [], 0
        for r in doc["bins"]:
            q = [round(v, 4) for v in maps[tn]([float(r[0]), float(r[1])])[:2]]
            n += abs(q[0] - r[0]) > 1e-3 or abs(q[1] - r[1]) > 1e-3
            rows.append(q + list(r[2:]))
        if not n:
            continue
        doc["bins"], doc["stretched_from"] = rows, str(f)
        dst = Path(root or Path.cwd()) / out_rel / (tn + "__stretched.json")
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(json.dumps(doc, separators=(",", ":")) + "\n")
        types[tn]["clock"]["sink_bins_file"] = str(out_rel / dst.name)
        done[tn] = n
    return done


def load_cuts(path):
    r = json.loads(Path(path).read_text())
    out = []
    for key in ("xcuts_um", "ycuts_um"):
        c = sorted((float(a), float(b)) for a, b in r[key])
        for _, add in c:
            if add <= 0 or abs(add / GRID - round(add / GRID)) > 1e-6:
                raise SystemExit(f"hgxy: add {add} in {path} is not a positive multiple of {GRID}")
        out.append(c)
    return out


def die_cuts(raw, cuts_of):
    """cuts_of(type) -> [xcuts, ycuts].  -> per axis sorted [(die threshold, add)]; instances sharing a die band must agree"""
    pt = raw["partition_types"]
    bands = [{}, {}]
    for p in raw["partitions"]:
        if not re.search(HG, p["type"]):
            continue
        c, wh, o = cuts_of(p["type"]), pt[p["type"]]["outline_um"], p.get("orient", "R0")
        for ax in (0, 1):
            if not c[ax]:            # a family cut on one axis only (PV: y gaps) claims no band on the other axis
                continue
            x0 = p["origin_um"][ax]
            flip = o in DF.FLIP[ax]
            lst = tuple(sorted((round(x0 + (wh[ax] - v if flip else v), 6), add) for v, add in c[ax]))
            key = (round(x0, 6), round(x0 + wh[ax], 6))
            old = bands[ax].setdefault(key, lst)
            if [a for _, a in old] != [a for _, a in lst] or any(abs(u - v) > 1e-3 for (u, _), (v, _) in zip(old, lst)):
                raise SystemExit(f"hgxy: {p['name']}: axis {'xy'[ax]} band {key} cut differently by two hg instances: {old} vs {lst}")
    out = []
    for ax in (0, 1):
        spans = sorted(bands[ax])
        for i, a in enumerate(spans):
            for b in spans[i + 1:]:
                lo, hi = max(a[0], b[0]), min(a[1], b[1])
                if hi - lo <= 1e-6:
                    continue
                inside = lambda k: [c for c in bands[ax][k] if lo - 1e-3 < c[0] < hi + 1e-3]
                u, v = inside(a), inside(b)
                if len(u) != len(v) or any(abs(p - q) > 1e-3 or abs(m - n) > 1e-6 for (p, m), (q, n) in zip(u, v)):
                    raise SystemExit(f"hgxy: hg bands cut their common range differently on axis {'xy'[ax]}: {a} {u} vs {b} {v}")
        merged = []
        for c in sorted(c for k in spans for c in bands[ax][k]):
            if merged and abs(merged[-1][0] - c[0]) <= 1e-3:
                if abs(merged[-1][1] - c[1]) > 1e-6:
                    raise SystemExit(f"hgxy: two adds at die {'xy'[ax]} {c[0]}: {merged[-1]} vs {c}")
                continue
            merged.append(c)
        out.append(merged)
    return out


def step_of(cuts):
    run, thr = 0, []
    for u, add in cuts:
        run += int(round(add / GRID))
        thr.append((u, run))
    return DF.Step(thr)


def stretch(raw, cuts_of, plan_path=None, reset_post=False, retap=True):
    dc = die_cuts(raw, cuts_of)
    steps = [step_of(c) for c in dc]
    saved = DF.solve_axis
    DF.solve_axis = lambda groups, cross, ax, *a, **k: steps[ax]
    try:
        new, rep = DF.apply(raw, HG, gap=0.0, grid=GRID, cross=False, plan_path=plan_path, retap=retap, reset_post=reset_post,
                            split_multi=True)
    finally:
        DF.solve_axis = saved
    rep["die_cuts_um"] = {"x": dc[0], "y": dc[1]}
    want = {}
    for p in raw["partitions"]:
        if re.search(HG, p["type"]):
            c, wh = cuts_of(p["type"]), raw["partition_types"][p["type"]]["outline_um"]
            want[p["name"]] = [round(wh[ax] + sum(a for _, a in c[ax]), 6) for ax in (0, 1)]
    got = {p["name"]: new["partition_types"][p["type"]]["outline_um"] for p in new["partitions"] if p["name"] in want}
    rep["hg_slots"] = len(want)
    rep["hg_outlines_um"] = sorted({tuple(v) for v in got.values()})
    rep["hg_outline_errors"] = [f"{n}: {got[n]} != {want[n]}" for n in sorted(want) if max(abs(a - b) for a, b in zip(got[n], want[n])) > 1e-3]
    return new, rep


def map_sidecar(side, raw, new, cuts_rep):
    """as-built clock landing table: region boxes = bbox of their partitions in the new plan; collector.types.<type> points through
    the type map of the type's first instance (rects corner by corner)"""
    P = {p["name"]: p for p in new["partitions"]}
    T = new["partition_types"]
    n = dict(regions=0, types=0, points=0)
    for r in side.get("regions") or []:
        ps = r.get("parts") or []
        if r.get("box_um") and ps and all(x in P for x in ps):
            rs = [DF.part_rect(P[x], T) for x in ps]
            r["box_um"] = [min(q[0] for q in rs), min(q[1] for q in rs), max(q[2] for q in rs), max(q[3] for q in rs)]
            n["regions"] += 1
    steps = [step_of(cuts_rep[a]) for a in "xy"]
    saved = DF.solve_axis
    DF.solve_axis = lambda groups, cross, ax, *a, **k: steps[ax]
    try:
        F = DF.Field(raw, HG, gap=0.0, grid=GRID, cross=False)
    finally:
        DF.solve_axis = saved
    first = {}
    for p in raw["partitions"]:
        first.setdefault(p["type"], p["name"])
    keys = {"xy_um", "pin_xy_um", "status_pins_xy_um", "up_xy", "collector_root_xy", "reset_entry_um",
            "xy", "pin_um", "outs", "root", "start_in"}     # (c5) sidecar tree: relays / core_resets / outs / root / start_in
    for tn, t in ((side.get("collector") or {}).get("types") or {}).items():
        if tn not in first or not F.changed(first[tn]):
            continue
        M = DF.TypeMap(F, first[tn])
        n["types"] += 1
        for b in (t.get("bus_geometry") or {}).values():             # keyed by bus name
            if b.get("window_um") and b.get("face") in ("N", "S", "E", "W"):
                b["window_um"] = M.window(b["face"], b["window_um"])

        def go(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in ("edges",):
                        continue
                    if k in keys and v:
                        o[k] = DF._map_pts(v, M.pt)
                        n["points"] += 1
                    elif k == "rect_um" and v:
                        o[k] = DF._map_rects(v, M.rect)
                        n["points"] += 1
                    else:
                        go(v)
            elif isinstance(o, list):
                for v in o:
                    go(v)
        go(t)
    return n


def set_families(regexes, with_hg=True):
    """the type regex every helper matches (module HG): the hg default plus the --family regexes"""
    global HG
    fam = ([HG_DEFAULT] if with_hg else []) + list(regexes)
    if not fam:
        raise SystemExit("hgxy: --only-family needs at least one --family REGEX")
    HG = "|".join(f"(?:{r})" for r in fam) if len(fam) > 1 else fam[0]
    return HG


def main(argv):
    pin, pout, report = argv[:3]
    a = argv[3:]
    set_families([v for i, v in enumerate(a) if i and a[i - 1] == "--family"], with_hg="--only-family" not in a)
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    default = load_cuts(opt("--cuts")) if opt("--cuts") else None
    over = [(re.compile(v.split("=", 1)[0]), load_cuts(v.split("=", 1)[1])) for i, v in enumerate(a) if i and a[i - 1] == "--cuts-for"]
    if opt("--hg-cuts"):                                       # the base kv3_hg type (no regex to quote in a row spec)
        over.append((re.compile(r"^kv3_hg$"), load_cuts(opt("--hg-cuts"))))
    def cuts_of(tn):
        c = next((c for rx, c in over if rx.search(re.sub(r"__i\d+$", "", tn))), default)
        if c is None:
            raise SystemExit(f"hgxy: no cut map for {tn}: give --cuts or a matching --cuts-for")
        return c
    # KV-AREA-C1: move the density added taps the new base grid covers BEFORE die_frame_reset.post loads the plan (one bad tap fails
    # every type's reset re-site: 59 reset_post_errors on the first static run)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import die_frame_reset as DR
    import kvc1_taps
    tap_moves, post0 = {}, DR.post

    def post(old_view, new_, maps, plan_path, root, *args, **kw):
        print("KVC3_SITES restored", keep_site_sizes(old_view["partition_types"], new_["partition_types"]))
        # (c5) reset.consumer_sites_um = [[name, x, y]]: the frozen tap view the reset solve reads instead of the clock taps
        nc = 0
        for tn, f_ in maps.items():
            for r_ in ((new_["partition_types"][tn].get("reset") or {}).get("consumer_sites_um") or []):
                q = f_([r_[1], r_[2]])[:2]
                nc += abs(q[0] - r_[1]) > 1e-6 or abs(q[1] - r_[2]) > 1e-6
                r_[1], r_[2] = q
        print("KVC5_CONSUMERS sites moved", nc)
        bm = map_sink_bins(new_["partition_types"], maps, plan_path, root)
        print("KVC4_BINS types", len(bm), "bins moved", sum(bm.values()))
        tap_moves.update(kvc1_taps.legalize(new_, list(maps), plan_path))
        # a split copy (<type>__iN) has no instance in the pre-move plan, so die_frame_reset's old tree raised KeyError: give the old
        # view the same instance -> copy assignment as the new plan (the copy's rows there are the parent's)
        used = {p["type"] for p in old_view["partitions"]}
        now = {p["name"]: p["type"] for p in new_["partitions"]}
        old_view = dict(old_view, partitions=[dict(p, type=now[p["name"]]) if now.get(p["name"]) not in used
                                              and now.get(p["name"]) in old_view["partition_types"] else p for p in old_view["partitions"]])
        return post0(old_view, new_, maps, plan_path, root, *args, **kw)
    DR.post = post
    raw = json.loads(Path(pin).read_text())
    new, rep = stretch(raw, cuts_of, plan_path=pin, reset_post="--no-reset-post" not in a)
    viol = list(rep["placement_errors"]) + rep["hg_outline_errors"]
    import kvc1_frame
    rep["frame_shift_declared"] = len(kvc1_frame.declare(raw, new, rep["die_cuts_um"]["x"]))
    print("KVC5_FRAME declared", rep["frame_shift_declared"])
    rep["c1_tap_moves"] = tap_moves
    print("KVC1_TAPS types", len(tap_moves), "taps", sum(map(len, tap_moves.values())))
    if "--no-refit" not in a:
        import rigid_refloor as R
        import schema as S
        import rows_kv_hgstrip as H
        changed = {p["name"]: p["type"] for p in new["partitions"] if p["type"] in rep["types"]}
        base = json.loads(Path(pin).read_text())
        for p in new["partitions"]:                     # a split copy has no base row: compare it with its parent type
            tn = p["type"]
            if tn not in base["partition_types"]:
                base["partition_types"][tn] = base["partition_types"][rep["split_types"][tn]]
                next(q for q in base["partitions"] if q["name"] == p["name"])["type"] = tn
        rep["hops_over_after_stretch"] = len(R.new_hop_overs(base, new, 405.0))
        try:
            H.refit_insert(new, base, changed, rep, R, S, rounds=14)
        except Exception as e:  # noqa: BLE001  reported; G0 decides
            rep["refit_error"] = f"{type(e).__name__}: {str(e)[:300]}"
        rep["hops_over_final"] = R.new_hop_overs(base, new, 405.0)
        rep["die_relays_stale"] = R.drop_stale_die_relays(new)
    asbuilt = opt("--asbuilt")
    if asbuilt and not viol:
        sc = Path(json.loads(Path(asbuilt).read_text())["clock_landing_table"])
        sc = sc if sc.is_absolute() else Path.cwd() / sc
        real = sc.resolve()
        if not real.is_relative_to(Path.cwd().resolve().parent):
            raise SystemExit(f"hgxy: {real} lies outside the gate out dir; run on a private fork")
        side = json.loads(sc.read_text())
        rep["sidecar"] = map_sidecar(side, raw, new, rep["die_cuts_um"])
        tmp = real.with_name(real.name + f".{os.getpid()}.tmp")
        tmp.write_text(json.dumps(side, separators=(",", ":")) + "\n")
        os.replace(tmp, real)
    rep["intended_drops"] = sorted(f"DROP partition_types.{tn}.*  # x/y-moved coordinate records of a stretched type" for tn in rep["types"])
    rep["intended_drops"] += sorted(f"clock.{t}.per_port_ps.{tn}.*" for tn in rep["types"] for t in ("tap_window", "tap_offset"))
    rep["normalize_drops"] = [f"partition_types.{tn}.clock.added_taps*" for tn in rep["types"]]
    rep["tap_types"] = sorted(rep["types"])
    rep["violations"] = viol
    Path(pout).write_text(json.dumps(new, separators=(",", ":")) + "\n")
    Path(report).write_text(json.dumps(rep, indent=1, default=str) + "\n")
    print("KV_HGXY", json.dumps({k: rep.get(k) for k in ("die_outline_um", "hg_slots", "hg_outlines_um", "types_changed", "hops_over_after_stretch",
                                                          "refit_error", "sidecar")}, default=str),
          "split", len(rep.get("split_types") or {}), "hops_final", len(rep.get("hops_over_final") or {}), "reset_post_errors", len(rep.get("reset_post_errors") or []))
    if viol:
        raise SystemExit("KV_HGXY SELF-GATE FAIL: " + "; ".join(viol[:12]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
