#!/usr/bin/env python3
"""rows_cland_stage.py PLAN_IN PLAN_OUT REPORT --table TYPE=TT_DUMP.tsv [--table ...] [--sidecar IN OUT] [--limit -42]
        [--max-hop-um 250] [--ps-per-um 0.62] [--ovh-ps 70] [--max-stages 6]

SVC-RTLSTAGES 12-06 (OWNER 12-06: "data paths simply add register stages ... additional cycles is not a problem").
CLAND CONTROL STAGE ROW.  Reads a MEASURED tt_path_dump v1 of a type's own placed kit and stages the two landing-contract control
classes that rows_data_stage lists as unmapped (svc t4 placed db: 89 endpoints cland_fstart_in_attn_i2 -> u_cland_attn_i2 write-enable
flops, worst -82 ps; cland_origin -> u_cland_rstart_tx, -128 ps).  The by-construction CDC contract of the ring (strap K, ready/fault,
count window) is NOT changed: only plan knobs that already exist and that bind / count_align_bind price are raised.

  FREG  a port -> u_cland_<bus>/ write-enable leg (the writer START cland_fstart_in_<bus> reaches ~90 half-cycle write-enable flops of a
        wide WREG ring from the pin): clock.landing_ring_wreg.freg_buses += [bus] (ot_dp_clk_landing_cas FREG=1: the rising-fclk face
        register on data AND start, full-period capture; the writer then reads the registered copies over a local T/2 path).  Cost = ONE
        added data cycle on that crossing (K + 1; the bind sidecar must DECLARE it: count_aligned row lat_cycles + 1 and freg = 1,
        written by --sidecar).  Stock reach DSREP / write chunk of the ring are kept (the listed cfg carries the same values
        clock_landings.ring_wreg_reach gives; checked below against ring_write_reg before / after).  Rings that are not wide soft WREG
        rings (e.g. the 2-bit vid ring) have no such leg and are reported unmapped.
  TX    cland_origin -> u_cland_rstart_tx(_n) one long hop: partition_types.<t>.landing_relay_tx_stages = n (count_align_bind
        .relay_tx_stages, schema 0..16): n ot_dp_landing_relay stages u_cland_rstart_tx_p0.. between origin and the tx flop.  The relay
        partitions that this origin starts begin n counts later (a START, not data: 0 data cycles; ca_relay_extra.py must regenerate the
        count_aligned table on the output plan, as for rows_kv_rowd).  n = stages_needed (slack split / wire reach), at least the
        value already in the plan.
Reset legs belong to rows_reset_window, data legs to rows_data_stage.  Without --table or without a failing cland endpoint PLAN_OUT is a
byte copy of PLAN_IN.  Latency: FREG +1 data cycle on the staged crossing (REAL; calendar / arrival / LATCHECK must be re-run, advisory
for closure per OWNER 12-06); TX 0 data cycles.  Idempotent.
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rows_data_stage as D  # noqa: E402
import clock_landings as CL  # noqa: E402

TAG = "CLAND-STAGE"
FS = re.compile(r"(?:^|\.)cland_fstart_in_([A-Za-z_]\w*?)(?:\[\d+\])?$")
RING = re.compile(r"(?:^|\.)u_cland_([A-Za-z_]\w*?)/")
TXE = re.compile(r"(?:^|\.)u_cland_rstart_tx(?:_\d+)?[/.]")
ORG = re.compile(r"(?:^|\.)u_cland_origin[/.]")
MAXTX = 16   # = count_align_bind.RELAY_TX_MAX (KV-TX300 12-26)


def classify(start, end):
    m, r = FS.search(start), RING.search(end)
    if m and r and m.group(1) == r.group(1):
        return ("freg", m.group(1))
    if ORG.search(start) and TXE.search(end):
        return ("tx", None)
    return ("other", None)


def eligible(plan, tn, bus):
    """the ring of input bus on type tn is a wide soft strap WREG ring: the only form with the write-enable fan-out leg"""
    if CL.hard_ring_params(plan, tn, bus) is not None:
        return False
    return CL.ring_wreg_reach(plan, tn, bus) is not None or bool(CL.ring_write_reg(plan, tn, bus))


def apply(raw, tables, limit=-42.0, **o):
    o = dict(dict(max_hop_um=250.0, ps_per_um=0.62, ovh_ps=70.0, max_stages=6), **o)
    rep = {"schema": "opentallas.rows_cland_stage.v1", "limit_ps": limit, "opts": o, "types": {}, "changed": [], "freg": [], "contract": {
        "latency": "FREG: +1 data cycle on every crossing landing on the staged bus (REAL, rate 1); TX: 0 data cycles, relay partitions start n counts later",
        "sidecar": "FREG needs count_aligned lat_cycles + 1 and freg = 1 on those crossings (--sidecar); TX needs ca_relay_extra.py on the output plan",
        "equivalence": "PENDING: ring window / ready / fault by the existing FREG bench (TB_FREG, results/dh58_turnb_1103/wreg_equiv) and the bind FREG-DECL-1 check"}}
    for tn in sorted(tables):
        if tn not in raw["partition_types"]:
            raise D.RowError("%s: no such type" % tn)
        t = raw["partition_types"][tn]
        clk = t.setdefault("clock", {})
        buses_in = {b["name"] for b in t.get("buses", []) if b.get("dir") == "in"}
        fregs, txn, unm, cnt = {}, 0, {}, dict(freg=0, tx=0, other=0, unmapped=0)
        for start, end, slack, dd, wd in tables[tn]:
            kind, bus = classify(start, end)
            if kind == "other":
                cnt["other"] += 1
                continue
            if kind == "freg":
                if bus not in buses_in or not eligible(raw, tn, bus):
                    u = unm.setdefault(bus, dict(reason="ring of this bus is not a wide soft WREG strap ring (no FREG form / hard child)", n=0, worst_ps=0.0))
                    u["n"] += 1; u["worst_ps"] = min(u["worst_ps"], slack); cnt["unmapped"] += 1
                    continue
                cnt["freg"] += 1
                fregs[bus] = min(fregs.get(bus, 0.0), slack)
            else:
                try:
                    n = D.stages_needed(slack, dd, wd, limit, o)
                except D.RowError as e:
                    u = unm.setdefault("tx", dict(reason=str(e), n=0, worst_ps=0.0))
                    u["n"] += 1; u["worst_ps"] = min(u["worst_ps"], slack); cnt["unmapped"] += 1
                    continue
                cnt["tx"] += 1
                txn = max(txn, n)
        done = []
        for bus in sorted(fregs):
            before = CL.ring_write_reg(raw, tn, bus)
            cfg = clk.get("landing_ring_wreg")
            if cfg and cfg.get("freg"):
                done.append(dict(bus=bus, how="type-wide freg already on")); continue
            if cfg and bus in (cfg.get("freg_buses") or []):
                done.append(dict(bus=bus, how="already listed")); continue
            if cfg:
                cfg.setdefault("freg_buses", []).append(bus)
            else:
                w = CL.plan_ring_width(raw, tn, bus)
                clk["landing_ring_wreg"] = dict(buses=[bus], dsrep=CL.ring_reach_select_copies(w),
                                                write_chunk=CL.RING_WREG_REACH_CHUNK, freg_buses=[bus])
            after = CL.ring_write_reg(raw, tn, bus)
            keep = {k: v for k, v in (before or {}).items() if k not in ("freg", "depth", "reach")}
            got = {k: v for k, v in after.items() if k not in ("freg", "depth", "reach")}
            if not after.get("freg") or keep != got or after["depth"] != (before["depth"] if before else 1) + 1:
                raise D.RowError("%s.%s: staged cfg changes more than the face register (before %r after %r)" % (tn, bus, before, after))
            done.append(dict(bus=bus, how="freg_buses", worst_slack_ps=fregs[bus], cfg=after, added_data_cycles=1))
            rep["freg"].append(dict(type=tn, bus=bus))
        txd = None
        if txn:
            if "cland_rstart_out" not in {q["name"] for q in (clk.get("landing_contract") or {}).get("pins", [])}:
                unm["tx"] = dict(reason="type has no cland_rstart_out pin", n=cnt["tx"], worst_ps=0.0)
            else:
                old = int(t.get("landing_relay_tx_stages", 0) or 0)
                new = max(old, txn)
                if new > MAXTX:
                    raise D.RowError("%s: landing_relay_tx_stages %d over %d" % (tn, new, MAXTX))
                if new != old:
                    t["landing_relay_tx_stages"] = new
                    t["note"] = (t.get("note", "") + " [%s landing_relay_tx_stages %d->%d]" % (TAG, old, new)).strip()
                    txd = dict(was=old, stages=new)
        rep["types"][tn] = dict(counts=cnt, freg_rows=done, tx=txd, unmapped=[dict(key=k, **v) for k, v in unm.items()])
        if txd or any(d.get("cfg") for d in done):
            rep["changed"].append(tn)
    return rep


def patch_sidecar(side, plan, freg):
    """count_aligned rows (dicts with port + lat_cycles) of the crossings that land on a (type, bus) of freg: lat_cycles + 1, freg = 1.
    Idempotent (freg already 1: left alone).  -> list of patched ports"""
    parts = {r["name"]: r["type"] for r in plan.get("partitions", [])}
    want = {(r["type"], r["bus"]) for r in freg}
    pid = {p["id"] for p in plan.get("ports", []) if (parts.get(p["dst"]["part"]), p["dst"]["bus"]) in want
           or (parts.get(p["dst"]["part"], "").split("__")[0], p["dst"]["bus"]) in want}
    out = []

    def walk(x):
        if isinstance(x, dict):
            # the bind sidecar form (count_align_bind.annotate_table): count_aligned.ports = {pid: {K, depth, sched_lat, tree, freg}} and
            # count_aligned.ring_cycles = {pid: added cycles}; K = sched_lat - 1 - .. - freg is unchanged by (+1, freg 1)
            for k in ("ports",):
                d = x.get(k)
                if isinstance(d, dict):
                    for q, v in d.items():
                        if q in pid and isinstance(v, dict) and "sched_lat" in v and not v.get("freg"):
                            v["sched_lat"] += 1
                            v["freg"] = 1
                            out.append(q)
            if x.get("port") in pid and "lat_cycles" in x and not x.get("freg"):
                x["lat_cycles"] += 1
                if x.get("rx_lat_counts") is not None:
                    x["rx_lat_counts"] += 1
                x["freg"] = 1
                out.append(x["port"])
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(side)

    def ring(x):
        if isinstance(x, dict):
            rc = x.get("ring_cycles")
            if isinstance(rc, dict):
                for q in out:
                    if isinstance(rc.get(q), int):
                        rc[q] += 1
            for v in x.values():
                ring(v)
        elif isinstance(x, list):
            for v in x:
                ring(v)
    ring(side)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan_in"); ap.add_argument("plan_out"); ap.add_argument("report")
    ap.add_argument("--table", action="append", default=[])
    ap.add_argument("--sidecar", nargs=2, metavar=("IN", "OUT"))
    ap.add_argument("--limit", type=float, default=-42.0)
    ap.add_argument("--max-hop-um", type=float, default=250.0)
    ap.add_argument("--ps-per-um", type=float, default=0.62)
    ap.add_argument("--ovh-ps", type=float, default=70.0)
    ap.add_argument("--max-stages", type=int, default=6)
    a = ap.parse_args(argv)
    tables = {}
    for spec in a.table:
        tn, _, p = spec.partition("=")
        tables[tn] = D.read_data(p, a.limit)
    raw = json.loads(Path(a.plan_in).read_text())
    rep = apply(raw, tables, a.limit, max_hop_um=a.max_hop_um, ps_per_um=a.ps_per_um, ovh_ps=a.ovh_ps, max_stages=a.max_stages) if tables \
        else {"schema": "opentallas.rows_cland_stage.v1", "types": {}, "changed": [], "freg": []}
    if rep["changed"]:
        Path(a.plan_out).write_text(json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
    else:
        shutil.copyfile(a.plan_in, a.plan_out)
    if rep["freg"]:
        parts = {r["name"]: r["type"] for r in raw.get("partitions", [])}
        want = {(r["type"], r["bus"]) for r in rep["freg"]}
        rep["crossings_plus_one"] = sorted(q["id"] for q in raw.get("ports", [])
                                           if (parts.get(q["dst"]["part"], "").split("__")[0], q["dst"]["bus"]) in {(t.split("__")[0], b) for t, b in want}
                                           or (parts.get(q["dst"]["part"]), q["dst"]["bus"]) in want)
        rep["note"] = ("the landing sidecar (the --clock-landing json = count_align_bind table) must carry count_aligned.ports[pid].sched_lat+1 and "
                       "freg=1 for crossings_plus_one; plan clock.landing_network.count_aligned_cycles is DERIVED from it by clock_landing_plan "
                       "(re-run it, or add +1 to those entries); --sidecar does the sidecar part")
    if a.sidecar:
        side = json.loads(Path(a.sidecar[0]).read_text())
        rep["sidecar_patched"] = patch_sidecar(side, raw, rep["freg"]) if rep["freg"] else []
        Path(a.sidecar[1]).write_text(json.dumps(side, indent=1) + "\n")
    Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    print("rows_cland_stage: changed %s, freg %s" % (rep["changed"], rep["freg"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
