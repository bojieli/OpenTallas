"""synthetic block database test of pin_gap_odb.py (needs `openroad` with python and an asap7 tech lef; skipped otherwise)"""
import glob
import json
import os
import shutil
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
OPENROAD = os.environ.get("OPENROAD_BIN") or shutil.which("openroad")
TECH = os.environ.get("ASAP7_TECH_LEF") or next(iter(glob.glob(os.path.expanduser("~/.local/opentallas-pdk-asap7-platform/asap7/lef/asap7_tech_1x_201209.lef"))), None)
pytestmark = pytest.mark.skipif(not (OPENROAD and TECH and os.path.exists(TECH)), reason="no openroad / asap7 tech lef")

MK = r'''
import odb, os, sys, utl
db = odb.dbDatabase.create(); db.setLogger(utl.Logger()); odb.read_lef(db, os.environ["TECH"]); tech = db.getTech()
blk = odb.dbBlock.create(odb.dbChip.create(db), "top")
M7 = tech.findLayer("M7"); M8 = tech.findLayer("M8")
def pin(name, rect):
    n = odb.dbNet.create(blk, name); bt = odb.dbBTerm.create(n, name); bp = odb.dbBPin.create(bt)
    odb.dbBox.create(bp, M7, *rect); bp.setPlacementStatus("FIRM"); return n
r = pin("R", [1000, 0, 1032, 432]); c = pin("C", [1040, -100, 1072, 900])
w = odb.dbWire.create(r); e = odb.dbWireEncoder(); e.begin(w); e.newPath(M8, "ROUTED"); e.addPoint(900, 200); e.addPoint(1016, 200); e.addTechVia(tech.findVia("VIA78")); e.end()
w = odb.dbWire.create(c); e = odb.dbWireEncoder(); e.begin(w); e.newPath(M7, "ROUTED"); e.addPoint(1056, 784); e.addPoint(1056, 1200); e.end()
lib = odb.dbLib.create(db, "lib", tech, "/"); ms = odb.dbMaster.create(lib, "MST"); ms.setWidth(1000); ms.setHeight(1000); ms.setType("CORE")
mt = odb.dbMTerm.create(ms, "A", "INPUT", "SIGNAL"); mp = odb.dbMPin.create(mt); odb.dbBox.create(mp, M7, 0, 0, 32, 32); ms.setFrozen()
inst = odb.dbInst.create(blk, ms, "u1"); inst.setLocation(5000, 6000); inst.setPlacementStatus("PLACED")
inst.findITerm("A").connect(c)
odb.dbObstruction.create(blk, M7, 3000, 3000, 3100, 3100)
if os.environ.get("SECOND") == "1":
    for name, r in (("R2", [5000, 0, 5032, 432]), ("C2", [5040, 0, 5072, 900])):
        n2 = odb.dbNet.create(blk, name); b2 = odb.dbBTerm.create(n2, name); q = odb.dbBPin.create(b2); odb.dbBox.create(q, M7, *r); q.setPlacementStatus("FIRM")
    w2 = odb.dbWire.create(n2); e2 = odb.dbWireEncoder(); e2.begin(w2); e2.newPath(M7, "ROUTED"); e2.addPoint(5056, 784); e2.addPoint(5056, 1200); e2.end()
if os.environ.get("THIRD") == "1":
    n3 = odb.dbNet.create(blk, "R3"); b3 = odb.dbBTerm.create(n3, "R3"); q3 = odb.dbBPin.create(b3); odb.dbBox.create(q3, M7, 1080, 0, 1112, 432); q3.setPlacementStatus("FIRM")
if os.environ.get("AP") == "1":
    ap = odb.dbAccessPoint.create(c.getBTerms()[0].getBPins()[0]); ap.setPoint(odb.Point(1056, 700)); ap.setLayer(M7)
if os.environ.get("NDR") == "1":
    rule = odb.dbTechNonDefaultRule.create(blk, "wide"); lr = odb.dbTechLayerRule.create(rule, M7); lr.setWidth(64); c.setNonDefaultRule(rule)
if os.environ.get("MULTI") == "1":
    bt = c.getBTerms()[0]; bp2 = odb.dbBPin.create(bt); odb.dbBox.create(bp2, (M7 if os.environ.get("SAMELAYER") == "1" else M8), 1040, 2000, 1072, 2300); bp2.setPlacementStatus("FIRM")
odb.write_db(db, os.environ["OUT"])
'''


def run(tmp, script, env):
    e = dict(os.environ, **env)
    p = subprocess.run([OPENROAD, "-python", "-no_init", "-exit", script], env=e, capture_output=True, text=True, timeout=300)
    return p


def make(tmp, **kw):
    s = tmp / "mk.py"
    s.write_text(MK)
    out = tmp / "in.odb"
    p = run(tmp, str(s), dict(TECH=TECH, OUT=str(out), **kw))
    assert out.exists(), p.stdout + p.stderr
    return out


def repair(tmp, odb_in, nets="R,C", **kw):
    rep = tmp / "rep.json"
    env = dict(ODB=str(odb_in), OUT_ODB=str(tmp / "out.odb"), REPORT=str(rep), NETS=nets, TOOLDIR=HERE, **kw)
    p = run(tmp, os.path.join(HERE, "pin_gap_odb.py"), env)
    return p, json.loads(rep.read_text()) if rep.exists() else None


def test_repair_changes_exactly_one_bpin_box(tmp_path):
    odb_in = make(tmp_path)
    p, rep = repair(tmp_path, odb_in)
    assert p.returncode == 0, p.stdout + p.stderr
    assert rep["verdict"] == "ONLY_ONE_BPIN_BOX_CHANGED" and rep["other_categories_equal"]
    assert rep["edit"]["net"] == "C" and rep["edit"]["edge"] == "B" and rep["edit"]["new"] == [1040, 472, 1072, 900]
    assert rep["pins_removed"] == [["M7", "C", 1040, -100, 1072, 900]] and len(rep["pins_added"]) == 1
    assert (tmp_path / "out.odb").exists() and odb_in.exists()


def test_dry_run_writes_no_database(tmp_path):
    p, rep = repair(tmp_path, make(tmp_path), DRY="1")
    assert p.returncode == 0 and rep["edit"]["new"][1] == 472
    assert not (tmp_path / "out.odb").exists()


def test_refusal_writes_no_database(tmp_path):
    p, rep = repair(tmp_path, make(tmp_path), OPTS=json.dumps({"max_shift": 1}))
    assert p.returncode == 3 and "shift" in rep["refused"] and not (tmp_path / "out.odb").exists()


def test_unknown_net_stops(tmp_path):
    p, rep = repair(tmp_path, make(tmp_path), nets="R,NOPE")
    assert p.returncode == 2 and not (tmp_path / "out.odb").exists()


def test_wire_width_comes_from_the_net_rule(tmp_path):
    p, rep = repair(tmp_path, make(tmp_path, NDR="1"), DRY="1")
    assert p.returncode == 0, p.stdout + p.stderr
    m = rep["ctx"]["metal"]["C"][0]
    assert m[2] - m[0] == 64          # NDR width 64 on M7, not the layer default 32


def test_several_bpins_on_one_bterm_keep_their_grouping(tmp_path):
    p, rep = repair(tmp_path, make(tmp_path, MULTI="1"))
    assert p.returncode == 0, p.stdout + p.stderr
    assert rep["bpin_grouping_as_expected"] and rep["verdict"] == "ONLY_ONE_BPIN_BOX_CHANGED"


def test_no_output_file_unless_comparison_is_clean(tmp_path):
    odb_in = make(tmp_path)
    p, rep = repair(tmp_path, odb_in, FORCE_BAD_COMPARE="1")
    assert p.returncode == 4 and rep["verdict"] == "DIFF_NOT_CLEAN"
    assert not (tmp_path / "out.odb").exists() and not (tmp_path / "out.odb.tmp").exists()


def test_two_pin_boxes_of_one_net_on_the_layer_stop(tmp_path):
    p, rep = repair(tmp_path, make(tmp_path, MULTI="1", SAMELAYER="1"))
    assert p.returncode == 2 and "need exactly 1" in p.stdout and not (tmp_path / "out.odb").exists()


def test_access_points_of_the_edited_bpin_refuse_unless_allowed(tmp_path):
    odb_in = make(tmp_path, AP="1")
    p, rep = repair(tmp_path, odb_in)
    assert p.returncode == 3 and "access point" in rep["refused"] and rep["access_points_of_edited_bpins_dropped"] == [{"net": "C", "point": [1056, 700], "layer": "M7"}]
    assert not (tmp_path / "out.odb").exists()
    p, rep = repair(tmp_path, odb_in, ALLOW_AP_DROP="1")
    assert p.returncode == 0, p.stdout + p.stderr
    assert rep["verdict"] == "ONLY_ONE_BPIN_BOX_CHANGED_APS_DROPPED:1" and rep["access_points_after"] == 0


def test_two_pairs_of_one_database_one_new_database(tmp_path):
    p, rep = repair(tmp_path, make(tmp_path, SECOND="1"), nets="R,C;R2,C2")
    assert p.returncode == 0, p.stdout + p.stderr
    assert rep["verdict"] == "ONLY_2_BPIN_BOXES_CHANGED" and rep["pins_as_expected"] and len(rep["edits"]) == 2
    assert {e["net"] for e in rep["edits"]} == {"C", "C2"} and (tmp_path / "out.odb").exists()


def test_edited_database_is_freed_before_the_reload():
    """PR-REVIEW-3 / PIN-GAP 12-22: two loaded 1-2 GB databases at once segfaulted write_db at 16 GB; the edited one is destroyed after the
    write and before the reload.  Source-order guard (the run itself is covered by the other tests)."""
    src = open(os.path.join(HERE, "pin_gap_odb.py")).read()
    w, d, r = src.index("odb.write_db(db, tmp)"), src.index("odb.dbDatabase.destroy(db)"), src.index("db2, blk2 = load(tmp)")
    assert w < d < r


def test_logger_is_kept_alive_not_a_temporary():
    """PIN-GAP 12-22: db.setLogger(utl.Logger()) left the logger to the garbage collector; write_db of a 1.7 GB database then segfaulted in
    pushScope (unedited read+write crashed too; a kept logger or the Tcl write works).  Source guard."""
    src = open(os.path.join(HERE, "pin_gap_odb.py")).read()
    assert "setLogger(utl.Logger())" not in src and "setLogger(LOGGER)" in src and "\nLOGGER = utl.Logger()" in src


def test_a_pin_in_two_pairs_is_chained(tmp_path):
    """C has R on its left and R3 on its right, both at 8 nm.  Pair 1 (R,C) trims C's bottom to clear R (R carries the via pad); that edit also clears R3
    (R3 is below).  Pair 2 (C,R3) must be planned on the ALREADY trimmed C and refuse 'already clean'.  Without the chain update (cur[net] = new)
    pair 2 is planned on the original C, yields a second edit whose old box is not in the database, and the run is not that refusal."""
    p, rep = repair(tmp_path, make(tmp_path, THIRD="1"), nets="R,C;C,R3")
    assert p.returncode == 3, p.stdout + p.stderr
    assert "already clean" in rep["refused"] and len(rep["edits_planned_before_refusal"]) == 1, rep.get("refused")
    assert rep["edits_planned_before_refusal"][0]["net"] == "C" and not (tmp_path / "out.odb").exists()


def test_pins_as_expected_turns_false_when_an_expected_box_is_wrong(tmp_path):
    """the expected-state comparison must be able to fail: FORCE_BAD_PINS shifts one expected box, the run must report DIFF_NOT_CLEAN and write nothing."""
    p, rep = repair(tmp_path, make(tmp_path), FORCE_BAD_PINS="1")
    assert rep is not None and rep["pins_as_expected"] is False and rep["verdict"] == "DIFF_NOT_CLEAN"
    assert not (tmp_path / "out.odb").exists()
