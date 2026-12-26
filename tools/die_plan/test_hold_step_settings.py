"""HOLD-SETTINGS 12-25: a hold setting that stands only in config.mk reaches the hold step, is printed, and an unknown one ends it."""
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pregrt_ff_hold as PG  # noqa: E402

TCLSH = shutil.which("tclsh")


def _run(tmp, config, env=""):
    t = PG.tail_text()
    code = t[t.index("proc ot_hp_settings {dir} {"):t.index("set pg_guard [expr")]
    names = "# " + " ".join(sorted(set(re.findall(r"OT_[A-Z0-9_]+", t))))          # the step's own text names its settings
    (tmp / "config.mk").write_text(config)
    f = tmp / "pregrt_ff_hold.tcl"
    f.write_text(f"{names}\n{env}\n{code}\nforeach k {{OT_HOLD_PAD_SCOPE OT_HOLD_SETUP_GUARD_PS}} {{ puts \"$k=<[expr {{[info exists ::env($k)] ? $::env($k) : {{}}}}]>\" }}\n")
    return subprocess.run([TCLSH, str(f)], capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})


pytestmark = pytest.mark.skipif(not TCLSH, reason="tclsh not installed")


def test_a_setting_only_in_the_kit_file_is_used_and_said(tmp_path):
    r = _run(tmp_path, "export OT_HOLD_PAD_SCOPE = zlxt\nexport OT_HOLD_SETUP_GUARD_PS ?= -20\n")
    assert r.returncode == 0, r.stderr
    assert "setting OT_HOLD_PAD_SCOPE = zlxt (config.mk)" in r.stdout
    assert "OT_HOLD_PAD_SCOPE=<zlxt>" in r.stdout and "OT_HOLD_SETUP_GUARD_PS=<-20>" in r.stdout


def test_the_environment_wins_and_a_difference_is_said(tmp_path):
    r = _run(tmp_path, "export OT_HOLD_SETUP_GUARD_PS = -42\n", "set ::env(OT_HOLD_SETUP_GUARD_PS) -10")
    assert "OT_HOLD_SETUP_GUARD_PS=<-10>" in r.stdout and "config.mk says -42" in r.stdout


def test_an_empty_variable_from_the_runner_does_not_hide_the_kit_value(tmp_path):
    r = _run(tmp_path, "export OT_HOLD_SETUP_GUARD_PS = -30\n", "set ::env(OT_HOLD_SETUP_GUARD_PS) {}")
    assert "OT_HOLD_SETUP_GUARD_PS=<-30>" in r.stdout


def test_a_setting_the_step_does_not_know_ends_it(tmp_path):
    r = _run(tmp_path, "export OT_HOLD_PAD_SCOPPE = zlxt\n")
    assert r.returncode == 200 and "SETTINGS STOP" in r.stdout and "OT_HOLD_PAD_SCOPPE" in r.stdout


def test_commented_and_absent_settings_change_nothing(tmp_path):
    r = _run(tmp_path, "# export OT_HOLD_PAD_SCOPE = zlxt\nexport OT_VCLK_TT = 250\n")
    assert r.returncode == 0 and "OT_HOLD_PAD_SCOPE=<>" in r.stdout and " setting " not in r.stdout


def test_every_setting_the_generator_can_write_is_known_to_the_step():
    src = (HERE / "pregrt_ff_hold.py").read_text() + (HERE / "gen_phys.py").read_text()
    written = {m for m in re.findall(r"export (OT_HOLD_PAD_\w+|OT_PREGRT_HOLD_\w+|OT_HOLD_SETUP_GUARD_PS|OT_HOLD_TWOSCENE|OT_HOLD2_\w+)", src)}
    t = PG.tail_text()
    assert written and not [w for w in written if not re.search(rf"\b{w}\b", t)], written


def test_the_pad_says_its_scope_with_and_without_one():
    t = (HERE / "hold_pad.tcl").read_text()
    assert 'scope zlxt: scope_dropped' in t and 'scope none: every end below the margin' in t
