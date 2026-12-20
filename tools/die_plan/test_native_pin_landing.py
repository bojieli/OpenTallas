"""Native via eligibility and post-route checks. All dimensions are nm."""
import collections
import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import native_pin_landing as n  # noqa: E402

SITE = dict(sha="a" * 64, net="data", instance="u1", master="AND3x1_ASAP7_75t_R",
            pin="Y", via="VIA12", x=297, y=117, marker="279 94 288 106")
PIN = [288, 76, 306, 201]


@pytest.mark.parametrize("master", ["AND3x1_ASAP7_75t_R", "OR3x1_ASAP7_75t_R"])
@pytest.mark.parametrize("gap,box", [("279 94 288 106", [-9, -37, 9, 11]),
                                     ("279 128 288 140", [-9, -11, 9, 37])])
def test_y(master, gap, box):
    site = dict(SITE, marker=gap, master=master)
    assert n.eligible(site, n.VIA12, [PIN]) == dict(n.VIA12, M1=box)


@pytest.mark.parametrize("marker,box", [("852 126 859 144", [-70, -9, 14, 9]),
                                        ("887 162 895 180", [-14, -9, 48, 9])])
def test_reset(marker, box):
    site = dict(SITE, master="DFFASRHQNx1_ASAP7_75t_R", pin="RESETN", via="VIA23",
                x=873, y=153, marker=marker)
    assert n.eligible(site, n.VIA23, [[632, 144, 1067, 162]]) == dict(n.VIA23, M2=box)


@pytest.mark.parametrize("change", [dict(pin="A"), dict(master="INVx1_ASAP7_75t_R"),
                                    dict(via="VIA23"), dict(marker="279 94 288 105"),
                                    dict(x=297.5), dict(via_boxes=n.VIA12)])
def test_wrong_target(change):
    with pytest.raises(ValueError):
        n.eligible(dict(SITE, **change), n.VIA12, [PIN])


def test_no_new_metal_or_cut_change():
    with pytest.raises(ValueError, match="escapes"):
        n.eligible(SITE, n.VIA12, [[288, 81, 306, 201]])
    with pytest.raises(ValueError, match="source via"):
        n.eligible(SITE, dict(n.VIA12, V1=[-9, -9, 10, 9]), [PIN])


def test_exactly_one_standalone_via():
    ops = [("path", "M1", "ROUTED", None), ("pt", 297, 117, 8), ("via", "VIA12", True, 9)]
    assert n.replace(ops, SITE, "trial") == ops[:2] + [("via", "trial", False, 9)]
    for bad in [[], ops * 2, ops + [("rect", 0, 0, 5, 6)], ops[:-1]]:
        with pytest.raises(ValueError):
            n.replace(bad, SITE, "trial")


def test_postcheck_requires_real_target_and_no_new_markers():
    m = n.marker(SITE)
    row = dict(verdict="REAL-CANDIDATE", rule="Metal Spacing", layer="M1", box=list(m), nets=["data"])
    raw = collections.Counter({("Metal Spacing", "M1", m, ("net:data",)): 1})
    before = dict(odb_sha256=SITE["sha"], real_candidates=1, real_first=[row])
    after = dict(odb_sha256="b" * 64, real_candidates=0)
    empty = collections.Counter()
    n.check_delta([SITE], (before, raw), (after, empty))
    for sites in [[], [SITE, SITE], [dict(SITE, sha="old")], [dict(SITE, net="wrong")]]:
        with pytest.raises(ValueError):
            n.check_delta(sites, (before, raw), (after, empty))
    for bad in [(after, raw), (before, empty), (dict(after, real_candidates=1), empty),
                (after, collections.Counter({("Short", "M1", m, ("net:x",)): 1}))]:
        with pytest.raises(ValueError):
            n.check_delta([SITE], (before, raw), bad)
    with pytest.raises(ValueError, match="classified real"):
        n.check_delta([SITE], (dict(before, real_first=[]), raw), (after, empty))


def test_directory_postcheck_and_immutable_output(tmp_path):
    base, out = tmp_path / "original", tmp_path / "candidate"
    root = Path(n.__file__).parent
    for d, count in ((base, 1), (out, 0)):
        d.mkdir()
        (d / "6_final.odb").write_bytes(d.name.encode())
        raw = ("violation type: Metal Spacing\n srcs: net:data\n"
               " bbox = (0.279, 0.094) - (0.288, 0.106) on Layer M1\n")
        (d / "raw.rpt").write_text(raw if count else "")
        geo = hashlib.sha256(b"".join((root / name).read_bytes()
                                     for name in ("drc_truth_geo.py", "drc_truth_def.py"))).hexdigest()
        marks = n.raw_report((d / "raw.rpt").read_text())
        for m in marks:
            m["near"] = []
        digest = n.sha(d / "6_final.odb")
        witness = dict(markers=marks, odb_sha256=digest, raw_sha256=n.sha(d / "raw.rpt"))
        truth = dict(n.drc_truth.classify(marks), schema=n.drc_truth.SCHEMA, odb_sha256=digest,
                     geo_sha256=geo, tool_sha256=n.sha(root / "drc_truth.py"))
        (d / "landing_geometry.json").write_text(json.dumps(witness))
        (d / "truth.json").write_text(json.dumps(truth))
    site = dict(SITE, sha=n.sha(base / "6_final.odb"))
    with pytest.raises(ValueError, match="outside baseline"):
        n.prepare(base, base / "subdir", [site])
    with pytest.raises(FileExistsError):
        n.prepare(base, out, [site])
    digest = n.sha(out / "6_final.odb")
    receipt = dict(sites=[site], helper=n.sha(Path(n.__file__)), candidate=digest)
    (out / "trial.json").write_text(json.dumps(receipt))
    rails = {name: dict(type=kind, sshapes=5, bterms=1, iterms=8, psm=dict(mode="bterm", rc=0))
             for name, kind in (("VDD", "POWER"), ("VSS", "GROUND"))}
    coverage = {name: dict(pin_rects=10, pins=10, pieces=9, untouched=0, partial_pins=0, unreached_pieces=0)
                for name in rails}
    pg = dict(schema="opentallas.pg_connectivity.v1", rc=0, tcl_verdict="PASS", errors=[], tcl_reasons=[],
              open_macro_supply_iterms=0, open_stdcell_supply_iterms=0, open_after=0,
              unconnected_instances=[], unconnected_nodes=[], unconnected_instance_messages=0,
              unconnected_node_messages=0, nets=rails, macros_without_supply_pin=0,
              pin_coverage=dict(checked=True, miswired_count=0, miswired=[], untouched_pins=0,
                                unreached_pieces=0, nets=coverage),
              odb_sha256=digest, tcl_sha256=n.sha(root / "pg_connectivity.tcl"), blocking=False, verdict="PASS")
    short = dict(schema="opentallas.signoff_short_scan.v1", shorts=0, short_pairs=0, first=[],
                 macro_pin_landing=dict(open_on_suspect=0), macro_pin_contact=dict(open_no_contact=0),
                 odb_sha256=digest, scanner_version=3, verdict="PASS",
                 tool_sha256=n.sha(root / "odb_short_scan.py"))
    for edits in (dict(pins=0, pieces=0, pin_rects=0), dict(pieces=7), dict(pieces=11), dict(pin_rects=9)):
        bad = dict(coverage, VDD=dict(coverage["VDD"], **edits))
        with pytest.raises(ValueError):
            n.check_supplies(dict(pg, pin_coverage=dict(pg["pin_coverage"], nets=bad)))
    with pytest.raises(ValueError):
        n.check_supplies(dict(pg, pin_coverage=dict(pg["pin_coverage"], nets={})))
    for q, r in (("short", short), ("pg", pg)):
        (out / (q + ".json")).write_text(json.dumps(r))
    n.verify(base, out)
    for q, r, change in (("truth", truth, dict(error="scan failed")),
                         ("truth", truth, dict(class_a=-1, class_b=1)),
                         ("truth", truth, dict(real_candidates=False)),
                         ("truth", truth, dict(by_rule={"bogus": 1})),
                         ("truth", truth, dict(real_first=[{"box": [1, 2, 3, 4]}])),
                         ("landing_geometry", witness, dict(raw_sha256="old")),
                         ("short", short, dict(shorts=12)),
                         ("short", short, dict(short_pairs=1)),
                         ("short", short, dict(scanner_version=2)),
                         ("pg", pg, dict(rc=1)),
                         ("pg", pg, dict(nets={"VDD": rails["VDD"]})),
                         ("pg", pg, dict(nets={"VSS": rails["VSS"]})),
                         ("pg", pg, dict(macros_without_supply_pin=1)),
                         ("pg", pg, dict(nets=dict(rails, VDD=dict(rails["VDD"], iterms=0)))),
                         ("pg", pg, dict(nets=dict(rails, VDD=dict(rails["VDD"], bterms=0)))),
                         ("pg", pg, dict(nets=dict(rails, VDD=dict(rails["VDD"], psm=dict(mode=None, rc=0))))),
                         ("pg", pg, dict(nets=dict(rails, VSS=dict(rails["VSS"], sshapes=0)))),
                         ("pg", pg, dict(nets=dict(rails, VDD=dict(rails["VDD"], psm=None)))),
                         ("pg", pg, dict(errors=["open"])),
                         ("pg", pg, dict(open_after=1)),
                         ("short", short, dict(odb_sha256=site["sha"])),
                         ("pg", pg, dict(blocking=True)),
                         ("pg", pg, dict(tcl_sha256="old")),
                         ("pg", pg, dict(verdict="FAIL"))):
        f = out / (q + ".json")
        f.write_text(json.dumps(dict(r, **change)))
        with pytest.raises(ValueError):
            n.verify(base, out)
        f.write_text(json.dumps(r))
    (out / "raw.rpt").write_text("error: no report available")
    with pytest.raises(ValueError, match="invalid raw"):
        n.verify(base, out)
    (out / "raw.rpt").write_text("")
    (out / "6_final.odb").write_bytes(b"changed")
    with pytest.raises(ValueError, match="wrong DRC database"):
        n.verify(base, out)
