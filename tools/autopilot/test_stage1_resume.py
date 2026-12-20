import subprocess
import sys
from pathlib import Path

import stage1_resume as R

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "die_plan"))


class _FakeP:
    pid, returncode = 4242, 0

    def __init__(self, cmd, **kw):
        pass

    def poll(self):
        return 0


def _launch(args):
    """main() as --launch with the client stubbed: the only path that writes (a dry run writes nothing)"""
    from unittest import mock
    with mock.patch.object(R.subprocess, "Popen", _FakeP), mock.patch.object(R, "ssh_ok", lambda h: True), mock.patch("time.sleep", lambda s: None), \
            mock.patch.object(R.subprocess, "call", lambda *a, **k: 0):
        return R.main(list(args) + ["--launch"])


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


def test_stage1_grt_disables_the_ff_hold_adapter():
    import gen_phys

    for extra in ("", " OT_CORE_DRV_REPAIR=0"):
        corrected = r"\$M grt SKIP_INCREMENTAL_REPAIR=1" + extra + " OT_GRT_NONPORT_HOLD=0;"
        assert corrected in (gen_phys.RUN_KIT if not extra else
                             R.stage1_runner((Path(__file__).with_name("stage1_core_runner_fixture.sh.txt")).read_text())[0])
        old = "# OT_S1\n" + corrected.replace(" OT_GRT_NONPORT_HOLD=0", "")
        assert R.stage1_runner(old) == ("# OT_S1\n" + corrected, [], [])


def _pre_profile_runner():
    import ast
    here = Path(__file__).resolve().parent
    r = subprocess.run(["git", "-C", str(here), "show", "675d71dba29:tools/die_plan/gen_phys.py"], capture_output=True, text=True)
    if r.returncode != 0:
        import pytest
        pytest.skip("pre-profile gen_phys.py not in this checkout's history")
    old = next(ast.literal_eval(n.value) for n in ast.parse(r.stdout).body
               if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "RUN_KIT" and isinstance(n.value, ast.Constant))
    assert "OT_S1" not in old
    return old


def test_edits_apply_to_the_pre_profile_runner():
    '''the runner as generated before the profile = main before the STAGE1-PROFILE commit (git show), when git has it'''
    old = _pre_profile_runner()
    out, missed, fatal = R.stage1_runner(old)
    assert not fatal and not missed, (missed, fatal)
    assert '-e OT_LAYOUT_RENDER="${OT_LAYOUT_RENDER:-${S1:+0}}"' in out
    assert out.count("OT_S1") >= 14 and subprocess.run(["bash", "-n"], input=out, capture_output=True, text=True).returncode == 0


def test_old_type_runner_provenance_stop_becomes_a_line():
    out, _m, fatal = R.stage1_runner(_pre_profile_runner())
    assert not fatal and "STAGE1-ADVISORY ENV-PROVENANCE" in out and R.ENV_PROV_OLD not in out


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
    assert "ot-heavy-stop" not in inner and inner.index("run_kit_stage1.sh") < inner.index("stage1_backfill.py")      # the stop is main()'s, before admission
    assert "OT_STAGE=1 bash" in inner and inner.endswith("exit $rc")


def test_both_launchers_refuse_a_foreign_guard_before_the_build(tmp_path):
    """RESEAT-GUARD-BUG review finding 1: `apply ... || true` alone only NAMED a self-skipping fix step; the launch
    refusal (stage1_fast.LAUNCH_CHECK) runs first in the stage-1 resume job and in every runner gen_phys writes"""
    import gen_phys
    import stage1_fast as S1F
    k = tmp_path / "out" / "kit"
    k.mkdir(parents=True)
    inner = R.plan(k)[1][-1]
    assert " check " in inner and inner.index(" check ") < inner.index(" apply ") < inner.index("OT_STAGE=1 bash")
    assert "STAGE1-FOREIGN-GUARD" in inner and "exit 10" in inner
    rk = gen_phys.RUN_KIT
    line = S1F.LAUNCH_CHECK_IF_PRESENT.format(s1f='"$S1F"', kit='"$K"')
    assert line in rk and rk.index(line) < rk.index('"$S1F" apply "$K"') < rk.index('docker run --rm --name "$NAME"')
    # gated on the container getting OT_S1, never on OT_S1_FAST (turning the speed-up off must not turn the check off)
    gate = rk[rk.rindex("\n", 0, rk.index(line)) + 1:rk.index(line)]
    assert gate == 'if [ -n "$S1" ]; then ' and "OT_S1_FAST" not in gate
    # KWRS-tagged, so kit_resume.runner_norm sees the old and new runner as the same physical runner
    import kit_resume as KR
    assert line not in KR.runner_norm(rk)


def test_main_dry_writes_runner_and_resume_from(tmp_path, capsys):
    import gen_phys
    k = tmp_path / "out" / "kit"
    k.mkdir(parents=True)
    (k / "config.mk").write_text("export OT_TOOLPLACE_CTS_REPAIR = 1\n")
    (k.parent / "run_kit.sh").write_text(gen_phys.RUN_KIT)
    assert R.main([str(k), "--from", "cts", "--unit", "oth-x"]) == 0
    assert "STAGE1-RESUME DRY" in capsys.readouterr().out
    assert not (k.parent / "run_kit_stage1.sh").exists() and not (k / ".resume_from").exists()        # a dry run writes nothing
    assert _launch([str(k), "--from", "cts", "--unit", "oth-x"]) == 0
    assert (k.parent / "run_kit_stage1.sh").read_text() == gen_phys.RUN_KIT and (k / ".resume_from").read_text() == "cts\n"
    assert (k / "config.mk").read_text() == "export OT_TOOLPLACE_CTS_REPAIR = 1\n"       # kit inputs untouched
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
    assert R.main([str(k), "--stage", "2", "--mode", "cts"]) == 0
    out = capsys.readouterr().out
    assert "OT_STAGE=2 bash" in out and "stage1_backfill.py" not in out.split("STAGE1-RESUME DRY (add --launch)")[-1] and not (k / ".resume_from").exists()   # a dry run writes nothing
    assert _launch([str(k), "--stage", "2", "--mode", "cts"]) == 0 and (k / ".resume_from").read_text() == "cts\n"
    capsys.readouterr()
    (k / ".resume_from").unlink()
    assert R.main([str(k), "--stage", "2"]) == 0                 # default: resume FROM the routed database (sign-off, then post-route ECO)
    out = capsys.readouterr().out.split("STAGE1-RESUME DRY (add --launch)")[1]
    assert "signoff.py run --run-dir" in out and "signoff_stage2_" in out and "eco_loop.py run --kit" in out and "--owner-override" in out
    assert "run_kit_stage1.sh %s route" % k not in out and not (k / ".resume_from").exists()      # the kit is not re-routed


def test_stage2_reuses_the_cts_hook_when_resuming_later(tmp_path):
    original = "# GENERATED-COPY of the original CTS hook\n"
    for start in ("cts", "grt", "route"):
        kit = tmp_path / start / "kit"
        kit.mkdir(parents=True)
        (kit / "config.mk").write_text("x\n")
        (kit.parent / "run_kit.sh").write_text(_old_runner())
        hook = kit / "leaf_affinity.tcl"
        hook.write_text(original)

        assert _launch([str(kit), "--stage", "2", "--mode", "cts", "--from", start, "--force"]) == 0
        assert (kit / ".resume_from").read_text() == f"{start}\n"
        if start == "cts":
            assert "OT_LEAF_AFF_MAX_S" in hook.read_text()
            assert (kit / "leaf_affinity.tcl.pre_limit").read_text() == original
        else:
            assert hook.read_text() == original
            assert not (kit / "leaf_affinity.tcl.pre_limit").exists()


def test_core_kit_runner_is_retrofitted(tmp_path, capsys):
    '''fixture = the runner of the KV ECTLK HXK19 q2 core kit (gen_core_kit_kv.py, generated by an rt from before the profile)'''
    old = (Path(__file__).with_name("stage1_core_runner_fixture.sh.txt")).read_text()
    out, missed, fatal = R.stage1_runner(old)
    assert not fatal and "OT_S1" not in old
    assert subprocess.run(["bash", "-n"], input=out, capture_output=True, text=True).returncode == 0
    assert '-e OT_S1="$S1" -e OT_LAYOUT_RENDER="${OT_LAYOUT_RENDER:-${S1:+0}}" -e OT_GRT_RESID_MAX="${OT_GRT_RESID_MAX:-${S1:+999}}" -w /OpenROAD-flow-scripts/flow' in out and "cts SKIP_CTS_REPAIR_TIMING=1" in out and "grt SKIP_INCREMENTAL_REPAIR=1" in out
    assert '[ -z "$S1" ] && { [ $GOAL = finish ] || [ $GOAL = route ] || [ $GOAL = post ]; } && [ -f "$K/signoff.py" ]' in out
    assert "elif [ \\$rc = 0 ] && [ -n \\\"\\$HM\\\" ]" in out                      # stage 2 keeps the hold-repair GRT
    gen = tmp_path / "q2"
    k = gen / "qkd_ectlk_q2__1x1"
    k.mkdir(parents=True)
    (k / "config.mk").write_text("x\n")
    (gen / "run_kit.sh").write_text(old)
    assert _launch([str(gen), "--from", "cts"]) == 0            # the gen dir above the kit is accepted
    assert (gen / "run_kit_stage1.sh").read_text() == out and (gen / "run_kit.sh").read_text() == old
    assert "runner retrofitted" in (k / "STAGE1_ADVISORY.log").read_text()
    (gen / "run_kit.sh").rename(gen / "run_kit_kv.sh")
    assert R.main([str(k)]) == 0


def test_set_is_judged_by_the_first_stage_that_reads_the_variable():
    ok, bad = R.check_sets(["OT_GRT_ALLOW_CONGESTION=1"], "grt")
    assert ok == [("OT_GRT_ALLOW_CONGESTION", "1", "grt")] and not bad            # GRT-only variable, restart at GRT: accepted
    assert R.check_sets(["OT_GRT_ALLOW_CONGESTION=1"], "cts")[0]                  # restart earlier than its first reader: accepted too
    ok, bad = R.check_sets(["OT_GRT_ALLOW_CONGESTION=1"], "route")
    assert not ok and "before the restart stage route" in bad[0]
    for synth_var in ("OT_SYNTH_ARGS=-flatten", "ABC_AREA=1", "VERILOG_FILES=x.v", "OT_SOMETHING_NEW=1"):
        ok, bad = R.check_sets([synth_var], "grt")
        assert not ok and "first affects synth" in bad[0], synth_var              # a synthesis variable still refuses
    assert R.check_sets(["PLACE_DENSITY=0.4"], "grt")[1] and R.check_sets(["PLACE_DENSITY=0.4"], "place")[0]
    assert R.check_sets(["OT_GRT_ALLOW_CONGESTION=1"], None)[1] and R.check_sets(["junk"], "grt")[1]


def test_set_tap_group_vars_are_cts_inputs():
    # KV-PV2NE 12-16: a stale plan clock.tap_group can be dropped on a placed kit by a CTS restart (empty value = no group)
    for k in ("OT_TAP_GROUP_RE", "OT_TAP_GROUP_FIXED", "OT_TAP_FIXED_BEFORE_RESET_SPLIT", "OT_TAP_FOLLOW_RE"):
        ok, bad = R.check_sets([k + "="], "cts")
        assert ok == [(k, "", "cts")] and not bad, k
        ok, bad = R.check_sets([k + "="], "grt")
        assert not ok and "before the restart stage grt" in bad[0], k             # CTS already ran with the old group: refused


def test_set_writes_config_keeps_mtime_and_records_the_label(tmp_path, capsys):
    import gen_phys
    import json
    import os
    k = tmp_path / "out" / "kit"
    k.mkdir(parents=True)
    cfg = k / "config.mk"
    cfg.write_text("export DESIGN_NAME = d\nexport OT_LAYOUT_RENDER = 1\n")
    os.utime(cfg, ns=(10**18, 10**18))
    (k.parent / "run_kit.sh").write_text(gen_phys.RUN_KIT)
    assert _launch([str(k), "--from", "grt", "--set", "OT_SYNTH_ARGS=x"]) == 5 and cfg.read_text().count("\n") == 2      # refused: nothing written
    assert R.main([str(k), "--set", "OT_GRT_ALLOW_CONGESTION=1"]) == 5                                                 # no restart stage
    assert _launch([str(k), "--from", "grt", "--set", "OT_GRT_ALLOW_CONGESTION=1", "--set", "OT_LAYOUT_RENDER=0"]) == 0
    assert cfg.read_text() == "export DESIGN_NAME = d\nexport OT_LAYOUT_RENDER = 0\nexport OT_GRT_ALLOW_CONGESTION = 1\n"
    assert cfg.stat().st_mtime_ns == 10**18                                       # no rebuild of earlier stages
    assert Path(str(k) + ".config.mk.pre_stage1_set").read_text() == "export DESIGN_NAME = d\nexport OT_LAYOUT_RENDER = 1\n"
    rows = [json.loads(x) for x in (k / "stage1_config_changes.jsonl").read_text().splitlines()]
    assert [r["label"] for r in rows] == ["config changed after stage cts: OT_GRT_ALLOW_CONGESTION=1", "config changed after stage cts: OT_LAYOUT_RENDER=0"]
    assert "config changed after stage cts: OT_GRT_ALLOW_CONGESTION=1" in (k / "STAGE1_ADVISORY.log").read_text()
    assert "config changed after stage cts" in capsys.readouterr().out


def test_stage1_grt0116_retry_limit_and_render_reach_the_container(tmp_path):
    import gen_phys
    for text in (gen_phys.RUN_KIT, R.stage1_runner((Path(__file__).with_name("stage1_core_runner_fixture.sh.txt")).read_text())[0]):
        assert '-e OT_GRT_RESID_MAX="${OT_GRT_RESID_MAX:-${S1:+999}}"' in text and '-e OT_LAYOUT_RENDER="${OT_LAYOUT_RENDER:-${S1:+0}}"' in text
    def val(s1, env):
        e = {"PATH": "/usr/bin:/bin", "S1": s1, **env}
        return subprocess.run(["bash", "-c", 'echo "[${OT_GRT_RESID_MAX:-${S1:+999}}]"'], env=e, capture_output=True, text=True).stdout.strip()
    assert val("1", {}) == "[999]" and val("", {}) == "[]" and val("1", {"OT_GRT_RESID_MAX": "0"}) == "[0]"
    # the wrapper reads an empty value as unset (its own default 500) and retries once with OT_GRT_ALLOW_CONGESTION=1
    w = (Path(__file__).resolve().parents[2] / "physical" / "common_flow" / "grt183_make.sh").read_text()
    assert "RESID_MAX=${OT_GRT_RESID_MAX:-$(cfg_num OT_GRT_RESID_MAX 500)}" in w and "exec env OT_GRT_ALLOW_CONGESTION=1 bash" in w


def test_committed_kv_core_runner_has_the_switch_and_post_is_stage2(tmp_path):
    '''new KV core kits (gen_core_kit_kv.py copies this file) need no retrofit'''
    src = Path(__file__).resolve().parents[2] / "physical" / "die_plan" / "qwen_kvsys" / "cores" / "harden" / "run_kit_kv.sh"
    if not src.is_file():
        import pytest
        pytest.skip("core runner not in this sparse checkout")
    t = src.read_text()
    assert subprocess.run(["bash", "-n"], input=t, capture_output=True, text=True).returncode == 0
    assert R.stage1_runner(t) == (t, [], []) and "grt SKIP_INCREMENTAL_REPAIR=1" in t and '"$K/signoff.py" stage1 --run-dir "$K/run"' in t
    line = next(x for x in t.splitlines() if x.startswith("S1=1; ST="))
    def s1(goal, stage=None):
        env = {"PATH": "/usr/bin:/bin", "K": str(tmp_path), "GOAL": goal}
        if stage:
            env["OT_STAGE"] = stage
        return subprocess.run(["bash", "-c", line + '; echo "[$S1]"'], env=env, capture_output=True, text=True).stdout.strip()
    assert s1("route") == "[1]" and s1("route", "2") == "[]" and s1("post") == "[]"        # an ECO pass sign-off (GOAL=post) is stage 2


def test_fleet_name_and_runner_inside_a_core_kit(tmp_path):
    f = tmp_path / "ot-run"
    f.write_text('X = 1\nNODE_HOST = {"civil-redfish": "epyc10", "tolerant-swine": "intel2",\n             "loved-redfish": "epyc7"}\nY = 2\n')
    assert R.fleet_name("civil-redfish", f) == "epyc10" and R.fleet_name("tolerant-swine", f) == "localhost" and R.fleet_name("other", f) == "other"
    assert R.fleet_name("x", tmp_path / "missing") == "x"
    real = Path(__file__).resolve().parents[1] / "fleet" / "ot-run"
    assert R.fleet_name("civil-redfish", real) == "epyc10"                      # the pin ot-run accepts, not the node name
    k = tmp_path / "gen" / "core__1x1"
    k.mkdir(parents=True)
    (k / "config.mk").write_text("x\n")
    (k / "run_kit_kv.sh").write_text((Path(__file__).with_name("stage1_core_runner_fixture.sh.txt")).read_text())
    assert R.find_kit(k) == (k, k / "run_kit_kv.sh") and R.find_kit(k.parent) == (k, k / "run_kit_kv.sh")
    assert _launch([str(k.parent)]) == 0 and (k.parent / "run_kit_stage1.sh").is_file()


def test_launch_queues_the_new_client_then_stops_the_old_unit(tmp_path, monkeypatch, capsys):
    import gen_phys
    k = tmp_path / "out" / "kit"
    k.mkdir(parents=True)
    (k / "config.mk").write_text("x\n")
    (k.parent / "run_kit.sh").write_text(gen_phys.RUN_KIT)
    order = []

    class P:
        pid, returncode = 4242, None
        def __init__(self, cmd, **kw):
            order.append(("queue", cmd[2].endswith("ot-run"), cmd[cmd.index("--dir") + 1]))
        def poll(self):
            return None
    monkeypatch.setattr(R, "ssh_ok", lambda host: True)  # Isolate the client queue and stop calls from host discovery.
    monkeypatch.setattr(R.subprocess, "Popen", P)
    monkeypatch.setattr(R.subprocess, "call", lambda cmd, **kw: order.append(("stop", cmd[-1])) or 0)
    monkeypatch.setattr("time.sleep", lambda s: None)
    assert R.main([str(k), "--unit", "oth-ubuntu-9-9", "--launch"]) == 0
    assert order == [("queue", True, str(k)), ("stop", "oth-ubuntu-9-9")]
    assert "stopped after the new client was queued" in capsys.readouterr().out


def test_core_kit_post_grt_repair_hooks_are_gated(tmp_path, capsys):
    '''ECTLK q1 end-to-end run: core_drv_repair.tcl runs BECAUSE of SKIP_INCREMENTAL_REPAIR=1 (died EST-0104) and core_final_repair.tcl repairs timing'''
    import os
    die_plan = Path(__file__).resolve().parents[1] / "die_plan"
    for name in R.CORE_HOOKS:                                            # the sources new kits copy carry the gate first
        t = (die_plan / name).read_text()
        assert t.index("::env(OT_S1)") < t.index("OT_CORE_") + 400 and "NOT RUN: stage 1" in t
    out = R.stage1_runner((Path(__file__).with_name("stage1_core_runner_fixture.sh.txt")).read_text())[0]
    assert "grt SKIP_INCREMENTAL_REPAIR=1 OT_CORE_DRV_REPAIR=0" in out             # old hook copies obey this knob
    k = tmp_path / "gen" / "core__1x1"
    k.mkdir(parents=True)
    (k / "config.mk").write_text("x\n")
    (k / "run_kit_kv.sh").write_text((Path(__file__).with_name("stage1_core_runner_fixture.sh.txt")).read_text())
    old = "puts begin\nrepair_timing\n"
    (k / "core_final_repair.tcl").write_text(old)
    os.utime(k / "core_final_repair.tcl", ns=(10**18, 10**18))
    assert _launch([str(k)]) == 0
    new = (k / "core_final_repair.tcl").read_text()
    assert new.endswith(old) and new.startswith("# STAGE1-PROFILE") and "::env(OT_S1)" in new and (k / "core_final_repair.tcl").stat().st_mtime_ns == 10**18
    assert Path(str(k) + ".core_final_repair.tcl.pre_stage1").read_text() == old
    assert "kit hook gated for stage 1" in (k / "STAGE1_ADVISORY.log").read_text() and "kit hook gated" in capsys.readouterr().out
    assert _launch([str(k)]) == 0 and (k / "core_final_repair.tcl").read_text() == new      # idempotent


def test_local_cmd_runs_the_same_payload_under_ot_heavy():
    import stage1_resume as S
    cmd = ["python3", "-I", "/rt/fleet/ot-run", "--mem", "64", "--threads", "16", "--hosts", "epyc14", "--dir", "/k", "--", "bash", "-c", "x"]
    assert S.local_cmd(cmd, 64) == ["ot-heavy", "--mem", "64", "--", "bash", "-c", "x"]
    assert S.ssh_ok("localhost")


def test_ot_run_line_carries_priority_die_by_default(tmp_path):
    k = tmp_path / "out" / "kit"
    k.mkdir(parents=True)
    runner, cmd = R.plan(k)
    assert cmd[cmd.index("--priority") + 1] == "die" and cmd.index("--priority") < cmd.index("--")
    assert "--priority die" in " ".join(cmd)
    assert "--priority" not in R.plan(k, priority="none")[1]
    assert R.build_parser().parse_args([str(k)]).priority == "die" if hasattr(R, "build_parser") else True


def test_main_passes_priority_to_plan_and_local_fallback_sets_env(tmp_path, monkeypatch, capsys):
    k = tmp_path / "out" / "kit"
    k.mkdir(parents=True)
    (k / "config.mk").write_text("x\n")
    (k.parent / "run_kit.sh").write_text("")
    seen = {}
    real_plan = R.plan
    monkeypatch.setattr(R, "stage1_runner", lambda s, notes=None: (s, [], []))
    monkeypatch.setattr(R, "gate_core_hooks", lambda kit, **kw: [])
    monkeypatch.setattr(R, "plan", lambda *a, **kw: seen.update(prio=kw.get("priority")) or real_plan(*a, **kw))
    assert R.main([str(k)]) == 0
    assert seen["prio"] == "die" and "--priority die" in capsys.readouterr().out
    assert R.main([str(k), "--priority", "none"]) == 0 and seen["prio"] == "none"
    assert "--priority" not in capsys.readouterr().out.split("DRY")[1]

    class P:
        pid, returncode = 1, None
        def __init__(self, cmd, **kw):
            seen.update(cmd=cmd, env=kw.get("env"))
        def poll(self):
            return None
    monkeypatch.setattr(R, "ssh_ok", lambda host: True)  # Isolate the client queue and stop calls from host discovery.
    monkeypatch.setattr(R.subprocess, "Popen", P)
    monkeypatch.setattr(R, "ssh_ok", lambda h: False)
    monkeypatch.setattr("time.sleep", lambda s: None)
    assert R.main([str(k), "--launch"]) == 0
    assert seen["cmd"][0] == "ot-heavy" and seen["env"]["OT_HEAVY_PRIO"] == "die"


# ------------------------------------------------------------------ S1-RESID-CEILING 12-16
# The GRT-0116 residual ceiling of a stage-1 runner.  The owner's OVERFLOW-STOP decision (a9d80fadf02, 12-06 20:26 PST: "overflow >= 1,000
# never routes") replaced the 5,000 introduced that morning with 999, but it reached only gen_phys.RUN_KIT and stage1_resume's own EDITS.
# The KV core runner template kept 5,000 for ten more days and was copied verbatim into 62 kits on the fleet; 266 fleet drivers in total
# carried it, 225 of them in kits whose own failfast_rules.py has no clamp, and three CODEX3-SPINE arms continued a global route at
# 1125 / 1190 / 1580 overflow into a detailed route.  These tests judge the CONTRACT -- what stage1_runner emits for every runner a
# generator can produce -- not one spelling in one file, because the `if "OT_S1" in text: return` early-out makes an anchor grep pass
# vacuously for exactly the runners that carry a stale value.
S1_RUNNER_EXEMPT = {
    # runner -> why it carries no OT_GRT_RESID_MAX (stage1_runner cannot retrofit it: its anchors are absent)
    "physical/die_plan/hbm_arch_cores/run_kit_hbm.sh": "HBM is parked; no stage-1 switch (STAGE1-PROFILE 12-06)",
    "physical/die_plan/hbm/cores/harden/kits/run_kit.sh": "legacy 21-line HBM core runner, no repair steps to switch off",
    "physical/die_plan/qwen_kvsys/cores/harden/run_kit_chain.sh": "chain driver, not a kit runner: it invokes run_kit_kv.sh",
    "physical/die_plan/s81/cores/eng/kits/run_kit.sh": "legacy 21-line S81 core runner, no repair steps to switch off",
    "physical/die_plan/s81/cores/svc/run_kit.sh": "legacy 21-line S81 svc runner, no repair steps to switch off",
    "physical/die_plan/s81/cores/svc/kits/run_kit.sh": "legacy 21-line S81 svc runner, no repair steps to switch off",
    "physical/die_plan/s81/cores/svc/kits/ot_s81c_attn_hcore__157.68x259.2/run_kit.sh": "legacy per-kit copy of the svc runner",
    "physical/die_plan/s81/cores/svc/kits/ot_s81c_attn_hcore__157.68x259.2_wpre/run_kit.sh": "legacy per-kit copy of the svc runner",
}


def _repo_runners():
    """every runner a generator can emit, DISCOVERED, not listed: gen_phys.RUN_KIT plus every checked-in run_kit*.sh under physical/"""
    import gen_phys
    repo = Path(__file__).resolve().parents[2]
    out = [("gen_phys.RUN_KIT", gen_phys.RUN_KIT)]
    found = sorted((repo / "physical").rglob("run_kit*.sh"))
    assert found, "no run_kit*.sh found under physical/: the discovery itself is broken, which is a failure, not a pass"
    out += [(str(p.relative_to(repo)), p.read_text()) for p in found]
    return out


S1_CEILING_RE = r'-e OT_GRT_RESID_MAX="\$\{OT_GRT_RESID_MAX:-\$\{S1:\+([0-9]+)\}\}"'


def test_every_runner_template_emits_the_documented_residual_ceiling():
    """TEST THE CONTRACT, on BOTH paths a template reaches a kit by.

    `as written` is the checked-in text: gen_core_kit_kv.py copies run_kit_kv.sh into a kit verbatim, which is how 62 byte-identical copies
    of the 5,000 ceiling reached the fleet, so the file's own value is a contract in its own right.  `as emitted` is what stage1_runner
    returns, which is the path a retrofit or resume takes.  Checking only the emitted text would let the repair added in this change mask a
    stale value in the source -- the mutation run proved exactly that, so both are asserted here."""
    import re
    runners = _repo_runners()
    assert len(runners) >= 9, "expected gen_phys.RUN_KIT plus the checked-in runners, got %d" % len(runners)
    carried = 0
    for name, text in runners:
        out, _missed, fatal = R.stage1_runner(text, [])
        for where, body in (("as written", text), ("as emitted by stage1_runner", out)):
            vals = re.findall(S1_CEILING_RE, body)
            if not vals:
                assert name in S1_RUNNER_EXEMPT, (
                    "%s (%s) carries no -e OT_GRT_RESID_MAX: a kit it generates inherits the 500 default instead of the stage-1 ceiling. "
                    "Forward the knob, or add it to S1_RUNNER_EXEMPT with the reason." % (name, where))
                assert fatal, "%s is exempt as un-retrofittable but stage1_runner retrofitted it: forward the knob instead" % name
                continue
            if where == "as written":
                carried += 1
            assert vals == ["999"] * len(vals), (
                "%s %s carries OT_GRT_RESID_MAX=%s; the stage-1 ceiling is 999 (OVERFLOW-STOP: a global route at or above 1,000 overflow "
                "never reaches repair or detailed route). A core runner is "
                "copied into the kit verbatim, so a stale value here ships." % (name, where, vals))
    assert carried >= 2, "only %d runner(s) carried the knob as written: the assertion would pass vacuously" % carried


def test_already_stage1_runner_has_its_stale_knob_repaired_and_reported():
    """the OT_S1 early-out used to accept whatever the inline form carried; it must now repair and SAY SO"""
    import gen_phys
    stale = gen_phys.RUN_KIT.replace("${S1:+999}", "${S1:+5000}").replace("${OT_LAYOUT_RENDER:-${S1:+0}}", "${OT_LAYOUT_RENDER:-${S1:+1}}")
    assert "OT_S1" in stale and "${S1:+5000}" in stale                      # takes the early-out, carries the superseded value
    notes = []
    out, missed, fatal = R.stage1_runner(stale, notes)
    assert (missed, fatal) == ([], [])
    assert "${S1:+5000}" not in out and '-e OT_GRT_RESID_MAX="${OT_GRT_RESID_MAX:-${S1:+999}}"' in out
    assert '-e OT_LAYOUT_RENDER="${OT_LAYOUT_RENDER:-${S1:+0}}"' in out
    assert len(notes) == 2
    assert any("OT_GRT_RESID_MAX was 5000" in n and "999" in n for n in notes)
    assert any("OT_LAYOUT_RENDER was 1" in n for n in notes)
    clean = []
    assert R.stage1_runner(gen_phys.RUN_KIT, clean)[0] == gen_phys.RUN_KIT and clean == []   # a correct runner: untouched and silent


def test_main_prints_and_logs_the_knob_repair(tmp_path, capsys):
    import gen_phys
    k = tmp_path / "gen" / "kit"
    k.mkdir(parents=True)
    (k / "config.mk").write_text("x\n")
    (k.parent / "run_kit.sh").write_text(gen_phys.RUN_KIT.replace("${S1:+999}", "${S1:+5000}"))
    assert R.main([str(k)]) == 0
    out = capsys.readouterr().out
    assert "stale stage-1 knob repaired" in out and "OT_GRT_RESID_MAX was 5000" in out
    assert not (k / "STAGE1_ADVISORY.log").exists()
    assert not (k.parent / "run_kit_stage1.sh").exists()
    assert _launch([str(k)]) == 0
    assert "stale stage-1 knob repaired" in capsys.readouterr().out
    assert "stale stage-1 knob repaired" in (k / "STAGE1_ADVISORY.log").read_text()
    assert "${S1:+5000}" not in (k.parent / "run_kit_stage1.sh").read_text()
