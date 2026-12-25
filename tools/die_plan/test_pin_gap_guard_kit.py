import os
import shutil
import subprocess
import sys

import pytest
import gen_phys as G

HERE = os.path.dirname(os.path.abspath(__file__))
OPENROAD = shutil.which("openroad")
TECH = os.path.expanduser("~/.local/opentallas-pdk-asap7-platform/asap7/lef/asap7_tech_1x_201209.lef")


def kit(tmp_path):
    (tmp_path / "config.mk").write_text("export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl\n")
    return tmp_path


def test_unset_is_a_no_op_and_writes_nothing(tmp_path):
    kd = kit(tmp_path)
    before = {p.name: p.read_bytes() for p in kd.iterdir()}
    assert G.install_pin_gap_guard(kd, "t", {}, env={}) is None
    assert G.install_pin_gap_guard(kd, "t", {"pin_gap_guard": False}, env={"OT_PIN_GAP_GUARD": "0"}) is None
    assert {p.name: p.read_bytes() for p in kd.iterdir()} == before


def test_full_generated_kit_is_byte_identical_when_unset(tmp_path, monkeypatch):
    """a real write_type_kit run: guard unset == the generator with the guard function removed"""
    from test_pad_keepout import _gen, _tree
    monkeypatch.delenv("OT_PIN_GAP_GUARD", raising=False)
    a = _tree(_gen(tmp_path / "a", "fa", {}))
    monkeypatch.setattr(G, "install_pin_gap_guard", lambda *a_, **k: None)
    b = _tree(_gen(tmp_path / "b", "fa", {}))
    assert a == b and "pin_gap_guard.tcl" not in a


def test_env_on_chains_the_kit_hook_and_stops(tmp_path):
    kd = kit(tmp_path)
    w, base, mode = G.install_pin_gap_guard(kd, "t", {}, env={"OT_PIN_GAP_GUARD": "1"})
    assert (w, base, mode) == ("pin_gap_gpl_pre.tcl", "/work/face_flops.tcl", "stop")
    text = (kd / w).read_text()
    assert "M7 {32 40}" in text and " stop\n" in text and text.rstrip().endswith("source /work/face_flops.tcl")
    assert (kd / "pin_gap_guard.tcl").exists()
    assert (kd / "config.mk").read_text().rstrip().endswith("override export PRE_GLOBAL_PLACE_TCL = /work/pin_gap_gpl_pre.tcl")


def test_plan_key_opts_in_and_waiver_only_reports(tmp_path):
    kd = kit(tmp_path)
    w, base, mode = G.install_pin_gap_guard(kd, "t", {"pin_gap_guard": True, "pin_gap_guard_waiver": "OWNER 12-22: signed die"}, env={})
    assert mode == "report" and "waiver: OWNER 12-22" in (kd / w).read_text()


def test_kit_without_pre_global_place_stops(tmp_path):
    (tmp_path / "config.mk").write_text("export X = 1\n")
    with pytest.raises(SystemExit, match="PRE_GLOBAL_PLACE_TCL"):
        G.install_pin_gap_guard(tmp_path, "t", {}, env={"OT_PIN_GAP_GUARD": "1"})


MK = r'''
import odb, os, utl
db = odb.dbDatabase.create(); db.setLogger(utl.Logger()); odb.read_lef(db, os.environ["TECH"]); tech = db.getTech()
blk = odb.dbBlock.create(odb.dbChip.create(db), "top"); M7 = tech.findLayer("M7")
for name, r in (("R", [1000, 0, 1080, 432]), ("C", [1088, 0, 1120, 900])):
    n = odb.dbNet.create(blk, name); bt = odb.dbBTerm.create(n, name); bp = odb.dbBPin.create(bt); odb.dbBox.create(bp, M7, *r)
odb.write_db(db, os.environ["OUT"])
'''


@pytest.mark.skipif(not (OPENROAD and os.path.exists(TECH)), reason="no openroad / tech lef")
def test_tcl_guard_names_both_pins_gap_and_rule_and_stops(tmp_path):
    (tmp_path / "mk.py").write_text(MK)
    env = dict(os.environ, TECH=TECH, OUT=str(tmp_path / "in.odb"))
    subprocess.run([OPENROAD, "-python", "-no_init", "-exit", str(tmp_path / "mk.py")], env=env, capture_output=True, text=True, timeout=300)
    rules = " ".join(f"{L} {{{x} {y}}}" for L, (x, y) in sorted(__import__("pin_gap_rules").RULES_NM.items()))
    (tmp_path / "g.tcl").write_text(
        f"read_db {tmp_path}/in.odb\nsource {HERE}/pin_gap_guard.tcl\n"
        f"if {{[catch {{ot_pin_gap_guard [dict create {rules}] stop}} msg]}} {{puts \"CAUGHT $msg\"}}\n"
        f"ot_pin_gap_guard [dict create {rules}] report\nputs DONE_REPORT\nexit\n")
    p = subprocess.run([OPENROAD, "-no_init", "-exit", str(tmp_path / "g.tcl")], capture_output=True, text=True, timeout=300)
    out = p.stdout + p.stderr
    assert "OT_PIN_GAP PAIR M7 pin R [1000 0 1080 432] and pin C [1088 0 1120 900]: x separation 8 nm, y separation -432 nm; rule: x >= 32 nm or y >= 40 nm" in out, out
    assert "CAUGHT OT_PIN_GAP: 1 different-net" in out and "DONE_REPORT" in out
