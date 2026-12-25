"""WELDED-PIN guard of the internal hold ECO (TOOLFIX 12-24).  Pure judge (welded_pins), the verdict/summary of the run
(hold_eco_internal_run.welded_check) and the database part on a real toy design under OpenROAD (skipped without openroad / tech lef)."""
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import welded_pins as W  # noqa: E402
import hold_eco_internal_run as R  # noqa: E402

OPENROAD = shutil.which("openroad")
TECH = os.path.expanduser("~/.local/opentallas-pdk-asap7-platform/asap7/lef/asap7_tech_1x_201209.lef")


def pin(inst, name, net, *shapes):
    return {"inst": inst, "pin": name, "net": net, "shapes": [(l, tuple(r)) for l, r in shapes]}


def run_judge(cand, *others):
    return W.judge([cand], [cand] + list(others))


C = pin("u_c", "r_err_a", "n1", ("M4", (925344, 1034988, 925476, 1035012)))


def test_gap_zero_is_welded():
    r = run_judge(C, pin("u_ha", "oerr", "n1", ("M4", (925476, 1034988, 925560, 1035012))))
    assert r["welded_pins"] == 1 and r["too_close_pairs"] == 0
    t = r["welded"][0]["touching"][0]
    assert t["partner"]["owner"] == "u_ha" and t["partner"]["pin"] == "oerr" and t["cand_shape"]["layer"] == "M4"


def test_overlap_and_corner_touch_are_welded():
    assert run_judge(C, pin("o", "p", "n", ("M4", (925400, 1034990, 925600, 1035000))))["welded_pins"] == 1
    assert run_judge(C, pin("o", "p", "n", ("M4", (925476, 1035012, 925600, 1035100))))["welded_pins"] == 1


def test_gap_one_nm_is_not_welded_and_is_too_close_below_the_layer_minimum():
    r = run_judge(C, pin("u_ha", "oerr", "n1", ("M4", (925477, 1034988, 925560, 1035012))))
    assert r["welded_pins"] == 0 and r["too_close_pairs"] == 1
    tc = r["too_close"][0]
    assert tc["gap_nm"] == 1 and tc["min_nm"] > 1


def test_gap_at_or_above_the_minimum_is_neither():
    from pin_gap_rules import min_gap_nm
    g = min_gap_nm("M4", "x")
    r = run_judge(C, pin("o", "p", "n", ("M4", (925476 + g, 1034988, 925600 + g, 1035012))))
    assert r["welded_pins"] == 0 and r["too_close_pairs"] == 0


def test_other_layer_is_not_welded():
    assert run_judge(C, pin("o", "p", "n", ("M5", (925476, 1034988, 925560, 1035012))))["welded_pins"] == 0


def test_same_net_after_the_eco_is_not_welded():
    """the partner is on the net the candidate sits on after the ECO (its hold_int label): no short"""
    label = W.post_label(C, {(C["inst"], C["pin"])})
    assert label.startswith("hold_int")
    r = run_judge(C, pin("o", "p", label, ("M4", (925476, 1034988, 925560, 1035012))))
    assert r["welded_pins"] == 0 and r["too_close_pairs"] == 0
    # the same partner on its original net, equal to the candidate's net BEFORE the ECO, is still welded: the candidate moves away
    assert run_judge(C, pin("o", "p", "n1", ("M4", (925476, 1034988, 925560, 1035012))))["welded_pins"] == 1


def test_die_port_touching_is_welded_and_named():
    r = run_judge(C, pin(None, "ad_o[3]", "n1", ("M4", (925476, 1034000, 925900, 1035012))))
    assert r["welded_pins"] == 1 and r["welded"][0]["touching"][0]["partner"]["owner"] == "<die port>"


def test_l_shaped_bounding_boxes_touch_but_real_shapes_apart_is_not_welded():
    ell = pin("u_a", "o", "n2", ("M4", (0, 0, 200, 24)), ("M4", (0, 0, 24, 400)))      # bbox (0,0,200,400)
    c = pin("u_b", "c", "n3", ("M4", (100, 200, 200, 224)))                            # inside that bbox, 176 nm / 76 nm from both arms
    assert W.judge([c], [c, ell])["welded_pins"] == 0
    c2 = pin("u_b", "c", "n3", ("M4", (24, 200, 100, 224)))                            # touches the vertical arm
    assert W.judge([c2], [c2, ell])["welded_pins"] == 1


def test_pins_of_the_same_instance_are_not_judged():
    assert run_judge(C, pin("u_c", "other", "n9", ("M4", (925476, 1034988, 925560, 1035012))))["welded_pins"] == 0


def test_two_candidates_welded_to_each_other_move_to_two_nets():
    a = pin("u_a", "o", "n", ("M4", (0, 0, 100, 24)))
    b = pin("u_b", "c", "n", ("M4", (100, 0, 200, 24)))
    r = W.judge([a, b], [a, b])
    assert r["welded_pins"] == 2 and r["welded_pairs"] == 2


def test_summary_line_and_exit_code(tmp_path):
    p = tmp_path / "welded.json"
    ends = [pin("u_c%d" % i, "r", "n%d" % i, ("M4", (100 * i, 0, 100 * i + 50, 24))) for i in range(35)]
    part = [pin("u_h%d" % i, "o", "n%d" % i, ("M4", (100 * i + 50, 0, 100 * i + 80, 24))) for i in range(35)]
    rep = W.judge(ends, ends + part)
    p.write_text(json.dumps(rep))
    code, why, _ = R.welded_check(p, 0)
    assert code == 4 and "welded 35 " in why and why.startswith("welded 35")
    p.write_text(json.dumps(W.judge(ends, ends)))
    assert R.welded_check(p, 0)[:2] == (0, "welded 0")


def test_a_check_that_did_not_run_is_a_refusal_not_a_pass(tmp_path):
    assert R.welded_check(tmp_path / "missing.json", 0)[0] == 3
    p = tmp_path / "w.json"
    p.write_text(json.dumps(W.judge([], [])))
    assert R.welded_check(p, 137)[0] == 3


def test_runner_checks_before_it_inserts_and_refuses_with_the_summary():
    src = (HERE / "hold_eco_internal_run.py").read_text()
    a, b = src.index("welded_check(out / \"ins\" / \"welded.json\""), src.index("ins_rc = run(insert_cmd(")
    assert a < b
    seg = src[a:b]
    assert "return finish(wcode" in seg and "if custom is None:" in src[src.index("WELDED-PIN guard") - 200:a]


# ---- real OpenROAD toy design ---------------------------------------------------------------------------------------------------------

BUILD = r'''
import json, os, odb, utl
spec = json.load(open(os.environ["SPEC"]))
db = odb.dbDatabase.create(); log = utl.Logger(); db.setLogger(log); odb.read_lef(db, os.environ["TECH"]); tech = db.getTech()
lib = odb.dbLib.create(db, "toy", tech, ",")
try: chip = odb.dbChip.create(db, tech, "top")      # asap7lock-ot6 image: (db, tech, name)
except TypeError: chip = odb.dbChip.create(db)       # asap7lock image (OpenROAD v2.0-17598): (db) only
blk = odb.dbBlock.create(chip, "top")
for name, m in spec["masters"].items():
    ma = odb.dbMaster.create(lib, name); ma.setType("BLOCK"); ma.setWidth(m["w"]); ma.setHeight(m["h"])
    for pn, shapes in m["pins"].items():
        mt = odb.dbMTerm.create(ma, pn, "INPUT", "SIGNAL"); mp = odb.dbMPin.create(mt)
        for l, x0, y0, x1, y1 in shapes:
            odb.dbBox.create(mp, tech.findLayer(l), x0, y0, x1, y1)
    ma.setFrozen()
nets = {}
def net(n):
    if n not in nets: nets[n] = odb.dbNet.create(blk, n)
    return nets[n]
for name, master, x, y, ori in spec["insts"]:
    i = odb.dbInst.create(blk, lib.findMaster(master), name); i.setOrient(ori); i.setLocation(x, y); i.setPlacementStatus("PLACED")
for n, pins in spec["nets"].items():
    for p in pins:
        inst, pn = p.split("/"); blk.findInst(inst).findITerm(pn).connect(net(n))
for bt in spec.get("bterms", []):
    b = odb.dbBTerm.create(net(bt["net"]), bt["name"]); bp = odb.dbBPin.create(b); odb.dbBox.create(bp, tech.findLayer(bt["layer"]), *bt["rect"])
odb.write_db(db, os.environ["OUT"])
'''


def toy(tmp_path, spec, plan):
    env = dict(os.environ, TECH=TECH, SPEC=str(tmp_path / "spec.json"), OUT=str(tmp_path / "in.odb"))
    (tmp_path / "spec.json").write_text(json.dumps(spec))
    (tmp_path / "mk.py").write_text(BUILD)
    p = subprocess.run([OPENROAD, "-python", "-no_init", "-exit", str(tmp_path / "mk.py")], env=env, capture_output=True, text=True, timeout=300)
    assert (tmp_path / "in.odb").is_file(), p.stdout + p.stderr
    (tmp_path / "plan.tsv").write_text(plan)
    return tmp_path / "in.odb"


def check(tmp_path):
    env = dict(os.environ, ODB=str(tmp_path / "in.odb"), PLAN=str(tmp_path / "plan.tsv"), REPORT=str(tmp_path / "rep.json"), TOOLDIR=str(HERE))
    p = subprocess.run([OPENROAD, "-python", "-no_init", "-exit", str(HERE / "welded_pins_odb.py")], env=env, capture_output=True, text=True, timeout=300)
    assert (tmp_path / "rep.json").is_file(), p.stdout + p.stderr
    return json.loads((tmp_path / "rep.json").read_text()), p.stdout


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def masters(**extra):
    m = {"MA": dict(w=400, h=400, pins={"o": [["M4", 0, 0, 100, 24]]}),
         "MB": dict(w=400, h=400, pins={"c": [["M4", 0, 0, 100, 24]]}),
         "MB5": dict(w=400, h=400, pins={"c": [["M5", 0, 0, 100, 24]]}),
         "ML": dict(w=400, h=400, pins={"o": [["M4", 0, 0, 200, 24], ["M4", 0, 0, 24, 300]]}),
         "MI": dict(w=400, h=400, pins={"c": [["M4", 100, 200, 140, 224]]})}
    m.update(extra)
    return m


needs = pytest.mark.skipif(not (OPENROAD and os.path.exists(TECH)), reason="no openroad / tech lef")


def spec_two(master_b="MB", bx=1100, by=0, ori="R0"):
    return {"masters": masters(), "insts": [["ua", "MA", 1000, 0, "R0"], ["ub", master_b, bx, by, ori]], "nets": {"n1": ["ua/o", "ub/c"]}}


@needs
def test_real_gap_zero_refused_gap_one_not_and_db_untouched(tmp_path):
    odb_path = toy(tmp_path, spec_two(), "ub/c\t1\n")
    before = sha(odb_path)
    rep, out = check(tmp_path)
    assert rep["welded_pins"] == 1 and "welded 1 " in out and rep["candidates"] == 1
    t = rep["welded"][0]["touching"][0]
    assert (t["partner"]["owner"], t["partner"]["pin"], t["partner"]["layer"], t["partner"]["rect"]) == ("ua", "o", "M4", [1000, 0, 1100, 24])
    assert t["cand_shape"]["rect"] == [1100, 0, 1200, 24]
    assert sha(odb_path) == before                                   # nothing inserted / written
    assert R.welded_check(tmp_path / "rep.json", 0)[0] == 4
    d = tmp_path / "g1"
    d.mkdir()
    toy(d, spec_two(bx=1101), "ub/c\t1\n")
    rep, _ = check(d)
    assert rep["welded_pins"] == 0 and rep["too_close_pairs"] == 1 and rep["too_close"][0]["gap_nm"] == 1


@needs
def test_real_other_layer_not_welded(tmp_path):
    toy(tmp_path, spec_two("MB5"), "ub/c\t1\n")
    assert check(tmp_path)[0]["welded_pins"] == 0


@needs
def test_real_orientation_is_applied(tmp_path):
    """ub (400 x 400) rotated R180 at (1300,100): its pin lands at x 1600..1700, y 476..500; uc ends at x 1600 on the same y"""
    s = spec_two("MB", 1300, 100, "R180")
    s["masters"]["MC"] = dict(w=100, h=24, pins={"o": [["M4", 0, 0, 100, 24]]})
    s["insts"].append(["uc", "MC", 1500, 476, "R0"])
    s["nets"] = {"n1": ["uc/o", "ub/c"]}
    toy(tmp_path, s, "ub/c\t1\n")
    rep, _ = check(tmp_path)
    t = rep["welded"][0]["touching"][0]
    assert rep["welded_pins"] == 1 and t["cand_shape"]["rect"] == [1600, 476, 1700, 500] and t["partner"]["owner"] == "uc"


@needs
def test_real_die_port_touching_is_welded(tmp_path):
    s = {"masters": masters(), "insts": [["ub", "MB", 1100, 0, "R0"]], "nets": {"n1": ["ub/c"]},
         "bterms": [{"name": "pad_o", "net": "n1", "layer": "M4", "rect": [1200, 0, 1300, 24]}]}
    toy(tmp_path, s, "ub/c\t1\n")
    rep, _ = check(tmp_path)
    assert rep["welded_pins"] == 1 and rep["welded"][0]["touching"][0]["partner"] == {"owner": "<die port>", "pin": "pad_o", "net": "n1", "layer": "M4", "rect": [1200, 0, 1300, 24]}


@needs
def test_real_l_shape_bbox_touch_but_shapes_apart_is_not_welded(tmp_path):
    """ML's L (arms along x and y) has bbox 0..200 x 0..300; MI's pin (100..140, 200..224) sits inside that bbox, apart from both arms"""
    s = {"masters": masters(), "insts": [["ua", "ML", 1000, 0, "R0"], ["ub", "MI", 1000, 0, "R0"]], "nets": {"n1": ["ua/o"], "n2": ["ub/c"]}}
    toy(tmp_path, s, "ub/c\t1\n")
    assert check(tmp_path)[0]["welded_pins"] == 0


@needs
def test_real_out_rows_and_unresolved_pins_are_reported_not_judged(tmp_path):
    toy(tmp_path, spec_two(), "out:ad_o[0]\t3\nnope/c\t1\nub/c\t1\n")
    rep, _ = check(tmp_path)
    assert rep["candidates"] == 1 and rep["unresolved"] == ["nope/c"] and rep["welded_pins"] == 1
