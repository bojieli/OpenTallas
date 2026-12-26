"""PWR-IN-KIT 12-25: the preflight that run_kit.sh runs inside the kit finds a kit with a core that has no supply: WARN by default, a stop with OT_KIT_FINDING_STOP=1 (gunit__t1: five of 22 cores)."""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_preflight as KP  # noqa: E402
import test_pg_precheck as T  # noqa: E402

FIND = dict(type="t", macro="u_m", master="ot_blk_x", net="VDD/VSS", reason="no tile M6 strap reaches the pins at this placement; no macro grid")


@pytest.fixture
def in_kit(monkeypatch):
    """as in the kit: pg_precheck is not there"""
    monkeypatch.setitem(sys.modules, "pg_precheck", None)


def receipt(d, *finds):
    (Path(d)/"pg_macro_reach.json").write_text(json.dumps(dict(findings=list(finds))))


def make(tmp_path, **k):
    return T.kit(tmp_path, "ot_blk_x", T.lef("ot_blk_x", **k))


@pytest.fixture(autouse=True)
def stops(monkeypatch):
    """the tests judge the finding; what it does without the switch is at the end of the file"""
    monkeypatch.setenv("OT_KIT_FINDING_STOP", "1")


def test_one_core_without_supply_stops_the_kit(tmp_path, in_kit):
    k = make(tmp_path)
    receipt(k, FIND)
    issues, _ = KP.pwr_precheck(k)
    assert len(issues) == 1 and "UNPOWERED macro=u_m" in issues[0]


def test_all_cores_supplied_passes(tmp_path, in_kit):
    k = make(tmp_path)
    receipt(k)
    assert KP.pwr_precheck(k) == ([], [])


def test_measured_receipt_stops(tmp_path, in_kit):
    k = make(tmp_path)
    receipt(k)
    (k/"pg_macro_reach_floorplan.json").write_text(json.dumps(dict(unconnected=[dict(inst="u_m", pin="VDD", net="VDD", unconnected=2, pin_shapes=2)])))
    assert len(KP.pwr_precheck(k)[0]) == 1


def test_measured_after_placement_stops(tmp_path, in_kit):
    k = make(tmp_path)
    receipt(k)
    (k/"pg_macro_reach_place.json").write_text(json.dumps(dict(unconnected=[dict(inst="u_m", pin="VSS", net="VSS", unconnected=1, pin_shapes=2)])))
    assert len(KP.pwr_precheck(k)[0]) == 1


def test_missing_lef_is_no_proof_of_nothing_to_power(tmp_path, in_kit):
    k = make(tmp_path)
    receipt(k, dict(FIND, master="ot_not_staged"))
    assert len(KP.pwr_precheck(k)[0]) == 1


def tree_says_pass(tmp_path, monkeypatch):
    k = make(tmp_path)
    receipt(k)
    assert KP.pwr_precheck(k)[0] == [] and json.loads((k/KP.PWR_FILE).read_text())["verdict"] == "PASS"
    monkeypatch.setitem(sys.modules, "pg_precheck", None)
    rec = {}
    assert KP.pwr_precheck(k, record=rec) == ([], []) and rec["verdict"] == "PASS"
    return k


def test_a_later_measurement_beats_the_trees_pass(tmp_path, monkeypatch):
    k = tree_says_pass(tmp_path, monkeypatch)
    (k/"pg_macro_reach_floorplan.json").write_text(json.dumps(dict(unconnected=[dict(inst="u_m", pin="VDD", net="VDD", unconnected=2, pin_shapes=2)])))
    assert len(KP.pwr_precheck(k)[0]) == 1


@pytest.mark.parametrize("name", ["macros/ot_blk_x.lef", "config.mk", "pg_macro_jog.tcl"])
def test_the_trees_pass_ends_with_a_changed_input(tmp_path, monkeypatch, name):
    k = tree_says_pass(tmp_path, monkeypatch)
    (k/"pg_macro_reach.json").unlink()                      # nothing else to read: the kit must say so instead of passing on the old verdict
    inputs = json.loads((k/KP.PWR_FILE).read_text())
    del inputs["inputs"]["pg_macro_reach.json"]
    (k/KP.PWR_FILE).write_text(json.dumps(inputs))
    assert KP.pwr_precheck(k) == ([], [])                   # control: still valid
    with open(k/name, "a") as f:
        f.write("# changed\n")
    assert "NOT checked" in KP.pwr_precheck(k)[1][0]


def test_fail_without_a_name_stops(tmp_path, monkeypatch):
    k = tree_says_pass(tmp_path, monkeypatch)
    r = json.loads((k/KP.PWR_FILE).read_text())
    (k/KP.PWR_FILE).write_text(json.dumps(dict(r, verdict="FAIL")))
    assert len(KP.pwr_precheck(k)[0]) == 1


def test_accept_works_in_the_trees_full_check(tmp_path, monkeypatch):
    k = make(tmp_path)
    receipt(k, FIND)
    monkeypatch.setenv("OT_PWR_ACCEPT", "u_m")
    assert KP.pwr_precheck(k)[0] == [] and (k/"DO_NOT_COUNT").is_file()


def test_master_without_supply_pins_has_nothing_to_power(tmp_path, in_kit):
    k = make(tmp_path, pins=False)
    receipt(k, FIND)
    assert KP.pwr_precheck(k)[0] == []


def test_no_receipt_is_said_not_checked(tmp_path, in_kit):
    rec = {}
    issues, notes = KP.pwr_precheck(make(tmp_path), record=rec)
    assert issues == [] and "NOT checked" in notes[0] and rec["verdict"] == "NOT_RUN"


def test_the_trees_verdict_reaches_the_kit(tmp_path, monkeypatch):
    k = T.kit(tmp_path, "ot_blk_x", T.lef("ot_blk_x"), pdn=T.PDN_TOP)          # no macro grid: only the full check sees it
    assert len(KP.pwr_precheck(k)[0]) == 1
    monkeypatch.setitem(sys.modules, "pg_precheck", None)
    assert len(KP.pwr_precheck(k)[0]) == 1
    (k/"pdn.tcl").write_text(T.PDN_TOP + T.GRID)                               # repaired since: the old verdict no longer holds
    assert KP.pwr_precheck(k)[0] == []


def test_a_repaired_kit_is_not_held_by_the_old_verdict(tmp_path, monkeypatch):
    k = make(tmp_path)
    receipt(k, FIND)
    assert KP.pwr_precheck(k)[0]
    receipt(k)
    monkeypatch.setitem(sys.modules, "pg_precheck", None)
    assert KP.pwr_precheck(k)[0] == []


def test_accept_takes_named_cores_only_and_marks_the_kit(tmp_path, in_kit, monkeypatch):
    k = make(tmp_path)
    receipt(k, FIND, dict(FIND, macro="u_n"))
    monkeypatch.setenv("OT_PWR_ACCEPT", "u_m")
    assert len(KP.pwr_precheck(k)[0]) == 2 and not (k/"DO_NOT_COUNT").exists()
    monkeypatch.setenv("OT_PWR_ACCEPT", "u_m,u_x")
    assert any("names u_x" in t for t in KP.pwr_precheck(k)[0])
    monkeypatch.setenv("OT_PWR_ACCEPT", "u_m,u_n,u_x")
    assert KP.pwr_precheck(k)[0] and not (k/"DO_NOT_COUNT").exists()
    monkeypatch.setenv("OT_PWR_ACCEPT", "u_m,u_n")
    assert KP.pwr_precheck(k)[0] == [] and "never export" in (k/"DO_NOT_COUNT").read_text()


def test_the_real_program_in_a_kit_folder_ends_red(tmp_path):
    k = make(tmp_path)
    receipt(k, FIND)
    from signoff import copy_signoff_bundle
    copy_signoff_bundle(k, extra=("kit_preflight.py", "kit_define_parity.py", "legacy_gate.py", "core_clock_band.py", "core_clock_comp.py"))
    assert not (k/"pg_precheck.py").exists()
    env = {a: b for a, b in os.environ.items() if a not in ("PYTHONPATH", "OT_PWR_PRECHECK", "OT_PWR_ACCEPT")}
    r = subprocess.run([sys.executable, "-B", "-I", str(k/"kit_preflight.py"), str(k), "--out", str(k/"o.json")], capture_output=True, text=True, env=env)
    assert r.returncode != 0
    assert "pwr_precheck: PWR-PRECHECK UNPOWERED macro=u_m" in r.stdout + r.stderr, (r.stdout + r.stderr)[-800:]


def test_the_default_warns_and_goes_on(tmp_path, in_kit, monkeypatch, capsys):
    """OWNER 11-13: kit preflight findings are advisory"""
    monkeypatch.delenv("OT_KIT_FINDING_STOP")
    k, rec = make(tmp_path), {}
    receipt(k, FIND)
    assert KP.pwr_precheck(k, record=rec)[0] == []
    assert len(rec["warnings"]) == 1 and rec["verdict"] == "FAIL"
    out = capsys.readouterr().out
    assert "KIT_PREFLIGHT WARN pwr_precheck: PWR-PRECHECK UNPOWERED" in out and "OT_KIT_FINDING_STOP=1 makes them stop it" in out
