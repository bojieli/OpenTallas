#!/usr/bin/env python3
"""pin_norm.py -- normalise a partition type's boundary seam pins (PIN-NORM, 12-05; opt-in, absent = unchanged).

A type bus declared by a face window has its pins spread evenly over the window, whatever the hard core behind that face
looks like.  Where the bus runs straight through to a core pin of the same name (BFWING: col3_c inputs on the wing's E
face), every such pin gets a jog along the macro face inside the narrow macro-to-edge channel.

For each selected type, each bus with a face window:
  * seam pin = a bit whose name bus[bit] (bus for a scalar) is a pin on the SAME face of a placed hard core of the type
    with no other hard core between that face and the type edge; its target is that core pin's coordinate along the face,
    at the placement the kit uses (origin_um + track_offset_um, then macro_grid_snap, the same call gen_phys makes);
  * common grid: every pin of a normalised bus sits on a die track of its layer (layers[bit % n]), off the partition PG
    stripe bands, one pin per layer track across all pins of the type face, >= --edge-um from both corners;
  * non-seam pins keep their window position and only move when it is taken or inside the edge distance.
The result is written as buses[].pin_um (+ window_um = their envelope), which schema.pin_positions checks.  The types
whose pins move keep their outline, cores and latencies.  The abutting neighbour of a normalised face must take the
same die coordinates (G0 abutment checks it): this is a die-plan delta, never a silent kit change.

    pin_norm.py PLAN OUT_PLAN --types T[,T] [--root DIR] [--edge-um 0.5] [--report JSON] [--check]
"""
import argparse
import copy
import json
import math
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_contract as KC  # noqa: E402
import macro_grid_snap as MGS  # noqa: E402
import schema as S  # noqa: E402

EDGE_TOL = 1e-3


def core_pins(lef_file, master, x, y, o):
    """(box, {face: {pin: along-face centre}}) of a placed core, parent frame; boundary pins only (rect on the face)."""
    spec = MGS.lef_master(lef_file, master)
    if spec is None:
        raise ValueError(f"pin_norm: macro {master} not found in {lef_file}")
    w, h, pins = spec
    box = MGS._box(spec, x, y, o)
    faces = {f: {} for f in "NSEW"}
    for name, _layer, *r in pins:
        X0, Y0, X1, Y1 = KC._place_rect(r, x, y, o, w, h)
        for f, d in (("W", X0 - box[0]), ("E", box[2] - X1), ("S", Y0 - box[1]), ("N", box[3] - Y1)):
            if abs(d) < EDGE_TOL:
                c = (Y0 + Y1) / 2 if f in "EW" else (X0 + X1) / 2
                faces[f].setdefault(name, c)
    return box, faces


def blocked(box, others, face, c):
    """another core lies between `box`'s face and the type edge at along-face coordinate c"""
    for b in others:
        if face in "EW":
            if b[1] < c < b[3] and (b[0] >= box[2] - EDGE_TOL if face == "E" else b[2] <= box[0] + EDGE_TOL):
                return True
        elif b[0] < c < b[2] and (b[1] >= box[3] - EDGE_TOL if face == "N" else b[3] <= box[1] + EDGE_TOL):
            return True
    return False


def seam_targets(cores, face):
    """{pin name: along-face target} from [(box, faces)]; a name on several cores (fanout) takes the core nearest the edge"""
    out, dist = {}, {}
    for i, (box, faces) in enumerate(cores):
        others = [b for j, (b, _f) in enumerate(cores) if j != i]
        edge = {"E": -box[2], "W": box[0], "N": -box[3], "S": box[1]}[face]
        for name, c in faces[face].items():
            if blocked(box, others, face, c):
                continue
            if name not in out or edge < dist[name]:
                out[name], dist[name] = c, edge
    return out


def free_track(L, ln, target, lo, hi, used, pg_free=False):
    """nearest track of layer ln to target in [lo, hi], off PG bands and unused; None when the face is full"""
    p, off = L["pitch_um"], L["offset_um"]
    k0, k1 = math.ceil((lo - off) / p - 1e-9), math.floor((hi - off) / p + 1e-9)
    if k1 < k0:
        return None
    kt = min(max(round((target - off) / p), k0), k1)
    for d in range(0, k1 - k0 + 1):
        cand = [k for k in (kt - d, kt + d) if k0 <= k <= k1]
        cand.sort(key=lambda k: abs(off + k * p - target))
        for k in cand:
            c = round(off + k * p, 6)
            if (ln, k) not in used and (pg_free or not S.pg_blocked_any(L, ln, c)):
                used.add((ln, k))
                return c
    return None


def assign_existing_tracks(pins, length, edge_um):
    """Minimise total displacement from requested coordinates on the original layer slots.

    Sorted matching minimises sum of absolute distances on a line. Fixed pins outside
    this list keep their slots, so all sliding-window counts stay exactly the same.
    """
    result = {}
    for layer in sorted({pin["layer"] for pin in pins}):
        group = [pin for pin in pins if pin["layer"] == layer]
        slots = sorted(pin["now"] for pin in group)
        if len(slots) != len(set(slots)) or slots[0] < edge_um or slots[-1] > length - edge_um:
            raise ValueError(f"pin_norm: existing {layer} slots violate uniqueness or corner clearance")
        ordered = sorted(group, key=lambda pin: (
            pin["now"] if pin["target"] is None else pin["target"], pin["now"], pin["key"]))
        result.update((pin["key"], slot) for pin, slot in zip(ordered, slots))
    return result


def allocated_window(coords, names, layers, length, pin_track_max):
    """Small window around the actual pins with enough non-PG tracks for each bus layer."""
    if not 0 < pin_track_max <= 1:
        raise ValueError("pin_norm: pin_track_max must be in (0, 1]")
    required = [(ln, math.ceil(len(coords[index::len(names)]) / pin_track_max - 1e-9))
                for index, ln in enumerate(names)]
    lo, hi = min(coords), max(coords)
    step = max(layers[ln]["pitch_um"] for ln in names)
    margin = 0.001
    while True:
        window = [round(max(0, lo - margin), 6), round(min(length, hi + margin), 6)]
        if all(S.usable_tracks(layers[ln], ln, *window) >= count for ln, count in required):
            return window
        if window == [0, length]:
            raise ValueError("pin_norm: bus exceeds the available face tracks")
        margin += step


def normalise_face(pins, length, layers, edge_um, used=None):
    """pins: [dict(key, layer, now, target or None)] of ONE face -> {key: coordinate}.  Seam pins are placed first (in
    target order), then the rest at their present place or the nearest free track."""
    used = set() if used is None else used
    lo, hi = edge_um, length - edge_um
    out = {}
    order = sorted((q for q in pins if q["target"] is not None), key=lambda q: (q["target"], str(q["key"])))
    order += sorted((q for q in pins if q["target"] is None), key=lambda q: (q["now"], str(q["key"])))
    for q in order:
        c = free_track(layers[q["layer"]], q["layer"], q["now"] if q["target"] is None else q["target"], lo, hi, used)
        if c is None:
            raise ValueError(f"pin_norm: no free {q['layer']} track for {q['key']} within [{lo:g}, {hi:g}]")
        out[q["key"]] = c
    return out


def type_core_placements(P, tn, root, tracks):
    """[(box, faces)] of the type's hard cores where the kit places them (grid snap included)"""
    t = P.types[tn]
    placed = []
    for h in t.get("hard_cores", []):
        f = Path(h["lef"])
        if not f.is_absolute():
            f = Path(root) / f
        x, y = [a + b for a, b in zip(h["origin_um"], h.get("track_offset_um", [0, 0]))]
        placed.append({"inst": h["inst"], "master": h["module"], "lef": f, "x": x, "y": y, "o": h.get("orient", "R0")})
    placed, rows = MGS.snap_all(placed, tuple(t["outline_um"]), tracks)
    bad = [r["inst"] for r in rows if "unresolved" in r]
    if bad:
        raise ValueError(f"pin_norm type {tn}: macros without an on-track origin: {bad}")
    return [core_pins(q["lef"], q["master"], q["x"], q["y"], q["o"]) for q in placed]


def normalise_type(raw, tn, root, edge_um=0.5, tracks=None, preserve_density=False):
    """-> (new raw plan, report).  Only type `tn` bus geometry changes."""
    P = S.Plan(copy.deepcopy(raw), None)
    t = P.types[tn]
    if tracks is None:
        import gen_phys
        tracks = MGS.tracks_for(gen_phys.make_tracks_tcl(P))
    cores = type_core_placements(P, tn, root, tracks)
    if not cores:
        raise ValueError(f"pin_norm type {tn}: no hard cores, nothing to normalise to")
    inst = next(n for n, p in P.parts.items() if p["type"] == tn)
    now, buses, skipped = {}, {}, []
    for pid, pr in P.ports.items():
        for side in ("src", "dst"):
            if pr[side]["part"] != inst:
                continue
            name = pr[side]["bus"]
            g = P._type_geom(inst, name)
            if g is None or pr.get("_geom_from") != side:
                skipped.append(name)
                continue
            tf, win, lays, order = g
            tp = dict(pr, face=tf, window_um=win, layers=lays, order=order)
            tp.pop("segments", None)
            if P.type_pin_um(tn, name) is not None:
                tp["pin_um"] = P.type_pin_um(tn, name)
            buses[name] = (tf, lays, S.port_pins_count(tp))
            now[name] = S.pin_positions(tp, P.layers)
    if t.get("superset") or t.get("ft_slots"):
        skipped.append("(superset spares / ft slots keep their windows)")
    w, h = t["outline_um"]
    face_used = {f: set() for f in "NSEW"}
    # tracks of pins this pass does not move stay taken
    for pid, pr in P.ports.items():
        for side in ("src", "dst"):
            if pr[side]["part"] == inst and pr[side]["bus"] not in buses:
                df = pr["face"] if side == "src" or pr["src"]["part"] == S.DIE_PART else S.OPP[pr["face"]]
                tf = P.type_face(inst, df)
                line = S.Plan.rect(P, inst)
                for _b, ln, c in P.port_pins(pid):
                    pt = ((line[2] if df == "E" else line[0]), c) if df in "EW" else (c, (line[3] if df == "N" else line[1]))
                    x, y = P.to_type(inst, pt)
                    v = y if tf in "EW" else x
                    L = P.layers[ln]
                    face_used[tf].add((ln, round((v - L["offset_um"]) / L["pitch_um"])))
    coords, report = {}, {"type": tn, "edge_um": edge_um, "faces": {}, "buses": {}, "skipped": sorted(set(skipped))}
    for face in "NSEW":
        targets = seam_targets(cores, face)
        pins = []
        for name, (tf, _lays, count) in buses.items():
            if tf != face:
                continue
            for bit, ln, c in now[name]:
                key = f"{name}[{bit}]" if count > 1 else name
                tg = targets.get(key, targets.get(name) if count == 1 else None)
                pins.append(dict(key=(name, bit), layer=ln, now=c, target=tg))
        if not pins:
            continue
        length = h if face in "EW" else w
        if preserve_density:
            got = assign_existing_tracks(pins, length, edge_um)
        else:
            got = normalise_face(pins, length, P.layers, edge_um, face_used[face])
        coords.update(got)
        seam = [q for q in pins if q["target"] is not None]
        before = [abs(q["now"] - q["target"]) for q in seam]
        after = [abs(got[q["key"]] - q["target"]) for q in seam]
        report["faces"][face] = dict(
            pins=len(pins), seam_pins=len(seam), moved=sum(abs(got[q["key"]] - q["now"]) > 5e-4 for q in pins),
            jog_um_before=_stats(before), jog_um_after=_stats(after),
            min_corner_um=round(min(min(c, (h if face in "EW" else w) - c) for c in got.values()), 3))
    new = copy.deepcopy(raw)
    for b in new["partition_types"][tn]["buses"]:
        name = b["name"]
        if name not in buses:
            continue
        cs = [coords[(name, i)] for i in range(buses[name][2])]
        b["pin_um"] = cs
        envelope = [round(min(cs) - 0.001, 6), round(max(cs) + 0.001, 6)]
        if preserve_density:
            face, names, _count = buses[name]
            envelope = allocated_window(cs, names, P.layers, h if face in "EW" else w,
                                        P.budgets["pin_track_max"])
        b["window_um"] = envelope
        report["buses"][name] = dict(face=buses[name][0], pins=len(cs))
    return new, report


def _stats(v):
    if not v:
        return None
    return dict(median=round(statistics.median(v), 3), max=round(max(v), 3), total=round(sum(v), 1))


def gen_hook(raw, types, root, out, edge_um, preserve_density=False):
    """gen.py phys --pin-norm: -> (normalised raw plan, its path); plan and receipt written beside the kits."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    reports = []
    for tn in [t for t in types if t]:
        raw, rep = normalise_type(raw, tn, root or Path(__file__).resolve().parents[2], edge_um, preserve_density=preserve_density)
        reports.append(rep)
        print(f"PIN_NORM {tn}: " + json.dumps(rep["faces"]))
    plan = out / "plan_pin_norm.json"
    plan.write_text(json.dumps(raw, indent=1) + "\n")
    (out / "pin_norm_receipt.json").write_text(json.dumps(reports, indent=1) + "\n")
    return raw, plan.resolve()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--types", required=True)
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[2]))
    ap.add_argument("--edge-um", type=float, default=0.5)
    ap.add_argument("--preserve-density", action="store_true", help="assign pins to existing face slots on each layer")
    ap.add_argument("--report")
    ap.add_argument("--check", action="store_true", help="report only")
    a = ap.parse_args(argv)
    raw, reports = S.load(a.plan), []
    for tn in a.types.split(","):
        raw, rep = normalise_type(raw, tn, a.root, a.edge_um, preserve_density=a.preserve_density)
        reports.append(rep)
    print(json.dumps([{k: r[k] for k in ("type", "edge_um", "faces", "skipped")} for r in reports], indent=1))
    if a.report:
        Path(a.report).write_text(json.dumps(reports, indent=1) + "\n")
    if not a.check:
        if not a.out:
            ap.error("OUT_PLAN required without --check")
        Path(a.out).write_text(json.dumps(raw, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
