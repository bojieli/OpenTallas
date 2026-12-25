"""LINT-JOIN 12-24: gen_lint's yosys elaboration is reused from OT_RTL_LINT_CACHE when RTL, defines, params, liberties, image and driver tcl are identical."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_gen_lint as GL
import rtl_lint


def mkkit(root, body="module demo; endmodule\n"):
    kit = root / "kit"
    (kit / "rtl").mkdir(parents=True, exist_ok=True)
    (kit / "config.mk").write_text("export DESIGN_NAME = demo\nexport VERILOG_FILES = /work/rtl/demo.sv\n")
    (kit / "rtl" / "demo.sv").write_text(body)
    return kit


@pytest.fixture
def env(tmp_path, monkeypatch):
    cache = tmp_path / "cache"
    cache.mkdir()
    monkeypatch.setenv(rtl_lint.CACHE_ENV, str(cache))
    monkeypatch.setattr(GL, "_image_id", lambda image: "sha256:img1")
    calls = []
    state = {"rc": 0, "check": ""}

    def fake_docker(kd, image, mem_gb):
        calls.append(kd)
        (kd / "gen_lint_yosys.log").write_text("log\n")
        (kd / "gen_lint_check.log").write_text(state["check"])
        (kd / "gen_lint_mem.tsv").write_text("demo/m\t8\t16\n")
        (kd / "gen_lint_hier.json").write_text("{}")
        return state["rc"]            # a failing run may still leave its files behind
    monkeypatch.setattr(GL, "_gl_docker", fake_docker)

    class E:
        pass
    e = E()
    e.cache, e.calls, e.state = cache, calls, state
    return e


def test_second_identical_elaboration_is_reused_in_another_kit(env, tmp_path):
    a = mkkit(tmp_path / "a")
    r1 = GL._run_yosys(a, "img", 8, None)
    (tmp_path / "b").mkdir()
    b = mkkit(tmp_path / "b")
    r2 = GL._run_yosys(b, "img", 8, None)
    assert r1 == r2 == ([], [("demo/m", 8, 16)], 0)
    assert len(env.calls) == 1, "second kit must not start yosys"
    assert (b / "gen_lint_hier.json").read_text() == "{}"


def test_one_changed_byte_of_rtl_runs_again(env, tmp_path):
    a = mkkit(tmp_path / "a")
    GL._run_yosys(a, "img", 8, None)
    (a / "rtl" / "demo.sv").write_text("module demo; wire x; endmodule\n")
    GL._run_yosys(a, "img", 8, None)
    assert len(env.calls) == 2


def test_another_image_runs_again(env, tmp_path, monkeypatch):
    a = mkkit(tmp_path / "a")
    GL._run_yosys(a, "img", 8, None)
    monkeypatch.setattr(GL, "_image_id", lambda image: "sha256:img2")
    GL._run_yosys(a, "img", 8, None)
    assert len(env.calls) == 2


def test_a_failed_run_is_never_stored(env, tmp_path):
    a = mkkit(tmp_path / "a")
    env.state["rc"] = 1
    GL._run_yosys(a, "img", 8, None)
    env.state["rc"] = 0
    GL._run_yosys(a, "img", 8, None)
    assert len(env.calls) == 2


def test_a_run_with_check_problems_is_not_stored(env, tmp_path):
    a = mkkit(tmp_path / "a")
    env.state["check"] = "Warning: found and reported 1 problems.\n"
    GL._run_yosys(a, "img", 8, None)
    GL._run_yosys(a, "img", 8, None)
    assert len(env.calls) == 2


def test_empty_env_turns_the_cache_off(env, tmp_path, monkeypatch):
    monkeypatch.setenv(rtl_lint.CACHE_ENV, "")
    a = mkkit(tmp_path / "a")
    GL._run_yosys(a, "img", 8, None)
    GL._run_yosys(a, "img", 8, None)
    assert len(env.calls) == 2


def test_a_damaged_entry_is_a_miss(env, tmp_path):
    a = mkkit(tmp_path / "a")
    GL._run_yosys(a, "img", 8, None)
    for f in env.cache.rglob("gen_lint_mem.tsv"):
        f.write_text("tampered\n")
    GL._run_yosys(a, "img", 8, None)
    assert len(env.calls) == 2


def test_another_driver_tcl_runs_again(env, tmp_path, monkeypatch):
    a = mkkit(tmp_path / "a")
    GL._run_yosys(a, "img", 8, None)
    orig = GL.lint_tcl
    monkeypatch.setattr(GL, "lint_tcl", lambda cfg, masters=(): orig(cfg, masters) + "# other census\n")
    GL._run_yosys(a, "img", 8, None)
    assert len(env.calls) == 2
