#!/usr/bin/env python3
"""Cut-layer keep-out of a hard-core view for a merged-DRC class the parent router cannot see (HEAD-FULL-DIE/HOSTE 12-03, hd_host_e attempt_2:
V5.S.1-2-3, a parent via on a core pin 32 nm from the core's own via of that net; cut layers are in neither LEF PIN nor OBS).

Rule: every core V4/V5/V6 cut within 50 nm of a signal pin on the metal below or above is a cut-layer OBS of the view.

  core_cut_keepout.py form --lef view.lef --cuts cuts.json --out new.lef [--tcl add.tcl --origin X_NM Y_NM]     (add.tcl: the same shapes as
                           block obstructions on an existing parent DB, orientation N, for a drt::check_drc replay)
  klayout -b -r core_cut_keepout.py -rd gds=core.gds -rd lef=view.lef -rd out=new.lef   form OBS directly from the matching layout
  klayout -b -r core_cut_keepout.py -rd gds=core.gds -rd out=cuts.json                                            core cuts from the real GDS

The 1 nm parent line-end patches beside core pins (M4/M5.S.5, the other class of the same run) are NOT expressed as OBS: a 48 nm edge band was
replayed on the routed hd_host_e DB and flagged about 2000 legal parent shapes besides the patches.  merged_seam_obs trims them after the route."""
import json
import sys
import tempfile
from pathlib import Path

GDS_CUT = {"V4": 45, "V5": 55, "V6": 65}
CUT_METALS = {"V4": ("M4", "M5"), "V5": ("M5", "M6"), "V6": ("M6", "M7")}
NEAR = 50


def cut_obs(cuts, signal_pins, cell=1000):
    """the core cuts (nm rects per cut layer) within NEAR of a signal pin on either metal of the cut"""
    got = {}
    for cl, metals in CUT_METALS.items():
        grid = {}
        for m in metals:
            for x0, y0, x1, y1 in signal_pins.get(m, []):
                r = (x0 - NEAR, y0 - NEAR, x1 + NEAR, y1 + NEAR)
                for i in range(int(r[0] // cell), int(r[2] // cell) + 1):
                    for j in range(int(r[1] // cell), int(r[3] // cell) + 1):
                        grid.setdefault((i, j), []).append(r)
        for c in cuts.get(cl, []):
            x0, y0, x1, y1 = c
            near = (r for i in range(int(x0 // cell), int(x1 // cell) + 1)
                    for j in range(int(y0 // cell), int(y1 // cell) + 1) for r in grid.get((i, j), ()))
            if any(x0 < r[2] and x1 > r[0] and y0 < r[3] and y1 > r[1] for r in near):
                got.setdefault(cl, []).append(tuple(c))
    return got


def lef_pins(path):
    """-> (W nm, H nm, {layer: all pin rects}, {layer: signal pin rects})"""
    import re
    W = H = None
    all_, sig, pin, use, lay, held = {}, {}, None, "SIGNAL", None, []
    for ln in open(path):
        t = ln.split()
        if not t:
            continue
        if t[0] == "SIZE":
            W, H = int(round(float(t[1]) * 1000)), int(round(float(t[3]) * 1000))
        elif t[0] == "PIN":
            pin, use, lay, held = t[1], "SIGNAL", None, []
        elif pin and t[0] == "USE":
            use = t[1]
        elif pin and t[0] == "LAYER":
            lay = t[1]
        elif pin and t[0] == "RECT":
            v = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", ln)][-4:]
            held.append((lay, tuple(int(round(x * 1000)) for x in v)))
        elif pin and t[0] == "END" and len(t) > 1 and t[1] == pin:
            for l, r in held:
                all_.setdefault(l, []).append(r)
                if use not in ("POWER", "GROUND"):
                    sig.setdefault(l, []).append(r)
            pin = None
    return W, H, all_, sig


def splice(lef_in, lef_out, add):
    """append the shapes to the macro's OBS; every other byte unchanged"""
    src, dst = Path(lef_in), Path(lef_out)
    if src.resolve() == dst.resolve():
        raise ValueError("output must be a separate derived view")
    with src.open() as fi:
        existing = existing_cut_obs(fi)
    missing = {layer: sorted(set(rs) - existing.get(layer, set())) for layer, rs in add.items()}
    missing = {layer: rs for layer, rs in missing.items() if rs}
    block = "".join("      LAYER %s ;\n" % layer + "".join(
        "        RECT %.3f %.3f %.3f %.3f ;\n" % tuple(v / 1000 for v in rect) for rect in rs)
        for layer, rs in sorted(missing.items()))
    in_obs = done = False
    with tempfile.NamedTemporaryFile(dir=dst.parent, delete=False) as temp:
        tmp = Path(temp.name)
    try:
        with src.open(newline="") as fi, tmp.open("w", newline="") as fo:
            for ln in fi:
                token = ln.strip()
                if token == "OBS":
                    in_obs = True
                elif in_obs and token == "END":
                    fo.write(block)
                    in_obs, done = False, True
                fo.write(ln)
        if not done:
            raise ValueError(f"core_cut_keepout: {src} has no OBS section")
        tmp.chmod(src.stat().st_mode & 0o666)
        tmp.replace(dst)
    finally:
        tmp.unlink(missing_ok=True)
    return missing


def tcl(path, add, ox, oy):
    with open(path, "w") as f:
        f.write("set b [ord::get_db_block]\nset t [ord::get_db_tech]\nset k [expr {[$b getDbUnitsPerMicron]/1000.0}]\n"
                "proc ko {l x0 y0 x1 y1} { global b t k; odb::dbObstruction_create $b [$t findLayer $l] "
                "[expr {int(round($x0*$k))}] [expr {int(round($y0*$k))}] [expr {int(round($x1*$k))}] [expr {int(round($y1*$k))}] }\n")
        for l, rs in sorted(add.items()):
            for x0, y0, x1, y1 in rs:
                f.write("ko %s %d %d %d %d\n" % (l, x0 + ox, y0 + oy, x1 + ox, y1 + oy))


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("form")
    c.add_argument("--lef", required=True)
    c.add_argument("--cuts", required=True)
    c.add_argument("--out", required=True)
    c.add_argument("--tcl")
    c.add_argument("--origin", type=int, nargs=2, default=(0, 0))
    a = ap.parse_args(argv)
    W, H, pins, sig = lef_pins(a.lef)
    add = cut_obs(json.load(open(a.cuts)), sig)
    splice(a.lef, a.out, add)
    if a.tcl:
        tcl(a.tcl, add, *a.origin)
    print("CORE-CUT-KEEPOUT", {l: len(r) for l, r in sorted(add.items())})
    return 0


def klayout_cuts(gds_path, out_path):
    import pya
    ly = pya.Layout()
    ly.read(gds_path)
    top = ly.top_cell()
    k = ly.dbu * 1000.0
    got = {}
    for cl, num in GDS_CUT.items():
        li = ly.find_layer(num, 0)
        if li is None:
            continue
        r = pya.Region(top.begin_shapes_rec(li))
        r.merge()
        got[cl] = [[int(round(v * k)) for v in (b.left, b.bottom, b.right, b.top)] for b in (p.bbox() for p in r.each())]
    json.dump(got, open(out_path, "w"))
    print("CUTS", {c: len(v) for c, v in got.items()})



def form_from_gds(gds_path, lef_path, out_path):
    """Intersect the hierarchical cut shapes with access windows in macro-local coordinates."""
    import pya

    if Path(out_path).resolve() in (Path(lef_path).resolve(), Path(gds_path).resolve()):
        raise ValueError("output must be a separate derived view")
    with open(lef_path) as stream:
        masters = [t[1] for line in stream if (t := line.split()) and t[0] == "MACRO"]
    if len(masters) != 1:
        raise ValueError("expected a single-macro LEF")
    layout = pya.Layout()
    layout.read(gds_path)
    top = layout.cell(masters[0])
    if top is None or top not in layout.top_cells():
        raise ValueError(f"missing GDS top for LEF master {masters[0]}")
    _, _, _, pins = lef_pins(lef_path)
    scale = layout.dbu * 1000
    add = {}
    for cut_layer, adjacent in CUT_METALS.items():
        li = layout.find_layer(GDS_CUT[cut_layer], 0)
        if li is None:
            continue
        windows = pya.Region()
        for metal in adjacent:
            for x0, y0, x1, y1 in pins.get(metal, []):
                windows.insert(pya.Box(*(round(v / scale) for v in
                                        (x0 - NEAR, y0 - NEAR, x1 + NEAR, y1 + NEAR))))
        cuts = pya.Region(top.begin_shapes_rec(li))
        hits = cuts.interacting(windows.merged())
        rects = set()
        for poly in hits.each():
            if not poly.is_box():
                raise ValueError(f"nonrectangular cut on {cut_layer} of {masters[0]}")
            box = poly.bbox()
            rect = tuple(round(v * scale) for v in (box.left, box.bottom, box.right, box.top))
            rects.add(rect)
        if rects:
            add[cut_layer] = rects
    added = splice(lef_path, out_path, add)
    print("CORE-CUT-KEEPOUT", masters[0], {layer: len(rs) for layer, rs in added.items()})


def existing_cut_obs(lines):
    obs = False
    layer = None
    existing = {}
    for line in lines:
        tokens = line.split()
        if tokens == ["OBS"]:
            obs = True
            layer = None
        elif tokens == ["END"]:
            obs = False
        elif obs and tokens[:1] == ["LAYER"]:
            layer = tokens[1]
        elif obs and layer in CUT_METALS and tokens[:1] == ["RECT"]:
            existing.setdefault(layer, set()).add(tuple(round(float(v) * 1000) for v in tokens[-5:-1]))
    return existing


if __name__ == "__main__":
    if "gds" in globals() and "out" in globals():      # klayout -r with -rd gds= out=
        if "lef" in globals():
            form_from_gds(gds, lef, out)                # noqa: F821
        else:
            klayout_cuts(gds, out)                      # noqa: F821
    else:
        sys.exit(main())
