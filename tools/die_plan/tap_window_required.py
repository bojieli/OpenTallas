#!/usr/bin/env python3
"""tap_window_required.py: the clock tap window each port of a die block NEEDS, from die tap arrivals, against what the kit holds.

A kit times every die tap port with `set_clock_latency -source -early -W` / `-late 0` (W = its window): a path launched by tap p
is charged W(p) in hold, a path captured by tap p is charged W(p) in setup.  So for a port p of one block

    need(p) = max(floor, e(q) - e(p))   over q that p launches to            (hold: the capture edge is later)
              max(..,    e(q) - e(p))   over q that launches to p            (setup: the launch edge is later)

over TT and FF and over every instance of the block, where e = die arrival at the tap minus the port's own planned source
latency in the kit SDC (0 for a plain tap).  Only pairs with data between them count (pairs.tsv of tappairs.py).

The arrivals are whatever the die clock source is: a calculated tree (ARRIVALS-ALL.tsv) today, a routed die clock when there is
one.  This tool does not make calculated arrivals measured ones.

need is the NOMINAL arrival difference: no clock OCV / AOCV is added, which is the die gate policy (OWNER 12.24b, METHODOLOGY
6.1; the 25 ps hold uncertainty is in the kit SDC).  It is only as good as the arrivals: with a calculated trial tree SHORT is a
finding about that tree, and NOT_SHORT signs off nothing.  --margin-ps adds a flat amount.

    tap_window_required.py --arrivals A.tsv --block B [--block B2 ...] --pairs T.pairs.tsv --sdc constraint.sdc
                           [--sdc-ff core_taps_ff.sdc] [--taps T.taps.tsv] [--margin-ps 0] [--floor 10] [--out req.tsv]

exit 0: no port is under its nominal need (not a sign-off of the windows); 1: at least one does (hidden hold / setup failure at the die);
exit 2: REFUSED (a port of the pairs has no arrival or no window, or --taps places disagree with the arrivals' places).
"""
import argparse
import csv
import re
import statistics
import sys
from collections import defaultdict

CLOCK = re.compile(r"-clock (?:\[get_clocks \{?(\w+)\}?\]|(\w+))")     # kit form `-clock clk`, write_sdc `-clock [get_clocks {clk}]`
PORTS = re.compile(r"\[get_ports \{?([^}\]]+)\}?\]")
PORT = re.compile(r"clk(_[tc]\d+)?$")


class Refused(Exception):
    pass


def rows(path):
    with open(path) as f:
        return list(csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t"))


def read_sdc(path):
    """(windows {port: W}, own {port: planned source latency}) of clock clk, from a kit SDC or a write_sdc file"""
    win, own = {}, {}
    for l in open(path):
        l = l.strip()
        if not l.startswith("set_clock_latency -source "):
            continue
        clock, ports = CLOCK.search(l), PORTS.search(l)
        if not ports or (clock and (clock[1] or clock[2]) != "clk"):
            continue
        values = re.findall(r"(?<!\S)-?\d+(?:\.\d+)?(?!\S)", CLOCK.sub("", PORTS.sub("", l)))
        if len(values) != 1:
            raise Refused(f"{path}: line of another form: {l[:100]}")
        for p in ports[1].split():
            if not PORT.match(p):
                continue
            if "-early" in l:
                win[p] = -float(values[0])
            elif "-late" not in l:
                own[p] = float(values[0])
    return win, own


def read_arrivals(path, blocks):
    """{block: {tap: (x, y, TT, FF)}}; each arrival is the mean of latest and earliest"""
    out = defaultdict(dict)
    for r in rows(path):
        if r["block"] in blocks:
            out[r["block"]][r["tap"]] = (float(r["x_die"]), float(r["y_die"]),
                                         (float(r["TT_rise_latest"]) + float(r["TT_rise_earliest"])) / 2,
                                         (float(r["FF_rise_latest"]) + float(r["FF_rise_earliest"])) / 2)
    missing = [b for b in blocks if b not in out]
    if missing:
        raise Refused(f"no arrivals for block(s) {missing}")
    return out


def check_places(taps_tsv, arr, tol_um):
    """the block's tap places must be the arrivals' places under one origin and one of R0 / MY / MX / R180"""
    here = {r["tap"]: (float(r["x_um"]), float(r["y_um"])) for r in rows(taps_tsv)}
    for block, a in arr.items():
        common = sorted(set(here) & set(a))
        if not common:
            raise Refused(f"{block}: no tap of --taps is in the arrivals")
        best = None
        for sx, sy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
            ox = statistics.median(a[p][0] - sx * here[p][0] for p in common)
            oy = statistics.median(a[p][1] - sy * here[p][1] for p in common)
            bad = [p for p in common if abs(a[p][0] - sx * here[p][0] - ox) + abs(a[p][1] - sy * here[p][1] - oy) > tol_um]
            if best is None or len(bad) < len(best):
                best = bad
        if best:
            raise Refused(f"{block}: {len(best)} of {len(common)} taps stand elsewhere than in the arrivals' tree, "
                          f"e.g. {best[:5]}: these arrivals are not this block's clock")


def required(arr, pairs, own, own_ff, floor=10.0):
    """{port: (need_ps, partner, block)} over the data pairs, both corners, every block"""
    need = {}
    for block, a in arr.items():
        for launch, capture in pairs:
            for p in (launch, capture):
                if p not in a:
                    raise Refused(f"{block}: port {p} of the pairs has no arrival")
            for corner, lat in ((2, own), (3, own_ff)):
                el = a[launch][corner] - lat.get(launch, 0.0)
                ec = a[capture][corner] - lat.get(capture, 0.0)
                for port, partner, v in ((launch, capture, ec - el), (capture, launch, el - ec)):
                    v = max(floor, v)
                    if port not in need or v > need[port][0]:
                        need[port] = (v, partner, block)
    return need


def judge(need, win, own, margin=0.0):
    """[(port, window, need+margin, partner, block)] of the ports that hold less than they need"""
    short, unknown = [], []
    for p, (v, partner, block) in sorted(need.items()):
        if p in own:        # a port with its own planned latency carries no window: it is checked through its partners
            continue
        if p not in win:
            unknown.append(p)
        elif win[p] + 1e-6 < v + margin:
            short.append((p, win[p], v + margin, partner, block))
    if unknown:
        raise Refused(f"{len(unknown)} port(s) with data have neither a window nor an own latency: {unknown[:5]}")
    return short


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--arrivals", required=True)
    ap.add_argument("--block", action="append", required=True)
    ap.add_argument("--pairs", required=True)
    ap.add_argument("--sdc", required=True)
    ap.add_argument("--sdc-ff")
    ap.add_argument("--taps")
    ap.add_argument("--tol-um", type=float, default=2.1)
    ap.add_argument("--margin-ps", type=float, default=0.0)
    ap.add_argument("--floor", type=float, default=10.0)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    try:
        win, own = read_sdc(a.sdc)
        own_ff = read_sdc(a.sdc_ff)[1] if a.sdc_ff else own
        arr = read_arrivals(a.arrivals, a.block)
        if a.taps:
            check_places(a.taps, arr, a.tol_um)
        pairs = [(r["launch_tap"], r["capture_tap"]) for r in rows(a.pairs)]
        if not pairs or not win:
            raise Refused("no data pairs or no window lines")
        need = required(arr, pairs, own, own_ff, a.floor)
        short = judge(need, win, own, a.margin_ps)
    except Refused as e:
        print("TAPWINREQ REFUSED", e)
        return 2
    judged = [p for p in need if p not in own]
    if a.out:
        with open(a.out, "w") as f:
            f.write("tap\tkit_window_ps\tneed_ps\tpartner\tblock\n")
            for p in sorted(judged):
                v, partner, block = need[p]
                f.write(f"{p}\t{win[p]:g}\t{v + a.margin_ps:.1f}\t{partner}\t{block}\n")
    over = sum(win[p] - need[p][0] - a.margin_ps > 100 for p in judged)
    worst = max((n - w for _p, w, n, *_r in short), default=0.0)
    print(f"TAPWINREQ {'FAIL' if short else 'NOT_SHORT'} ports {len(judged)} short {len(short)} worst_short_ps {worst:.1f} "
          f"window_over_need_by_100ps {over} margin_ps {a.margin_ps:g} variation none(nominal) places {'checked' if a.taps else 'NOT CHECKED'}")
    for r in sorted(short, key=lambda r: r[1] - r[2])[:10]:
        print(f"  {r[0]} window {r[1]:g} need {r[2]:.1f} partner {r[3]} block {r[4]}")
    return 1 if short else 0


if __name__ == "__main__":
    sys.exit(main())
