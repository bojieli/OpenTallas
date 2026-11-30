#!/usr/bin/env python3
"""path_classify.py (PATHCENSUS 11-29): classify the failing paths path_census.py dumped.

    path_classify.py [--limit -42] [--json OUT.json] DIR...        (DIR = path_census --out)

Per path: data delay split into wire (driver -> load steps) and cell, logic levels (non-buffer cells), buffers, hop
distance, direct start -> end distance, worst fanout step, worst hop, clock skew penalty (launch latency - capture
latency - CRPR).  Class, first match (the thing whose removal would recover most of the miss):
  io   start or end is a top port (parent budget)                 latch  the start is a lockup latch (data leaves on the falling edge, half a cycle)
  d  clock penalty (800 - window, window = required - launch edge) >= max(40, 0.6 * |slack|); core-pretap: into a hard-core pin
  b    a net with fanout >= 24 costs >= 90 ps (driver + wire)      a  one hop >= 120 um, or path >= 220 um with wire+buffer >= 45 %
  e    logic levels >= 11                                          c  one logic cell >= 110 ps
  f    other (sub-name: macro clk->q, async recovery, short mixed)
A per-path table row is also tagged 'fixable alone' when removing that component brings slack above the limit.
"""
import argparse, collections, json, re, sys
from pathlib import Path

BUF = re.compile(r"^(BUF|INV|HB\d|CKINV|DLY)")
SEQ = re.compile(r"^(DFF|DHL|DLL|SDF|ICG|DFFASRHNQ)")
STD = re.compile(r"_ASAP7_")


def fold(n):
    n = re.sub(r"\$_\w+", "", n)
    n = re.sub(r"\[\d+\]", "[*]", n)
    return re.sub(r"(?<=[._])\d+(?=[._/\[]|$)", "*", n)


def man(a, b):
    if a["x"] < 0 or b["x"] < 0:
        return 0.0
    return abs(a["x"] - b["x"]) + abs(a["y"] - b["y"])


def num(s):
    try:
        v = float(s)
    except ValueError:
        return None
    return None if v != v else v


def parse(f):
    paths, launch = [], {}
    for ln in open(f, errors="replace"):
        p = ln.rstrip("\n").split("\t")
        if p[0] == "P":
            paths.append(dict(slack=float(p[2]), role=p[3], launch=num(p[4]), start=p[5], end=p[6], arr=num(p[7]), req=num(p[8]),
                              margin=num(p[9]), cap=num(p[10]), pts=[]))
        elif p[0] == "L":
            launch[p[1]] = float(p[2])
        elif p[0] == "T" and paths:
            paths[-1]["pts"].append(dict(pin=p[2], a=float(p[3]), kind=p[4], master=p[5], x=float(p[6]), y=float(p[7]), fo=int(p[8]), net=p[9]))
    for x in paths:
        x["launch"] = launch.get(x["start"].rsplit("/", 1)[0], x["launch"])
    return paths


def measure(p, stage=""):
    pts = p["pts"]
    inst = p["start"].rsplit("/", 1)[0]
    si = next((i for i, q in enumerate(pts) if q["pin"] == p["start"] or ("/" in p["start"] and q["pin"].rsplit("/", 1)[0] == inst)), 0)
    data = pts[si:]
    if len(data) < 2:
        return None
    start_port = data[0]["kind"] == "port"
    # a register start: the first point may be the output pin (clk->q is then arrival - launch clock arrival) or the clock pin
    if stage == "place" and not start_port:
        launch = 0.0  # ideal clocks before CTS
    else:
        launch = p["launch"] if (p["launch"] is not None and abs(p["launch"]) < 5000 and not start_port) else data[0]["a"]
    if not start_port and data[0]["kind"] == "drv":
        data = [dict(data[0], kind="load", a=launch, pin=p["start"])] + data
    wire = cell = bufd = 0.0
    levels = bufs = 0
    hop = maxhop = 0.0
    worst_fo = (0.0, 0, "-")
    worst_cell = (0.0, "-")
    worst_wire = (0.0, 0.0, "-")
    macro_q = 0.0
    clkq = 0.0
    for i in range(1, len(data)):
        u, v = data[i - 1], data[i]
        d = v["a"] - u["a"]
        if u["kind"] in ("drv", "port") and v["kind"] != "drv":
            wire += d
            l = man(u, v)
            hop += l
            maxhop = max(maxhop, l)
            if d > worst_wire[0]:
                worst_wire = (d, l, u["net"])
            drv_d = u["a"] - data[i - 2]["a"] if i >= 2 else 0.0
            if u["fo"] >= 24 and d + drv_d > worst_fo[0]:
                worst_fo = (d + drv_d, u["fo"], u["net"])
        else:
            cell += d
            m = v["master"]
            if i == 1 and not start_port:
                if STD.search(m):
                    clkq = d
                else:
                    macro_q = d
            elif BUF.match(m):
                bufs += 1
                bufd += d
            else:
                levels += 1
                if d > worst_cell[0]:
                    worst_cell = (d, m)
    end = data[-1]
    end_port = end["kind"] == "port"
    # window = time the capture check leaves for data after the launch clock edge (required - launch).  A normal register pair
    # at zero skew has about 800 ps of the 833 ps period; what is missing is the clock penalty (cross-tap skew, pre-skewed
    # hard-core tap plus its ETM check arc, multi-edge relation).
    window = None if start_port or p["req"] is None else p["req"] - launch
    skew = None if window is None else 800.0 - window
    latch = bool(re.match(r"^(DLL|DHL)", data[0]["master"]))
    core_pin = not STD.search(end["master"]) and end["master"] != "-"
    return dict(launch=launch, data=end["a"] - launch, wire=wire, cell=cell, bufd=bufd, levels=levels, bufs=bufs,
                hop_um=hop, maxhop_um=maxhop, direct_um=man(data[0], end), fo_ps=worst_fo[0], fo=worst_fo[1], fo_net=worst_fo[2],
                cell_ps=worst_cell[0], cell_m=worst_cell[1], wire_step_ps=worst_wire[0], wire_step_um=worst_wire[1],
                clkq=clkq, macro_q=macro_q, skew=skew, window=window, latch=latch, core_pin=core_pin, start_port=start_port, end_port=end_port,
                start_xy=(data[0]["x"], data[0]["y"]), end_xy=(end["x"], end["y"]), end_master=end["master"], start_master=data[0]["master"])


def classify(p, m):
    s = p["slack"]
    if m["start_port"] or m["end_port"]:
        return "f:io-port"
    if m["latch"]:
        return "f:latch-halfcycle>core" if m["core_pin"] else "f:latch-halfcycle>flop"
    if m["skew"] is not None and m["skew"] >= max(40.0, 0.6 * abs(s)) and m["data"] <= 760:
        return "d:core-pretap" if m["core_pin"] and m["skew"] > 300 else "d:skew"
    if m["fo_ps"] >= 90:
        return "b:fanout-reset" if re.search(r"rst|reset", m["fo_net"] + p["start"] + p["end"], re.I) else "b:fanout"
    if m["maxhop_um"] >= 120 or (m["hop_um"] >= 220 and m["wire"] + m["bufd"] >= 0.45 * m["data"]):
        return "a:distance"
    if m["levels"] >= 11:
        return "e:logic-depth"
    if m["cell_ps"] >= 110:
        return "c:slow-cell"
    if m["macro_q"] > 150:
        return "f:macro-clkq"
    if p["role"] and p["role"] not in ("setup", ""):
        return "f:async-" + p["role"]
    return "f:mixed-short"


def census(d, limit):
    d = Path(d)
    meta = json.loads((d / "meta.json").read_text()) if (d / "meta.json").is_file() else {}
    rows = []
    for p in parse(d / "paths.tsv"):
        m = measure(p, meta.get("stage"))
        if m:
            rows.append(dict(p, **m, cls=classify(p, m)))
    for r in rows:
        r.pop("pts", None)
    rows.sort(key=lambda r: r["slack"])
    fail = [r for r in rows if r["slack"] < limit]
    res = dict(dir=str(d), type=d.name, stage=meta.get("stage"), image=meta.get("image"), paths=len(rows), neg=sum(r["slack"] < 0 for r in rows),
               failing=len(fail), tns_fail=round(sum(r["slack"] for r in fail), 0), counts=dict(collections.Counter(r["cls"] for r in fail)))
    if rows:
        res["worst"] = rows[0]
    fam = collections.defaultdict(list)
    for r in (fail or rows[:50]):
        fam[(r["cls"], fold(r["start"]), fold(r["end"]))].append(r)
    res["families"] = [dict(cls=k[0], start=k[1], end=k[2], n=len(v), worst=v[0]["slack"], levels=v[0]["levels"], wire=round(v[0]["wire"]),
                            cell=round(v[0]["cell"]), hop_um=round(v[0]["hop_um"]), direct_um=round(v[0]["direct_um"]), fo=v[0]["fo"],
                            skew=None if v[0]["skew"] is None else round(v[0]["skew"])) for k, v in
                       sorted(fam.items(), key=lambda kv: kv[1][0]["slack"])][:25]
    return res


def line(r):
    w = r.get("worst")
    if not w:
        return f"{r['type']}\t{r['stage']}\tno paths"
    sk = "-" if w["window"] is None else f"{w['window']:.0f}"
    return "\t".join(map(str, [r["type"], r["stage"], f"{w['slack']:.1f}", r["neg"], r["failing"], w["cls"], w["levels"], w["bufs"],
                               f"{w['wire']:.0f}/{w['cell']:.0f}", f"{w['direct_um']:.0f}/{w['hop_um']:.0f}/{w['maxhop_um']:.0f}", w["fo"], sk,
                               w["start"], w["end"], " ".join(f"{k}={v}" for k, v in sorted(r["counts"].items(), key=lambda kv: -kv[1]))]))


HEAD = "type\tstage\tworst_ps\tneg_eps\teps_below_limit\tworst_class\tlogic_levels\tbufs\twire/cell_ps\tdirect/hop/maxhop_um\tfanout>=24\twindow_ps\tstart\tend\tclass_counts_below_limit"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=float, default=-42.0)
    ap.add_argument("--json")
    ap.add_argument("dirs", nargs="+")
    a = ap.parse_args()
    out = []
    print(HEAD)
    for d in a.dirs:
        if not (Path(d) / "paths.tsv").is_file():
            print(f"{Path(d).name}\tNO paths.tsv")
            continue
        r = census(d, a.limit)
        out.append(r)
        print(line(r))
    tot, wt = collections.Counter(), collections.Counter()
    for r in out:
        tot.update(r["counts"])
        if r["failing"]:
            wt[r["worst"]["cls"]] += 1
    print("TYPES_BY_WORST_CLASS", dict(wt.most_common()))
    print("TYPES_WITH_CLASS", dict(collections.Counter(k for r in out for k in r["counts"]).most_common()))
    print("ENDPOINTS_BY_CLASS", dict(tot.most_common()))
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    sys.exit(main())
