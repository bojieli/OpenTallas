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


def _generator_names():
    """every hold setting that gen_phys.py, the config_lines modules or kit_flags.py can put into a kit's config.mk"""
    import kit_flags
    names = set()
    for v in vars(kit_flags).values():
        if isinstance(v, dict):
            names |= {str(k) for k in v} | {str(x.get("config")) for x in v.values() if isinstance(x, dict)}
        elif isinstance(v, (set, frozenset, tuple, list)):
            names |= {str(x) for x in v}
    for f in ("gen_phys.py", "hold_margin_family.py", "pregrt_ff_hold.py"):
        names |= set(re.findall(r"export (OT_\w+)", (HERE / f).read_text()))
    # names a loop writes ("for _hk in (...): cfg.append(f'export {_hk} = ...')") stand as plain strings
    names |= set(re.findall(r"""["'](OT_\w+)["']""", (HERE / "gen_phys.py").read_text()))
    return sorted(n for n in names if re.match(r"OT_(HOLD|PREGRT_HOLD)", n))


# read at kit generation (they become other config.mk lines), never written there under their own name
GENERATION_ONLY = {"OT_PREGRT_HOLD_PORT_MARGIN_PS", "OT_PREGRT_HOLD_PORTS_SCOPE"}


def test_no_setting_the_generator_can_write_stops_the_step(tmp_path):
    names = _generator_names()
    assert {"OT_HOLD2_SETUP_TOL_PS", "OT_HOLD2_TNS_TOL_PS", "OT_HOLD_TWOSCENE", "OT_PREGRT_HOLD_R2R_MARGIN", "OT_HOLD_PAD_SETUP_FLOOR"} <= set(names)
    for n in names:
        if n not in GENERATION_ONLY:
            r = _run(tmp_path, f"export {n} = 1\n")
            assert r.returncode == 0 and "STOP" not in r.stdout, (n, r.stdout)


def test_a_setting_of_another_step_is_named_and_not_set(tmp_path):
    r = _run(tmp_path, "export OT_HOLD2_SETUP_TOL_PS = 3\n", "")
    assert "setting OT_HOLD2_SETUP_TOL_PS = 3 is for another step, not used here" in r.stdout


@pytest.mark.parametrize("rc,log,first,absent", [
    (200, "OT_PREGRT_FF_HOLD SETTINGS STOP config.mk names X = 1, which this step does not know: 4_cts.odb unchanged", "FAIL_POSTCTS OT_PREGRT_FF_HOLD SETTINGS STOP config.mk names X = 1", "tool died"),
    (200, "OT_PREGRT_FF_HOLD SETUP-RESERVE STOP why: 4_cts.odb unchanged", "FAIL_POSTCTS OT_PREGRT_FF_HOLD SETUP-RESERVE STOP why", "tool died"),
    (200, "nothing said", "FAIL_POSTCTS pregrt_ff_hold crashed rc 200", " STOP "),
    (139, "OT_PREGRT_FF_HOLD before", "FAIL_POSTCTS pregrt_ff_hold crashed rc 139", " STOP "),
])
def test_the_runner_shows_the_reason_of_a_deliberate_stop(tmp_path, rc, log, first, absent):
    src = (HERE / "gen_phys.py").read_text()
    a = src.index('if [ \\$pgrc = 200 ] && grep')
    b = src.index("elif [ \\$pgrc != 0 ]", a)
    code = src[a:b].replace('\\"', '"').replace("\\$", "$").replace("/work/", f"{tmp_path}/") + " fi; echo rc=$rc"
    (tmp_path / "pregrt_ff_hold.log").write_text(log + "\n")
    r = subprocess.run(["bash", "-c", f"rc=0; pgrc={rc}; {code}"], capture_output=True, text=True)
    fail = (tmp_path / "FAIL_POSTCTS").read_text()
    assert r.returncode == 0 and "rc=9" in r.stdout and not r.stderr, r.stderr
    assert fail.startswith(first) and absent not in fail and "(pregrt_ff_hold.log)" in fail, fail


def test_the_pad_says_its_scope_with_and_without_one():
    t = (HERE / "hold_pad.tcl").read_text()
    assert 'scope zlxt: scope_dropped' in t and 'scope none: every end below the margin' in t
