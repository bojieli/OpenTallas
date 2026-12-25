#!/usr/bin/env python3
"""clip_abstract_pins: cut every signal-pin rectangle of an abstract LEF to the metal the core really has (MDRC-CORES 12-09).

An abstract M4 pin stub that overhangs the core's real metal (38 rows on dsfd_qbank_N, ot_s81_cfg7_seq, cfg7_seq_bfp, ot_v41_bf_col3_c) lets
the parent route land on air: an open at the core.  The real extent of a port is ALL metal of its net on that layer (bterm rectangles plus
the internal wire: merged_landing_check.port_metal), never the bterm rectangle alone, or valid stubs get clipped.

  clip_abstract_pins.py dump-real CORE.odb OUT.json         (openroad -python: {pin: [[layer, x0, y0, x1, y1] nm, core frame]})
  clip_abstract_pins.py clip IN.lef OUT.lef REAL.json [--master M] [--tol-nm 1]
  clip_abstract_pins.py verify IN.lef REAL.json [--master M] [--tol-nm 1]      exit 1 while any stub still overhangs

Rules: overhang of at most --tol-nm (1 nm) is skipped; a rectangle is replaced by its intersections with the real rectangles of the same
layer; a rect with no real metal under it is dropped when another rect of the pin and layer survives; a pin left with NO rectangle on a layer it had one on FAILS LOUDLY (exit 2, nothing written); power pins and pins the
core has no data for are left alone and counted."""
import argparse
import json
import re
import sys
from pathlib import Path

NM = 1000.0
RECT = re.compile(r"^(\s*RECT\s+)([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)(\s*;.*)$")


def to_nm(v):
    return int(round(float(v) * NM))


def uncovered(r, ms):
    """-> (uncovered area nm2, largest distance nm of an uncovered cell from the real metal) of rect r against rects ms"""
    xs = sorted({r[0], r[2]} | {min(max(v, r[0]), r[2]) for m in ms for v in (m[0], m[2])})
    ys = sorted({r[1], r[3]} | {min(max(v, r[1]), r[3]) for m in ms for v in (m[1], m[3])})
    area, ov = 0, 0
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            cx, cy = (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2
            if not any(m[0] <= cx <= m[2] and m[1] <= cy <= m[3] for m in ms):
                area += (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j])
                d = min([max(m[0] - xs[i], xs[i + 1] - m[2], 0) + max(m[1] - ys[j], ys[j + 1] - m[3], 0) for m in ms], default=10 ** 6)     # far edge of the cell
                ov = max(ov, d)
    return area, ov


def clip_rect(r, ms):
    """r replaced by its non-empty intersections with the real rects ms (a single rect when they join); [] when nothing is left"""
    out = []
    for m in ms:
        c = (max(r[0], m[0]), max(r[1], m[1]), min(r[2], m[2]), min(r[3], m[3]))
        if c[0] < c[2] and c[1] < c[3] and c not in out:
            out.append(c)
    out = [c for c in out if not any(o != c and o[0] <= c[0] and o[1] <= c[1] and o[2] >= c[2] and o[3] >= c[3] for o in out)]
    merged = True
    while merged:                                   # pieces that share a full edge are one rectangle again
        merged = False
        for p in out:
            for q in out:
                if p is q:
                    continue
                if p[1] == q[1] and p[3] == q[3] and p[2] >= q[0] and q[2] >= p[0]:
                    n = (min(p[0], q[0]), p[1], max(p[2], q[2]), p[3])
                elif p[0] == q[0] and p[2] == q[2] and p[3] >= q[1] and q[3] >= p[1]:
                    n = (p[0], min(p[1], q[1]), p[2], max(p[3], q[3]))
                else:
                    continue
                out = [c for c in out if c is not p and c is not q] + [n]
                merged = True
                break
            if merged:
                break
    return out


def process(lef_text, real, master=None, tol_nm=1, write=True):
    """-> (new text, report dict).  An overhanging rect is clipped to the real metal; a rect with NO real metal under it is dropped
    when another rect of the same pin and layer survives, and the pin FAILS (report['failed']) when none does."""
    lines = lef_text.split("\n")
    rep = dict(clipped=[], dropped=[], tolerated=0, failed=[], no_data=0, power=0, pins_checked=0)
    plan = {}                                                  # line index -> list of replacement rects ([] = drop)
    alive = {}                                                 # (master, pin, layer) -> surviving rect count
    cur, pin, use, layer = None, None, "SIGNAL", None
    for i, ln in enumerate(lines):
        m = re.match(r"^\s*MACRO\s+(\S+)", ln)
        if m:
            cur = m.group(1)
        m = re.match(r"^\s*PIN\s+(\S+)", ln)
        if m and cur:
            pin, use = m.group(1), "SIGNAL"
        m = re.match(r"^\s*USE\s+(\S+)", ln)
        if m and pin:
            use = m.group(1)
        m = re.match(r"^\s*LAYER\s+(\S+)\s*;", ln)
        if m:
            layer = m.group(1)
        m = RECT.match(ln)
        if not (m and cur and pin and layer and (master is None or cur == master)):
            continue
        key = (cur, pin, layer)
        r = tuple(to_nm(m.group(k)) for k in (2, 3, 4, 5))
        rp = (real.get(cur) or {}).get(pin)
        if use in ("POWER", "GROUND"):
            rep["power"] += 1
            continue
        if rp is None:
            rep["no_data"] += 1
            continue
        ms = [tuple(x[1:5]) for x in rp if x[0] == layer]
        rep["pins_checked"] += 1
        area, ov = uncovered(r, ms)
        if area > 0 and ov <= tol_nm:
            rep["tolerated"] += 1
            alive[key] = alive.get(key, 0) + 1
        elif area > 0:
            new = clip_rect(r, ms)
            plan[i] = new
            alive[key] = alive.get(key, 0) + len(new)
            (rep["clipped"] if new else rep["dropped"]).append((cur, pin, layer, list(r), [list(c) for c in new], ov))
        else:
            alive[key] = alive.get(key, 0) + 1
    rep["failed"] = [(k[0], k[1], k[2], [d[3] for d in rep["dropped"] if d[:3] == k][0]) for k, n in alive.items() if n == 0]
    out = []
    for i, ln in enumerate(lines):
        if i in plan:
            m = RECT.match(ln)
            for c in plan[i]:
                out.append("%s%.4f %.4f %.4f %.4f%s" % (m.group(1), c[0] / NM, c[1] / NM, c[2] / NM, c[3] / NM, m.group(6)))
        else:
            out.append(ln)
    return "\n".join(out), rep


def cmd_dump(a):
    import odb
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import merged_landing_check as L
    db = odb.dbDatabase.create()
    odb.read_db(db, a.odb)
    blk = db.getChip().getBlock()
    real = L.port_metal(odb, blk)
    Path(a.out).write_text(json.dumps(real))
    print("CLIP_DUMP pins", len(real), "rects", sum(len(v) for v in real.values()))
    return 0


def load_real(path):
    d = json.loads(Path(path).read_text())
    if d and not isinstance(next(iter(d.values())), dict):     # {pin: [...]}: one core, master chosen by --master
        return None, d
    return d, None


def real_for(a, text):
    d, flat = load_real(a.real)
    if d is not None:
        return d
    master = a.master or re.search(r"(?m)^\s*MACRO\s+(\S+)", text).group(1)
    return {master: flat}


def cmd_clip(a):
    text = Path(a.inp).read_text()
    new, rep = process(text, real_for(a, text), a.master, a.tol_nm)
    for f in rep["failed"]:
        print("CLIP FAIL no real metal left for %s %s on %s (stub %s)" % f, file=sys.stderr)
    if rep["failed"]:
        return 2
    Path(a.out).write_text(new)
    print("CLIP clipped %d rect(s) on %d pin(s), dropped %d redundant stub(s); tolerated %d; no data for %d; power %d -> %s" % (
        len(rep["clipped"]), len({(c[0], c[1]) for c in rep["clipped"]}), len(rep["dropped"]), rep["tolerated"], rep["no_data"], rep["power"], a.out))
    return 0


def cmd_verify(a):
    text = Path(a.inp).read_text()
    _, rep = process(text, real_for(a, text), a.master, a.tol_nm)
    for c in rep["clipped"] + rep["dropped"]:
        print("OVERHANG %s %s %s %s %d nm" % (c[0], c[1], c[2], c[3], c[5]))
    for f in rep["failed"]:
        print("NO-REAL-METAL %s %s %s %s" % f)
    print("VERIFY overhanging %d, no real metal %d, tolerated %d" % (len(rep["clipped"]), len(rep["failed"]), rep["tolerated"]))
    return 1 if rep["clipped"] or rep["dropped"] or rep["failed"] else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("dump-real"); d.add_argument("odb"); d.add_argument("out"); d.set_defaults(fn=cmd_dump)
    for n, fn in (("clip", cmd_clip), ("verify", cmd_verify)):
        p = sub.add_parser(n)
        p.add_argument("inp")
        if n == "clip":
            p.add_argument("out")
        p.add_argument("real")
        p.add_argument("--master")
        p.add_argument("--tol-nm", type=int, default=1)
        p.set_defaults(fn=fn)
    a = ap.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
