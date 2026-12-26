"""TYPE_DEFINE_UNREAD: a switch that a plan sets and nothing reads stops the bind (OT_KV_PC_SLICEPIPE, 12-25)."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import type_define_effect as T


def _case(tmp, defines, body="module leaf(input a);\n`ifdef OT_READ\n wire x;\n`endif\n// `ifdef OT_COMMENT\nendmodule\n"):
    (tmp / "rtl").mkdir(exist_ok=True)
    (tmp / "rtl/leaf.sv").write_text(body)
    (tmp / "rtl/top.sv").write_text("module top; leaf u(.a(1'b0)); endmodule\n")
    ab = dict(top="top", defines=[])
    out = tmp / "o"
    out.mkdir(exist_ok=True)
    (out / "asbuilt_sources.json").write_text(json.dumps(dict(tops=[str(tmp / "rtl/top.sv")], full=[], lib=[str(tmp / "rtl/leaf.sv")])))
    return dict(partition_types=dict(t0=dict(verilog_defines=defines))), ab, out, tmp


def _codes(msgs):
    return [m.split()[0] + " " + m.split()[2] for m in msgs]


@pytest.mark.parametrize("mode", ["warn", "on", None])
@pytest.mark.parametrize("stage", ["1", "2", None])
def test_unread_switch_is_an_error_in_every_mode_and_stage(tmp_path, monkeypatch, mode, stage):
    for k, v in (("OT_BIND_TYPE_DEFINES", mode), ("OT_STAGE", stage)):
        monkeypatch.setenv(k, v) if v else monkeypatch.delenv(k, raising=False)
    err, warn = T.bind_check(*_case(tmp_path, ["OT_READ", "OT_ZZ_NOBODY=1", "OT_COMMENT"]))
    assert sorted(_codes(err)) == ["TYPE_DEFINE_UNREAD OT_COMMENT", "TYPE_DEFINE_UNREAD OT_ZZ_NOBODY"]
    assert not warn


@pytest.mark.parametrize("stage,harmless", [("1", "warning"), ("2", "error")])
def test_stage_1_waives_the_harmless_finding_only(tmp_path, monkeypatch, stage, harmless):
    monkeypatch.setenv("OT_BIND_TYPE_DEFINES", "on")
    monkeypatch.setenv("OT_STAGE", stage)
    err, warn = T.bind_check(*_case(tmp_path, ["OT_ZZ_NOBODY", "OT_DLY_CPL"]))
    assert "TYPE_DEFINE_UNREAD OT_ZZ_NOBODY" in _codes(err)
    assert "TYPE_DEFINE_NOEFFECT OT_DLY_CPL" in _codes(warn if harmless == "warning" else err)


@pytest.mark.parametrize("mode", ["warn", "on"])
def test_trial_bind_only_warns(tmp_path, monkeypatch, mode):
    monkeypatch.setenv("OT_BIND_TYPE_DEFINES", mode)
    err, warn = T.bind_check(*_case(tmp_path, ["OT_ZZ_NOBODY"]), trial=True)
    assert err == [] and _codes(warn) == ["TYPE_DEFINE_UNREAD OT_ZZ_NOBODY"]


def test_generator_switch_and_foreign_names_do_not_stop(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_BIND_TYPE_DEFINES", "warn")
    err, warn = T.bind_check(*_case(tmp_path, ["OT_DLY_CPL", "OT_ST_QNALT", "SYNTHESIS"]))
    assert err == [] and len(warn) == 3


def test_only_real_use_in_a_generator_counts_as_a_reader(tmp_path):
    n = "OT_ZZ_ONE"
    use = f'def f(d):\n    return "{n}" in d\n'
    for name in ("test_a.py", "adv_a.py", "rows_a.py", "kit_define_parity.py"):
        (tmp_path / name).write_text(use)
    (tmp_path / "gen_phys.py").write_text(f'"""{n} text"""\n# {n}\nX = "{n}_LONGER"\ndef g():\n    """{n}"""\n')
    assert T.tool_readers({n}, tmp_path) == {n: []}
    (tmp_path / "bind.py").write_text(use)
    assert T.tool_readers({n}, tmp_path) == {n: ["bind.py"]}


def test_the_generator_modules_exist():
    assert all((Path(T.__file__).resolve().parent / g).is_file() for g in T.GENERATORS)


def test_not_selected_copy_stops(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_BIND_TYPE_DEFINES", "warn")
    plan, ab, out, base = _case(tmp_path, ["OT_ZZ_OTHER"])
    (tmp_path / "rtl/leaf_other.sv").write_text("module leaf(input a);\n`ifdef OT_ZZ_OTHER\n`endif\nendmodule\n")
    err, _ = T.bind_check(plan, ab, out, base)
    assert len(err) == 1 and "NOT_SELECTED" in err[0]


def test_bind_passes_the_trial_flag():
    src = (Path(__file__).resolve().parent / "bind.py").read_text()
    assert "TDE.bind_check(raw, B.ab, out, B.base, trial=trial)" in src and "trial, fresh = _elab_trial(a), None" in src


def _plan_tool(tmp, defines, tooldir=None):
    plan, ab, _, base = _case(tmp, defines)
    (tmp / "p.json").write_text(json.dumps(plan))
    (tmp / "a.json").write_text(json.dumps(dict(ab, files=["rtl/top.sv", "rtl/leaf.sv"], rtl_roots=[])))
    here = Path(__file__).resolve().parent
    return subprocess.run([sys.executable, "-I", str(here / "plan_unread_switches.py"), str(tmp / "p.json"), str(tmp / "a.json"), str(base),
                           str(tooldir or here)], capture_output=True, text=True)


def test_plan_tool_passes_finds_and_checks_itself(tmp_path):
    r = _plan_tool(tmp_path, ["OT_READ", "OT_DLY_CPL"])
    assert r.returncode == 0 and "CONTROL planted switch reported" in r.stdout and "RESULT PASS" in r.stdout
    r = _plan_tool(tmp_path, ["OT_READ", "OT_ZZ_NOBODY"])
    assert r.returncode == 1 and "UNREAD OT_ZZ_NOBODY DEAD" in r.stdout and "['t0']" in r.stdout
    blind = tmp_path / "blind"                          # a rule that excuses everything must fail the control
    blind.mkdir()
    src = Path(T.__file__).read_text().replace('return [r for r in bad if not tools[r["define"]]]', "return []")
    assert src != Path(T.__file__).read_text()
    (blind / "type_define_effect.py").write_text(src)
    r = _plan_tool(tmp_path, ["OT_READ"], blind)
    assert r.returncode == 3 and "RESULT CONTROL FAILED" in r.stdout
