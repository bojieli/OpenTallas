"""HOLD-SETUP-RESERVE 12-25: the setup margin and the pad floor of the kit config.mk reach the hold build before global route; one setting turns both on for it alone."""
import shutil
import subprocess
from pathlib import Path

import pytest

import kit_flags
import pregrt_ff_hold as PG

ON = {"clock": {"pregrt_ff_hold": True}}
HAND = PG.TAIL[PG.TAIL.index("proc pg_h2_args"):PG.TAIL.index("proc pg_repair_hold")]
PAD_ENV = (Path(PG.__file__).with_name("hold_pad.tcl")).read_text().split("proc ot_hp_env", 1)[1].split("\n")[0]
SHOW = '\nputs "ARGS [pg_h2_args] FLOOR [ot_hp_env OT_HOLD_PAD_SETUP_FLOOR 0.0] ENV [info exists ::env(OT_HOLD_PAD_SETUP_FLOOR)][info exists ::env(OT_HOLD_TWOSCENE)]"\n'
R = "export OT_PREGRT_HOLD_SETUP_RESERVE = "


def run(tmp_path, cfg, env=None, two=1, rc=0):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    if cfg is not None:
        (tmp_path / "config.mk").write_text(cfg)
    (tmp_path / "t.tcl").write_text(f"set pg_two {two}\nproc ot_hp_env{PAD_ENV}\n" + HAND + SHOW)
    r = subprocess.run(["tclsh", str(tmp_path / "t.tcl")], capture_output=True, text=True, env={"PATH": "/usr/bin:/bin", **(env or {})})
    assert r.returncode == rc, r.stdout + r.stderr
    return r.stdout.splitlines()


@pytest.mark.parametrize("cfg", [None, "", "export OT_HOLD2_SETUP_TOL_PS = 1\n# OT_PREGRT_HOLD_SETUP_RESERVE is off\n", R + "0\n"])
def test_without_a_setting_nothing_changes(tmp_path, cfg):
    assert run(tmp_path, cfg) == ["ARGS  FLOOR 0.0 ENV 00"]


def test_the_reserve_turns_on_margin_and_floor(tmp_path):
    out = run(tmp_path, R + "60\n")
    assert "OT_PREGRT_FF_HOLD two-scene hold arm: -setup_margin 60" in out and out[-1] == "ARGS -setup_margin 60 FLOOR 60 ENV 11"
    # the reserve wins over a two-scene switch and values that are there for the step after global route
    assert run(tmp_path, R + "60\nexport OT_HOLD_TWOSCENE = 0\nexport OT_HOLD2_SETUP_MARGIN = 5\n")[-1] == "ARGS -setup_margin 60 FLOOR 60 ENV 11"


def test_margin_and_floor_arrive_from_config_mk(tmp_path):
    assert run(tmp_path, "export OT_HOLD_TWOSCENE = 1\nexport OT_HOLD2_SETUP_MARGIN = 60\n")[-1] == "ARGS -setup_margin 60 FLOOR 0.0 ENV 00"
    assert run(tmp_path, "export OT_HOLD_PAD_SETUP_FLOOR = -12.5\n")[-1] == "ARGS  FLOOR -12.5 ENV 10"
    assert run(tmp_path, "export OT_HOLD2_SETUP_MARGIN = 60\n")[-1] == "ARGS  FLOOR 0.0 ENV 00"      # a margin alone does not turn the arm on


def test_the_environment_wins_and_an_empty_one_does_not(tmp_path):
    cfg = "export OT_HOLD_TWOSCENE = 1\nexport OT_HOLD2_SETUP_MARGIN = 60\nexport OT_HOLD_PAD_SETUP_FLOOR = 40\n"
    assert run(tmp_path, cfg, {"OT_HOLD2_SETUP_MARGIN": "7", "OT_HOLD_PAD_SETUP_FLOOR": ""})[-1] == "ARGS -setup_margin 7 FLOOR 40 ENV 10"


@pytest.mark.parametrize("cfg", [R + "sixty\n", R + "-5\n", R + "\n", R + "60 70\n", "OT_PREGRT_HOLD_SETUP_RESERVE = 60\n", "export OT_HOLD2_SETUP_MARGIN = x\n", "export OT_HOLD_PAD_SETUP_FLOOR=\n"])
def test_a_setting_that_cannot_be_used_stops_the_kit(tmp_path, cfg):
    out = run(tmp_path, cfg, rc=200)
    assert out[-1].startswith("OT_PREGRT_FF_HOLD SETUP-RESERVE STOP") and "FALLBACK" not in out[-1]


def test_the_reserve_needs_the_tt_scene(tmp_path):
    assert "TLIBS" in run(tmp_path, R + "60\n", two=0, rc=200)[-1]


def test_generator_lines(monkeypatch, capsys):
    base = PG.config_lines(ON)
    assert not any("RESERVE" in x or "FLOOR" in x or "CORE_LAUNCH" in x for x in base)
    monkeypatch.setenv("OT_PREGRT_HOLD_SETUP_RESERVE", "60")
    monkeypatch.setenv("OT_PREGRT_HOLD_CORE_LAUNCH", "1")
    got = PG.config_lines(ON)
    assert set(got) - set(base) == {"export OT_PREGRT_HOLD_SETUP_RESERVE = 60", "export OT_PREGRT_HOLD_CORE_LAUNCH = 1"} and not any("TWOSCENE" in x for x in got)
    assert PG.config_lines({}) == [] and "no effect" in capsys.readouterr().err
    monkeypatch.setenv("OT_HOLD_PAD_SETUP_FLOOR", "20")
    with pytest.raises(ValueError, match="beside it"):
        PG.config_lines(ON)
    monkeypatch.delenv("OT_PREGRT_HOLD_SETUP_RESERVE")
    assert "export OT_HOLD_PAD_SETUP_FLOOR = 20" in PG.config_lines(ON)
    monkeypatch.setenv("OT_PREGRT_HOLD_CORE_LAUNCH", "0")
    assert "export OT_PREGRT_HOLD_CORE_LAUNCH = 1" not in PG.config_lines(ON)


@pytest.mark.parametrize("k,v", [("OT_PREGRT_HOLD_SETUP_RESERVE", x) for x in ("-1", "x", "nan", "inf", "6 0")] + [("OT_PREGRT_HOLD_CORE_LAUNCH", x) for x in ("2", "yes")] + [("OT_HOLD_PAD_SETUP_FLOOR", "x")])
def test_generator_refuses_a_bad_value(monkeypatch, k, v):
    monkeypatch.setenv(k, v)
    with pytest.raises(ValueError):
        PG.config_lines(ON)


def test_the_block_runs_after_the_library_choice_and_before_the_first_repair():
    text = PG.READ2 + PG.tail_text()
    assert text.index("set pg_two [expr") < text.index("set pg_h2n [pg_h2_num OT_PREGRT_HOLD_SETUP_RESERVE 0]") < text.index("[pg_repair_hold $tag") < text.index("[pg_repair_hold $pg_tag")


def test_registered_for_generation_and_resume():
    resume = (Path(PG.__file__).resolve().parents[1] / "autopilot" / "kit_resume.py").read_text()
    for k in ("OT_PREGRT_HOLD_SETUP_RESERVE", "OT_HOLD_PAD_SETUP_FLOOR", "OT_PREGRT_HOLD_CORE_LAUNCH"):
        assert k in kit_flags.KIT_FLAGS and f'"{k}": "cts"' in resume
