"""GRT-FLOW-FIX 12-17 (KV lane findings on stage1_resume): (1) the documented `python3 -I stage1_resume.py ... --set MAX_ROUTING_LAYER=M11 --from place` reaches kit_resume's
VAR_STAGE (under -I the script folder is not on sys.path); a kit_resume that cannot be imported is a LOUD refusal, never a silent 'synth'; (2) a dry run (no --launch) writes
nothing; (3) a layer change on a stack13 kit is refused up front (a resume cannot change the stack13 keepout set).
    python3 -m pytest -q tools/autopilot/test_stage1_resume_dry_1217.py"""
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import stage1_resume as R  # noqa: E402

SCRIPT = HERE / "stage1_resume.py"
STACK13 = "export TECH_LEF = /work/tech/stack13.lef\nexport MAX_ROUTING_LAYER = M9\n"
PLAIN = "export MAX_ROUTING_LAYER = M9\n"


def make_kit(tmp_path, cfg, name="out"):
    import gen_phys
    k = tmp_path / name / "kit"
    k.mkdir(parents=True)
    (k / "config.mk").write_text(cfg)
    (k.parent / "run_kit.sh").write_text(gen_phys.RUN_KIT)
    return k


def tree_digest(root):
    out = {}
    for p in sorted(Path(root).rglob("*")):
        if p.is_file():
            out[str(p.relative_to(root))] = (hashlib.sha256(p.read_bytes()).hexdigest(), p.stat().st_mtime_ns)
    return out


def run_script(script, *args):
    return subprocess.run([sys.executable, "-I", str(script)] + [str(a) for a in args], capture_output=True, text=True, cwd="/")


# ---- (1) python3 -I
def test_the_documented_command_line_under_dash_I_reaches_the_variable_table(tmp_path):
    k = make_kit(tmp_path, PLAIN)
    r = run_script(SCRIPT, k, "--set", "MAX_ROUTING_LAYER=M11", "--from", "place")
    assert r.returncode == 0, (r.stdout, r.stderr)
    assert "DRY would set MAX_ROUTING_LAYER=M11" in r.stdout and "first read at place" in r.stdout, r.stdout
    r = run_script(SCRIPT, k, "--set", "MAX_ROUTING_LAYER=M11", "--from", "grt")
    assert r.returncode == 5 and "first affects place" in r.stdout and "--from place" in r.stdout and "first affects synth" not in r.stdout, r.stdout


def test_a_kit_resume_that_cannot_be_imported_is_a_loud_refusal_not_synth(tmp_path):
    lone = tmp_path / "lone"
    lone.mkdir()
    shutil.copy(SCRIPT, lone / "stage1_resume.py")                          # no kit_resume.py beside it
    k = make_kit(tmp_path, PLAIN)
    r = run_script(lone / "stage1_resume.py", k, "--set", "MAX_ROUTING_LAYER=M11", "--from", "place")
    assert r.returncode == 5 and "cannot import kit_resume.py" in r.stdout and "first affects synth" not in r.stdout, (r.stdout, r.stderr)


def test_var_stage_raises_instead_of_answering_synth(monkeypatch):
    monkeypatch.setattr(R, "HERE", Path("/nonexistent-dir"))
    monkeypatch.delitem(sys.modules, "kit_resume", raising=False)
    monkeypatch.setattr(sys, "path", [p for p in sys.path if not (Path(p or ".") / "kit_resume.py").exists()])      # no entry anywhere carries kit_resume.py
    with pytest.raises(R.KitResumeUnavailable):
        R.var_stage("MAX_ROUTING_LAYER")


# ---- (2) a dry run writes nothing
def test_a_dry_run_writes_nothing_anywhere(tmp_path):
    k = make_kit(tmp_path, PLAIN)
    hook = k / R.CORE_HOOKS[0]
    hook.write_text("puts begin\nrepair_timing\n")                           # an ungated old core hook: the real run would gate it
    before = tree_digest(tmp_path)
    for args in (["--from", "place", "--set", "MAX_ROUTING_LAYER=M11"], ["--from", "cts"], ["--stage", "2", "--mode", "cts", "--force"]):
        r = run_script(SCRIPT, k, *args)
        assert r.returncode == 0 and "STAGE1-RESUME DRY (add --launch)" in r.stdout, (args, r.stdout, r.stderr)
        assert tree_digest(tmp_path) == before, args                         # contents and mtimes of kit and parent: nothing written, nothing created
    assert "would gate kit hook" in run_script(SCRIPT, k, "--from", "cts").stdout


# ---- (3) stack13 / stack14: raising the cap is a regeneration (the preflight keys on stack13_kit.json / stack14_kit.json)
def stack_kit(tmp_path, cfg=PLAIN, which="stack13_kit.json", name="out"):
    k = make_kit(tmp_path, cfg, name=name)
    (k / which).write_text("{}")
    return k


@pytest.mark.parametrize("which", ["stack13_kit.json", "stack14_kit.json"])
def test_raising_the_cap_of_a_stack_kit_is_refused_up_front(tmp_path, which):
    k = stack_kit(tmp_path, which=which)
    for start in ("place", "grt"):
        ok, bad = R.check_sets(["MAX_ROUTING_LAYER=M11"], start, k)
        assert not ok and len(bad) == 1 and "OT_GEN_STACK13_MAX=M11" in bad[0] and "cannot change the stack13 keepout set" in bad[0] and "above M9" in bad[0], bad
    r = run_script(SCRIPT, k, "--set", "MAX_ROUTING_LAYER=M11", "--from", "place")
    assert r.returncode == 5 and "OT_GEN_STACK13_MAX" in r.stdout, r.stdout
    assert (k / "config.mk").read_text() == PLAIN                           # nothing written


def test_the_stack_kit_is_found_by_its_json_not_by_config_text(tmp_path):
    # TECH_LEF through an indirection, a quoted path, a trailing comment: config.mk text says nothing; the preflight's own file does
    k = stack_kit(tmp_path, "export TECH_LEF = $(S13)\nexport MAX_ROUTING_LAYER = M9 # cap\n")
    assert R.check_sets(["MAX_ROUTING_LAYER=M11"], "place", k)[1]
    k2 = stack_kit(tmp_path, 'export TECH_LEF = "/w/stack14.lef"\nexport MAX_ROUTING_LAYER = M9\n', "stack14_kit.json", name="b")
    assert R.check_sets(["MAX_ROUTING_LAYER=M11"], "place", k2)[1]
    # a kit whose config.mk says stack13.lef but which has no stack json is not judged by the keepout rule
    only_text = make_kit(tmp_path, "export TECH_LEF = /work/tech/stack13.lef\nexport MAX_ROUTING_LAYER = M9\n", name="c")
    assert R.check_sets(["MAX_ROUTING_LAYER=M11"], "place", only_text)[0]


def test_the_equal_value_is_not_a_change_even_with_a_trailing_comment_or_quotes(tmp_path):
    for cfg in ("export MAX_ROUTING_LAYER = M9 # cap\n", 'export MAX_ROUTING_LAYER = "M9"\n', "override export MAX_ROUTING_LAYER := M9\t# x\n"):
        k = stack_kit(tmp_path, cfg, name="eq%d" % hash(cfg))
        assert R.check_sets(["MAX_ROUTING_LAYER=M9"], "place", k)[0], cfg


def test_lowering_is_allowed_to_m9_and_refused_below_with_the_layer_default_reason(tmp_path):
    k = stack_kit(tmp_path, "export MAX_ROUTING_LAYER = M11\n")
    assert R.check_sets(["MAX_ROUTING_LAYER=M9"], "place", k)[0]            # M11 -> M9: fewer layers pass the keepout check, and M9 is the default stack
    ok, bad = R.check_sets(["MAX_ROUTING_LAYER=M8"], "place", k)
    assert not ok and "M8 is refused by LAYER-DEFAULT admission" in bad[0] and "keepout" not in bad[0], bad
    k2 = stack_kit(tmp_path, PLAIN, name="b")
    ok, bad = R.check_sets(["MAX_ROUTING_LAYER=M8"], "place", k2)
    assert not ok and "LAYER-DEFAULT" in bad[0] and "keepout" not in bad[0]


def test_min_layer_other_variables_non_stack_kits_and_library_use_are_not_judged_by_the_keepout_rule(tmp_path):
    k = stack_kit(tmp_path)
    assert R.check_sets(["MIN_ROUTING_LAYER=M2"], "place", k)[0]
    assert R.check_sets(["PLACE_DENSITY=0.4"], "place", k)[0]
    plain = make_kit(tmp_path, PLAIN, name="plain")
    assert R.check_sets(["MAX_ROUTING_LAYER=M11"], "place", plain)[0]       # a non-stack kit keeps the #182 behaviour
    assert R.check_sets(["MAX_ROUTING_LAYER=M8"], "place", plain)[0]
    assert R.check_sets(["MAX_ROUTING_LAYER=M11"], "place", None)[0]


def test_an_unparseable_cap_value_on_a_stack_kit_is_refused_and_a_commented_one_is_judged(tmp_path):
    k = stack_kit(tmp_path)
    for v in ("$(X)", "metal10", "", "M", "M1O"):
        ok, bad = R.check_sets(["MAX_ROUTING_LAYER=%s" % v], "place", k)
        assert not ok and "not a literal M<n>" in bad[0], (v, bad)
    ok, bad = R.check_sets(["MAX_ROUTING_LAYER=M10 # x"], "place", k)                      # the comment is stripped, then it is judged as the raise it is
    assert not ok and "OT_GEN_STACK13_MAX=M10 # x" in bad[0] or "raises" in bad[0]
    assert R.check_sets(["MAX_ROUTING_LAYER=M9 # same"], "place", k)[0]
    plain = make_kit(tmp_path, PLAIN, name="plain")
    assert R.check_sets(["MAX_ROUTING_LAYER=$(X)"], "place", plain)[0]                      # a non-stack kit is not judged by this rule
