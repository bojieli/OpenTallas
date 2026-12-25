#!/usr/bin/env python3
"""START tap cover in TYPE-frame distances to the anchored faces (S81-START-PROVIDER 12-23).

Why: the joint plan translates partitions (origin shifts) and grows types towards the face opposite to the anchored face
(ANCHOR-1223.tsv).  A tap stored as a die xy goes stale; a tap stored as (type, distance to the anchored x face, distance to the
anchored y face) survives both.  encode: die xy -> anchored distances on plan A; decode: anchored distances -> die xy on plan B.
Round trip on the same plan reproduces the die xy.  Reach (hop to the START stage rects) is NOT part of this file: it is
re-evaluated on the die xy of the decoded tap against the stage rects of the new solve.

Pure geometry core (no plan needed): to_anchored / from_anchored.  CLI needs the plan tools (schema, clock_bay_legal).
"""
import csv, json, os, sys

try:                          # one definition of the die clock cell box: clock_bay_legal.BODY (the pure core runs without the plan tools)
    from clock_bay_legal import BODY
except ImportError:
    BODY = (1.62, 0.27)


def to_anchored(u, v, W, H, xface, yface, body=BODY):
    """type-frame lower-left (u, v) of the cell box -> (a, b): distance of the box edge to the anchored x face (W: left edge, E: right edge)
    and to the anchored y face (S: bottom, N: top).  A face other than W/E (x) or S/N (y) (CONFLICT, none) falls back to W / S and is flagged."""
    xf = xface if xface in ("W", "E") else "W"
    yf = yface if yface in ("S", "N") else "S"
    a = u if xf == "W" else W - (u + body[0])
    b = v if yf == "S" else H - (v + body[1])
    return a, b, xf, yf, (xf != xface) or (yf != yface)


def from_anchored(a, b, W, H, xface, yface, body=BODY):
    xf = xface if xface in ("W", "E") else "W"
    yf = yface if yface in ("S", "N") else "S"
    u = a if xf == "W" else W - body[0] - a
    v = b if yf == "S" else H - body[1] - b
    return u, v


def read_anchor(path):
    """ANCHOR-1223.tsv -> {type: {x_anchor_face_type, y_anchor_face_type, W, H}}; the first line is a '#' comment, then the header."""
    lines = [l.rstrip("\n") for l in open(path) if l.strip() and not l.startswith("#")]
    hdr = lines[0].split("\t"); out = {}
    for l in lines[1:]:
        r = dict(zip(hdr, l.split("\t")))
        out[r["type"]] = dict(x=r["x_anchor_face_type"], y=r["y_anchor_face_type"], W=float(r["W"]), H=float(r["H"]), part=r["partition"])
    return out


def _plan(tools, plan_path):
    sys.path.insert(0, tools); os.chdir(os.path.dirname(os.path.dirname(tools)) or ".")
    import schema, clock_bay_legal as BL
    P = schema.Plan(json.load(open(plan_path)), None)
    return P, BL.Parts(P)


def encode(P, parts, anchor, taps):
    rows = []
    for i, tp in enumerate(taps):
        x, y = tp["site_xy_um"]; n = parts.at(x, y)
        if not n:
            rows.append(dict(i=i, die_xy=[x, y], part=None, note="no partition")); continue
        t = P.parts[n]["type"]; W, H = P.types[t]["outline_um"]; u, v = parts.to_type_ll(n, x, y)
        an = anchor.get(t, {})
        a, b, xf, yf, fb = to_anchored(u, v, W, H, an.get("x"), an.get("y"))
        rows.append(dict(i=i, type=t, part=n, die_xy=[x, y], uv=[u, v], outline=[W, H], a=a, b=b, xface=xf, yface=yf,
                         face_fallback=fb, in_anchor_table=t in anchor, edges=tp["edges"]))
    return rows


def decode(P, parts, anchor, rows):
    out = []
    for r in rows:
        if not r.get("type"):
            out.append(dict(r, status="NO_PARTITION")); continue
        t = r["type"]
        cand = [n for n, p in P.parts.items() if p["type"] == t]
        if not cand:
            out.append(dict(r, status="TYPE_NOT_IN_PLAN")); continue
        renamed = r["part"] not in cand
        if renamed and len(cand) != 1:
            out.append(dict(r, status="PART_AMBIGUOUS", candidates=sorted(cand))); continue   # never pick "the first instance" silently
        n = cand[0] if renamed else r["part"]
        W, H = P.types[t]["outline_um"]; an = anchor.get(t, {})
        # per axis: a REAL face (W/E, S/N) or a CONFLICT/none axis (both faces fixed, the type cannot grow there): a conflict axis keeps
        # the face used at encode, so its stored distance still means the same place; a real axis whose face differs from encode is changed
        not_in_table = t not in anchor
        xreal, yreal = an.get("x") in ("W", "E"), an.get("y") in ("S", "N")
        if not_in_table:      # no face known for this type: W/S as at encode of an untabled type; an encoded E/N tap is a real change, not a conflict
            xf, yf, conflict = "W", "S", []
            changed = [ax for ax, new, old in (("x", xf, r["xface"]), ("y", yf, r["yface"])) if new != old]
        else:
            xf = an["x"] if xreal else r["xface"]
            yf = an["y"] if yreal else r["yface"]
            conflict = [ax for ax, real in (("x", xreal), ("y", yreal)) if not real]
            changed = [ax for ax, real, new, old in (("x", xreal, xf, r["xface"]), ("y", yreal, yf, r["yface"])) if real and new != old]
        if changed:
            # the stored distance on a changed real axis measures from another face: NO position on that axis (a silent shift of a whole
            # type width/height otherwise); a conflict axis still has a position (type-frame coordinate), a die xy needs both axes
            row = dict(r, status="FACE_CHANGED", changed_axes=changed, encoded_faces=[r["xface"], r["yface"]], new_faces=[xf, yf])
            row.update(not_in_table=True) if not_in_table else row.update(conflict_axes=conflict)
            if conflict and len(changed) < 2:
                u0, v0 = from_anchored(r["a"], r["b"], W, H, xf, yf)
                row.update(status="FACE_CHANGED_AXIS", axis_uv={ax: (u0 if ax == "x" else v0) for ax in conflict})
            out.append(row); continue
        u, v = from_anchored(r["a"], r["b"], W, H, xf, yf)
        inside = u >= -1e-9 and v >= -1e-9 and u + BODY[0] <= W + 1e-9 and v + BODY[1] <= H + 1e-9
        dx, dy = parts.to_die_ll(n, u, v)
        out.append(dict(r, new_part=n, new_outline=[W, H], new_uv=[u, v], new_die_xy=[dx, dy],
                        shift_um=[round(dx - r["die_xy"][0], 3), round(dy - r["die_xy"][1], 3)], inside=inside,
                        status=("OUTSIDE_OUTLINE" if not inside else "PART_RENAMED" if renamed else "OK"),
                        **(dict(not_in_table=True) if not_in_table else dict(conflict_axes=conflict))))
    return out


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    for c in ("encode", "decode"):
        s = sp.add_parser(c); s.add_argument("--tools", required=True, help="tools/die_plan dir of the plan's tool tree")
        s.add_argument("--plan", required=True); s.add_argument("--anchor", required=True); s.add_argument("--out", required=True)
        s.add_argument("--in", dest="inp", required=True, help="encode: tap_groups json [{site_xy_um, edges}]; decode: encode output")
    a = ap.parse_args(argv)
    P, parts = _plan(a.tools, a.plan); anchor = read_anchor(a.anchor); data = json.load(open(a.inp))
    res = encode(P, parts, anchor, data) if a.cmd == "encode" else decode(P, parts, anchor, data)
    json.dump(res, open(a.out, "w"), indent=0)
    import collections
    print(dict(collections.Counter(r.get("status", "ENCODED" if r.get("type") else "NO_PARTITION") for r in res)))


if __name__ == "__main__":
    main(sys.argv[1:])
