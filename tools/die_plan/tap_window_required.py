#!/usr/bin/env python3
"""tap_window_required.py: the clock tap window each port of a die block NEEDS, from die tap arrivals, against what the kit holds.

A kit gives every die clock port p an early and a late source latency E(p), L(p) (`set_clock_latency -source [-early|-late]`;
a plain line sets both; a window kit has E = -W, L = 0).  STA then allows the capture-or-launch port x to arrive later than
port y by L(x) - E(y) only.  A directed pair p -> q is checked for hold with x = q, y = p and for setup with x = p, y = q,
so with a(p) the die arrival at the tap, EVERY data pair must satisfy, both ways round:

    a(x) - a(y) <= L(x) - E(y)

over TT and FF (FF = --sdc with --sdc-ff on top) and over every instance of the block.  A y that carries a window (no plain
line) also needs at least --floor.  Two ports with plain planned latencies (core taps) are judged like any other pair.
Only pairs with data between them count (pairs.tsv of tappairs.py).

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


def read_sdc(path, into=None):
    """({port: E}, {port: L}, {ports set by a plain line}) of clock clk, from a kit SDC or a write_sdc file; in file order,
    a later line overrides; `into` = an earlier result to overlay"""
    early, late, planned = (dict(into[0]), dict(into[1]), set(into[2])) if into else ({}, {}, set())
    for l in open(path):
        l = l.strip()
        if not l.startswith("set_clock_latency "):
            continue
        clock, ports = CLOCK.search(l), PORTS.search(l)
        if "-source" not in l.split() or not ports or (clock and (clock[1] or clock[2]) != "clk"):
            continue
        rest = CLOCK.sub("", PORTS.sub("", l)).split()[1:]
        values = [t for t in rest if re.fullmatch(r"-?\d+(\.\d+)?", t)]
        flags = {t for t in rest if t not in values} - {"-source"}
        if len(values) != 1 or flags - {"-early", "-late"}:
            raise Refused(f"{path}: line of another form: {l[:100]}")
        for p in ports[1].split():
            if not PORT.match(p):
                continue
            if flags != {"-late"}:
                early[p] = float(values[0])
            if flags != {"-early"}:
                late[p] = float(values[0])
            if not flags:
                planned.add(p)
    return early, late, planned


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


def required(arr, pairs, tt, ff, floor=10.0, margin=0.0):
    """{port y: (slack, allowed, need, partner, block)} = the worst of a(x) - a(y) <= L(x) - E(y) over its data partners x,
    both corners, every block; tt / ff = read_sdc results"""
    worst, unknown = {}, set()
    for block, a in arr.items():
        for launch, capture in pairs:
            for p in (launch, capture):
                if p not in a:
                    raise Refused(f"{block}: port {p} of the pairs has no arrival")
            for corner, (early, late, planned) in ((2, tt), (3, ff)):
                for x, y in ((capture, launch), (launch, capture)):
                    if x == y:
                        continue
                    if x not in late or y not in early:
                        unknown.update(p for p in (x, y) if p not in late or p not in early)
                        continue
                    need = a[x][corner] - a[y][corner]
                    if y not in planned:
                        need = max(floor, need)
                    need += margin
                    allowed = late[x] - early[y]
                    if y not in worst or allowed - need < worst[y][0]:
                        worst[y] = (allowed - need, allowed, need, x, block)
    if unknown:
        raise Refused(f"{len(unknown)} port(s) with data lack an early or late latency: {sorted(unknown)[:5]}")
    return worst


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
        tt = read_sdc(a.sdc)
        ff = read_sdc(a.sdc_ff, tt) if a.sdc_ff else tt
        arr = read_arrivals(a.arrivals, a.block)
        if a.taps:
            check_places(a.taps, arr, a.tol_um)
        pairs = [(r["launch_tap"], r["capture_tap"]) for r in rows(a.pairs)]
        if not pairs or not tt[0]:
            raise Refused("no data pairs or no latency lines")
        worst = required(arr, pairs, tt, ff, a.floor, a.margin_ps)
    except Refused as e:
        print("TAPWINREQ REFUSED", e)
        return 2
    short = sorted(((v, p) for p, v in worst.items() if v[0] < -1e-6))
    if a.out:
        with open(a.out, "w") as f:
            f.write("tap\tallowed_ps\tneed_ps\tpartner\tblock\n")
            for p in sorted(worst):
                _s, allowed, need, x, block = worst[p]
                f.write(f"{p}\t{allowed:g}\t{need:.1f}\t{x}\t{block}\n")
    over = sum(v[0] > 100 for v in worst.values())
    print(f"TAPWINREQ {'FAIL' if short else 'NOT_SHORT'} ports {len(worst)} short {len(short)} "
          f"worst_short_ps {-short[0][0][0] if short else 0.0:.1f} window_over_need_by_100ps {over} margin_ps {a.margin_ps:g} "
          f"variation none(nominal) places {'checked' if a.taps else 'NOT CHECKED'}")
    for (slack, allowed, need, x, block), p in short[:10]:
        print(f"  {p} allowed {allowed:g} need {need:.1f} partner {x} block {block}")
    return 1 if short else 0


if __name__ == "__main__":
    sys.exit(main())
