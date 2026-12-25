#!/usr/bin/env python3
"""ring_schedule.py : static schedule of an x all-gather over the 16 ring stops of an S81 die, and of the commands that go with it.

The ring has no back-pressure: two beats on one line slot, or a command one cycle off, are wrong data or a sticky fault.  So every beat gets a
date, and the dates have to know the register stage between the ring stop and the control plane of each slice (ring_stage_rows.py):
ci = registers on ci_b / ci_dir, dl = registers on the six dl words.

Slices: sid = 2 * column + tier; one line of eight stops a tier, E and W; the V output of a stop feeds the V pin of its column partner.
Cycles, stop pin to stop pin (measured by ring_stage_bench.sh for (ci, dl) = (0,0), (1,1), (2,1)):
  ring or V pin -> u_xr            P2D + dl          V command -> line, both ways   P2D + dl + D2C + ci + C2L
  u_xr -> issuer command is_v      LC                ring pin -> gather output, or -> line pin of the next stop   HOP, no stage in it
  leaf beat (four fragments, first at t) -> V output t + C2L; line outputs and own gather t + OWN; the partner the same from its V pin

x beats start in the leaves: owner of beat b = slice b // 5, one leaf a beat.  A stop shows them on gather source 0 (own and partner), 1 (came
from W), 2 (came from E).  Commands enter on the V pin of the column 4 stop of each tier, as in dv_layer_compile.py.

  depths(plan, bound)       {sid: Stop}: plan rows, checked against the registers counted in the bound RTL; a difference is an error
  gather(ring, ...)         books one all-gather and returns the arrivals of every slice
  Ring.command(...)         books one issuer command for one tier and returns its arrival in every slice
"""
import collections
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "die_plan"))
from ring_stage_rows import bound_depths, stage_depths, xr_cores  # noqa: E402

P2D, D2C, C2L, LC, LV, X4, HOP = 2, 3, 2, 3, 3, 3, 2
OWN = 3 + X4                       # leaf beat, first fragment -> own gather output and both lines
VSRC = C2L + LV + 3 + X4           # leaf beat, first fragment -> gather output and lines of the column partner
NS, NT, NC, LEAVES = 16, 2, 8, 5
ROOT_COL = 4
CTL, XQ, XB = 0, 1, 2
Stop = collections.namedtuple("Stop", "ci dl type source")


class ScheduleError(ValueError):
    pass


def pin(i):
    return "s_%d%s" % (i // 2, "SN"[i % 2])


def depths(plan, bound=None, xmid=()):
    """{sid: Stop(ci, dl, type, source)}.  plan: plan dict; bound: {sid: bound RTL text of the slice}.  source says what the number rests on:
    'netlist' (counted in the bound RTL and equal to the plan rows) or 'plan rows'."""
    bound = bound or {}
    types = plan["partition_types"]
    out = {}
    for p in plan["partitions"]:
        m = re.match(r"s_([0-7])([NS])(_|$)", p["name"])
        t = types.get(p["type"], {})
        if not m or not xr_cores(t):
            continue
        i = 2 * int(m.group(1)) + (m.group(2) == "N")
        if i in out:
            raise ScheduleError(f"{pin(i)}: two partitions hold a control plane")
        if p["type"] in xmid or "OT_S81SL_RSTOP_XMID1" in (t.get("verilog_defines") or []):
            raise ScheduleError(f"{pin(i)}: extra router stage (XMID) is not in this model")
        ci, dl = stage_depths(t, p["type"])
        src = "plan rows"
        if i in bound:
            got = bound_depths(bound[i])
            if len(got) != 1:
                raise ScheduleError(f"{pin(i)}: {len(got)} control planes in the bound RTL")
            o = next(iter(got.values()))
            b = {o[x] for x in o if x.startswith("ci_")}, {o[x] for x in o if x.startswith("dl_")}
            if b != ({ci}, {dl}):
                raise ScheduleError(f"{pin(i)} {p['type']}: plan rows say ci {ci} dl {dl}, the bound RTL has ci {sorted(b[0])} dl {sorted(b[1])}")
            src = "netlist"
        out[i] = Stop(ci, dl, p["type"], src)
    miss = [pin(i) for i in range(NS) if i not in out]
    if miss:
        raise ScheduleError("no control plane found for " + " ".join(miss))
    return out


def declared(digits):
    """{sid: Stop} from one digit a slice, slice 0 first: 0 no stage, 1 ci 1 dl 1, 2 ci 2 dl 1, 3 ci 2 dl 0, 4 ci 0 dl 1
    (3 and 4: wrong bookings of a 2, for controls; no slice has them)"""
    n = {"0": (0, 0), "1": (1, 1), "2": (2, 1), "3": (2, 0), "4": (0, 1)}
    if len(digits) != NS or set(digits) - set(n):
        raise ScheduleError("one digit 0..4 for each of the 16 slices")
    return {i: Stop(*n[d], None, "declared") for i, d in enumerate(digits)}


class Ring:
    def __init__(self, stops):
        self.s, self.used = stops, {}

    def book(self, res, who):
        """all of res or nothing.  Returns False when a slot is taken."""
        if len(set(res)) != len(res) or any(r in self.used for r in res):
            return False
        self.used.update((r, who) for r in res)
        return True

    @staticmethod
    def ride(i, w):
        """a beat put on both lines by stop i at w: [(resource)], [(slice, gather source, date)]"""
        c, k = divmod(i, NT)
        res, arr = [], []
        for d in range(c, NC - 1):
            res.append(("E", k, d, w + HOP * (d - c)))
            arr.append((NT * (d + 1) + k, 1, w + HOP * (d - c) + P2D))
        for d in range(c, 0, -1):
            res.append(("W", k, d, w + HOP * (c - d)))
            arr.append((NT * (d - 1) + k, 2, w + HOP * (c - d) + P2D))
        return res, arr

    def leaf_beat(self, i, t):
        """leaf beat of slice i, first fragment at t -> (resources, [(slice, source, date)])"""
        q, res = i ^ 1, [("xf", i, t + n) for n in range(4)] + [("vo", i, t + C2L + n) for n in range(4)] + [("vpin", i ^ 1, t + C2L + LV + n) for n in range(4)]
        arr = []
        for j, w in ((i, t + OWN), (q, t + VSRC)):
            r, a = self.ride(j, w)
            res += r
            arr += [(j, 0, w)] + a
        return res + [("g", *a) for a in arr], arr

    def command_dates(self, tier, t):
        """command on the V pin of the tier's root stop at t -> ({slice: date of is_v}, date on the lines)"""
        r = NT * ROOT_COL + tier
        w = t + P2D + self.s[r].dl + D2C + self.s[r].ci + C2L
        out = {r: t + P2D + self.s[r].dl + LC}
        for c in range(NC):
            if c != ROOT_COL:
                i = NT * c + tier
                out[i] = w + HOP * (abs(c - ROOT_COL) - 1) + P2D + self.s[i].dl + LC
        return out, w

    def command(self, tier, t, who):
        r = NT * ROOT_COL + tier
        dates, w = self.command_dates(tier, t)
        u = t + P2D + self.s[r].dl
        res = [("vpin", r, t), ("ci", r, u + D2C)] + self.ride(r, w)[0] + [("ctl", i, d) for i, d in dates.items()]
        if not self.book(res, who):
            raise ScheduleError(f"command {who} at {t}: slot taken")
        return dates


def gather(ring, t0, name, beats=NS * LEAVES):
    """Books an all-gather of `beats` beats, none before t0, each at the first free date; the leaves take turns and the outer slices go
    first (random orders were not shorter).  Returns (starts {beat: (slice, leaf, date)}, arrivals {slice: [(date, source, beat)]})."""
    starts, out = {}, {i: [] for i in range(NS)}
    for b in sorted(range(beats), key=lambda b: (b % LEAVES, -abs(2 * (b // LEAVES // NT) - NC + 1), b)):
        i, t = b // LEAVES, t0
        while True:
            res, arr = ring.leaf_beat(i, t)
            if ring.book(res, (name, b)):
                break
            t += 1
        starts[b] = (i, b % LEAVES, t)
        for j, src, d in arr:
            out[j].append((d, src, b))
    for i, a in out.items():
        if sorted(b for _, _, b in a) != list(range(beats)):
            raise ScheduleError(f"{pin(i)}: not every beat arrives once")
        a.sort()
    return starts, out


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", help="plan JSON with the ring stage rows")
    ap.add_argument("--bound", action="append", default=[], metavar="s_6N=FILE", help="bound RTL of one slice, to check the plan rows")
    ap.add_argument("--declared", help="one digit a slice instead of a plan")
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--out", help="JSON: stops, starts, gather arrivals of every slice (xs_calendar.py gen --ring)")
    a = ap.parse_args(argv)
    if a.declared:
        st = declared(a.declared)
    else:
        with open(a.plan) as f:
            plan = json.load(f)
        names = {pin(i): i for i in range(NS)}
        st = depths(plan, {names[x.split("=", 1)[0]]: Path(x.split("=", 1)[1]).read_text() for x in a.bound})
    ring = Ring(st)
    starts, arr = gather(ring, a.start, "x")
    last = max(d for v in arr.values() for d, _, _ in v)
    if a.out:
        Path(a.out).write_text(json.dumps(dict(stops={pin(i): s._asdict() for i, s in st.items()}, starts=starts, arrivals={pin(i): v for i, v in arr.items()})))
    print("RING_SCHEDULE beats %d first leaf fragment %d last arrival %d; stage registers from %s" % (
        len(starts), min(s[2] for s in starts.values()), last, dict(collections.Counter(s.source for s in st.values()))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
