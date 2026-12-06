#!/usr/bin/env python3
"""rows_data_stage.py PLAN_IN PLAN_OUT REPORT --table TYPE=TT_DUMP.tsv [--table ...] [--limit -42] [--max-hop-um 250]
        [--ps-per-um 0.62] [--ovh-ps 70] [--max-stages 6] [--period-ps P]

MULTICYCLE-ROWS2 12-06 (OWNER 12-06: "data paths should simply add register stages ... additional cycles is not a problem").
GENERIC DATA STAGE ROW.  Reads a MEASURED tt_path_dump v1 of a type's own placed kit (tools/die_plan/tt_path_dump.tcl) and, for every
DATA endpoint below --limit ps (setup role; reset legs are rows_reset_window's), finds the plan knob that already stages that
leg and raises it by n stages:
  lane     the leg starts at / ends in the landing register of an INPUT bus of the type (u_bin_<bus>, u_lpad_<bus>):
           entry lane:<type>:<bus> delta n  ->  rows_autoloop_lane.apply (lane min_cycles, the receiver lane pad, plan latency table
           recomputed there).  Every lane landing on that bus of every instance of the type takes the n stages together.
  relay    the leg lies in a relay chain of a hard-core pin (u_y_xd_<inst>_<pin>_0_<s>): partition_types.<t>.relay_depth sink row of
           (inst, pin) whose bits hold the failing bit gets D + n (D <= 128); none: a new sink row {inst, port, side sink, bits} D = n
           (note "DATA-STAGE").  The bind emits one ot_dp_dly stage per D.
Everything else is reported in "unmapped" with its signature and the reason (cland control pins, hard-leaf internals, sync reset pins,
output-bus legs: the stage belongs on the receiving bus) and is NOT changed: no guess of a name.
n per knob = max over its failing endpoints of
  n_slack  split the data delay dd into m = n+1 segments, each segment + --ovh-ps (clk->q + setup of the new flop) <= allowed + 42 where
           allowed = dd + slack (what the path may take); no positive segment -> refused (stages cannot close it)
  n_wire   wire delay wd / --ps-per-um = length; ceil(length / --max-hop-um) - 1
  and at least 1, at most --max-stages.
Latency: +n cycles on the staged lanes / core pins = a REAL latency change (rate 1, access 1); the calendar, ROMs, arrival check and
LATCHECK of the die must be re-run on the result (this row only writes the plan).  Idempotent for lanes (request key in the lane note);
relay rows carry the tag and are replaced, not stacked, when the same table is applied again.
Without --table or with no failing data endpoint: PLAN_OUT is a byte copy of PLAN_IN.
"""
import argparse
import hashlib
import json
import math
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.append(str(HERE / ".." / "autoloop"))
import rows_reset_window as RW  # noqa: E402

TAG = "DATA-STAGE"
LAND = re.compile(r"(?:^|\.)u_(?:bin|lpad)_(.+?)(?:/|\.q|\.r\b|\[)")
CHAIN = re.compile(r"(?:^|\.)u_y_xd_(.+)_0_(\d+)\.q(?:\[(\d+)\])?(?:\$|/|$)")
MAXD = 128


class RowError(ValueError):
    pass


def read_data(path, limit):
    """-> [(start, end, slack, data_delay, wire_delay)] of the setup-role endpoints below limit"""
    out = []
    with open(path) as f:
        if not f.readline().startswith("#tt_path_dump v1"):
            raise RowError("%s: not a tt_path_dump v1 table" % path)
        for ln in f:
            w = ln.rstrip("\n").split("\t")
            if len(w) >= 12 and w[0] == "E" and w[11] == "setup" and float(w[2]) < limit:
                out.append((w[10], w[1], float(w[2]), float(w[6]), float(w[7])))
    return out


def stages_needed(slack, dd, wd, limit, o):
    allowed = dd + slack
    room = allowed - limit - o["ovh_ps"]          # limit is negative: slack >= limit is the target
    if room <= 0:
        raise RowError("no stage closes it: allowed %.0f ps - overhead %.0f ps <= 0 (slack %.1f)" % (allowed, o["ovh_ps"], slack))
    n_slack = math.ceil(dd / room) - 1
    n_wire = math.ceil((wd / o["ps_per_um"]) / o["max_hop_um"]) - 1
    return min(max(1, n_slack, n_wire), o["max_stages"])


def classify(tn, t, start, end, buses_in, hard):
    """-> ("lane", bus) | ("relay", inst, port, bit) | ("unmapped", reason, signature)"""
    sig = lambda s: re.sub(r"\d+", "#", re.sub(r"\$_.*", "", s))[:100]
    key = (sig(start), sig(end))
    for pt in (end, start):
        m = CHAIN.search(pt)
        if m:
            body = m.group(1)
            for h in sorted(hard, key=len, reverse=True):
                if body.startswith(h + "_"):
                    return ("relay", h, body[len(h) + 1:], int(m.group(3)) if m.group(3) else None)
    for pt in (start, end):
        m = LAND.search(pt)
        if m and m.group(1) in buses_in:
            return ("lane", m.group(1))
        if m:
            return ("unmapped", "landing register of a bus that is not an input bus of the type (output-bus leg: stage the receiving bus)", key)
    if re.search(r"cland_|/rst(_in)?$|rst_n", start + end):
        return ("unmapped", "landing-contract control / hard-leaf sync reset pin: kit or reset row, no data stage knob", key)
    return ("unmapped", "inside a hard leaf / generated module: no plan knob names it (define knob or generator)", key)


def row_for(t, inst, port, bit):
    norm = lambda p: p.replace("__", "_")
    rows = t.setdefault("relay_depth", [])
    for r in rows:
        if r["inst"] == inst and norm(r.get("port", "")) == norm(port) and r.get("side") == "sink":
            b = r.get("bits")
            if bit is None or not b or b[0] <= bit <= b[1]:
                return r
    return None


def apply(raw, tables, limit=-42.0, **o):
    o = dict(dict(max_hop_um=250.0, ps_per_um=0.62, ovh_ps=70.0, max_stages=6), **o)
    rep = {"schema": "opentallas.rows_data_stage.v1", "limit_ps": limit, "opts": o, "types": {}, "lag": [], "changed": [], "contract": {
        "latency": "+n cycles on every staged lane / core pin (rate 1, access 1): REAL; re-run calendar, arrival check, LATCHECK",
        "equivalence": "PENDING: the staged leg must be consumed by a schedule that knows the +n"}}
    entries = []
    for tn in sorted(tables):
        if tn not in raw["partition_types"]:
            raise RowError("%s: no such type" % tn)
        t = raw["partition_types"][tn]
        buses_in = {b["name"] for b in t.get("buses", []) if b.get("dir") == "in"}
        hard = [h["inst"] for h in t.get("hard_cores", [])]
        reset_rx = __import__("re").compile(RW.RESET_RE)
        names = RW.plan_reset_names(t)
        lanes, relays, unm = defaultdict(int), {}, {}
        rcount = dict(lane=0, relay=0, unmapped=0, reset_skipped=0)
        for start, end, slack, dd, wd in tables[tn]:
            sc, _ = RW.split_point(start)
            if RW.is_reset(sc, reset_rx, names):
                rcount["reset_skipped"] += 1
                continue
            c = classify(tn, t, start, end, buses_in, hard)
            if c[0] == "unmapped":
                u = unm.setdefault(c[2], dict(reason=c[1], n=0, worst_ps=0.0, example=[start, end]))
                u["n"] += 1
                u["worst_ps"] = min(u["worst_ps"], slack)
                rcount["unmapped"] += 1
                continue
            try:
                n = stages_needed(slack, dd, wd, limit, o)
            except RowError as e:
                u = unm.setdefault(("refused", start[:60]), dict(reason=str(e), n=0, worst_ps=0.0, example=[start, end]))
                u["n"] += 1
                u["worst_ps"] = min(u["worst_ps"], slack)
                continue
            rcount[c[0]] += 1
            if c[0] == "lane":
                lanes[c[1]] = max(lanes[c[1]], n)
            else:
                k = (c[1], c[2])
                e = relays.setdefault(k, dict(n=0, bits=[]))
                e["n"] = max(e["n"], n)
                if c[3] is not None:
                    e["bits"].append(c[3])
        for bus, n in sorted(lanes.items()):
            req = "dstage_" + hashlib.sha256(("%s|%s|%d|%s" % (tn, bus, n, limit)).encode()).hexdigest()[:10]
            entries.append(dict(scope="lane:%s:%s" % (tn, bus), type=tn, request=req, delta_cycles=n, rate=1, access_cycles=1))
        added = []
        for (inst, port), e in sorted(relays.items()):
            bit = min(e["bits"]) if e["bits"] else None
            r = row_for(t, inst, port, bit)
            if r is not None and str(r.get("note", "")).find(TAG) < 0:
                # existing row: raise D once, remember it in the note
                if r["D"] + e["n"] > MAXD:
                    raise RowError("%s %s.%s: D %d + %d over %d" % (tn, inst, port, r["D"], e["n"], MAXD))
                old = r["D"]
                r["D"] += e["n"]
                r["note"] = (r.get("note", "") + " [%s +%d from D %d]" % (TAG, e["n"], old)).strip()
                added.append(dict(inst=inst, port=r["port"], bits=r.get("bits"), D=r["D"], was=old, how="raised"))
            elif r is None:
                lo, hi = (min(e["bits"]), max(e["bits"])) if e["bits"] else (0, 1)
                nr = dict(inst=inst, port=port, side="sink", bits=[lo, max(hi, lo + 1)], D=e["n"], stages_existing=0,
                          note="%s new sink row: %d stage(s)" % (TAG, e["n"]))
                t["relay_depth"].append(nr)
                added.append(dict(inst=inst, port=port, bits=nr["bits"], D=e["n"], was=0, how="new"))
        rep["types"][tn] = dict(counts=rcount, lanes=dict(lanes), relay_rows=added,
                                unmapped=[dict(signature=list(k) if isinstance(k, tuple) else k, **v) for k, v in unm.items()])
        if added:
            rep["changed"].append(tn)
    if entries:
        import rows_autoloop_lane as L
        lr = L.apply(raw, entries)
        rep["lane_report"] = {k: lr[k] for k in ("lanes", "types", "skipped")}
        rep["changed"] = sorted(set(rep["changed"]) | set(lr["types"]))
        rep["lag"] = [dict(scope=e["scope"], delta_cycles=e["delta_cycles"], rate=1, access_cycles=1) for e in entries]
    for tn, r in rep["types"].items():
        rep["lag"] += [dict(scope="relay:%s:%s.%s" % (tn, x["inst"], x["port"]), delta_cycles=x["D"] - x["was"], rate=1,
                            access_cycles=1) for x in r["relay_rows"]]
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan_in"); ap.add_argument("plan_out"); ap.add_argument("report")
    ap.add_argument("--table", action="append", default=[])
    ap.add_argument("--limit", type=float, default=-42.0)
    ap.add_argument("--max-hop-um", type=float, default=250.0)
    ap.add_argument("--ps-per-um", type=float, default=0.62)
    ap.add_argument("--ovh-ps", type=float, default=70.0)
    ap.add_argument("--max-stages", type=int, default=6)
    a = ap.parse_args(argv)
    tables = {}
    for spec in a.table:
        tn, _, p = spec.partition("=")
        tables[tn] = read_data(p, a.limit)
    raw = json.loads(Path(a.plan_in).read_text())
    rep = apply(raw, tables, a.limit, max_hop_um=a.max_hop_um, ps_per_um=a.ps_per_um, ovh_ps=a.ovh_ps, max_stages=a.max_stages) \
        if tables else {"schema": "opentallas.rows_data_stage.v1", "types": {}, "changed": [], "lag": []}
    if rep["changed"]:
        Path(a.plan_out).write_text(json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
    else:
        shutil.copyfile(a.plan_in, a.plan_out)
    Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    print("rows_data_stage: changed %s, lag rows %d" % (rep["changed"], len(rep["lag"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
