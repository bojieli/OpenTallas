#!/usr/bin/env python3
"""classify.py (AUTOLOOP/CORE): kit item -> autoloop.cut_request.v1.  Die-agnostic (S81, KV, QC, HEAD); one ot-run job per type.

    classify.py run   --die D --type T --kit KIT --out OUT [--host H] [--iter N] [--plan P] [--stage auto]
    classify.py build --die D --type T --out OUT ...          (rebuild the request from OUT/records.json + graph.json)

run = measure.py (the kit's OWN timing reports, propagated clocks; a read-only re-time only for old post-place reports)
    + or_graph.py (read-only netlist pass on the stage DB: pin masters / places, start points, register cycles, bus widths)
    + build.  Writes OUT/cut_request.json, OUT/summary.tsv.  Exit 0 ok, 1 failure.

Family of one endpoint, first match:
  RESET   recovery/removal check or an asynchronous set/reset pin endpoint
  RESEAT  detour dominated (needs a reported path): path length >= 2 x start-end distance and >= 150 um longer, wire+buffer
          >= 45 % of the data delay, and removing the detour's share of the wire+buffer delay alone would pass (-42)
  PORT    starts or ends on a type port
  LOOP    start and end on a common TRUE register cycle (hard-core depth known; standard-cell cycles included)
  MACRO   starts at / ends on a hard core or memory pin (loop_true false, or "unknown" through a core without depth table)
  FF      everything else (flop -> flop; "unknown" cycles through a core stay FF with loop_true "unknown")
A bundle with loop_true "unknown" is treated as a FIXED loop: the ask is a stage OUTSIDE it (ask.x_outside_loop,
evidence x_loop_fixed), then multicycle, rate, re-seat; never a stage inside it.
Latch-launched (half-cycle) paths that are not RESET / RESEAT / PORT / LOOP / MACRO are FF with evidence key x_latch.
Evidence x_start_derived: the report lists the endpoint without its start point (signoff ep_tt.tsv); the start is then one
source of the netlist fan-in cone (x_cone_buses lists them).
"""
import argparse
import collections
import json
import os
import re
import socket
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cutreq as C  # noqa: E402
import loopgraph as L  # noqa: E402
import measure as M  # noqa: E402

BUF = re.compile(r"^(BUF|INV|HB\d|CKINV|DLY)")
STD = re.compile(r"_ASAP7_")
OUTPINS = ("Y", "Q", "QN", "CON", "SN", "GCLK", "H", "L")
RSTPIN = ("RESETN", "SETN", "RESET", "SET", "RN", "SN")
RESEAT_RATIO, RESEAT_EXTRA_UM, RESEAT_WIRE_FRAC = 2.0, 150.0, 0.45


def kind(x):
    """port | macro | latch | icg | flop | other"""
    return "port" if x["port"] else x["kind"]


def man(ax, ay, bx, by):
    return 0.0 if min(ax, ay, bx, by) < 0 else abs(ax - bx) + abs(ay - by)


def measure_record(r, fact):
    """one report record + its netlist facts -> numbers"""
    start, end = fact["start"], fact["end"]
    pts = r.get("pts") or []
    wire = r.get("wire", 0.0)
    cell = r.get("cell", 0.0)
    bufd = macro_q = 0.0
    cells = r.get("stages", 0)
    data = r.get("data", 0.0)
    if pts:
        wire = cell = 0.0
        cells = 0
        for i, (u, v) in enumerate(zip(pts, pts[1:]), 1):
            ui, (vi, vp) = L.split_pin(u["pin"])[0], L.split_pin(v["pin"])
            # reports with input-pin rows give net and cell delay separately; reports without them give both on the output row
            if ui != vi and (i == len(pts) - 1 or vp not in OUTPINS):
                wire += v["d"]
            elif not start["port"] and vi == start["inst"]:
                if start["kind"] == "macro":
                    macro_q = v["d"]          # clk -> q of the launching core
            elif BUF.match(v["master"]):
                bufd += v["d"]
            else:
                cell += v["d"]
                cells += 1
        data = pts[-1]["t"] - pts[0]["t"]
    dist = man(start["x"], start["y"], end["x"], end["y"])
    sk, ek = kind(start), kind(end)
    reset = bool(re.search(r"recovery|removal", r.get("role") or "")) or (ek in ("flop", "latch") and end["pin"] in RSTPIN)
    return dict(start=start, end=end, sk=sk, ek=ek, wire=wire, cell=cell, bufd=bufd, cells=cells, path_um=fact.get("path_um") or 0.0,
                dist_um=dist, data=data, macro_q=macro_q, reset=reset, derived=fact.get("derived", False), cone=fact.get("cone", []))


def is_reseat(slack, m):
    extra = m["path_um"] - m["dist_um"]
    wb = m["wire"] + m["bufd"]
    if m["path_um"] <= 0 or extra < RESEAT_EXTRA_UM or m["path_um"] < RESEAT_RATIO * m["dist_um"] or wb < RESEAT_WIRE_FRAC * max(m["data"], 1.0):
        return False
    return slack + wb * extra / m["path_um"] >= C.LIMIT_PS


def family(slack, m, loop):
    lt = loop.get("lt", False)
    if m["reset"]:
        return "RESET"
    if is_reseat(slack, m):
        return "RESEAT"
    if "port" in (m["sk"], m["ek"]):
        return "PORT"
    if lt is True:
        return "LOOP"
    if "macro" in (m["sk"], m["ek"]):
        return "MACRO"
    return "FF"


def busname(x, k):
    if k == "port":
        return L.fold(x["pin"])
    if k == "macro":
        return L.fold(x["inst"]) + "." + L.fold(x["pin"])
    return L.fold(x["inst"]) or "_anon_"


def endinfo(x, k):
    if k == "port":
        return {"inst": "", "module": "", "pin_or_port": L.fold(x["pin"])}
    return {"inst": L.fold(x["inst"]), "module": "" if x["master"] == "-" else x["master"], "pin_or_port": L.fold(x["pin"])}


def bundle_key(fam, r):
    """-> (key, bundle name, width bus)"""
    m = r["m"]
    s, e = busname(m["start"], m["sk"]), busname(m["end"], m["ek"])
    if fam == "RESET":
        return (fam, s), s, s
    if fam == "PORT":
        if m["sk"] == "port":
            return (fam, "in", s), s, s
        return (fam, "out", e), e, e
    if fam == "RESEAT":
        return (fam, s, e), e, e
    if m["sk"] == "macro":
        return (fam, "from", s), s, s
    if m["ek"] == "macro":
        return (fam, "to", e), e, e
    return (fam, e, m["sk"] == "latch"), e, e


def worst_path(r, limit=14):
    pins = [q["pin"] for q in r["p"].get("pts") or []]
    if len(pins) > limit:
        pins = pins[:limit // 2] + ["..."] + pins[-limit // 2:]
    if not pins:
        s = r["m"]["start"]
        pins = [(s["inst"] + "/" if s["inst"] else "") + s["pin"], r["p"]["end"]]
    return pins


def reseat_info(m):
    return {"from": busname(m["start"], m["sk"]), "to": busname(m["end"], m["ek"]), "from_um": [m["start"]["x"], m["start"]["y"]],
            "to_um": [m["end"]["x"], m["end"]["y"]], "path_um": round(m["path_um"], 1), "dist_um": round(m["dist_um"], 1)}


def ask_for(fam, r, need, unknown_loop=False):
    n = max(1, need - 1)
    m = r["m"]
    stage = ("stage", {"stages": n})
    multi = ("multicycle", {"access_cycles": need})
    if fam == "RESET":
        return ("reset", {"reset_stages": n}), []
    if unknown_loop and fam != "RESEAT":
        # DIECOMP v1: an unknown loop is FIXED: no stage inside it; a boundary stage outside it, else multicycle / rate / re-seat
        out = dict(stages=n, x_outside_loop=True)
        if fam == "PORT":
            out["side"] = "in" if m["sk"] == "port" else "out"
        alts = [multi, ("rate", {"rate": need})]
        if m["path_um"] > 0:
            alts.append(("reseat", {"reseat": reseat_info(m)}))
        return ("stage", out), alts
    if fam == "RESEAT":
        return ("reseat", {"reseat": reseat_info(m)}), [stage]
    if fam == "PORT":
        return ("stage", {"stages": n, "side": "in" if m["sk"] == "port" else "out"}), [multi]
    if fam == "LOOP":
        return stage, [("rate", {"rate": need})]
    if fam == "MACRO" and m["sk"] == "macro" and m["macro_q"] >= C.PERIOD_PS + C.LIMIT_PS:
        return multi, [stage]          # the core's own arc exceeds a period: no boundary flop can help
    return stage, [multi]


def absorb_reseat(rows):
    """A detoured endpoint of a (from bus, to bus) that also fails undetoured joins that family: the construct asked there
    (a stage on the whole bundle) covers it, and a bundle is never split by which endpoints had a reported path."""
    other = collections.defaultdict(collections.Counter)
    for r in rows:
        if r["fam"] != "RESEAT":
            other[(busname(r["m"]["start"], r["m"]["sk"]), busname(r["m"]["end"], r["m"]["ek"]))][r["fam"]] += 1
    for r in rows:
        k = (busname(r["m"]["start"], r["m"]["sk"]), busname(r["m"]["end"], r["m"]["ek"]))
        if r["fam"] == "RESEAT" and k in other:
            r["fam"] = other[k].most_common(1)[0][0]
            r["detour"] = True


def build_request(die, type_id, records, graph, kitinfo, plan="", iteration=0, meta=None, limit=C.LIMIT_PS):
    rows = []
    unmatched = 0
    for p in records:
        if not p["slack"] < limit:
            continue
        fact = graph.get("facts", {}).get(p["pid"])
        if fact is None:
            unmatched += 1
            continue
        m = measure_record(p, fact)
        loop = dict(lt=fact.get("lt", False), k=fact.get("k"))
        rows.append(dict(p=p, m=m, loop=loop, fam=family(p["slack"], m, loop)))
    if unmatched:
        raise C.CutError(type_id, ["records: %d failing endpoint(s) of the report are not in the netlist facts (wrong database?)" % unmatched])
    rows.sort(key=lambda r: (r["p"]["slack"], r["p"]["end"]))
    absorb_reseat(rows)
    groups = collections.OrderedDict()
    for r in rows:
        key, name, wbus = bundle_key(r["fam"], r)
        groups.setdefault(key, dict(name=name, wbus=wbus, fam=r["fam"], rows=[]))["rows"].append(r)
    widths = graph.get("widths", {})
    reqs = []
    for i, g in enumerate(groups.values(), 1):
        w = g["rows"][0]
        m, slack, fam = w["m"], w["p"]["slack"], g["fam"]
        need = C.need_cycles(slack)
        lts = [r["loop"].get("lt", False) for r in g["rows"]]
        lt = True if True in lts else ("unknown" if "unknown" in lts else False)
        ks = [r["loop"]["k"] for r in g["rows"] if r["loop"].get("k") is not None]
        ebus = collections.Counter(busname(r["m"]["end"], r["m"]["ek"]) for r in g["rows"])
        sbus = collections.Counter(busname(r["m"]["start"], r["m"]["sk"]) for r in g["rows"])
        eps = len({r["p"]["end"] for r in g["rows"]})
        # Evidence and cycle count must use the same slack at cycle boundaries.
        ev = {"wns_ps": slack, "n_endpoints": len(g["rows"]), "need_cycles": need, "path_um": round(m["path_um"], 1),
              "dist_um": round(m["dist_um"], 1), "cells": m["cells"], "loop_k": min(ks) if ks else None, "loop_true": lt,
              "worst_path": worst_path(w), "x_tns_ps": round(sum(r["p"]["slack"] for r in g["rows"]), 1), "x_role": w["p"].get("role") or "",
              "x_start_kind": m["sk"], "x_end_kind": m["ek"], "x_data_ps": round(m["data"], 1), "x_wire_ps": round(m["wire"], 1),
              "x_cell_ps": round(m["cell"], 1), "x_buf_ps": round(m["bufd"], 1), "x_failing_bits": eps,
              "x_end_buses": dict(ebus.most_common(40)), "x_start_buses": dict(sbus.most_common(40))}
        det = [r for r in g["rows"] if r.get("detour")]
        if det:
            ev["x_detour_endpoints"] = len(det)
            ev["x_detour_path_um"] = round(det[0]["m"]["path_um"], 1)
            ev["x_detour_dist_um"] = round(det[0]["m"]["dist_um"], 1)
        if m["derived"]:
            ev["x_start_derived"] = True
            ev["x_cone_buses"] = m["cone"]
        nder = sum(r["m"]["derived"] for r in g["rows"])
        if nder:
            ev["x_n_start_derived"] = nder
        if any(r["m"]["sk"] == "latch" for r in g["rows"]):
            ev["x_latch"] = True
        # every failing hop latch by instance name: the launching ones, else the capturing ones
        starts = sorted({r["m"]["start"]["inst"] for r in g["rows"] if r["m"]["sk"] == "latch"})
        ends = sorted({r["m"]["end"]["inst"] for r in g["rows"] if r["m"]["ek"] == "latch"})
        if starts or ends:
            ev["x_latches"] = starts or ends
            if starts and ends:
                ev["x_end_latches"] = ends
        if m["sk"] == "macro":
            ev["x_macro_clkq_ps"] = round(m["macro_q"], 1)
        if lt == "unknown":
            ev["x_loop_fixed"] = True
        (construct, ask), alts = ask_for(fam, w, need, lt == "unknown")
        bits = widths.get(g["wbus"], eps)
        reqs.append({"id": "r%03d" % i, "family": fam, "construct": construct,
                     "bundle": {"name": g["name"], "from": endinfo(m["start"], m["sk"]), "to": endinfo(m["end"], m["ek"]),
                                "bits": int(bits), "rtl_hint": g["name"]},
                     "evidence": ev, "ask": ask, "alternatives": [{"construct": c, "ask": a} for c, a in alts]})
    fams = collections.Counter(r["fam"] for r in rows)
    req = {"schema": C.REQUEST_SCHEMA, "die": die, "type": type_id, "plan": plan, "iter": iteration, "kit": kitinfo,
           "clock": {"period_ps": C.PERIOD_PS, "limit_ps": C.LIMIT_PS, "propagated": True},
           "summary": {"wns_ps": round(rows[0]["p"]["slack"], 2) if rows else 0.0, "tns_ps": round(sum(r["p"]["slack"] for r in rows), 1),
                       "n_endpoints": len(rows), "by_family": {f: fams.get(f, 0) for f in C.FAMILIES}},
           "requests": reqs}
    if meta:
        req["x_source"] = {k: meta.get(k) for k in ("reports", "report_sha", "frame", "capped", "retimed", "place_wns") if meta.get(k) is not None}
    req["x_masters_without_depth"] = graph.get("unknown_on_failing", [])
    return C.validate(req)


def summary_line(req):
    s = req["summary"]
    need = max([q["evidence"]["need_cycles"] for q in req["requests"]] or [1])
    return "\t".join([req["die"], req["type"], req["kit"]["stage"], "%.1f" % s["wns_ps"], str(s["n_endpoints"]),
                      " ".join("%s=%d" % (f, s["by_family"][f]) for f in C.FAMILIES if s["by_family"][f]) or "-",
                      str(len(req["requests"])), str(need)])


SUMMARY_HEAD = "die\ttype\tstage\twns_ps\tendpoints_below_-42\tendpoints_by_family\tbundles\tneed_cycles_max"


def plan_of(kit):
    m = re.search(r"/kit-wave/[^/]+/([^/]+)/", kit)
    return m.group(1) if m else ""


def read_first(p):
    try:
        return Path(p).read_text().split()[0]
    except (OSError, IndexError):
        return ""


def graph_run(out, meta):
    odb = Path(meta["odb"])
    env = {"ODB": "/db/" + odb.name, "RECORDS": "/out/records.json", "DEPTH": "/al/data/core_depth.tsv", "OUT": "/out/graph.json", "AL_DIR": "/al"}
    mounts = [(odb.parent, "/db", "ro"), (out, "/out", "rw"), (HERE, "/al", "ro")]
    (out / "graph.json").unlink(missing_ok=True)
    rc = None
    for img in M.images(meta["kit"]):
        if not M.image_ok(img):
            continue
        rc = M.run_log(M.docker_cmd(img, mounts, env, ["-python", "-exit", "/al/or_graph.py"], "autoloop-graph"), out / "graph.log")
        if rc == 0 and (out / "graph.json").is_file():
            return
    raise M.MeasureError("netlist pass failed (rc %s), see %s" % (rc, out / "graph.log"))


def do_build(a, out):
    doc = json.loads((out / "records.json").read_text())
    meta, records = doc["meta"], doc["records"]
    graph = json.loads((out / "graph.json").read_text()) if records else {}
    kit = a.kit or meta["kit"]
    info = {"host": a.host, "dir": kit, "stage": meta["stage"], "db": meta["odb"], "db_sha": meta.get("odb_sha", ""),
            "rt": a.rt or read_first(Path(meta["kit"]) / "flow_tag")}
    req = build_request(a.die, a.type, records, graph, info, a.plan or plan_of(kit), a.iter, meta)
    if meta.get("stale_paths"):
        req["x_stale_paths"] = meta["stale_paths"]
        if meta["stale_paths"].get("before_wns_ps") is not None:
            req["summary"]["wns_ps"] = meta["stale_paths"]["before_wns_ps"]      # of the kept database
    C.dump(req, str(out / "cut_request.json"))
    (out / "summary.tsv").write_text(SUMMARY_HEAD + "\n" + summary_line(req) + "\n")
    print("CLASSIFY OK " + summary_line(req))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "build"])
    ap.add_argument("--die", required=True, choices=C.DIES)
    ap.add_argument("--type", required=True)
    ap.add_argument("--kit", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--host", default=socket.gethostname())
    ap.add_argument("--iter", type=int, default=0)
    ap.add_argument("--plan", default="")
    ap.add_argument("--rt", default="")
    ap.add_argument("--stage", default="auto", choices=["auto", "route", "grt", "cts", "place"])
    a = ap.parse_args(argv)
    out = Path(a.out).resolve()
    try:
        if a.cmd == "run":
            if not a.kit:
                ap.error("run needs --kit")
            doc = M.collect(a.kit, out, a.stage)
            if doc["records"]:
                graph_run(out, doc["meta"])
        return do_build(a, out)
    except (M.MeasureError, C.CutError) as e:
        print("CLASSIFY FAIL %s %s: %s" % (a.die, a.type, e))
        return 1


if __name__ == "__main__":
    sys.exit(main())
