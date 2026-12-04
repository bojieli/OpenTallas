#!/usr/bin/env python3
"""rows_autoloop_lane.py PLAN_IN PLAN_OUT REPORT --die QC|HEAD|KV [--lag TABLE]   (AUTOLOOP GEN-QCHEAD; KV: CONS-KV)

Plan row (row_gate.py --row script:tools/die_plan/rows_autoloop_lane.py::'{in} {out} {report} --die QC') that applies the
family lag table physical/die_plan/<die>/autoloop_lag.json to a QC / HEAD die plan.  No table, or no entry for the plan
(empty list): PLAN_OUT is a byte copy of PLAN_IN.  Library use: apply(raw, entries) edits the plan dict, returns a report.

KV: the lag is only exact together with the regenerated KV static calendar (tools/diecomp/pair_regen.py on the rebound
bus_groups); tools/autoloop/adapters/kv.py is the writer of KV entries.

Scopes (lag entry):
  lane:<type>:<bus>   delta_cycles extra register stages on EVERY lane that lands on <bus> of a partition of <type> (all
                      instances, whole bus with its epoch bit).  Knob: lane min_cycles (the schema's delivered-age floor);
                      the existing receiver lane pad (bind.lane_pad) realises it, Plan.lane_pads() widens latency groups
                      and replica groups, and the plan latency table (HEAD latency table + LATCHECK, QC bind latency table)
                      is recomputed here by gen.latency_table.  generator_args ["--after", "<k>"]: the failing pad hop is
                      r[k] -> next, so the FIRM relay seats above k move up and the new rank k+1.. floats between them.
  reseat:<type>:<bus> 0 cycles: re-place the FIRM seats u_lpad_<bus>.r[k] of the bits whose longest core-avoiding leg is over
                      405 um (tools/autoloop/reseat.py; relay_sites values only, netlist unchanged).  Applied to the plan given,
                      so the seats are recomputed on the live plan; nothing over reach = skipped, byte copy.
  mcp:<type>:<name>   0 cycles, access_cycles C >= 2: partition_types[<type>].mcp row {name, c, from, to} (generator_args
                      ["--from", "g g..", "--to", "g g.."]); gen_phys emits the SDC.  Netlist unchanged.
  latch:<type>        0 cycles: clock.core_input_lockup.no_latch + zero HB4 pads for <type> (form of QC-R3-NKIF /
                      PATHCENSUS C-NK-LOCKUP-HALF-CYCLE-1).
Opt-in --cb16-bind BASEBIND --cb16-asbuilt AB [--cb16-repair-base]: after the lanes, run the CB16 phase re-solve
(qc_cb16_resolve.py) in place on the tree's extra R8 tables (cwd = the row gate's launch tree; PLAN_IN = the bound
plan).  Without the options nothing changes.
Idempotent: an applied request key is recorded in the lane note (lane scope) / seen in no_latch (latch scope).
"""
import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path.cwd() / "tools" / "die_plan"))
sys.path.append(str(HERE))
sys.path.append(str(HERE.parent / "autoloop"))

DIE_DIR = {"QC": "qwen_compute", "HEAD": "s81_head", "KV": "qwen_kvsys"}


class RowError(ValueError):
    pass


def default_lag(die):
    return os.path.join("physical", "die_plan", DIE_DIR[die], "autoloop_lag.json")


def dst_lanes(raw, tn, bus):
    """ids of every lane whose last port lands on <bus> of a partition of type <tn>"""
    parts = {p["name"] for p in raw["partitions"] if p["type"] == tn}
    ports = {p["id"]: p for p in raw["ports"]}
    out = []
    for ln in raw["lanes"]:
        d = ports[ln["ports"][-1]]["dst"]
        if d["part"] in parts and d["bus"] == bus:
            out.append(ln["id"])
    return sorted(out)


def lane_width(raw, lid):
    ports = {p["id"]: p for p in raw["ports"]}
    ln = next(x for x in raw["lanes"] if x["id"] == lid)
    return ports[ln["ports"][0]]["width"]


def _table(raw):
    import schema as S
    import gen as G
    return G.latency_table(S.Plan(raw))


def literal(path):
    return "".join("[%s]" % c if c in "*?[]" else c for c in path)


def shift_seats(t, bus, after, g):
    """insert g unseated pad ranks after rank `after` (-1 = before r[0]) of u_lpad_<bus>: seats of ranks > after move up
    by g.  -> (dropped seat keys, moved count)"""
    rs = t.get("relay_sites") or {}
    pat = re.compile(r"^u_lpad_%s\.r\[(\d+)\](\[\d+\])?$" % re.escape(bus))
    ranks = {}
    for k in rs:
        m = pat.match(k)
        if m:
            ranks[k] = (int(m.group(1)), m.group(2) or "")
    move = {k: v for k, v in ranks.items() if v[0] > after}
    if not move:
        return [], 0
    vals = {k: rs.pop(k) for k in move}
    new = {"u_lpad_%s.r[%d]%s" % (bus, r + g, bit): vals[k] for k, (r, bit) in move.items()}
    rs.update(new)
    return sorted(set(move) - set(new)), len(move)


def apply_latch(raw, tn):
    c = (raw.get("clock") or {}).get("core_input_lockup")
    if not c or tn not in raw["partition_types"]:
        raise RowError("latch:%s: plan has no clock.core_input_lockup or no such type" % tn)
    nl = c.get("no_latch") or []
    if tn in nl:
        return False
    c["no_latch"] = sorted(set(nl) | {tn})
    pads = (c.get("latch_except_hb4_by_type") or {}).get(tn)
    if pads is not None:
        common = c.get("latch_except_hb4") or {}
        c["latch_except_hb4_by_type"][tn] = {m: {b: 0 for b in sorted(dict(common.get(m) or {}) | dict(pads.get(m) or {}))}
                                             for m in sorted(set(common) | set(pads))}
    return True


def apply_mcp(raw, e):
    _, tn, name = e["scope"].split(":", 2)
    a = e.get("generator_args") or []
    if tn not in raw["partition_types"]:
        raise RowError("%s: no such type" % e["scope"])
    if e["delta_cycles"] or e["access_cycles"] < 2 or "--from" not in a or "--to" not in a:
        raise RowError("%s: needs delta 0, access_cycles >= 2 and --from / --to globs" % e["scope"])
    row = {"name": name, "c": e["access_cycles"], "from": a[a.index("--from") + 1].split(),
           "to": a[a.index("--to") + 1].split()}
    rows = raw["partition_types"][tn].setdefault("mcp", [])
    old = [r for r in rows if r["name"] == name]
    if old == [row]:
        return False
    if old:
        raise RowError("%s: the plan already holds a different mcp row of that name" % e["scope"])
    rows.append(row)
    return True


def apply(raw, entries):
    """edit `raw` in place by the lag entries; -> report dict"""
    rep = dict(row="AUTOLOOP-LANE", lanes={}, latch=[], reseat={}, seats_moved=0, intended_drops=[], types=[], skipped=[])
    lane_e = [e for e in entries if e["scope"].startswith("lane:")]
    for e in entries:
        s = e["scope"].split(":")
        if s[0] == "reseat" and len(s) == 3:
            if e["delta_cycles"] or e["rate"] != 1 or e["access_cycles"] != 1:
                raise RowError("%s: a re-seat carries 0 cycles" % e["scope"])
            import reseat as RS
            try:
                r = RS.apply_sites(raw, s[1], s[2])
            except RS.ReseatError as x:
                raise RowError("%s: %s" % (e["scope"], x))
            if r["sites"]:
                rep["reseat"]["%s:%s" % (s[1], s[2])] = dict(r, sites=len(r["sites"]), unfixed=len(r["unfixed"]))
                rep["seats_moved"] += len(r["sites"])
                rep["types"].append(s[1])
            else:
                rep["skipped"].append(e["request"])
        elif s[0] == "mcp" and len(s) == 3:
            if apply_mcp(raw, e):
                rep.setdefault("mcp", []).append(e["scope"])
                rep["types"].append(s[1])
            else:
                rep["skipped"].append(e["request"])
        elif s[0] == "latch" and len(s) == 2:
            if e["delta_cycles"]:
                raise RowError("%s: a latch form change carries 0 cycles" % e["scope"])
            if apply_latch(raw, s[1]):
                rep["latch"].append(s[1])
                rep["types"].append(s[1])
            else:
                rep["skipped"].append(e["request"])
        elif not (s[0] == "lane" and len(s) == 3):
            raise RowError("unknown lag scope %r" % e["scope"])
    if not lane_e:
        rep["types"] = sorted(set(rep["types"]))
        return rep
    before = _table(raw)
    lanes = {x["id"]: x for x in raw["lanes"]}
    todo = {}
    for e in lane_e:
        _, tn, bus = e["scope"].split(":")
        ids = dst_lanes(raw, tn, bus)
        if not ids:
            raise RowError("%s: no lane lands there" % e["scope"])
        mark = "[autoloop:%s]" % e["request"]
        done = [mark in lanes[i].get("note", "") for i in ids]
        if all(done):
            rep["skipped"].append(e["request"])
            continue
        if any(done):
            raise RowError("%s: request applied on only part of the lanes (partial cut)" % e["scope"])
        if e["delta_cycles"] < 1 or e["rate"] != 1 or e["access_cycles"] != 1:
            raise RowError("%s: this row builds register stages only" % e["scope"])
        a = e.get("generator_args") or []
        after = int(a[a.index("--after") + 1]) if "--after" in a else None
        q = todo.setdefault((tn, bus), dict(delta=0, after=after, ids=ids, marks=[]))
        q["delta"] += e["delta_cycles"]
        q["marks"].append(mark)
    if not todo:
        return rep
    for (tn, bus), q in sorted(todo.items()):
        for i in q["ids"]:
            lanes[i]["min_cycles"] = before[i]["cycles"] + q["delta"]
            lanes[i]["note"] = (lanes[i].get("note", "") + " " + " ".join(q["marks"])).strip()
        if q["after"] is not None:
            dropped, moved = shift_seats(raw["partition_types"][tn], bus, q["after"], q["delta"])
            rep["seats_moved"] += moved
            rep["intended_drops"] += ["DROP %s  # AUTOLOOP: new pad rank floats between FIRM ranks"
                                      % literal("partition_types.%s.relay_sites.%s" % (tn, k)) for k in dropped]
    after_t = _table(raw)
    ports = {p["id"]: p for p in raw["ports"]}
    ptype = {p["name"]: p["type"] for p in raw["partitions"]}
    for i in sorted(after_t):
        d = after_t[i]["cycles"] - before[i]["cycles"]
        if d:
            dst = ports[lanes[i]["ports"][-1]]["dst"]
            direct = (ptype.get(dst["part"]), dst["bus"]) in todo
            rep["lanes"][i] = dict(before=before[i]["cycles"], after=after_t[i]["cycles"], direct=direct,
                                   type=ptype.get(dst["part"]), bus=dst["bus"])
            if ptype.get(dst["part"]):
                rep["types"].append(ptype[dst["part"]])
    for (tn, bus), q in todo.items():
        for i in q["ids"]:
            if after_t[i]["cycles"] - before[i]["cycles"] < q["delta"]:
                raise RowError("lane %s did not take the stage" % i)
    lat = raw.setdefault("latency", {})
    old = lat.get("lanes") or {}
    lat["lanes"] = {i: (after_t[i] if i in rep["lanes"] or i not in old else old[i]) for i in after_t}
    rep["types"] = sorted(set(rep["types"]))
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan_in"); ap.add_argument("plan_out"); ap.add_argument("report")
    ap.add_argument("--die", choices=sorted(DIE_DIR), required=True)
    ap.add_argument("--lag")
    ap.add_argument("--cb16-bind")
    ap.add_argument("--cb16-asbuilt")
    ap.add_argument("--cb16-repair-base", action="store_true")
    a = ap.parse_args(argv)
    lag = a.lag or default_lag(a.die)
    entries = []
    if os.path.exists(lag):
        t = json.loads(Path(lag).read_text())
        if t.get("die") != a.die:
            raise SystemExit("lag table %s is for die %s" % (lag, t.get("die")))
        entries = t.get("entries") or []
    raw = json.loads(Path(a.plan_in).read_text()) if entries else None
    if entries:
        types = set(raw["partition_types"])
        entries = [e for e in entries if e["type"] in types]
        if a.die == "KV":       # the KV table also carries the 0-cycle entries of rows_kv_autoloop.py
            entries = [e for e in entries if e["delta_cycles"] or e["scope"].startswith(("lane:", "latch:", "reseat:"))]
    rep = apply(raw, entries) if entries else dict(row="AUTOLOOP-LANE", lanes={}, latch=[], reseat={}, types=[], intended_drops=[])
    if rep["lanes"] or rep["latch"] or rep.get("reseat") or rep.get("mcp"):
        Path(a.plan_out).write_text(json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
    else:
        shutil.copyfile(a.plan_in, a.plan_out)
    if a.cb16_bind and rep["lanes"]:
        if not a.cb16_asbuilt:
            raise SystemExit("--cb16-bind needs --cb16-asbuilt")
        import qc_cb16_resolve as C
        out = a.plan_out + ".cb16"
        argv = ["regen", "--bind", a.cb16_bind, "--tree", str(Path.cwd()), "--asbuilt", a.cb16_asbuilt, "--plan",
                os.path.abspath(a.plan_in), "--lag", os.path.abspath(lag), "--out", out, "--in-place"]
        rc = C.main(argv + (["--repair-base"] if a.cb16_repair_base else []))
        if rc:
            os.unlink(a.plan_out)
            raise SystemExit("CB16 re-solve failed (rc %s): the lanes are not written without it" % rc)
        res = json.loads((Path(out) / "resolve.json").read_text())
        rep["cb16"] = {k: res.get(k) for k in ("verdict", "changed_tables", "adds", "root_added", "types_pads_changed")}
    Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    print("rows_autoloop_lane: %d lane(s), latch %s, reseat %s" % (len(rep["lanes"]), rep["latch"], sorted(rep.get("reseat") or {})))
    return 0


if __name__ == "__main__":
    sys.exit(main())
