#!/usr/bin/env python3
"""LEAF-REG 12-06: the LEAF-VP t74 "b0gap" SRAM re-seat as a GENERATED plan row (hand kit: LEAF-VP/court3.py).

Measured cause (LEAF-VP2 12-05, t74, same synth ODB / SDC / outline): the vp leaf store banks u_vp.u_b0 and u_vp.u_b1 stand on
OPPOSITE sides of the stacked vn pair (vn.u_b, vn.u_a), so the vp store glue crosses a vn core.  Hand arm b0gap (vn.u_b slid away
from vn.u_a, u_b0 seated in the opened vn_b|vn_a gap, banks re-seated, OT_STAGEBAL=report): flow GRT overflow 68 -> 0, GRT TT setup
-182.6 -> +0.57 ps (estimates, not routed).  The arms were never separated (LEAF-VP2), so this row keeps them as options.

Rule (static, any leaf type):  split(t) = the two vp banks lie on opposite sides of the vn stack (vn.u_a and vn.u_b stacked in y with
x overlap).  For a split type the outer vn core next to the moving bank slides AWAY from the other vn core by whole STEP (8.64 um)
steps until the gap holds the bank plus CLEAR on both sides, and the bank is seated in the gap: y centred, x = the bank that stays
(clamped to the vn x span), both on the site lattice.  Every rider (lane / station / bank / relay / clock sink records) is re-sited
by construction by leaf_resite.apply_moves; a type it refuses keeps its base rows and the row FAILS (ValueError), raw is edited only
when every selected type passes.  Outline, pins, windows, station counts, cycles and RTL are unchanged.

  survey PLAN [--types RE] [--json OUT]              per type: topology class, gap, the moves the row would make (no edit)
  row    PLAN OUT REPORT --types RE [--bank b0|b1] [--clear UM] [--root TREE] [--allow-nonsplit]
         row-script form: script:<tree>/tools/die_plan/leaf_sram_gap.py::row {in} {out} {report} --types <re>
Not generated (hand-only in court3.py, t74 numbers): the lpad r/q bank destination-order re-seat, the lo_d site block, the clock
tap pin y moves and OT_STAGEBAL=report (a kit env key, not plan geometry).  Run this row BEFORE an ft_band row on the same type
(LEAF-FTSTRIP: ft_band reads the final core boxes)."""
import argparse, copy, json, math, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if not (HERE / "leaf_resite.py").exists():      # run as a row script from outside the tree: the launch tree tools
    HERE = Path.cwd() / "tools/die_plan"
for _p in (str(HERE), str(HERE.parents[1])):
    if _p not in sys.path:
        sys.path.insert(0, _p)

STEP = 8.64
CLEAR = 51.84            # t74 b0gap left 57.2 / 51.8 um below / above the bank
SX, SY = 0.054, 0.27     # site lattice
XOVER = 200.0            # vn cores count as stacked when their x spans overlap by this much
LEAF_TYPE = re.compile(r"^ot_s81sl_(kv_)?leaf__")


def _snap(v, g):
    return round(round(v / g) * g, 4)


def _one(boxes, suffix):
    k = [n for n in boxes if n.endswith(suffix)]
    return (k[0], boxes[k[0]]) if len(k) == 1 else (None, None)


def topology(boxes):
    """boxes = {inst: (x0, y0, x1, y1)} -> dict(cls, ...).  cls: no_vp_sram | nostack | split | same_side | in_gap | beside"""
    (nb0, b0), (nb1, b1) = _one(boxes, "u_vp.u_b0"), _one(boxes, "u_vp.u_b1")
    (nvb, vb), (nva, va) = _one(boxes, "u_vn.u_b"), _one(boxes, "u_vn.u_a")
    if not (b0 and b1):
        return dict(cls="no_vp_sram")
    if not (vb and va) or min(vb[2], va[2]) - max(vb[0], va[0]) < XOVER:
        return dict(cls="nostack")
    cy = lambda b: (b[1] + b[3]) / 2                                        # noqa: E731
    (nlo, lo), (nhi, hi) = sorted(((nvb, vb), (nva, va)), key=lambda p: cy(p[1]))
    if hi[1] < lo[3]:
        return dict(cls="nostack")

    def pos(b):
        return "below" if cy(b) < lo[1] else "above" if cy(b) > hi[3] else "gap" if lo[3] <= cy(b) <= hi[1] else "beside"
    p0, p1 = pos(b0), pos(b1)
    if {p0, p1} == {"below", "above"}:
        cls = "split"
    elif "beside" in (p0, p1):
        cls = "beside"
    elif "gap" in (p0, p1):
        cls = "in_gap"
    else:
        cls = "same_side"
    return dict(cls=cls, b0=p0, b1=p1, gap_um=round(hi[1] - lo[3], 3), lo=nlo, hi=nhi,
                names=dict(b0=nb0, b1=nb1), boxes=dict(b0=b0, b1=b1, lo=lo, hi=hi))


def plan_moves(boxes, origins, bank="b0", clear=CLEAR, allow_nonsplit=False):
    """-> ({inst: [x, y] new origin}, info).  origins = {inst: [x, y]} plan origin_um (a move is applied as the box delta, so any
    orientation / LEF origin offset is carried).  ValueError when the type is not split (unless allow_nonsplit and the bank is
    outside the stack) or the slid core would leave the y range of the cores it passes (apply_moves judges overlap)."""
    tp = topology(boxes)
    if tp["cls"] != "split" and not (allow_nonsplit and tp.get(bank) in ("below", "above")):
        raise ValueError("not a split type (class %s, b0 %s, b1 %s)" % (tp["cls"], tp.get("b0"), tp.get("b1")))
    bx, lo, hi = tp["boxes"][bank], tp["boxes"]["lo"], tp["boxes"]["hi"]
    stay = tp["boxes"]["b1" if bank == "b0" else "b0"]
    side = tp[bank]                                      # the bank stands below / above the stack
    h, w = bx[3] - bx[1], bx[2] - bx[0]
    need = h + 2 * clear
    d = max(0.0, math.ceil((need - tp["gap_um"]) / STEP - 1e-9) * STEP)
    slide, sn = (lo, tp["lo"]) if side == "below" else (hi, tp["hi"])       # the vn core next to the bank slides outward
    sgn = -1.0 if side == "below" else 1.0
    glo, ghi = (lo[3] - d, hi[1]) if side == "below" else (lo[3], hi[1] + d)
    ny = _snap((glo + ghi) / 2 - h / 2, SY)
    x0, x1 = max(lo[0], hi[0]), min(lo[2], hi[2])
    nx = _snap(min(max(stay[0], x0), x1 - w), SX)
    mv = {}
    if d:
        o = origins[sn]
        mv[sn] = [round(o[0], 4), round(o[1] + sgn * d, 4)]
    o = origins[tp["names"][bank]]
    mv[tp["names"][bank]] = [round(o[0] + nx - bx[0], 4), round(o[1] + ny - bx[1], 4)]
    return mv, dict(topology={k: tp[k] for k in ("cls", "b0", "b1", "gap_um")}, bank=bank, slide=sn if d else None, slide_um=sgn * d,
                    gap_after_um=round(tp["gap_um"] + d, 3), bank_box_after=[nx, ny, round(nx + w, 4), round(ny + h, 4)])


def _types(P, rex):
    return [(n, t) for n, t in sorted(P["partition_types"].items()) if LEAF_TYPE.match(n) and re.search(rex, n) and t.get("hard_cores")]


def survey(P, rex, bank="b0", clear=CLEAR):
    import leaf_resite as R
    rep = {}
    for tn, t in _types(P, rex):
        boxes = R.corebox(t)
        tp = topology(boxes)
        r = {k: tp[k] for k in ("cls", "b0", "b1", "gap_um") if k in tp}
        if tp["cls"] == "split":
            mv, info = plan_moves(boxes, {h["inst"]: h["origin_um"] for h in t["hard_cores"]}, bank, clear)
            r.update(moves=mv, slide_um=info["slide_um"], gap_after_um=info["gap_after_um"])
        rep[tn] = r
    return rep


def plan_row(raw, rex, bank="b0", clear=CLEAR, root=None, allow_nonsplit=False):
    """row: every selected type must be split and must be moved by leaf_resite.apply_moves; raw is edited only when all pass."""
    import leaf_resite as R
    work = copy.deepcopy(raw)
    names = _types(work, rex)
    if not names:
        raise ValueError("no leaf type with hard cores matches %r" % rex)
    rep, bad = {}, []
    for tn, t in names:
        try:
            mv, info = plan_moves(R.corebox(t), {h["inst"]: h["origin_um"] for h in t["hard_cores"]}, bank, clear, allow_nonsplit)
        except ValueError as e:
            bad.append("%s: %s" % (tn, e))
            continue
        r = R.apply_moves(work, tn, {k: tuple(v) for k, v in mv.items()}, root=root)
        rep[tn] = dict(info, resite=r)
        if r.get("result") != "moved":
            bad.append("%s: %s" % (tn, r.get("result")))
        else:
            t = work["partition_types"][tn]
            t["note"] = t.get("note", "") + " | LEAF-REG 12-06 leaf_sram_gap: vp %s seated in the vn gap (slide %+.2f um, clear %.2f)" % (bank, info["slide_um"], clear)
    if bad:
        raise ValueError("; ".join(bad))
    for tn, _ in names:
        raw["partition_types"][tn] = work["partition_types"][tn]
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("survey")
    s.add_argument("plan"); s.add_argument("--types", default=LEAF_TYPE.pattern); s.add_argument("--json")
    r = sp.add_parser("row")
    r.add_argument("plan"); r.add_argument("out"); r.add_argument("report")
    r.add_argument("--types", required=True); r.add_argument("--root"); r.add_argument("--allow-nonsplit", action="store_true")
    for p in (s, r):
        p.add_argument("--bank", choices=("b0", "b1"), default="b0"); p.add_argument("--clear", type=float, default=CLEAR)
    a = ap.parse_args(argv)
    P = json.load(open(a.plan))
    if a.cmd == "survey":
        rep = survey(P, a.types, a.bank, a.clear)
        if a.json:
            Path(a.json).write_text(json.dumps(rep, indent=1) + "\n")
        cls = {}
        for tn, v in rep.items():
            cls.setdefault(v["cls"], []).append(tn)
        for k, v in sorted(cls.items(), key=lambda kv: -len(kv[1])):
            print("LEAF_SRAM_GAP", k, len(v), " ".join(x.replace("ot_s81sl_", "") for x in v))
        return 0
    try:
        rep = plan_row(P, a.types, a.bank, a.clear, a.root, a.allow_nonsplit)
    except ValueError as e:
        Path(a.report).write_text(json.dumps(dict(result="REFUSED", why=str(e)), indent=1) + "\n")
        print("LEAF_SRAM_GAP REFUSED", str(e)[:1500])
        return 2
    Path(a.out).write_text(json.dumps(P, separators=(",", ":")))
    Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    print("LEAF_SRAM_GAP moved", {k: [v["slide_um"], v["gap_after_um"]] for k, v in rep.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
