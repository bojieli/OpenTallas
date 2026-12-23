#!/usr/bin/env python3
"""Every die START input has a real driver: check of a die route netlist against its START provider manifest
(S81-START-PROVIDER 12-22).

A kit without a START provider leaves every part START input (cland_tstart_in) on a provisional die input port pst_*
(landing_route 'provisional': a pin on the die edge, no source).  With the provider imported (plan
landing_network.start_tree.provider) each such pin must sit on an internal net whose ONE driver is the start_o pin of a
START stage anchor of the manifest.  This reads the netlist itself, never the kit's own report:

  drivers   every part pin named --pin (default cland_tstart_in) of the netlist: its net has exactly one stage anchor
            start_o on it, that anchor is a stage of the manifest, and the stage is the one the manifest names for the part
  ports     no pst_* (or other landing_boundary_ports) module port is left
  chain     every stage anchor except the root has its start_i on a net driven by its parent's start_o (through the
            relay / fed_by chain of the plan provider when --provider is given: here the manifest parent)
  reset     every stage and reset-relay anchor has rst_i on a net that has a driver in the netlist
  guides    with --guide: every START net and every stage reset net has routed guide segments
  want      with --want FILE (one net or part name per line, or a JSON map {net: [part, type, pin]}): those parts are
            reported apart (the open list this run was started for)
Exit 0 only when every check holds.

  start_driver_check.py ROUTE.v --stages start_stages.json [--guide route.guide] [--want pst_map.json] --json OUT
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

SCHEMA = "ot_start_driver_check/1"
ANCHOR = re.compile(r"ot_landing_start_route_\d+s$")
INST = re.compile(r"(?m)^\s*([A-Za-z_][\w$]*)\s+(\\\S+\s|[A-Za-z_][\w$]*)\s*\((.*)\);\s*$")
CONN = re.compile(r"\.([A-Za-z_][\w$]*)\(([^()]*)\)")


def parse(text):
    """-> (module ports, {instance: (master, {pin: net})}) of the first module (one instance per line, named binds)"""
    m = re.search(r"\bmodule\s+\w+\s*\((.*?)\)\s*;", text, re.S)
    if not m:
        raise ValueError("no module header")
    ports = [p.strip() for p in m.group(1).split(",") if p.strip()]
    inst = {}
    for g in INST.finditer(text[m.end():]):
        master, name, body = g.group(1), g.group(2).strip(), g.group(3)
        if master in ("module", "input", "output", "wire", "assign", "inout"):
            continue
        if name in inst:
            raise ValueError(f"duplicate instance {name}")
        inst[name] = (master, {a: b.strip() for a, b in CONN.findall(body)})
    return ports, inst


def guide_nets(path):
    """{net: segment count} of an OpenROAD route guide"""
    out, cur = {}, None
    with open(path) as f:
        for line in f:
            s = line.strip()
            if s == "(":
                continue
            if s == ")":
                cur = None
            elif cur is None:
                cur = s
                out[cur] = 0
            elif s:
                out[cur] += 1
    return out


def check(text, doc, pin="cland_tstart_in", guides=None, want=None, boundary=()):
    ports, inst = parse(text)
    stage = {"u_st_" + re.sub(r"\W", "_", s["id"]): s for s in doc["stages"]}
    relay = {"u_st_" + re.sub(r"\W", "_", r["id"]): s for s in doc["stages"] for r in s.get("reset_relays", ())}
    anchors = {n: b for n, (m, b) in inst.items() if ANCHOR.search(m)}
    errors = []
    unknown = sorted(set(anchors) - set(stage) - set(relay))
    absent = sorted((set(stage) | set(relay)) - set(anchors))
    if unknown:
        errors.append(f"{len(unknown)} stage anchors are not in the manifest: {unknown[:3]}")
    if absent:
        errors.append(f"{len(absent)} manifest stages / reset relays have no anchor in the netlist: {absent[:3]}")
    drives, loads = {}, {}
    for n, (m, b) in inst.items():
        is_anchor = n in anchors
        for p, w in b.items():
            if not w or w.startswith("{"):
                continue
            # drivers the check needs: stage anchors (start_o / rst_o), die reset relays (q), part reset outputs (rst_o_*)
            if (is_anchor and p in ("start_o", "rst_o")) or (not is_anchor and (p == "q" or p.startswith("rst_o_"))):
                drives.setdefault(w, []).append((n, p))
            else:
                loads.setdefault(w, []).append((n, p))
    left = sorted(p for p in ports if p.startswith("pst_") or p in set(boundary))
    if left:
        errors.append(f"{len(left)} provisional START ports are still module ports: {left[:3]}")
    feed = {o["dst_part"]: "u_st_" + re.sub(r"\W", "_", o["stage"]) for o in doc["die_outputs"] if "logical_net" not in o}
    rows, start_nets = [], set()
    pins = sorted((n, b[pin]) for n, (m, b) in inst.items() if n not in anchors and pin in b)
    for part, net in pins:
        d = [x for x in drives.get(net, []) if x[1] == "start_o"]
        ok = len(d) == 1 and len(drives.get(net, [])) == 1 and d[0][0] in stage and feed.get(part) == d[0][0]
        rows.append(dict(part=part, net=net, driver=d[0][0] if len(d) == 1 else None, drivers=len(drives.get(net, [])), ok=ok))
        start_nets.add(net)
    missing = sorted(set(feed) - {p for p, _ in pins})
    if missing:
        errors.append(f"{len(missing)} parts of the manifest have no {pin} pin in the netlist: {missing[:3]}")
    bad = [r for r in rows if not r["ok"]]
    if bad:
        errors.append(f"{len(bad)} START inputs without their one stage driver: {[r['part'] for r in bad[:3]]}")
    by_region = {s["region"]: n for n, s in stage.items()}
    chain_bad, reset_bad, reset_nets = [], [], set()
    for n, s in sorted(stage.items()):
        b = anchors.get(n, {})
        if not s["root"]:
            net = b.get("start_i")
            d = drives.get(net, [])
            if len(d) != 1 or d[0] != (by_region.get(s["parent"]), "start_o"):
                chain_bad.append(n)
            if net:
                start_nets.add(net)
    for n in sorted(set(stage) | set(relay)):
        net = anchors.get(n, {}).get("rst_i")
        if not net or len(drives.get(net, [])) != 1:
            reset_bad.append(n)
        else:
            reset_nets.add(net)
    if chain_bad:
        errors.append(f"{len(chain_bad)} stages are not fed by their parent stage: {chain_bad[:3]}")
    if reset_bad:
        errors.append(f"{len(reset_bad)} stages / reset relays have no driven reset net: {reset_bad[:3]}")
    rep = dict(schema=SCHEMA, pin=pin, start_inputs=len(rows), start_inputs_with_stage_driver=sum(r["ok"] for r in rows),
               provisional_ports_left=len(left), stage_anchors=len(anchors), manifest_stages=len(stage),
               manifest_reset_relays=len(relay), chain_errors=len(chain_bad), reset_errors=len(reset_bad),
               start_nets=len(start_nets), reset_nets=len(reset_nets))
    if guides is not None:
        nog = sorted(w for w in start_nets | reset_nets if not guides.get(w))
        rep.update(nets_with_guides=len(start_nets | reset_nets) - len(nog), nets_without_guides=len(nog), first_without_guides=nog[:5])
        if nog:
            errors.append(f"{len(nog)} START / stage reset nets have no routed guide: {nog[:3]}")
    if want is not None:
        by = {r["part"]: r for r in rows}
        w = sorted(want)
        got = [q for q in w if q in by and by[q]["ok"]]
        rep.update(wanted=len(w), wanted_with_stage_driver=len(got), wanted_open=sorted(set(w) - set(got))[:20])
        if len(got) != len(w):
            errors.append(f"{len(w) - len(got)} of the {len(w)} wanted START inputs have no stage driver")
    rep.update(errors=errors, verdict="PASS" if not errors and rows else "FAIL", rows=rows)
    return rep


def wanted(path):
    """parts of a --want file: a JSON map {net: [part, type, pin]} (DIE-S81 pst_map.json) or lines 'pst_<part>' / '<part>'"""
    t = Path(path).read_text()
    try:
        d = json.loads(t)
        return sorted({v[0] for v in d.values()})
    except ValueError:
        return sorted({l.strip()[4:] if l.strip().startswith("pst_") else l.strip() for l in t.splitlines() if l.strip()})


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("netlist")
    ap.add_argument("--stages", required=True)
    ap.add_argument("--pin", default="cland_tstart_in")
    ap.add_argument("--guide")
    ap.add_argument("--want")
    ap.add_argument("--boundary", help="landing_boundary_ports.txt of the kit (must be empty of START ports)")
    ap.add_argument("--json", required=True)
    a = ap.parse_args(argv)
    sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
    rep = check(Path(a.netlist).read_text(), json.loads(Path(a.stages).read_text()), a.pin,
                guide_nets(a.guide) if a.guide else None, wanted(a.want) if a.want else None,
                Path(a.boundary).read_text().split() if a.boundary else ())
    rep["inputs"] = {k: dict(path=str(v), sha256=sha(v)) for k, v in (("netlist", a.netlist), ("stages", a.stages),
                                                                      ("guide", a.guide), ("want", a.want)) if v}
    Path(a.json).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps({k: v for k, v in rep.items() if k not in ("rows", "inputs")}, indent=1))
    return 0 if rep["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
