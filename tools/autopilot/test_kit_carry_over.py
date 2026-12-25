"""CARRY-OVER 12-25 (COORD, HEAD-REBUILD hd_lep0N): stages up to CTS may be carried into a kit with new constraints only with named hashes and a passed check on exactly that database."""
import json
import os
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "die_plan"))
import kit_resume as KR  # noqa: E402
import signoff  # noqa: E402
from test_kit_resume_auto import T0, edit, kit, put  # noqa: E402

ORDER = "COORD 12-25, only port delays changed"
B = "run/results/asap7/dp_x/base/"


def setup(tmp, **check):
    old = kit(tmp / "old", "cts")
    put(old / "rtl/a.sv", T0, "module a; endmodule\n")
    put(old / "constraint.sdc", T0, "set_input_delay 1\n")
    new = tmp / "new"
    shutil.copytree(old, new, copy_function=shutil.copy2)
    edit(new / "constraint.sdc", T0 + 5000)
    log = tmp / "FF.log"
    log.write_text("hold 0\n")
    sha = KR._sha_full
    corner = {"setup_wns_ps": 12.0, "hold_wns_ps": 1.5, "setup_ends": 0, "hold_ends": 0}
    c = {"pass": True, "db_sha256": sha(new / (B + "4_cts.odb")), "cts_sdc_sha256": sha(new / (B + "4_cts.sdc")), "sdc_sha256": sha(new / "constraint.sdc"),
         "tt": dict(corner), "ff": dict(corner), "port_groups": {"i": 3.0}, "logs": [{"path": str(log), "sha256": sha(log)}], **check}
    (tmp / "CHECK.json").write_text(json.dumps(c))
    return old, new, str(tmp / "CHECK.json")


def start(k, goal="route"):
    r = KR.auto_write(str(k), goal)
    return r and r["start"]


def test_without_the_record_the_changed_constraints_repeat_everything(tmp_path):
    _old, new, _c = setup(tmp_path)
    assert start(new) is None


def test_the_ordered_carry_over_starts_at_grt_and_says_so(tmp_path):
    old, new, c = setup(tmp_path)
    rec = KR.carry_over_make(str(new), str(old), ORDER, c)
    assert rec["changed_inputs"] == ["constraint.sdc"]
    r = KR.auto_write(str(new), "route")
    assert r["start"] == "grt" and r["reused_steps"] == ["synth", "floorplan", "place", "cts"] and ORDER in r["why"] and "constraint.sdc" in r["why"]
    assert start(new) == "grt"                                           # a second start
    so = signoff.put_carry_over({}, str(new))["carry_over"]
    assert so["order"] == ORDER and so["changed_inputs"] == ["constraint.sdc"] and so["cts_odb_sha256"] == rec["stages"]["4_cts.odb"]


def test_after_the_global_route_the_ordinary_plan_goes_on(tmp_path):
    old, new, c = setup(tmp_path)
    KR.carry_over_make(str(new), str(old), ORDER, c)
    assert start(new) == "grt"
    for n in KR.STEP_OUT["grt"]:
        put(new / (B + n), T0 + 9000)
    for n in KR.STEP_LOGS["grt"]:
        put(new / "run/logs/asap7/dp_x/base" / n, T0 + 9000, "all good\n")
    assert start(new) == "route"


@pytest.mark.parametrize("what", [B + "3_place.odb", B + "4_cts.odb", B + "4_cts.sdc", "constraint.sdc", "rtl/a.sv", "config.mk", "../CHECK.json"])
def test_anything_changed_afterwards_ends_the_exception(tmp_path, what, capsys):
    old, new, c = setup(tmp_path)
    KR.carry_over_make(str(new), str(old), ORDER, c)
    p = new / what
    p.write_text(p.read_text() + " ")
    assert start(new) != "grt" and "CARRY_REFUSED" in capsys.readouterr().err


@pytest.mark.parametrize("name", ["new_hook.tcl"])
def test_an_added_input_ends_it_too(tmp_path, name):
    old, new, c = setup(tmp_path)
    KR.carry_over_make(str(new), str(old), ORDER, c)
    (new / name).write_text("puts x\n")
    assert start(new) != "grt"


F = {"setup_wns_ps": 1, "hold_wns_ps": 1, "setup_ends": 0, "hold_ends": 0}


@pytest.mark.parametrize("check, text", [({"pass": False}, "pass: true"), ({"pass": "yes"}, "pass: true"), ({"db_sha256": "0" * 64}, "db_sha256"), ({"cts_sdc_sha256": "0" * 64}, "cts_sdc_sha256"),
                                         ({"sdc_sha256": "0" * 64}, "sdc_sha256"), ({"ff": dict(F, hold_ends=2)}, "2 failing hold ends"), ({"tt": {}}, "tt.setup_wns_ps"),
                                         ({"port_groups": {}}, "port_groups"), ({"logs": []}, "logs")])
def test_a_missing_or_failed_check_is_refused(tmp_path, check, text):
    old, new, c = setup(tmp_path, **check)
    with pytest.raises(ValueError, match=text):
        KR.carry_over_make(str(new), str(old), ORDER, c)
    assert not (new / KR.CARRY_FILE).exists()


def test_a_changed_log_changed_rtl_or_no_order_is_refused(tmp_path):
    old, new, c = setup(tmp_path)
    with pytest.raises(ValueError, match="who ordered it"):
        KR.carry_over_make(str(new), str(old), "ok", c)
    (tmp_path / "FF.log").write_text("other\n")
    with pytest.raises(ValueError, match="another content"):
        KR.carry_over_make(str(new), str(old), ORDER, c)
    (new / "rtl/a.sv").write_text("module b; endmodule\n")
    with pytest.raises(ValueError, match="RTL of the two kits differs: rtl/a.sv"):
        KR.carry_over_make(str(new), str(old), ORDER, c)


def recheck(tmp, new):
    c = json.loads((tmp / "CHECK.json").read_text())
    c.update(db_sha256=KR._sha_full(new / (B + "4_cts.odb")), cts_sdc_sha256=KR._sha_full(new / (B + "4_cts.sdc")))
    (tmp / "CHECK.json").write_text(json.dumps(c))


@pytest.mark.parametrize("n", ["1_synth.odb", "2_floorplan.odb", "3_place.odb"])
def test_a_stage_that_is_not_the_sources_is_refused(tmp_path, n):
    old, new, c = setup(tmp_path)
    (old / (B + n)).write_text("of another kit")
    with pytest.raises(ValueError, match=f"stage file {n} is not the one of --src"):
        KR.carry_over_make(str(new), str(old), ORDER, c)


@pytest.mark.parametrize("n", ["4_cts.odb", "4_cts.sdc"])
def test_another_clock_tree_needs_its_own_check_and_is_disclosed(tmp_path, n):
    old, new, c = setup(tmp_path)
    assert KR.carry_over_make(str(new), str(old), ORDER, c)["cts_differs_from_source"] == {}
    assert "note" not in signoff.put_carry_over({}, str(new))["carry_over"]
    was = KR._sha_full(new / (B + n))
    (new / (B + n)).write_text("hold step repeated")
    with pytest.raises(ValueError, match="made on another file"):
        KR.carry_over_make(str(new), str(old), ORDER, c)
    recheck(tmp_path, new)
    KR.carry_over_make(str(new), str(old), ORDER, c)
    so = signoff.put_carry_over({}, str(new))["carry_over"]
    assert so["cts_differs_from_source"] == {n: {"kit": KR._sha_full(new / (B + n)), "source": was}} and "NOT the source kit's" in so["note"]


def test_the_kit_itself_is_no_source_not_even_through_a_link(tmp_path):
    _old, new, c = setup(tmp_path)
    (tmp_path / "link").symlink_to(new)
    for src in (new, tmp_path / "link", new / "../new"):
        with pytest.raises(ValueError, match="the kit itself"):
            KR.carry_over_make(str(new), str(src), ORDER, c)


def test_no_or_several_results_directories_are_refused(tmp_path):
    old, new, c = setup(tmp_path)
    for k in (new, old):
        shutil.copytree(k / B, k / "run/results/asap7/dp_y/base")
        with pytest.raises(ValueError, match=f"2 ORFS results dirs in {k}"):
            KR.carry_over_make(str(new), str(old), ORDER, c)
        shutil.rmtree(k / "run/results/asap7/dp_y")
    shutil.rmtree(old / "run")
    with pytest.raises(ValueError, match=f"0 ORFS results dirs in {old}"):
        KR.carry_over_make(str(new), str(old), ORDER, c)


def test_an_input_only_the_source_kit_has_is_named(tmp_path):
    old, new, c = setup(tmp_path)
    (old / "gone_hook.tcl").write_text("puts x\n")
    assert KR.carry_over_make(str(new), str(old), ORDER, c)["changed_inputs"] == ["constraint.sdc", "gone_hook.tcl"]


def test_a_failed_stage_is_not_carried(tmp_path):
    old, new, c = setup(tmp_path)
    KR.carry_over_make(str(new), str(old), ORDER, c)
    put(new / "run/logs/asap7/dp_x/base/4_1_cts.log", T0 + 450, "[ERROR CTS-0001] boom\n")
    assert start(new) != "grt"


def test_the_record_names_an_unreadable_file_and_is_silent_without_one(tmp_path):
    assert signoff.put_carry_over({}, str(tmp_path)) == {} and signoff.put_carry_over({}, None) == {}
    (tmp_path / "carry_over.json").write_text("{")
    assert "unreadable" in signoff.put_carry_over({}, str(tmp_path))["carry_over"]["error"]
    src = Path(signoff.__file__).read_text()
    assert src.count("put_carry_over(rec, disc.get(\"kit\"))") == 2
