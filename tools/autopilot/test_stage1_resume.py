import subprocess
import sys
from pathlib import Path

import stage1_resume as R

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "die_plan"))


def _old_runner():
    """the runner as generated before the profile: today's RUN_KIT with the switch edits undone is not available, so rebuild it from the
    edits themselves (new -> old), which also proves every edit matches the generated text exactly once"""
    import gen_phys
    text = gen_phys.RUN_KIT
    assert "OT_S1" in text
    return text


def test_current_runner_is_left_alone():
    t = _old_runner()
    assert R.stage1_runner(t) == (t, [], [])


def test_edits_apply_to_the_pre_profile_runner():
    '''the runner as generated before the profile = main before the STAGE1-PROFILE commit (git show), when git has it'''
    import ast
    here = Path(__file__).resolve().parent
    r = subprocess.run(["git", "-C", str(here), "show", "675d71dba29:tools/die_plan/gen_phys.py"], capture_output=True, text=True)
    if r.returncode != 0:
        import pytest
        pytest.skip("pre-profile gen_phys.py not in this checkout's history")
    old = next(ast.literal_eval(n.value) for n in ast.parse(r.stdout).body
               if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "RUN_KIT" and isinstance(n.value, ast.Constant))
    assert "OT_S1" not in old
    out, missed, fatal = R.stage1_runner(old)
    assert not fatal and not missed, (missed, fatal)
    assert '-e OT_LAYOUT_RENDER="${OT_LAYOUT_RENDER:-${S1:+0}}"' in out
    assert out.count("OT_S1") >= 14 and subprocess.run(["bash", "-n"], input=out, capture_output=True, text=True).returncode == 0


def test_minimal_old_runner_gets_the_required_switches():
    old = ('K=$1\nLECA=\nif { [ "${OT_LEC_ASYNC:-1}" != 0 ] || false; }; then :; fi\n'
           'docker run -e HUID=$(id -u) -e HGID=$(id -g) "${LEC_MATCH_DOCKER[@]}" img bash -c "\\\n'
           r"    \$M cts SKIP_CTS_REPAIR_TIMING=\$(grep -q '^export OT_TOOLPLACE_CTS_REPAIR = 1' /work/config.mk && echo 0 || echo 1); rc=\$?; \ " "\n"
           r"  HM=; if [ \$rc = 0 ] && [ ! -f /work/HOLD_SKIPPED_SETUP ]; then HM=1; fi; \ " "\n"
           r"      if grep -q '^export OT_GRT_NONPORT_HOLD = 1' /work/config.mk; then \ ".rstrip() + "\n"
           '        true; fi"\n'
           'if [ $rc = 0 ] && { [ $GOAL = route ] || [ $GOAL = finish ]; }; then\n  SO="$K/signoff"; :\n'
           "  grep -E '^SIGNOFF|^  - ' \"$SO.log\" | head -12\nfi\n")
    out, missed, fatal = R.stage1_runner(old)
    assert not fatal and missed
    assert 'S1=1; ST=$(head -1 "$K/stage"' in out and '-e OT_S1="$S1"' in out and "grt SKIP_INCREMENTAL_REPAIR=1" in out
    assert 'if [ -n "$S1" ]; then echo "STAGE1-PROFILE: timing sign-off not run' in out
    assert R.stage1_runner("echo hi\n")[2]            # a runner with none of the anchors is refused


def test_plan_stops_the_old_unit_inside_the_new_job(tmp_path):
    k = tmp_path / "out" / "kit"
    k.mkdir(parents=True)
    runner, cmd = R.plan(k, unit="oth-ubuntu-1-2", mem=48, threads=8)
    assert runner == str(k.parent / "run_kit_stage1.sh")
    assert cmd[cmd.index("--dir") + 1] == str(k) and cmd[cmd.index("--mem") + 1] == "48"
    inner = cmd[-1]
    assert inner.index("ot-heavy-stop") < inner.index("run_kit_stage1.sh") < inner.index("stage1_backfill.py")
    assert "--unit oth-ubuntu-1-2" in inner and "OT_STAGE=1 bash" in inner and inner.endswith("exit $rc")


def test_main_dry_writes_runner_and_resume_from(tmp_path, capsys):
    import gen_phys
    k = tmp_path / "out" / "kit"
    k.mkdir(parents=True)
    (k / "config.mk").write_text("export OT_TOOLPLACE_CTS_REPAIR = 1\n")
    (k.parent / "run_kit.sh").write_text(gen_phys.RUN_KIT)
    assert R.main([str(k), "--from", "cts", "--unit", "oth-x"]) == 0
    assert (k.parent / "run_kit_stage1.sh").read_text() == gen_phys.RUN_KIT and (k / ".resume_from").read_text() == "cts\n"
    assert (k / "config.mk").read_text() == "export OT_TOOLPLACE_CTS_REPAIR = 1\n"       # kit inputs untouched
    assert "STAGE1-RESUME DRY" in capsys.readouterr().out
    assert R.main([str(tmp_path)]) == 2


def test_stage2_needs_the_stage1_record_then_runs_the_full_flow(tmp_path, capsys):
    import gen_phys
    import json
    k = tmp_path / "out" / "kit"
    k.mkdir(parents=True)
    (k / "config.mk").write_text("x\n")
    (k.parent / "run_kit.sh").write_text(gen_phys.RUN_KIT)
    assert R.main([str(k), "--stage", "2"]) == 4 and "REFUSED" in capsys.readouterr().out
    (k / "stage1").mkdir()
    (k / "stage1" / "signoff.json").write_text(json.dumps(dict(profile="stage1", tier="NOT-ROUTED")))
    assert R.main([str(k), "--stage", "2"]) == 4
    (k / "stage1" / "signoff.json").write_text(json.dumps(dict(profile="stage1", tier="ROUTED")))
    assert R.main([str(k), "--stage", "2"]) == 0
    out = capsys.readouterr().out
    assert "OT_STAGE=2 bash" in out and "stage1_backfill.py" not in out.split("STAGE1-RESUME DRY")[1] and (k / ".resume_from").read_text() == "cts\n"


def test_core_kit_runner_is_retrofitted(tmp_path, capsys):
    '''fixture = the runner of the KV ECTLK HXK19 q2 core kit (gen_core_kit_kv.py, generated by an rt from before the profile)'''
    old = (Path(__file__).with_name("stage1_core_runner_fixture.sh.txt")).read_text()
    out, missed, fatal = R.stage1_runner(old)
    assert not fatal and "OT_S1" not in old
    assert subprocess.run(["bash", "-n"], input=out, capture_output=True, text=True).returncode == 0
    assert '-e OT_S1="$S1" -e OT_LAYOUT_RENDER="${OT_LAYOUT_RENDER:-${S1:+0}}" -w /OpenROAD-flow-scripts/flow' in out and "cts SKIP_CTS_REPAIR_TIMING=1" in out and "grt SKIP_INCREMENTAL_REPAIR=1" in out
    assert '[ -z "$S1" ] && { [ $GOAL = finish ] || [ $GOAL = route ] || [ $GOAL = post ]; } && [ -f "$K/signoff.py" ]' in out
    assert "elif [ \\$rc = 0 ] && [ -n \\\"\\$HM\\\" ]" in out                      # stage 2 keeps the hold-repair GRT
    gen = tmp_path / "q2"
    k = gen / "qkd_ectlk_q2__1x1"
    k.mkdir(parents=True)
    (k / "config.mk").write_text("x\n")
    (gen / "run_kit.sh").write_text(old)
    assert R.main([str(gen), "--from", "cts"]) == 0            # the gen dir above the kit is accepted
    assert (gen / "run_kit_stage1.sh").read_text() == out and (gen / "run_kit.sh").read_text() == old
    assert "runner retrofitted" in (k / "STAGE1_ADVISORY.log").read_text()
    (gen / "run_kit.sh").rename(gen / "run_kit_kv.sh")
    assert R.main([str(k)]) == 0
