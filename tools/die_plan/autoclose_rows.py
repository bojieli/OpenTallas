#!/usr/bin/env python3
"""AUTOCLOSE-C: autoclose state.json (output-bundle lag) -> plan ops row + price report.  Opt-in, side-effect free.

  autoclose_rows.py --state STATE.json --type TYPE --plan PLAN.json [--out-ops OPS.json] [--out-report REP.json]
                    [--traversals TRAV.json] [--cycles-per-token N] [--clock-hz 1.2e9]

Row form (existing, row_normalize.py apply-row --ops accepts it): a lag n on output bus B of type T is n more registers on the
plan row partition_types[T].internal_stations[i] with conn "bus:B" (regs_um grows by n; plan_gate_pre._bus_depth = max over rows).
row_normalize step REPRICE then moves every lane whose source/dest end-bus depth changed (fixed_cycles, latency lanes); LATCHECK
needs the registers realised in the type RTL/netlist (UNREALIZED_STATION_ROW otherwise).  Bundles that cannot be mapped
safely (no plan port with src.bus == B on a partition of TYPE, no/ambiguous station row, no geometry) are REPORTED, never guessed.
Price: delta cycles/token = sum_b lag[b] * traversals[b] (TRAV.json {bundle: traversals on the serial chain per token}, from the
schedule/DAG; bundles absent from it are listed UNPRICED, not assumed 0).  tok/s = clock / cycles.

AUTOCLOSE-C2 (plan lanes):
  autoclose_rows.py lanes --plan PLAN.json --type T [--kit KITDIR] --out lanes.json
    -> {"lanes":[{inst (placed-netlist name u_bound.<..>), bus (pin base), dir in|out, n (stations the plan prices now), group,
       row{kind,index,path}, ...}], "skipped":[{row, why}]}: ONLY hard-core pin bundles that the plan prices (never guessed):
       partition_types[T].internal_stations rows whose launch/capture is "<hard core>.<pin>" (n = len(regs_um));
       relay_depth sink rows on a hard core (n = D); relay_depth source rows whose relay input wire is, in the kit's bound
       netlist, the output wire w_<core>_<pin> of a hard core (out lane) and the u_y_xd_* stage chains that lead from the
       relay (or one of its relay_branch copies) into a hard-core input pin (in lanes; n = chain length).  With --kit the
       macro names come from bound_macro_paths.json / hard_cores[].physical_inst and the bound .sv (kit/rtl, ../rtl, ../../rtl).
  autoclose_rows.py --state S --type T --plan P [--kit KITDIR] ...   state.json "lane_lag":[{src:{inst,bus},dst:{inst,bus},n,
       bits,group,declared,x,y}] -> ops (+n regs_um sites on the internal_stations row, or D += n on the relay_depth row / on
       the relay_branch copy that feeds only that sink) + latency_groups_to_realign; unmatched / ambiguous lanes are REPORTED (exit 2)."""
import argparse
import copy
import glob
import json
import os
import re
import sys


def _dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def add_regs(row, n):
    """n new sites at the midpoints of the currently longest hops of from_um -> regs -> to_um (existing sites kept)."""
    pts = [list(row["from_um"])] + [list(q) for q in row.get("regs_um") or []] + [list(row["to_um"])]
    for _ in range(n):
        i = max(range(len(pts) - 1), key=lambda k: _dist(pts[k], pts[k + 1]))
        a, b = pts[i], pts[i + 1]
        pts.insert(i + 1, [round((a[0] + b[0]) / 2, 3), round((a[1] + b[1]) / 2, 3)] + a[2:2][:0])
    return pts[1:-1]


def build(state, tname, raw, traversals=None, cycles_per_token=None, clock_hz=1.2e9, kit=None):
    lag = {b: int(n) for b, n in (state.get("lag") or {}).items() if int(n) > 0}
    pt = (raw.get("partition_types") or {}).get(tname)
    rep = {"type": tname, "lag": lag, "mapped": {}, "report": [], "price": {}}
    if pt is None:
        rep["report"].append({"bundle": None, "why": f"type {tname} not in plan"})
        return [], rep
    parts = {p.get("name"): p for p in raw.get("partitions") or [] if p.get("type") == tname}
    ports = [p for p in raw.get("ports") or [] if (p.get("src") or {}).get("part") in parts]
    srcbuses = sorted({p["src"].get("bus") for p in ports})
    lane_of = {}
    for L in raw.get("lanes") or []:
        for pid in L.get("ports") or []:
            lane_of.setdefault(pid, []).append(L.get("id"))
    ops = []
    rows = pt.get("internal_stations") or []
    for b, n in sorted(lag.items()):
        cand = [i for i, e in enumerate(rows) if e.get("conn") == "bus:" + b]
        lanes = sorted({l for p in ports if p["src"].get("bus") == b for l in lane_of.get(p.get("id"), [])
                        if (l not in lane_of.get(p.get("id"), [])) is False})
        # only lanes whose FIRST port is this src (end-bus rule of stn_reprice)
        first = {L["id"] for L in raw.get("lanes") or [] if L.get("ports") and any(
            p.get("id") == L["ports"][0] and p["src"].get("bus") == b for p in ports)}
        lanes = sorted(first)
        if b not in srcbuses:
            near = [s for s in srcbuses if s and (s.startswith(b) or b.startswith(s) or re.sub(r"\[\d+\]|_\d+$", "", b) == s)]
            rep["report"].append({"bundle": b, "lag": n, "why": "no plan port with src.bus == bundle on this type",
                                  "candidate_buses": near[:12], "candidate_rows": cand})
            continue
        if not cand:
            rep["report"].append({"bundle": b, "lag": n, "why": "no internal_stations row conn bus:" + b +
                                  " (new row needs from_um/to_um/launch/capture from the netlist: not guessed)", "lanes": lanes[:12]})
            continue
        if len(cand) > 1:
            rep["report"].append({"bundle": b, "lag": n, "why": "several station rows; row depth is their max: all get +n",
                                  "rows": cand})
        bad = [i for i in cand if not (rows[i].get("from_um") and rows[i].get("to_um"))]
        if bad:
            rep["report"].append({"bundle": b, "lag": n, "why": "row without from_um/to_um", "rows": bad})
            continue
        for i in cand:
            regs = rows[i].get("regs_um") or []
            ops.append({"op": "replace", "path": f"/partition_types/{tname}/internal_stations/{i}/regs_um",
                        "old": regs, "value": add_regs(rows[i], n)})
        rep["mapped"][b] = {"rows": cand, "lag": n, "lanes": lanes}
    # latency groups holding an affected lane: siblings must be re-equalised (count_align_plan / wire_pipe check)
    aff = {l for m in rep["mapped"].values() for l in m["lanes"]}
    grp = []
    for g in raw.get("latency_groups") or []:
        txt = json.dumps(g)
        hit = sorted(l for l in aff if f"\"{l}\"" in txt)
        if hit:
            grp.append({"group": g.get("name"), "affected_lanes": hit[:12], "n": len(hit)})
    rep["latency_groups_to_realign"] = grp
    if state.get("lane_lag"):
        lops, lrep = lane_ops(state["lane_lag"], tname, raw, kit)
        ops += lops
        rep["lane_lag"] = lrep["mapped"]
        rep["report"] += lrep["report"]
        rep["latency_groups_to_realign"] += lrep["groups"]
    # price
    tr = traversals or {}
    d, unp = 0, []
    for b, n in lag.items():
        if b in tr:
            d += n * int(tr[b])
        else:
            unp.append(b)
    rep["price"] = {"delta_cycles_per_token": d, "unpriced_bundles": unp,
                    "formula": "sum lag[b]*traversals[b]; hidden (interleaved/off-critical) lanes have traversals 0"}
    if cycles_per_token:
        rep["price"].update(cycles_per_token=cycles_per_token, tok_s_before=clock_hz / cycles_per_token,
                            tok_s_after=clock_hz / (cycles_per_token + d),
                            pct_tok_s=-100.0 * d / (cycles_per_token + d))
    return ops, rep


# ---------------------------------------------------------------- plan lanes (AUTOCLOSE-C2)
def sv_id(s):
    return re.sub(r"_+", "_", s)


def _tail(inst):
    return inst.split(".")[-1]


def _pin_base(p):
    return re.sub(r"\[.*$", "", p.replace("\\", ""))


def _norm(n):
    return (n or "").replace("\\", "")


def _span(txt, iname):
    m = re.search(rf"(?m)^[ \t]*[\w$]+[ \t]+(?:#[ \t]*\(.*?\)[ \t]*)?{re.escape(iname)}[ \t]*\(", txt)
    if not m:
        return None
    i = m.end() - 1
    depth = 0
    for j in range(i, len(txt)):
        if txt[j] == "(":
            depth += 1
        elif txt[j] == ")":
            depth -= 1
            if depth == 0:
                return i + 1, j
    return None


def _conns(txt, iname):
    sp = _span(txt, iname)
    if not sp:
        return None
    seg, out, i = txt[sp[0]:sp[1]], {}, 0
    while True:
        m = re.compile(r"\.(\w+)\s*\(").search(seg, i)
        if not m:
            return out
        j, depth = m.end(), 1
        while depth and j < len(seg):
            depth += {"(": 1, ")": -1}.get(seg[j], 0)
            j += 1
        out[m.group(1)] = seg[m.end():j - 1].strip()
        i = j


def _wire(expr):
    m = re.match(r"[A-Za-z_]\w*", expr.strip())
    return m.group(0) if m else None


def load_kit(kitdir):
    k = {"dir": kitdir, "phys": {}, "text": None, "text_path": None, "lat": set()}
    if not kitdir:
        return k
    cands = []
    p = os.path.join(kitdir, "bound_macro_paths.json")
    if os.path.exists(p):
        d = json.load(open(p))
        for r in d.get("rows") or []:
            if r.get("inst") and r.get("physical_inst"):
                k["phys"][r["inst"]] = r["physical_inst"]
        if d.get("bound_rtl"):
            cands.append(d["bound_rtl"])
    p = os.path.join(kitdir, "core_latency.json")
    if os.path.exists(p):
        k["lat"] = {r.get("inst") for r in json.load(open(p)).get("rows") or []}
    for rel in ("rtl", "../rtl", "../../rtl", "."):
        cands += sorted(glob.glob(os.path.join(kitdir, rel, "*_bound.sv")))
    for c in cands:
        if os.path.exists(c):
            k["text"], k["text_path"] = open(c).read(), c
            break
    return k


def _cores(pt, kit):
    """logical hard-core inst -> {phys, derived}; plus reference-name index (full inst, tail) for unique names."""
    cores, ref = {}, {}
    for h in pt.get("hard_cores") or []:
        inst = h["inst"]
        ph = h.get("physical_inst") or kit["phys"].get(inst)
        cores[inst] = {"phys": ph or "u_bound.u_" + sv_id(_tail(inst)), "derived": ph is None, "module": h.get("module")}
    cnt = {}
    for inst in cores:
        for r in {inst, _tail(inst), sv_id(inst), sv_id(_tail(inst))}:
            cnt.setdefault(r, set()).add(inst)
    for r, s in cnt.items():
        if len(s) == 1:
            ref[r] = next(iter(s))
    return cores, ref


def _end_core(s, ref):
    """'<hard core>.<pin>' (optionally prefixed 'core ') -> (logical inst, pin base) or None."""
    if not s or not isinstance(s, str):
        return None
    s = s.strip()
    if s.startswith("core "):
        s = s[5:]
    if re.search(r"[\s+]", s):
        return None
    parts = s.split(".")
    for i in range(len(parts) - 1, 0, -1):
        c = ".".join(parts[:i])
        if c in ref:
            return ref[c], _pin_base(".".join(parts[i:]))
    return None


def _lane_ids(raw, tname, bus, dirn):
    parts = {p.get("name") for p in raw.get("partitions") or [] if p.get("type") == tname}
    side = "src" if dirn == "out" else "dst"
    pids = {p.get("id") for p in raw.get("ports") or [] if (p.get(side) or {}).get("part") in parts and (p.get(side) or {}).get("bus") == bus}
    ids = []
    for L in raw.get("lanes") or []:
        ps = L.get("ports") or []
        if ps and (ps[0] if dirn == "out" else ps[-1]) in pids:
            ids.append(L)
    return ids


def _groups_of(raw, lane_ids):
    out = []
    for g in raw.get("latency_groups") or []:
        gl = g.get("lanes")
        if any((l in gl) if isinstance(gl, list) else f'"{l}"' in json.dumps(g) for l in lane_ids):
            out.append(g.get("name"))
    return out


def _stage_chains(txt):
    """q-wire/d-wire view of every u_y_xd_* single-stage ot_dp_dly: {d wire: (inst, q wire)}."""
    out = {}
    for m in re.finditer(r"ot_dp_dly\s*#\s*\(.*?\)\)\s*(u_y_xd_\w+)\s*\(\s*\.clk\(clk\)\s*,\s*\.d\((.*?)\)\s*,\s*\.q\((\w+)\)\s*\)", txt):
        w = _wire(m.group(2))
        if w:
            out.setdefault(w, []).append((m.group(1), m.group(3)))
    return out


def build_lanes(raw, tname, kit=None):
    kit = kit or load_kit(None)
    pt = (raw.get("partition_types") or {}).get(tname)
    res = {"type": tname, "lanes": [], "skipped": [], "bound_rtl": kit.get("text_path"),
           "keys": ["partition_types.T.internal_stations[].launch/capture/conn/regs_um", "partition_types.T.relay_depth[]",
                    "partition_types.T.relay_branch[].copies[]", "partition_types.T.hard_cores[].physical_inst",
                    "lanes[].fixed_cycles", "latency_groups[].lanes"]}
    if pt is None:
        res["skipped"].append({"row": None, "why": f"type {tname} not in plan"})
        return res
    cores, ref = _cores(pt, kit)
    fixed = {L.get("id"): L.get("fixed_cycles") for L in raw.get("lanes") or []}

    def add(inst, bus, dirn, n, row, **kw):
        c = cores[inst]
        e = {"inst": c["phys"], "logical_inst": inst, "bus": bus, "dir": dirn, "n": n, "row": row}
        if c["derived"]:
            e["inst_derived"] = True
        elif kit["lat"] and c["phys"] not in kit["lat"]:
            e["inst_not_in_core_latency"] = True
        e.update(kw)
        res["lanes"].append(e)
        return e

    # 1. internal_stations rows with a hard-core pin end
    for i, r in enumerate(pt.get("internal_stations") or []):
        conn = r.get("conn") or ""
        la, ca = _end_core(r.get("launch"), ref), _end_core(r.get("capture"), ref)
        if ca == la:
            ca = None
        if not (la or ca):
            res["skipped"].append({"row": f"internal_stations[{i}]", "conn": conn,
                                   "why": f"neither end is a hard-core pin (launch {r.get('launch')!r}, capture {r.get('capture')!r})"})
            continue
        bus = conn[4:] if conn.startswith("bus:") else None
        for end, dirn in ((la, "out"), (ca, "in")):
            if not end:
                continue
            L = _lane_ids(raw, tname, bus, dirn) if bus else []
            ids = [x.get("id") for x in L]
            gs = _groups_of(raw, ids)
            add(end[0], end[1], dirn, len(r.get("regs_um") or []),
                {"kind": "internal_stations", "index": i, "path": f"/partition_types/{tname}/internal_stations/{i}"},
                conn=conn, bits=r.get("bits"), lanes=ids, fixed_cycles=[fixed.get(x) for x in ids],
                group=(gs[0] if gs else None), groups=gs, has_geometry=bool(r.get("from_um") and r.get("to_um")))
    # 2. relay_depth rows
    txt = kit.get("text")
    chains = _stage_chains(txt) if txt else {}
    cwire = {}
    if txt:
        for inst, c in cores.items():
            cn = c["phys"].split("u_bound.", 1)[-1]
            cc = _conns(txt, cn)
            if cc is None:
                continue
            for p, e in cc.items():
                w = _wire(e)
                if w:
                    cwire.setdefault(w, []).append((inst, p))
    branches = {}
    for bi, b in enumerate(pt.get("relay_branch") or []):
        branches.setdefault(b.get("inst"), []).append((bi, b))
    for i, r in enumerate(pt.get("relay_depth") or []):
        D, port, rinst = int(r.get("D") or 0), r.get("port"), r.get("inst")
        rowname = f"{rinst}.{port}"
        path = f"/partition_types/{tname}/relay_depth/{i}"
        if r.get("side") == "sink":
            tgt = ref.get(rinst)
            if tgt is None:
                res["skipped"].append({"row": f"relay_depth[{i}] {rowname}", "why": "sink instance is not a hard core of the type"})
                continue
            add(tgt, port, "in", D, {"kind": "relay_depth_sink", "index": i, "path": path + "/D"}, bits=r.get("bits"),
                stages_existing=r.get("stages_existing", 0), group=f"rd:{rowname}", groups=[f"rd:{rowname}"])
            continue
        if not txt:
            res["skipped"].append({"row": f"relay_depth[{i}] {rowname}", "why": "source row: needs --kit (bound netlist) to find the driving hard core and the sinks"})
            continue
        sid = "u_" + sv_id(rinst)
        cc = _conns(txt, sid)
        if cc is None:
            res["skipped"].append({"row": f"relay_depth[{i}] {rowname}", "why": f"instance {sid} not in bound netlist"})
            continue
        drv = sorted({tuple(x) for p, e in cc.items() for x in cwire.get(_wire(e) or "", [])
                      if _wire(e) == "w_%s_%s" % (sv_id(_tail(x[0])), x[1])})
        gname = f"rd:{rowname}"
        if len(drv) != 1:
            res["skipped"].append({"row": f"relay_depth[{i}] {rowname}", "why": f"relay input is not driven by exactly one hard-core pin wire w_<core>_<pin> ({drv})"})
        else:
            add(drv[0][0], drv[0][1], "out", D, {"kind": "relay_depth_source", "index": i, "path": path + "/D"},
                relay=rinst, group=gname, groups=[gname])
        outs = [(sv_id(rinst), {"kind": "relay_depth_source", "index": i, "path": path + "/D"})]
        for bi, b in branches.get(rinst, []):
            for cj, c in enumerate(b.get("copies") or []):
                outs.append((sv_id(c["name"]), {"kind": "relay_branch_copy", "index": bi, "copy": cj, "path":
                                                f"/partition_types/{tname}/relay_branch/{bi}/copies/{cj}/D"}))
        for nm, row in outs:
            w = f"w_{nm}_{port}"
            for first in chains.get(w, []):
                n, q, seen = 1, first[1], {first[0]}
                while q in chains and chains[q][0][0] not in seen:
                    seen.add(chains[q][0][0]); n += 1; q = chains[q][0][1]
                sinks = [x for x in cwire.get(q, []) if x[0] in cores]
                if len(sinks) != 1:
                    res["skipped"].append({"row": f"relay_depth[{i}] {rowname}", "why": f"stage chain {first[0]} ends on {q}: not exactly one hard-core pin"})
                    continue
                add(sinks[0][0], sinks[0][1], "in", n, row, relay=rinst, via=nm, plan_D=D, group=gname, groups=[gname])
    return res


def _match(lanes, end, dirn):
    inst, bus = _norm(end.get("inst")), _pin_base(end.get("bus") or "")
    return [e for e in lanes if e["dir"] == dirn and _norm(e["inst"]) == inst and e["bus"] == bus]


def lane_ops(lane_lag, tname, raw, kit=None):
    """state.json lane_lag -> (ops, {"mapped","report","groups"})"""
    res = build_lanes(raw, tname, kit)
    lanes, pt = res["lanes"], (raw.get("partition_types") or {}).get(tname) or {}
    rep = {"mapped": [], "report": [], "groups": []}
    rows = {}
    for ll in lane_lag:
        n = int(ll.get("n") or 0)
        if n <= 0:
            continue
        s, d = _match(lanes, ll.get("src") or {}, "out"), _match(lanes, ll.get("dst") or {}, "in")
        cand = {}
        for e in s + d:
            cand.setdefault(e["row"]["path"], e)
        why = None
        if not cand:
            why = "no plan-priced lane for src/dst (not in the lanes list)"
        elif len(cand) > 1:
            cp = [e for e in cand.values() if e["row"]["kind"] == "relay_branch_copy" and e.get("relay") in {x.get("relay") for x in cand.values()}]
            if len(cp) == 1 and len({e.get("relay") for e in cand.values()}) == 1:
                cand = {cp[0]["row"]["path"]: cp[0]}
            else:
                why = "src and dst match different plan rows: " + ", ".join(sorted(cand))
        if why:
            rep["report"].append({"lane": {k: ll.get(k) for k in ("src", "dst", "n", "group")}, "why": why})
            continue
        path, e = next(iter(cand.items()))
        cur = rows.setdefault(path, {"entry": e, "n": 0, "xy": [], "lanes": []})
        cur["n"] = max(cur["n"], n)
        if ll.get("x") is not None and ll.get("y") is not None:
            cur["xy"].append([ll["x"], ll["y"]])
        cur["lanes"].append({"src": ll.get("src"), "dst": ll.get("dst"), "n": n})
    ops, gr = [], {}
    for path, c in sorted(rows.items()):
        e, n = c["entry"], c["n"]
        k, row = e["row"]["kind"], e["row"]
        if k == "internal_stations":
            r = pt["internal_stations"][row["index"]]
            if not (r.get("from_um") and r.get("to_um")):
                rep["report"].append({"row": path, "why": "internal_stations row without from_um/to_um", "lanes": c["lanes"]})
                continue
            regs = r.get("regs_um") or []
            new = add_regs_at(r, n, c["xy"][0]) if c["xy"] else add_regs(r, n)
            ops.append({"op": "replace", "path": path + "/regs_um", "old": regs, "value": new})
        else:
            D = _get(raw, path)
            if not isinstance(D, int):
                rep["report"].append({"row": path, "why": "D is not an integer in the plan", "lanes": c["lanes"]})
                continue
            ops.append({"op": "replace", "path": path, "old": D, "value": D + n})
        rep["mapped"].append({"row": path, "kind": k, "n": n, "lanes": c["lanes"], "group": e.get("group")})
        for g in e.get("groups") or ([e["group"]] if e.get("group") else []):
            gr.setdefault(g, set()).add(path)
    for r in rep["mapped"]:
        if r["kind"] == "relay_depth_source":
            r["note"] = "all sinks of the relay gain n stage(s)"
        elif r["kind"] == "relay_branch_copy":
            r["note"] = "only the sinks of this branch copy gain n stage(s); sibling branches of the same relay must be re-equalised"
    for g, ps in sorted(gr.items()):
        rep["groups"].append({"group": g, "rows": sorted(ps), "via": "lane_lag"})
    return ops, rep


def _get(raw, path):
    o = raw
    for p in path.strip("/").split("/"):
        o = o[int(p)] if isinstance(o, list) else o[p]
    return o


def add_regs_at(row, n, xy):
    """n new sites at xy, inserted where they add the least path length of from_um -> regs -> to_um."""
    pts = [list(row["from_um"])] + [list(q) for q in row.get("regs_um") or []] + [list(row["to_um"])]
    i = min(range(len(pts) - 1), key=lambda k: _dist(pts[k], xy) + _dist(xy, pts[k + 1]) - _dist(pts[k], pts[k + 1]))
    for _ in range(n):
        pts.insert(i + 1, [xy[0], xy[1]])
    return pts[1:-1]


def main_lanes(argv):
    ap = argparse.ArgumentParser(prog="autoclose_rows.py lanes")
    ap.add_argument("--plan", required=True)
    ap.add_argument("--type", required=True)
    ap.add_argument("--kit")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    res = build_lanes(json.load(open(a.plan)), a.type, load_kit(a.kit))
    json.dump(res, open(a.out, "w"), indent=1)
    print(f"AUTOCLOSE-LANES {a.type}: {len(res['lanes'])} lane(s), {len(res['skipped'])} skipped -> {a.out}")
    return 0


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] == "lanes":
        return main_lanes(argv[1:])
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--kit")
    ap.add_argument("--state", required=True)
    ap.add_argument("--type", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--out-ops")
    ap.add_argument("--out-report")
    ap.add_argument("--traversals")
    ap.add_argument("--cycles-per-token", type=float)
    ap.add_argument("--clock-hz", type=float, default=1.2e9)
    a = ap.parse_args(argv)
    ld = lambda p: json.load(open(p))  # noqa: E731
    tr = ld(a.traversals) if a.traversals else None
    ops, rep = build(ld(a.state), a.type, ld(a.plan), tr, a.cycles_per_token, a.clock_hz, load_kit(a.kit))
    if a.out_ops:
        json.dump({"schema": "plan_ops.v1", "note": f"AUTOCLOSE lag row for {a.type}", "ops": ops}, open(a.out_ops, "w"), indent=1)
    if a.out_report:
        json.dump(rep, open(a.out_report, "w"), indent=1)
    pr, nm, nl, nr = rep["price"], len(rep["mapped"]), len(rep["lag"]), len(rep["report"])
    print(f"AUTOCLOSE-ROWS {a.type}: {len(ops)} op(s), mapped {nm}/{nl} bundle(s), {nr} REPORT, "
          f"delta {pr['delta_cycles_per_token']} cyc/token")
    return 0 if not rep["report"] else 2


if __name__ == "__main__":
    sys.exit(main())
