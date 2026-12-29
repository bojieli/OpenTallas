"""Private ASAP7 native pin landing trials. Never issues a signoff or edits its input.

Supply a JSON list of visually reviewed sites (one ODB, one site per net).
Each row needs sha (ODB SHA256), net, instance, master, pin, via, x, y and
marker (four space-separated nm coordinates). Optional via_boxes must agree.
For each input to verification, stage a private directory containing 6_final.odb,
raw.rpt and truth.json from the same full DRC run. Keep the source ODB mounted
read-only. In the pinned OpenROAD image generate a fresh geometry witness:
  LANDING_MEASURE=/base openroad -python -no_init -exit native_pin_landing.py
Repeat with /trial after candidate DRC, before verification.
Run the repair in a pinned OpenROAD process with the baseline directory mounted read-only,
a separate writable trial directory and these environment variables:
  export LANDING_BASE=/base LANDING_SITES=/work/sites.json LANDING_OUT=/trial
  openroad -python -no_init -exit native_pin_landing.py
The baseline contains 6_final.odb, truth.json and raw.rpt. Run fresh drc_truth,
short and PG checks on the trial 6_final.odb in that separate directory, then
  unset LANDING_SITES
  python3 native_pin_landing.py /base /trial
This checks the repair delta only. Router binding, timing and release checks
remain independent. Unrelated real DRC markers can remain on either database.
"""
import collections
import hashlib
import json
import os
import re
import runpy
import tempfile
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import drc_truth  # noqa: E402

VIA12 = {"M1": [-9, -11, 9, 11], "V1": [-9, -9, 9, 9], "M2": [-14, -9, 14, 9]}
VIA23 = {"M2": [-14, -9, 14, 9], "V2": [-9, -9, 9, 9], "M3": [-9, -14, 9, 14]}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(4 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read(path):
    return json.loads(path.read_text())


def marker(site):
    return tuple(map(int, site["marker"].split()))


def template(site):
    """Select an enclosure from the measured corner direction in die coordinates."""
    x, y = site["x"], site["y"]
    require(type(x) is int and type(y) is int, "integer nm coordinates required")
    left, b, r, t = marker(site)
    master, pin, via = site["master"], site["pin"], site["via"]
    if master in ("AND3x1_ASAP7_75t_R", "OR3x1_ASAP7_75t_R"):
        require((pin, via) == ("Y", "VIA12") and (left-x, r-x) == (-18, -9), "unsupported Y landing")
        require((b-y, t-y) in ((-23, -11), (11, 23)), "unexpected M1 gap")
        box = [-9, -37, 9, 11] if t < y else [-9, -11, 9, 37]
        return "Metal Spacing", "M1", VIA12, dict(VIA12, M1=box)
    require((master, pin, via) == ("DFFASRHQNx1_ASAP7_75t_R", "RESETN", "VIA23"),
            "unsupported cell, pin or via")
    require((b-y, t-y) in ((-27, -9), (9, 27)), "unexpected M2 offset")
    require((left-x, r-x) in ((-21, -14), (14, 22)), "unexpected M2 gap")
    box = [-70, -9, 14, 9] if r < x else [-14, -9, 48, 9]
    return "Corner Spacing", "M2", VIA23, dict(VIA23, M2=box)


def contains(a, b):
    return a[0] <= b[0] and a[1] <= b[1] and a[2] >= b[2] and a[3] >= b[3]


def eligible(site, old, pin_boxes):
    _, layer, expected, new = template(site)
    require(old == expected, "unexpected source via geometry")
    require(site.get("via_boxes", new) == new, "reviewed via geometry differs")
    require(contains(new[layer], old[layer]), "would shrink original landing")
    landing = [a + b for a, b in zip(new[layer], [site["x"], site["y"]] * 2)]
    require(any(contains(g, landing) for g in pin_boxes), "extension escapes its own pin")
    return new


def zero(value):
    return type(value) is int and value == 0


def successful(row):
    require(not any(row.get(k) for k in ("error", "errors", "blocking", "failed", "reason", "failure")),
            "error in measurement")
    require(zero(row.get("rc", 0)) and row.get("verdict", "PASS") == "PASS", "failed measurement")


def raw_report(text):
    # drc_truth.parse_report parses markers within a stream. Here the entire
    # file must be a report, including a genuine empty file for zero markers.
    lines = text.splitlines()
    rows = drc_truth.parse_report(text)
    require(len(lines) == len(rows) * 3, "invalid raw DRC report")
    for i, r in enumerate(rows):
        a, b, c = lines[3*i:3*i+3]
        require(r["rule"] and a == "violation type: " + r["rule"] and r["srcs"]
                and b.strip().startswith("srcs:") and r["box"]
                and re.fullmatch(r"bbox = \( *[-.0-9]+, *[-.0-9]+ *\) - \( *[-.0-9]+, *[-.0-9]+ *\) on Layer \S+", c.strip()),
                "malformed raw DRC marker")
    return rows


def measure(directory):
    """Reclassify the complete raw report on its own ODB without changing scanner code."""
    db, rpt = directory / "6_final.odb", directory / "raw.rpt"
    digest, raw_sha = sha(db), sha(rpt)
    require(digest == read(directory / "truth.json")["odb_sha256"], "wrong DRC database")
    raw_report(rpt.read_text())
    with tempfile.TemporaryDirectory(dir=directory) as temp:
        output = Path(temp) / "markers.json"
        os.environ.update(ODB=str(db), RPT=str(rpt), OUT=str(output), HALO="120", GEO_DEF="1")
        runpy.run_path(str(Path(drc_truth.__file__).with_name("drc_truth_geo.py")))
        require(sha(db) == digest and sha(rpt) == raw_sha, "input changed during measurement")
        with (directory / "landing_geometry.json").open("x") as f:
            json.dump(dict(odb_sha256=digest, raw_sha256=raw_sha, markers=read(output)), f)
    evidence(directory)


def evidence(directory):
    truth = read(directory / "truth.json")
    successful(truth)
    digest = sha(directory / "6_final.odb")
    require(truth["odb_sha256"] == digest and truth["schema"] == drc_truth.SCHEMA, "wrong DRC database")
    tool = Path(drc_truth.__file__)
    geo = hashlib.sha256(b"".join(tool.with_name(n).read_bytes()
                                 for n in ("drc_truth_geo.py", "drc_truth_def.py"))).hexdigest()
    require(truth["tool_sha256"] == sha(tool) and truth["geo_sha256"] == geo, "stale DRC scanner")
    report = directory / "raw.rpt"
    raw = raw_report(report.read_text())
    counts = [truth[k] for k in ("report_markers", "real_candidates", "class_a", "class_b",
                                 "class_c", "class_d", "class_e")] + [truth.get("class_m", 0)]
    require(all(type(c) is int and c >= 0 for c in counts)
            and counts[0] == sum(counts[1:]) == len(raw), "invalid DRC accounting")
    witness = read(directory / "landing_geometry.json")
    require(witness["odb_sha256"] == digest and witness["raw_sha256"] == sha(report), "stale geometry")
    marks = witness["markers"]
    require(len(raw) == len(marks) and all({k: m[k] for k in r} == r for r, m in zip(raw, marks)),
            "raw and measured markers disagree")
    classified = drc_truth.classify(marks)
    require(all(truth[k] == v for k, v in classified.items()), "DRC reclassification disagrees")
    return truth, collections.Counter((r["rule"], r["layer"], tuple(r["box"]), tuple(sorted(r["srcs"])))
                                      for r in raw)


def reviewed(sites, truth, raw):
    require(isinstance(sites, list) and sites, "empty review")
    require(len({s["net"] for s in sites}) == len(sites), "one site per net required")
    for s in sites:
        rule, layer, _, _ = template(s)
        require(s["sha"] == truth["odb_sha256"], "stale reviewed database")
        sources = ["net:" + s["net"]]
        if layer == "M2":
            sources.append("inst:" + s["instance"])
        key = (rule, layer, marker(s), tuple(sorted(sources)))
        require(raw[key] == 1, "missing or ambiguous reviewed marker")
        require(any(r["verdict"] == "REAL-CANDIDATE" and r["rule"] == rule and r["layer"] == layer
                    and tuple(r["box"]) == key[2] and r["nets"] == [s["net"]] for r in truth["real_first"]),
                "not a classified real marker")


def check_delta(sites, before, after):
    old, a = before
    new, b = after
    reviewed(sites, old, a)
    require(old["odb_sha256"] != new["odb_sha256"], "unchanged database")
    require(not b - a, "added raw DRC markers")
    require(not any(k[2] == marker(s) for k in b for s in sites), "target marker remains")
    require(new["real_candidates"] == old["real_candidates"] - len(sites), "unexpected real DRC delta")


def check_supplies(row):
    nets = row["nets"]
    require({"POWER", "GROUND"} <= {v["type"] for v in nets.values()}, "missing supply kind")
    coverage = row["pin_coverage"]
    require(coverage["checked"] is True and coverage["miswired"] == []
            and all(zero(coverage[k]) for k in ("miswired_count", "untouched_pins", "unreached_pieces")),
            "incomplete supply pin coverage")
    require(set(coverage["nets"]) == set(nets), "missing rail coverage")
    for name, net in nets.items():
        require(all(type(net[k]) is int and net[k] > 0 for k in ("sshapes", "iterms", "bterms")),
                "invalid supply counts")
        require(net["psm"] and zero(net["psm"]["rc"]) and net["psm"]["mode"] == "bterm",
                "unverified supply network")
        pins = coverage["nets"][name]
        # pg_uf reports "pins" as the number of rectangles. A macro ITerm
        # may have several disjoint pieces, each made of several rectangles.
        require(all(type(pins[k]) is int for k in ("pins", "pin_rects", "pieces"))
                and pins["pin_rects"] == pins["pins"] >= pins["pieces"] >= net["iterms"]
                and all(zero(pins[k]) for k in ("untouched", "partial_pins", "unreached_pieces")),
                "inconsistent supply pin coverage")


def verify(base, out):
    receipt = read(out / "trial.json")
    before, after = evidence(base), evidence(out)
    check_delta(receipt["sites"], before, after)
    digest = after[0]["odb_sha256"]
    require(receipt["helper"] == sha(Path(__file__)), "helper changed after readback")
    require(receipt["candidate"] == digest, "candidate changed after readback")
    for check in ("short", "pg"):
        row = read(out / (check + ".json"))
        successful(row)
        require(row.get("odb_sha256") == digest and row.get("verdict") == "PASS",
                "missing or failed fresh " + check)
        if check == "short":
            require(row.get("schema") == "opentallas.signoff_short_scan.v1"
                    and zero(row["shorts"]) and zero(row["short_pairs"]) and row["first"] == []
                    and zero(row["macro_pin_landing"]["open_on_suspect"])
                    and zero(row["macro_pin_contact"]["open_no_contact"]), "inconsistent short check")
            require(row.get("scanner_version") == 3 and row.get("tool_sha256") ==
                    sha(Path(__file__).with_name("odb_short_scan.py")), "stale short scanner")
        else:
            check_supplies(row)
            require(row.get("schema") == "opentallas.pg_connectivity.v1"
                    and zero(row["rc"]) and row["tcl_verdict"] == "PASS" and row["errors"] == []
                    and row["tcl_reasons"] == [] and row["unconnected_instances"] == []
                    and row["unconnected_nodes"] == [] and all(zero(row[k]) for k in (
                        "open_macro_supply_iterms", "open_stdcell_supply_iterms", "open_after", "macros_without_supply_pin",
                        "unconnected_instance_messages", "unconnected_node_messages")),
                    "inconsistent PG check")
            require(row.get("blocking") is False and row.get("tcl_sha256") ==
                    sha(Path(__file__).with_name("pg_connectivity.tcl")), "stale or blocking PG check")
    print("Private landing delta verified", digest, "remaining real DRC", after[0]["real_candidates"])


def wire_ops(odb, net):
    """Only the unbranched ROUTED subset can be replayed without resolving junctions."""
    wire = net.getWire()
    require(wire is not None and not net.getNonDefaultRule() and not net.isSpecial(), "nonstandard net")
    D = odb.dbWireDecoder
    d = D()
    d.begin(wire)
    ops = []
    while True:
        op = d.next()
        if op == D.END_DECODE:
            return ops
        if op == D.PATH:
            require(str(d.getWireType()) == "ROUTED", "non-routed path")
            ops.append(("path", d.getLayer().getName(), "ROUTED", None))
        elif op == D.POINT:
            ops.append(("pt", *d.getPoint()[:2], d.getJunctionId()))
        elif op == D.POINT_EXT:
            ops.append(("ptx", *d.getPoint_ext()[:3], d.getJunctionId()))
        elif op in (D.VIA, D.TECH_VIA):
            v = d.getTechVia() if op == D.TECH_VIA else d.getVia()
            ops.append(("via", v.getName(), op == D.TECH_VIA, d.getJunctionId()))
        elif op == D.RECT:
            j = d.getJunctionId()
            ops.append(("rect", *(wire.getData(j + k) for k in range(4))))
        else:
            raise ValueError(f"unsupported wire operation {op}")


def replace(ops, site, name):
    layer = template(site)[1]
    hits = [i for i, o in enumerate(ops) if i >= 2 and o[:3] == ("via", site["via"], True)
            and ops[i-1][:3] == ("pt", site["x"], site["y"]) and ops[i-2][:2] == ("path", layer)]
    require(len(hits) == 1, "missing or ambiguous standalone via")
    i = hits[0]
    require(i + 1 == len(ops) or ops[i+1][0] == "path", "via in a compound path")
    return ops[:i] + [("via", name, False, ops[i][3])] + ops[i+1:]


def via_boxes(via):
    boxes = list(via.getBoxes())
    result = {b.getTechLayer().getName(): [b.xMin(), b.yMin(), b.xMax(), b.yMax()] for b in boxes}
    require(len(boxes) == len(result), "multiple rectangles on via layer")
    return result


def inspect_site(odb, db, site):
    block = db.getChip().getBlock()
    require(block.getDbUnitsPerMicron() == 1000, "unexpected database units")
    net = block.findNet(site["net"])
    inst = block.findInst(site["instance"])
    require(inst and net and inst.getMaster().getName() == site["master"], "wrong master, instance or net")
    it = inst.findITerm(site["pin"])
    require(it and it.getNet() and it.getNet().getName() == site["net"], "wrong terminal binding")
    layer = template(site)[1]
    transform = inst.getTransform()
    pins = []
    for mp in it.getMTerm().getMPins():
        for g in mp.getGeometry():
            if g.getTechLayer() and g.getTechLayer().getName() == layer:
                p, q = odb.Point(g.xMin(), g.yMin()), odb.Point(g.xMax(), g.yMax())
                transform.apply(p)
                transform.apply(q)
                pins.append([min(p.x(), q.x()), min(p.y(), q.y()), max(p.x(), q.x()), max(p.y(), q.y())])
    source = via_boxes(db.getTech().findVia(site["via"]))
    return net, eligible(site, source, pins)


def state(net, ops):
    # OpenDB's block-via opcode changes subsequent junction IDs. All references
    # to junctions are excluded by wire_ops. Keep every coordinate, cap and RECT.
    return (sorted((t.getInst().getName(), t.getMTerm().getName()) for t in net.getITerms()),
            sorted(t.getName() for t in net.getBTerms()),
            [o[:-1] if o[0] in ("pt", "ptx", "via") else o for o in ops])


def prepare(base, out, sites):
    truth, raw = evidence(base)
    reviewed(sites, truth, raw)
    require(not out.resolve().is_relative_to(base.resolve()), "trial must be outside baseline")
    out.mkdir()
    (out / "DO_NOT_COUNT").touch()
    import odb
    from band_wire_combine import encode

    db = odb.dbDatabase.create()
    odb.read_db(db, str(base / "6_final.odb"))
    block, tech = db.getChip().getBlock(), db.getTech()
    expected = {}
    for i, site in enumerate(sites):
        net, boxes = inspect_site(odb, db, site)
        name = f"PIN_LANDING_{site['via']}_{i}"
        require(not block.findVia(name) and not tech.findVia(name), "via name collision")
        ops = replace(wire_ops(odb, net), site, name)
        expected[name] = state(net, ops)
        via = odb.dbVia_create(block, name)
        for layer, rect in boxes.items():
            odb.dbBox_create(via, tech.findLayer(layer), *rect)
        encode(odb, block, tech, net, [ops])
    candidate = out / "6_final.odb"
    odb.write_db(db, str(candidate))
    check = odb.dbDatabase.create()
    odb.read_db(check, str(candidate))
    for site, name in zip(sites, expected):
        net, boxes = inspect_site(odb, check, site)
        require(via_boxes(check.getChip().getBlock().findVia(name)) == boxes, "via did not persist")
        require(state(net, wire_ops(odb, net)) == expected[name], "terminal or wire changed on readback")
    require(sha(base / "6_final.odb") == truth["odb_sha256"], "baseline changed")
    with (out / "trial.json").open("x") as f:
        json.dump(dict(candidate=sha(candidate), sites=sites, private=True, helper=sha(Path(__file__))), f, indent=2)


if __name__ == "__main__":
    if "LANDING_MEASURE" in os.environ:
        measure(Path(os.environ["LANDING_MEASURE"]))
    elif "LANDING_SITES" in os.environ:
        prepare(Path(os.environ["LANDING_BASE"]), Path(os.environ["LANDING_OUT"]),
                read(Path(os.environ["LANDING_SITES"])))
    else:
        verify(Path(sys.argv[1]), Path(sys.argv[2]))
