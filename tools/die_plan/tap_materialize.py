#!/usr/bin/env python3
"""tap_materialize.py: keep the tap names and indices of a grid+explicit type through an extend growth (COORD 12-23, M11-SVC-HI rs t5).

A grid+explicit type derives its R4 grid from the outline, so growing it renumbers clk_t<N> (rs t5: rst_n_t30 became rst_n_t70, and the as-built
sidecar landing_B5s.json still says rst_n_t30). This tool writes the BASE type's tap sites, name for name, into the grown type as a plain
tap_mode "explicit" table moved by the translation grow.py applied (read off the grown clock.added_taps / clock.taps rows against the base: it
is the type-frame shift, which depends on the cell orientation, e.g. rs t5 is MY so a die-low x growth shifts its type frame by the full growth), drops clock.added_taps and replaces the
grid snapshot rows of clock.taps (core rows stay as grow.py moved them), and leaves the new area to explicit_tap_append, which numbers its taps after the last one.

    tap_materialize.py BASE GROWN TYPE OUT

Refuses: a type that is not grid+explicit in the base, grown rows that are not one common translation of the base rows (or none to read it
from), and any site that leaves the grown outline. Exit 0 = written, 1 = refused, 2 = usage."""
import copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


class MaterializeError(Exception):
    pass


def sites_of(base_raw, tn):
    """[(name, x, y)] of the base type's grid+explicit sites: the R4 grid, then clock.added_taps, in plan order."""
    sys.path.insert(0, HERE)
    import schema, taps
    P = schema.Plan(copy.deepcopy(base_raw))
    return taps.grid_explicit_sites(P, tn)


def infer_shift(b_ck, g_ck, tol=1e-3):
    """the one translation grow.py applied: every grown clock.added_taps / non-core clock.taps row of a base name against the base row"""
    cnt = {}
    for key, nc in (("added_taps", False), ("taps", True)):
        bm = {p["name"]: p["xy"] for p in b_ck.get(key, []) or [] if "xy" in p and (not nc or p.get("kind") != "core")}
        for p in g_ck.get(key, []) or []:
            if "xy" in p and p["name"] in bm and (not nc or p.get("kind") != "core"):
                d = (round((p["xy"][0] - bm[p["name"]][0]) / tol) * tol, round((p["xy"][1] - bm[p["name"]][1]) / tol) * tol)
                cnt[d] = cnt.get(d, 0) + 1
    if not cnt: raise MaterializeError("no grown added_taps / taps row of a base name to read the growth translation from")
    if len(cnt) > 1: raise MaterializeError(f"grown rows are not one translation of the base rows: {dict(sorted(cnt.items())[:4])}")
    (dx, dy), = cnt
    return dx, dy


def materialize(base_raw, grown_raw, tn, sites=None):
    """-> (new grown raw, report). sites: the base sites (tests); default from the plan."""
    b = base_raw["partition_types"][tn]; g = copy.deepcopy(grown_raw)
    gt = g["partition_types"][tn]; ck = gt.setdefault("clock", {})
    if (b.get("clock") or {}).get("tap_mode") != "grid+explicit":
        raise MaterializeError(f"{tn}: base tap_mode is {(b.get('clock') or {}).get('tap_mode')!r}, not grid+explicit")
    if ck.get("tap_mode") != "grid+explicit":
        raise MaterializeError(f"{tn}: grown tap_mode is {ck.get('tap_mode')!r}, not grid+explicit (already materialized?)")
    if ck.get("child_root_taps") is not None:
        raise MaterializeError(f"{tn}: child_root_taps type")
    (W0, H0), (W1, H1) = b["outline_um"], gt["outline_um"]
    if W1 < W0 - 1e-9 or H1 < H0 - 1e-9:
        raise MaterializeError(f"{tn}: outline shrinks {W0}x{H0} -> {W1}x{H1}, extend growth only")
    sx, sy = infer_shift(b.get("clock") or {}, ck)
    sites = sites_of(base_raw, tn) if sites is None else sites
    names = [n for n, _, _ in sites]
    if names != ["clk"] + [f"clk_t{i}" for i in range(1, len(names))]:
        raise MaterializeError(f"{tn}: base sites are not named clk, clk_t1..clk_t{len(names) - 1}, an explicit table needs exactly that")
    rows = []
    for n, x, y in sites:
        X, Y = round(x + sx, 6), round(y + sy, 6)
        if not (0.0 <= X <= W1 and 0.0 <= Y <= H1):
            raise MaterializeError(f"{tn}: site {n} ({X}, {Y}) leaves the grown outline {W1}x{H1}")
        rows.append(dict(name=n, xy=[X, Y]))
    core = [p for p in ck.get("taps", []) or [] if p.get("kind") == "core"]
    gm = {p["name"]: p["xy"] for p in ck.get("taps", []) or [] if p.get("kind") != "core" and "xy" in p}
    stale = sorted(r["name"] for r in rows if r["name"] in gm and (abs(gm[r["name"]][0] - r["xy"][0]) > 1e-3 or abs(gm[r["name"]][1] - r["xy"][1]) > 1e-3))
    ck["taps"] = core + rows
    ck["tap_mode"] = "explicit"
    ck.pop("added_taps", None)
    rep = dict(type=tn, old_outline=[W0, H0], new_outline=[W1, H1], shift=[sx, sy], sites=len(rows), core_rows=len(core),
               stale_snapshot_rows=len(stale), added_dropped=len((b.get("clock") or {}).get("added_taps") or []))
    return g, rep


def main(argv):
    pos = [a for a in argv if not a.startswith("--")]
    if len(pos) != 4:
        print(__doc__, file=sys.stderr); return 2
    base, grown, tn, out = pos
    try:
        g, rep = materialize(json.load(open(base)), json.load(open(grown)), tn)
    except MaterializeError as e:
        print(f"tap_materialize: {e}. Nothing written.", file=sys.stderr); return 1
    json.dump(g, open(out, "w"), sort_keys=True, indent=1)
    print("MATERIALIZED " + json.dumps(rep)); return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
