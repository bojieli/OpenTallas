"""GEN-LINT-JOIN 12-24: the kit_wave side -- mode parsing, the synchronous mark step, the detached start."""
import os
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402


def test_mode_values():
    assert KW.gen_lint_join_mode({}) == "" and KW.gen_lint_join_mode({"OT_GEN_LINT_JOIN": "grt"}) == "grt"
    with pytest.raises(ValueError, match="only 'grt'"):
        KW.gen_lint_join_mode({"OT_GEN_LINT_JOIN": "place"})
    with pytest.raises(ValueError, match="key_resolve"):
        KW.gen_lint_join_mode({"OT_GEN_LINT_JOIN": "grt", "OT_KEY_RESOLVE": "1"})
    assert KW.gen_lint_join_mode({"OT_KEY_RESOLVE": "1"}) == ""            # without the join the existing behaviour is untouched


GL = ("cd /src && if [ -f tools/die_plan/kit_gen_lint.py ]; then python3 tools/die_plan/kit_gen_lint.py /k --plan-dir /p --mem 8"
      " $(grep -q -- --probe-only tools/die_plan/kit_gen_lint.py && echo --probe-only); else echo 'KW_NOTE no kit_gen_lint.py in this source'; fi")


def test_the_detached_command_adds_the_flag_to_the_call_only():
    c = KW.gen_lint_join_cmd(GL)
    assert c.count("--join-pending") == 1 and "kit_gen_lint.py --join-pending /k --plan-dir" in c
    assert "-f tools/die_plan/kit_gen_lint.py ]" in c and "grep -q -- --probe-only tools/die_plan/kit_gen_lint.py &&" in c
    with pytest.raises(AssertionError):
        KW.gen_lint_join_cmd("echo nothing")


def tree(tmp_path, body):
    (tmp_path / "tools" / "die_plan").mkdir(parents=True)
    (tmp_path / "tools" / "die_plan" / "kit_gen_lint.py").write_text(body)
    (tmp_path / "kit").mkdir()
    return tmp_path


def test_a_source_without_mark_pending_refuses_with_rc_3(tmp_path):
    t = tree(tmp_path, "print('old')\n")
    r = subprocess.run(["bash", "-c", KW.gen_lint_mark_cmd(str(t), str(t / "kit"))], capture_output=True, text=True)
    assert r.returncode == 3 and "needs a newer rt" in r.stdout


def test_a_source_with_mark_pending_runs_it(tmp_path):
    t = tree(tmp_path, "import sys, pathlib\n# --mark-pending\npathlib.Path(sys.argv[1], 'LINT_PENDING').write_text('x')\nassert sys.argv[2] == '--mark-pending'\n")
    r = subprocess.run(["bash", "-c", KW.gen_lint_mark_cmd(str(t), str(t / "kit"))], capture_output=True, text=True)
    assert r.returncode == 0 and (t / "kit" / "LINT_PENDING").exists(), r.stdout + r.stderr


def test_the_lint_is_started_in_its_own_session_with_a_log(tmp_path):
    seen = {}

    class P:
        pid = 4242

    def fake(argv, **k):
        seen.update(argv=argv, **k)
        return P()
    assert KW.start_detached(["ot-run", "--mem", "10"], tmp_path / "d.log", popen=fake) == 4242
    assert seen["start_new_session"] is True and seen["argv"][0] == "ot-run" and seen["stdin"] == subprocess.DEVNULL and (tmp_path / "d.log").exists()


def test_the_stage_uses_the_join_only_behind_the_option():
    """the gen_lint stage of kit_wave: option parsed first, mark step before the detached start, ordinary run in the else branch"""
    src = Path(KW.__file__).read_text()
    i = src.index("_glj = gen_lint_join_mode()")
    seg = src[i:i + 2200]
    assert seg.index("gen_lint_mark_cmd(") < seg.index("start_detached(") < seg.index("else:")
    assert 'run("gen_lint", otrun(' in seg[seg.index("else:"):]
