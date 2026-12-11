#!/usr/bin/env python3
"""hold_pad_cells: which hold-buffer cell (HB1xp67 .. HB4xp67) pads a hold end without breaking its setup room.

Cell delays are EXTRACTED from the platform liberty of this flow (asap7sc7p5t_INVBUF_RVT_{TT,FF}_nldm_220122, orfs asap7lock image), pin A -> Y,
input slew 20 ps, load 1.44 fF, mean of rise and fall, ps.  They are not the delays in place: the placed pad sees the real slew and wire load, so
callers pass `scale` = measured in-place delay of a pad of this kit / the table value (AUTO-CLOSE2 measured HB4 at 132.8 ps TT in hd_ctl arm A, the
table says 67.0: scale about 2.0).  The platform DONT_USE_CELLS = *x1p* *xp* ... lists every HBnxp67 cell, so the resizer never picks one: each pad
is inserted explicitly, as the HB4 pad is.

  choose(need_ff_ps, room_tt_ps, scale=1.0, margin_ps=2.0, max_stack=1)
      need_ff_ps  the hold shortfall at the FF corner (positive number: slack -41.45 -> 41.45), room_tt_ps the setup room of the same end at TT
      -> dict(cell, n, ff_ps, tt_ps) of the SMALLEST pad (fewest stages, then smallest delay) with ff >= need and tt <= room - margin; or
         dict(cell=None, reason=...) when no pad does it: that end needs a skew fix (clock offset on the capture flop) or a launch-side change.
"""
CELLS = {  # name: (TT ps, FF ps) at slew 20 ps, load 1.44 fF
    "HB1xp67_ASAP7_75t_R": (27.9, 20.8),
    "HB2xp67_ASAP7_75t_R": (39.9, 29.7),
    "HB3xp67_ASAP7_75t_R": (52.8, 38.8),
    "HB4xp67_ASAP7_75t_R": (66.9, 48.7),
}


def choose(need_ff_ps, room_tt_ps, scale=1.0, margin_ps=2.0, max_stack=1):
    best = None
    for n in range(1, max_stack + 1):
        for name, (tt, ff) in CELLS.items():
            ff_ps, tt_ps = ff * scale * n, tt * scale * n
            if ff_ps >= need_ff_ps and tt_ps <= room_tt_ps - margin_ps:
                cand = (n, tt_ps, name, ff_ps)
                if best is None or cand[:2] < best[:2]:
                    best = cand
    if best:
        return dict(cell=best[2], n=best[0], ff_ps=round(best[3], 1), tt_ps=round(best[1], 1))
    lo = min(CELLS.values(), key=lambda v: v[1])
    ratio = max(v[1] / v[0] for v in CELLS.values())
    why = "no pad fits: need %.1f ps FF but the setup room is %.1f ps TT; the best FF/TT ratio of a pad is %.2f, so %.1f ps of FF needs >= %.1f ps TT" % (
        need_ff_ps, room_tt_ps, ratio, need_ff_ps, need_ff_ps / ratio / scale * scale)
    return dict(cell=None, reason=why)


def main(argv=None):
    import sys
    a = sys.argv[1:] if argv is None else argv
    scale = float(a[a.index("--scale") + 1]) if "--scale" in a else 1.0
    for ln in sys.stdin:
        f = ln.split()
        if len(f) >= 2 and not ln.startswith("#"):
            print(f[0], f[1], choose(float(f[0]), float(f[1]), scale))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
