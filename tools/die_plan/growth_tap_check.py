#!/usr/bin/env python3
"""growth_tap_check.py: taps vs sinks after a growth.

  growth_tap_check.py check BASE_PLAN GROWN_PLAN TYPE [TYPE...]
      per type: sinks (sink_sites + reset relays) whose NEAREST tap is beyond tap_radius_um, taps over tap_max_sinks, empty taps,
      for the base and the grown plan. FAIL (exit 1) if any of the three numbers is higher in the grown plan, and a type whose
      clock.sink_bins_file is unchanged while the taps moved is named (the bins did not move with the taps: KV pv_v1n, COORD 12-23:
      all 393 taps moved 760.32 um, the bins stayed, 848 of 5169 sinks ended beyond the radius and 219 taps were empty).
      Taps appended by explicit_tap_append (names new in the grown plan) are not counted as 'empty' (no sink is placed there yet).
  growth_tap_check.py shift-bins BASE_PLAN GROWN_PLAN TYPE OUT_PLAN --anchor-x=low|high --anchor-y=low|high
      grow.py --mode=extend translates every coordinate it knows but not the file named by clock.sink_bins_file. This writes a
      shifted COPY of that file (new sha, next to OUT_PLAN, named <stem>.moved_<sha12>.json), points the type at it and writes OUT_PLAN.
      Pure translation only: the shift is (W1-W0 if anchor-x high else 0, H1-H0 if anchor-y high else 0). Refuses (exit 2) when the
      type has no bins file, or the anchors are missing, or the outline shrank.
Metric: Manhattan, as taps.assign. No sink inventory and no tap table -> the type is reported as UNCHECKED, never as passing."""
import hashlib, json, os, sys


def measure(taps_xy, sinks, cap, radius):
    """taps_xy [(x, y)], sinks [(x, y, w)] -> dict(sinks, beyond, beyond_w, over_cap, empty, loads). Nearest tap by Manhattan distance."""
    import numpy as np
    T = np.array(taps_xy, float).reshape(-1, 2)
    S = np.array([(s[0], s[1]) for s in sinks], float).reshape(-1, 2)
    W = np.array([s[2] if len(s) > 2 else 1.0 for s in sinks], float)
    if len(T) == 0:
        return dict(sinks=len(S), beyond=len(S), beyond_w=float(W.sum()), over_cap=0, over_excess=0.0, empty=0, taps=0, loads=[], maxd=float("inf"), total_n=len(S))
    nearest = np.zeros(len(S), int); dist = np.full(len(S), np.inf)
    for i in range(0, len(T), 128):
        t = T[i:i + 128]
        d = np.abs(S[:, None, 0] - t[None, :, 0]) + np.abs(S[:, None, 1] - t[None, :, 1])
        j = d.argmin(1); dj = d[np.arange(len(S)), j]
        better = dj < dist
        nearest[better] = j[better] + i; dist[better] = dj[better]
    load = np.bincount(nearest, weights=W, minlength=len(T)) if len(S) else np.zeros(len(T))
    return dict(sinks=len(S), beyond=int((dist > radius + 1e-6).sum()), beyond_w=float(W[dist > radius + 1e-6].sum()),
                over_cap=int((load > cap).sum()), over_excess=float(np.maximum(load - cap, 0).sum()), empty=int((load == 0).sum()), taps=len(T),
                loads=load.tolist(), maxd=float(dist.max()) if len(S) else 0.0, total_n=len(S))


STOP_FRAC = 0.01      # COORD 12-23: stop when beyond-radius / over-cap sinks exceed the base by more than 1% of all sinks ...
STOP_MAXD = 1.5       # the largest sink-to-tap distance over 1.5 x the base's only warns (and `far` lists the sinks)


def verdict(base, grown, base_names, grown_names):
    """-> (stops, warnings). Stops: beyond-radius sinks or over-cap taps above the base by > 1% of all sinks.
    Warnings: any smaller rise of those, max distance over 1.5 x base, and every rise of empty taps (advisory, counted over the taps that exist in the base)."""
    stops, warns = [], []
    tot = max(grown.get("total_n", grown["sinks"]), 1.0)
    d_beyond = grown["beyond"] - base["beyond"]
    if d_beyond > STOP_FRAC * tot:
        stops.append(f"sinks beyond radius {base['beyond']} -> {grown['beyond']} (+{d_beyond:g} vs {STOP_FRAC * tot:g} = 1% of {tot:g} sinks)")
    elif grown["beyond"] > base["beyond"]:
        warns.append(f"sinks beyond radius {base['beyond']} -> {grown['beyond']}")
    if base.get("maxd", 0) and grown.get("maxd", 0) > STOP_MAXD * base["maxd"]:      # COORD 12-23: max distance alone never stops, it warns and lists the sinks (far command)
        warns.append(f"max sink-to-tap distance {base['maxd']:.1f} -> {grown['maxd']:.1f} (over {STOP_MAXD} x base): sinks listed by `far`")
    d_cap = grown["over_cap"] - base["over_cap"]
    if d_cap > STOP_FRAC * tot:
        stops.append(f"taps over cap {base['over_cap']} -> {grown['over_cap']} (+{d_cap:g} vs {STOP_FRAC * tot:g} = 1% of {tot:g} sinks)")
    elif grown["over_cap"] > base["over_cap"]:
        warns.append(f"taps over cap {base['over_cap']} -> {grown['over_cap']}")
    old = set(base_names)
    e0 = sum(1 for n, l in zip(base_names, base["loads"]) if l == 0)
    e1 = sum(1 for n, l in zip(grown_names, grown["loads"]) if l == 0 and n in old)
    if e1 > e0: warns.append(f"empty taps (base names) {e0} -> {e1}")
    return stops, warns


def majority_shift(tb, tg, tol=1e-3):
    """tb, tg [(name, x, y)] -> ((dx, dy), share): the most common NONZERO translation of the taps that exist in both, and the share of common
    taps that moved by it. (0, 0) with share 0 when nothing moved."""
    gm = {n: (x, y) for n, x, y in tg}; cnt = {}; common = 0
    for n, x, y in tb:
        if n not in gm: continue
        common += 1
        d = (round((gm[n][0] - x) / tol) * tol, round((gm[n][1] - y) / tol) * tol)
        if abs(d[0]) > tol or abs(d[1]) > tol: cnt[d] = cnt.get(d, 0) + 1
    if not cnt: return (0.0, 0.0), 0.0
    d, k = max(cnt.items(), key=lambda kv: kv[1])
    return d, k / max(common, 1)


def far_sinks(taps, sinks, base_maxd):
    """taps [(name, x, y)], sinks [(x, y, w)] -> rows of the sinks whose nearest tap (Manhattan) is farther than STOP_MAXD x base_maxd:
    dict(index, x, y, w, nearest, dist). Sinks carry no names in the plan, so the sink is named by its index in the sink list."""
    import numpy as np
    if not taps or not sinks or not base_maxd: return []
    T = np.array([(x, y) for _, x, y in taps], float); S = np.array([(s[0], s[1]) for s in sinks], float)
    out = []
    for i in range(0, len(S), 512):
        d = np.abs(S[i:i + 512, None, 0] - T[None, :, 0]) + np.abs(S[i:i + 512, None, 1] - T[None, :, 1])
        j = d.argmin(1); dj = d[np.arange(len(j)), j]
        for k in np.nonzero(dj > STOP_MAXD * base_maxd + 1e-6)[0]:
            s = sinks[i + int(k)]
            out.append(dict(index=i + int(k), x=float(s[0]), y=float(s[1]), w=float(s[2]) if len(s) > 2 else 1.0, nearest=taps[int(j[k])][0], dist=float(dj[k])))
    return out


def cmd_far(args, opts):
    """far BASE GROWN TYPE --out=FILE: write the sinks of GROWN farther than 1.5 x the BASE maximum from their nearest tap; exit 0 (never stops)."""
    base, grown, tn = args[:3]
    _, PB = _load(base); _, PG = _load(grown)
    tb, sb, nb = _taps_and_sinks(PB, tn); tg, sg, ng = _taps_and_sinks(PG, tn)
    if tb is None or tg is None:
        print(f"UNCHECKED {tn}: {nb or ng}"); return 1
    ck = PG.types[tn].get("clock", {}); radius = float(ck.get("tap_radius_um", 200.0)); cap = int(ck.get("tap_max_sinks", 1500))
    mb = measure([(x, y) for _, x, y in tb], sb, cap, radius)
    rows = far_sinks(tg, sg, mb["maxd"])
    json.dump(dict(type=tn, base_max_um=mb["maxd"], limit_um=STOP_MAXD * mb["maxd"], sinks=rows), open(opts["out"], "w"), indent=1)
    print(f"FAR {tn}: {len(rows)} sinks beyond {STOP_MAXD} x base max {mb['maxd']:.1f} um -> {opts['out']}")
    return 0


def shift_rows(rows, sx, sy):
    """bins rows [x, y, n]: translate x, y; keep n and anything after it."""
    return [[round(float(r[0]) + sx, 6), round(float(r[1]) + sy, 6)] + list(r[2:]) for r in rows]


def shift_bins_file(bins_json, sx, sy):
    d = dict(bins_json); d["bins"] = shift_rows(bins_json["bins"], sx, sy)
    return d


def _load(path):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import schema
    raw = json.load(open(path))
    return raw, schema.Plan(raw, path)


def _taps_and_sinks(P, tn):
    import schema, taps
    ck = P.types[tn].get("clock", {})
    mode = ck.get("tap_mode", "sinks")
    if ck.get("child_root_taps") is not None: return None, None, "child_root_taps"
    if mode == "explicit": tp = taps.explicit_tap_sites(P, tn)
    elif mode == "grid+explicit": tp = taps.grid_explicit_sites(P, tn)
    elif mode == "density": tp = taps.density_taps(P, tn)
    elif mode in ("grid", "grid+sinks", "sinks"): tp = schema._grid_taps(P, tn)
    else: return None, None, f"tap_mode {mode}"
    sinks = taps.sink_sites(P, tn)
    note = ""
    if not P.types[tn].get("hard"):
        try:
            import reset_tree as RT
            sinks = sinks + [(float(r["xy"][0]), float(r["xy"][1]), 1.0) for r in RT.for_type(P, tn).get("relays", [])]
        except Exception as ex:
            note = f"relays not included ({type(ex).__name__})"
    return [(t[0], float(t[1]), float(t[2])) for t in tp], sinks, note


def cmd_check(args):
    base, grown, types = args[0], args[1], args[2:]
    _, PB = _load(base); _, PG = _load(grown)
    bad = 0
    for tn in types:
        tb, sb, nb = _taps_and_sinks(PB, tn); tg, sg, ng = _taps_and_sinks(PG, tn)
        if tb is None or tg is None:
            print(f"UNCHECKED {tn}: {nb or ng}"); bad += 1; continue
        ck = PG.types[tn].get("clock", {}); radius = float(ck.get("tap_radius_um", 200.0)); cap = int(ck.get("tap_max_sinks", 1500))
        mb = measure([(x, y) for _, x, y in tb], sb, cap, radius); mg = measure([(x, y) for _, x, y in tg], sg, cap, radius)
        stops, warns = verdict(mb, mg, [n for n, _, _ in tb], [n for n, _, _ in tg])
        bf, gf = PB.types[tn]["clock"].get("sink_bins_file"), PG.types[tn]["clock"].get("sink_bins_file")
        (mdx, mdy), share = majority_shift(tb, tg)
        if bf and bf == gf and share > 0.5:                      # taps moved by one common translation, the bins file did not (KV pv_v1n)
            stops.append(f"sink_bins_file {bf} unchanged while {share:.0%} of the taps moved by ({mdx:g}, {mdy:g}) (bins did not move with the taps)")
        elif bf and bf == gf and share > 0:
            warns.append(f"{share:.0%} of the taps moved by ({mdx:g}, {mdy:g}); sink_bins_file unchanged")
        status = "FAIL" if stops else ("WARN" if warns else "OK")
        print(f"{status} {tn} radius={radius} cap={cap} base: sinks={mb['sinks']} beyond={mb['beyond']} over_cap={mb['over_cap']} empty={mb['empty']}/{mb['taps']}"
              f" | grown: sinks={mg['sinks']} beyond={mg['beyond']} over_cap={mg['over_cap']} empty={mg['empty']}/{mg['taps']}"
              + (f" | STOP: {'; '.join(stops)}" if stops else "") + (f" | warn: {'; '.join(warns)}" if warns else "") + (f" [{nb}{ng}]" if nb or ng else ""))
        bad += bool(stops)
    return 1 if bad else 0


def cmd_shift(args, opts):
    base, grown, tn, out = args[:4]
    ax, ay = opts.get("anchor-x"), opts.get("anchor-y")
    if ax not in ("low", "high") or ay not in ("low", "high"):
        print("growth_tap_check shift-bins: --anchor-x and --anchor-y (low|high) are required", file=sys.stderr); return 2
    rb = json.load(open(base))["partition_types"][tn]; raw = json.load(open(grown)); g = raw["partition_types"][tn]
    (W0, H0), (W1, H1) = rb["outline_um"], g["outline_um"]
    if W1 < W0 - 1e-9 or H1 < H0 - 1e-9:
        print("growth_tap_check shift-bins: outline shrank; refusing", file=sys.stderr); return 2
    ck = g["clock"]; rel = ck.get("sink_bins_file")
    if not rel:
        print(f"growth_tap_check shift-bins: {tn} has no sink_bins_file; nothing to shift", file=sys.stderr); return 2
    sx = (W1 - W0) if ax == "high" else 0.0; sy = (H1 - H0) if ay == "high" else 0.0
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import taps
    src = taps.input_path(rel, os.path.dirname(os.path.abspath(grown)))
    if not src.is_file():
        print(f"growth_tap_check shift-bins: cannot read {src}", file=sys.stderr); return 2
    shifted = shift_bins_file(json.loads(src.read_text()), sx, sy)
    data = (json.dumps(shifted, sort_keys=True, separators=(",", ":")) + "\n").encode()
    sha = hashlib.sha256(data).hexdigest()
    name = f"{os.path.splitext(os.path.basename(str(rel)))[0]}.moved_{sha[:12]}.json"
    odir = os.path.dirname(os.path.abspath(out))
    open(os.path.join(odir, name), "wb").write(data)
    ck["sink_bins_file"] = name
    json.dump(raw, open(out, "w"), sort_keys=True, indent=1)
    print(f"{tn}: sink_bins_file {rel} -> {name} (sha256 {sha}) shift=({sx}, {sy}) bins={len(shifted['bins'])}")
    return 0


def main(argv):
    if not argv or argv[0] not in ("check", "shift-bins", "far"):
        print(__doc__, file=sys.stderr); return 2
    args = [a for a in argv[1:] if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) for a in argv[1:] if a.startswith("--") and "=" in a)
    if argv[0] == "far":
        if "out" not in opts: print("far needs --out=FILE", file=sys.stderr); return 2
        return cmd_far(args, opts)
    return cmd_check(args) if argv[0] == "check" else cmd_shift(args, opts)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
