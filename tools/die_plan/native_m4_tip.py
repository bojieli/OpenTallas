"""Private trial for one reviewed ASAP7 M4 or M2 patch.

Use native_pin_landing's LANDING_MEASURE on the baseline (6_final.odb,
raw.rpt and truth.json) first. In OpenROAD Python set M4_BASE, M4_OUT
(new directory), M4_SITE (JSON). The site binds sha, layer, net, other,
marker and the original x,y anchor and relative old,new rectangles in nm.
Re-run drc_truth and LANDING_MEASURE on the serialized candidate, add fresh
short.json and pg.json, then run this script in Python with BASE OUT.
This checks a local ECO. Timing, kit pin census, route binding and signoff
remain separate obligations. For the same-net M2 stacked-via template use
M2_BASE, M2_OUT, M2_SITE instead and omit the second net (other). The M4
entry point continues to accept only the two-net M4 geometry. No record is published.
"""
import json
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import native_pin_landing as native
from native_pin_landing import evidence, read, require, sha, state, wire_ops


def validate(site, truth, marks):
    require(site["sha"] == truth["odb_sha256"], "wrong source database")
    net, other = site["net"], site["other"]
    require(site["layer"] == "M4" and net and other and net != other, "expected two M4 nets")
    x, y = site["x"], site["y"]
    require(all(type(v) is int for v in (x, y, *site["old"], *site["new"], *site["marker"])),
            "nonintegral geometry")
    # Only the measured 37 nm tail and 52 nm growth. An arbitrary wider
    # neighborhood would require revalidating the geometry witness halo.
    require(site["old"] == [-37, -12, 0, 12] and site["new"] == [-89, -12, 0, 12],
            "unsupported M4 extension")
    tip = x - 37
    require(site["marker"] == [tip, y + 12, tip, y + 36], "wrong side or track")
    key = ("Lef58EolKeepOut", "M4", tuple(site["marker"]), tuple(sorted(("net:" + net, "net:" + other))))
    hits = [m for m in marks if (m["rule"], m["layer"], tuple(m["box"]), tuple(sorted(m["srcs"]))) == key]
    require(len(hits) == 1 and truth["real_candidates"] == 1, "expected one unresolved target")
    require(native.drc_truth.eol_keepout_check(hits[0])[0] == "CONFIRMED", "unconfirmed M4 target")
    near = hits[0]["near"]
    for owner, kind, box in (
        (net, "rect", [tip, y - 12, x, y + 12]),
        (net, "via", [x - 20, y - 12, x + 20, y + 12]),
        (other, "rect", [tip - 15, y + 36, tip + 1, y + 60]),
    ):
        require(sum(g["owner"] == owner and g["kind"] == kind and g["box"] == box for g in near) == 1,
                "missing or ambiguous landing")
    for g in near:
        a, b, c, d = g["box"]
        if g["owner"] == net:
            require(not (a < tip and c >= x - 89 and b < y + 12 and d > y - 12), "occupied extension")
        else:
            require(max(x - 89 - c, a - tip, y - 12 - d, b - y - 12) >= 24, "foreign metal")
            if b < y + 12 and d > y - 12:
                require(max(x - 89 - c, a - tip) >= 48, "facing end")
    return key


def validate_m2(site, truth, marks):
    """M2 lower landing with two via plates below one adjacent end on the same net."""
    require(site["sha"] == truth["odb_sha256"], "wrong source database")
    net, x, y = site["net"], site["x"], site["y"]
    require(site["layer"] == "M2" and net and "other" not in site, "expected one M2 net")
    require(all(type(v) is int for v in (x, y, *site["old"], *site["new"], *site["marker"])),
            "nonintegral geometry")
    require(site["old"] == [-23, -9, 0, 9] and site["new"] == [-23, -9, 33, 9],
            "unsupported M2 extension")
    require(site["marker"] == [x, y + 9, x + 9, y + 27], "wrong side or track")
    key = ("Lef58EolKeepOut", "M2", tuple(site["marker"]), ("net:" + net,))
    hits = [m for m in marks if (m["rule"], m["layer"], tuple(m["box"]), tuple(m["srcs"])) == key]
    require(len(hits) == 1 and truth["real_candidates"] == 1
            and native.drc_truth.judge(hits[0])[0] == "REAL-CANDIDATE", "expected one unresolved M2 target")
    near = hits[0]["near"]
    for kind, box, count in (
        ("rect", [x - 23, y - 9, x, y + 9], 1),
        ("via", [x - 14, y - 9, x + 14, y + 9], 2),
        ("via", [x - 14, y + 27, x + 14, y + 45], 1),
        ("wire", [x - 81, y + 27, x + 9, y + 45], 1),
    ):
        require(sum(g["owner"] == net and g["kind"] == kind and g["box"] == box for g in near) == count,
                "missing or ambiguous M2 landing")
    # Via plates already cover through x + 14. Only the next 19 nm are new.
    for g in near:
        a, b, c, d = g["box"]
        if g["owner"] == net:
            require(not (c > x + 14 and a <= x + 33 and b < y + 9 and d > y - 9), "occupied extension")
        else:
            require(max(x + 14 - c, a - x - 33, y - 9 - d, b - y - 9) >= 18, "foreign metal")
            if b < y + 9 and d > y - 9:
                require(max(x + 14 - c, a - x - 33) >= 36, "facing end")
    return key


def check_stack(ops, x, y):
    # Coincident metal alone cannot distinguish duplicate cuts from a stack.
    for layer, via, v in (("M1", "VIA12", y), ("M2", "VIA23", y), ("M2", "VIA23", y + 36)):
        require(sum(ops[i - 2] == ("path", layer, "ROUTED", None)
                    and ops[i - 1][:3] == ("pt", x, v)
                    and ops[i][:3] == ("via", via, True)
                    for i in range(2, len(ops))) == 1, "wrong M2 via stack")


def edit(ops, site):
    layer = site["layer"]
    require(layer in ("M2", "M4"), "unsupported layer")
    if layer == "M2":
        check_stack(ops, site["x"], site["y"])
    indices = [i for i in range(2, len(ops))
               if ops[i] == ("rect", *site["old"])
               and ops[i - 1][:3] == ("pt", site["x"], site["y"])
               and ops[i - 2] == ("path", layer, "ROUTED", None)]
    require(len(indices) == 1, "missing or ambiguous route patch")
    i = indices[0]
    require(i + 1 == len(ops) or ops[i + 1][0] == "path", "compound landing")
    return ops[:i] + [("rect", *site["new"])] + ops[i + 1:]


def baseline(base, site):
    truth, raw = evidence(base)
    check = validate_m2 if site["layer"] == "M2" else validate
    target = check(site, truth, read(base / "landing_geometry.json")["markers"])
    require(raw[target] == 1, "raw target count")
    return target, raw


def prepare(base, out, site):
    baseline(base, site)
    require(not out.resolve().is_relative_to(base.resolve()), "trial must be outside baseline")
    out.mkdir()
    (out / "DO_NOT_COUNT").touch()
    import odb
    from band_wire_combine import encode

    db = odb.dbDatabase.create()
    source = base / "6_final.odb"
    odb.read_db(db, str(source))
    block = db.getChip().getBlock()
    net = block.findNet(site["net"])
    require(block.getDbUnitsPerMicron() == 1000, "wrong database units")
    pins = 3 if site["layer"] == "M2" else 2
    require(net and str(net.getSigType()) == "SIGNAL" and not net.getBTerms()
            and len(net.getITerms()) == pins, "unexpected internal signal terminals")
    ops = edit(wire_ops(odb, net), site)
    expected = state(net, ops)
    encode(odb, block, db.getTech(), net, [ops])
    target = out / "6_final.odb"
    odb.write_db(db, str(target))
    check = odb.dbDatabase.create()
    odb.read_db(check, str(target))
    actual = check.getChip().getBlock().findNet(site["net"])
    require(actual and state(actual, wire_ops(odb, actual)) == expected, "wire or terminals changed on readback")
    require(sha(source) == site["sha"], "source changed")
    receipt = dict(site=site, helper=sha(Path(__file__)), candidate=sha(target), expected=expected)
    (out / "trial.json").write_text(json.dumps(receipt, indent=1))


def verify(base, out):
    receipt = read(out / "trial.json")
    target, raw = baseline(base, receipt["site"])
    truth, new = evidence(out)
    digest = truth["odb_sha256"]
    require(receipt["helper"] == sha(Path(__file__)) and receipt["candidate"] == digest
            and digest != receipt["site"]["sha"], "stale trial")
    require(not truth["real_candidates"] and not new[target] and not (new - raw), "DRC delta failed")
    for check in ("short", "pg"):
        row = read(out / (check + ".json"))
        native.successful(row)
        require(row.get("odb_sha256") == digest and row.get("verdict") == "PASS",
                "missing or failed fresh " + check)
        if check == "short":
            require(row.get("schema") == "opentallas.signoff_short_scan.v1"
                    and native.zero(row["shorts"]) and native.zero(row["short_pairs"]) and row["first"] == []
                    and native.zero(row["macro_pin_landing"]["open_on_suspect"])
                    and native.zero(row["macro_pin_contact"]["open_no_contact"]), "inconsistent short check")
            require(row.get("scanner_version") == 3 and row.get("tool_sha256") ==
                    sha(Path(__file__).with_name("odb_short_scan.py")), "stale short scanner")
        else:
            native.check_supplies(row)
            require(row.get("schema") == "opentallas.pg_connectivity.v1"
                    and native.zero(row["rc"]) and row["tcl_verdict"] == "PASS" and row["errors"] == []
                    and row["tcl_reasons"] == [] and row["unconnected_instances"] == []
                    and row["unconnected_nodes"] == [] and all(native.zero(row[k]) for k in (
                        "open_macro_supply_iterms", "open_stdcell_supply_iterms", "open_after", "macros_without_supply_pin",
                        "unconnected_instance_messages", "unconnected_node_messages")),
                    "inconsistent PG check")
            require(row.get("blocking") is False and row.get("tcl_sha256") ==
                    sha(Path(__file__).with_name("pg_connectivity.tcl")), "stale or blocking PG check")
    print("Private", receipt["site"]["layer"], "tip delta verified", digest, sum(raw.values()), sum(new.values()))


if __name__ == "__main__":
    layers = [layer for layer in ("M4", "M2") if layer + "_SITE" in os.environ]
    if layers:
        require(len(layers) == 1, "choose one template")
        layer = layers[0]
        site = read(Path(os.environ[layer + "_SITE"]))
        require(site["layer"] == layer, "wrong template for entry point")
        prepare(Path(os.environ[layer + "_BASE"]), Path(os.environ[layer + "_OUT"]), site)
    else:
        verify(Path(sys.argv[1]), Path(sys.argv[2]))
