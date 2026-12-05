#!/usr/bin/env python3
"""LEAF-FTSTRIP 12-05: PRIVATE kit probe form of ft_band (default off, never writes the plan): in a COPY of a generated S81 leaf kit,
shift every hard macro +DX in x (the W band opens between the pin face and the cores; outline unchanged, so pins / neighbours abut as
before) and re-site the ft register banks with ft_band.band_type on the shifted type.

  ft_band_kit.py KITDIR TYPE --dx DX [--width W] [--sides WSEN] [--dry]

Rewrites (originals kept as *.orig, everything logged to ft_band_kit.log): macro_place.tcl (all macros +DX), io.tcl (clock tap pins of
cores listed in core_taps.txt ride), istations.tcl / core_infra.tcl / landing_placement.tcl / ft_bit_sites.tcl coordinates with
x in [core xmin, core xmax] move +DX, a record that would sit inside a shifted macro is moved to the free side; banded ft slots get the
band sites (ft_bit_sites.tcl + ft_stations.txt regs).  Needs the kit's kit_plan.json (type frame = kit frame)."""
import argparse, json, os, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1])]
import ft_band as FB          # noqa: E402
import ft_bit_sites as FS     # noqa: E402

PAIR = re.compile(r"\{(-?\d+\.?\d*) (-?\d+\.?\d*)\}")


def fm(v):
    return ("%.4f" % v).rstrip("0").rstrip(".")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("kit"); ap.add_argument("type")
    ap.add_argument("--dx", type=float, required=True)
    ap.add_argument("--width", type=float, default=40.0); ap.add_argument("--sides", default="WSEN")
    ap.add_argument("--reach", type=float, default=FB.REACH); ap.add_argument("--dry", action="store_true")
    a = ap.parse_args(argv)
    K, dx, log = a.kit, a.dx, []
    rd = lambda f: open(os.path.join(K, f)).read()

    def wr(f, s):
        if a.dry:
            return
        p = os.path.join(K, f)
        if not os.path.exists(p + ".orig"):
            open(p + ".orig", "w").write(open(p).read())
        open(p, "w").write(s)
    P = json.load(open(os.path.join(K, "kit_plan.json")))
    t = P["partition_types"][a.type]
    W, H = map(float, t["outline_um"])
    boxes0 = FB.boxes_of(t)
    xmin, xmax = min(b[0] for b in boxes0), max(b[2] for b in boxes0)
    # plan type with every core / physical content shifted
    for c in (t.get("hard_cores") or []) + (t.get("contents") or []):
        if "origin_um" in c:
            c["origin_um"] = [c["origin_um"][0] + dx, c["origin_um"][1]]
    for c in t.get("contents") or []:
        for p in c.get("physical_parts") or []:
            p["origin_um"] = [p["origin_um"][0] + dx, p["origin_um"][1]]
    boxes1 = FB.boxes_of(t)
    assert dx == 0 or max(b[2] for b in boxes1) <= W, "shifted macros leave the outline"
    log.append("type %s outline %sx%s macros x %.2f..%.2f -> +%.2f; core-free depth after: %s" % (a.type, W, H, xmin, xmax, dx, FB.free_depth(t, boxes1)))
    x0o, x1o = xmin, xmax                      # records between these move with the cores
    x1n = xmax + dx

    def mv(x, y):
        if x0o - 1e-6 <= x <= x1o + 1e-6:
            return x + dx
        if x1o < x < x1n + 2.2:                # in the strip the cores now cover: clear the E face of the shifted macros
            return x1n + 2.2
        return x
    # macro_place.tcl
    s = rd("macro_place.tcl"); n = [0]

    def mp(q):
        n[0] += 1
        return "%s{%.4f %s}" % (q.group(1), float(q.group(2)) + dx, q.group(3))
    s = re.sub(r"(-macro_name \{\S+\} -location )\{([\d.]+) ([\d.]+)\}", mp, s)
    log.append("macro_place.tcl %d macros +%.2f" % (n[0], dx)); wr("macro_place.tcl", s)
    # io.tcl clock tap pins of cores
    taps = set()
    if os.path.exists(os.path.join(K, "core_taps.txt")):
        taps = {l.split()[0] for l in rd("core_taps.txt").splitlines() if len(l.split()) > 2}
    io = rd("io.tcl"); c = [0]

    def pin(q):
        if q.group(2).strip("{}") in taps:
            c[0] += 1
            return "%s{%.4f %s}" % (q.group(1), float(q.group(4)) + dx, q.group(5))
        return q.group(0)
    io = re.sub(r"(place_pin -pin_name (\{[^}]*\}|\S+) -layer (\w+) -location )\{([\d.]+) ([\d.]+)\}", pin, io)
    log.append("io.tcl %d core clock tap pins +%.2f" % (c[0], dx)); wr("io.tcl", io)
    # coordinate pairs / rects in the other generated tcl
    for f in ("istations.tcl", "core_infra.tcl"):
        if not os.path.exists(os.path.join(K, f)):
            continue
        cnt = [0]

        def pr(q):
            x, y = float(q.group(1)), float(q.group(2))
            nx = mv(x, y)
            if nx != x:
                cnt[0] += 1
                return "{%s %s}" % (fm(nx), q.group(2))
            return q.group(0)
        wr(f, PAIR.sub(pr, rd(f))); log.append("%s %d points moved" % (f, cnt[0]))
    f = "landing_placement.tcl"
    if os.path.exists(os.path.join(K, f)):
        cnt = [0]

        def rc(q):
            v = [float(q.group(i)) for i in range(1, 5)]
            nx = mv(v[0], v[1])
            if nx == v[0]:
                return q.group(0)
            cnt[0] += 1
            return "{%.5f %.5f %.5f %.5f}" % (nx, v[1], nx + v[2] - v[0], v[3])
        wr(f, re.sub(r"\{(-?\d+\.?\d*) (-?\d+\.?\d*) (-?\d+\.?\d*) (-?\d+\.?\d*)\}", rc, rd(f))); log.append("%s %d rects moved" % (f, cnt[0]))
    # ft: band the slots on the shifted type; slots that stay keep their sites (moved with the cores like the rest)
    cfg = dict(width_um=a.width, sides=a.sides, reach_um=a.reach)
    t["ft_band"] = cfg
    import ft_spread
    pins = {}
    pf = os.path.join(K, "pins.json")
    # pin coordinates: io.tcl place_pin lines name ftK_i[b] / ftK_o[b]
    for q in re.finditer(r"place_pin -pin_name \{?(ft\d+)_([io])\[?(\d+)\]?\}? -layer \w+ -location \{([\d.]+) ([\d.]+)\}", rd("io.tcl")):
        pins[(q.group(1) + "_" + q.group(2), int(q.group(3)))] = (float(q.group(4)), float(q.group(5)))
    assert pins, "no ft pins parsed from io.tcl"
    slots = [dict(s_) for s_ in t["ft_slots"]]
    out, led = FB.band_type(None, a.type, t, slots=slots, pins=pins)
    for r in led:
        log.append("ft %s %s b %s st: %s %s %s" % (r["slot"], r.get("width"), r.get("stations"), r["form"], r.get("reason", ""), r.get("hops_um", "")))
    banded = {s_["name"]: s_ for s_ in out if s_.get("bit_sites_um") and any(r["slot"] == s_["name"] and r["form"] == "band" for r in led)}
    fs = rd("ft_bit_sites.tcl")
    kept = []
    for q in re.finditer(r"^dict set ff_bit_sites \{(ft\d+),\d+,\d+\}", fs, re.M):
        if q.group(1) not in banded and q.group(1) not in kept:
            kept.append(q.group(1))
    cnt = [0]
    # simpler: rewrite kept slots' sites through the same mover
    def mover(q):
        x, y = float(q.group(2)), float(q.group(3))
        nx = mv(x, y)
        cnt[0] += nx != x
        return "%s{%s %s}" % (q.group(1), fm(nx), q.group(3))
    body = []
    for ln in fs.splitlines():
        m = re.match(r"dict set ff_bit_sites \{(ft\d+),", ln)
        if m and m.group(1) in banded:
            continue
        if m:
            ln = re.sub(r"(dict set ff_bit_sites \{[^}]*\} )\{([\d.]+) ([\d.]+)\}", mover, ln)
        body.append(ln)
    new = "\n".join(body) + "\n" + "".join(l for l in FS.table(list(banded.values())).splitlines(True) if l.startswith("dict set ff_bit_sites {") or l.startswith("dict set ff_bit_site_cells"))
    wr("ft_bit_sites.tcl", new)
    log.append("ft_bit_sites.tcl: %d banded slots, %d kept slots, %d kept sites moved" % (len(banded), len(kept), cnt[0]))
    # ft_stations.txt: regs of banded slots
    st = rd("ft_stations.txt").splitlines(); res = []
    for ln in st:
        w = ln.split()
        if w and w[0] in banded:
            regs = " ".join("%s %s" % (fm(x), fm(y)) for x, y in banded[w[0]]["regs_um"])
            ln = " ".join(w[:4]) + " " + regs
        res.append(ln)
    wr("ft_stations.txt", "\n".join(res) + "\n")
    open(os.path.join(K, "ft_band_kit.log"), "w").write("\n".join(log) + "\n") if not a.dry else None
    print("\n".join(log))


if __name__ == "__main__":
    main()
