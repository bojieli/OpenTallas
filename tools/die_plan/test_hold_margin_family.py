"""HOLD-MARGIN-FAMILY 11-17: reg-to-reg hold repair target per die family, and that it reaches config.mk / the pre-route tcl / the GRT guard."""
import pytest
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hold_margin_family as F  # noqa: E402


def test_family_table():
    assert F.family_margin("qwen_compute") == F.family_margin("qwen_kvsys") == F.family_margin("s81_head") == 40.0
    assert F.family_margin("s81") == 30.0 and F.family_margin("hbm") is None
    assert F.core_margin() == 15.0


def test_plan_keys_override_and_are_range_checked():
    assert F.family_margin("qwen_compute", {"hold_ff_margin_ps": 30}) == 40.0       # die key is a floor next to the table: the larger wins
    assert F.family_margin("qwen_compute", {"hold_ff_margin_ps": 55}) == 55.0
    assert F.family_margin("qwen_compute", {"hold_ff_margin_ps": 30}, {"hold_ff_margin_ps": 20}) == 40.0
    assert F.family_margin("hbm", {"hold_ff_margin_ps": 12}) == 12.0          # a die can opt in
    try:
        F.family_margin("hbm", {"hold_ff_margin_ps": 400})
        raise AssertionError("must refuse")
    except ValueError:
        pass


def test_off_switch_gives_the_old_flow():
    env = {"OT_HOLD_FAMILY_MARGIN": "0"}
    assert F.family_margin("qwen_compute", env=env) is None and F.core_margin(env) is None
    assert F.grt_margin(10.0, "qwen_compute", env=env) == 10.0 and F.config_lines(None) == []


def test_grt_margin_only_raises_never_lowers_and_keeps_none():
    assert F.grt_margin(10.0, "qwen_kvsys") == 40.0
    assert F.grt_margin(55.0, "qwen_kvsys") == 55.0
    assert F.grt_margin(None, "qwen_kvsys") is None             # two-mode kit: unchanged
    assert F.grt_margin(10.0, core=True) == 15.0 and F.grt_margin(20.0, core=True) == 20.0
    assert F.grt_margin(10.0, "hbm") == 10.0


def test_config_lines():
    ls = F.config_lines(40.0)
    assert ls == ["export OT_HOLD_FAMILY_MARGIN_PS = 40", "export OT_PREGRT_HOLD_R2R_MARGIN = 40", "export OT_HOLD_SETUP_GUARD_PS = -42"]
    assert "OT_PREGRT_HOLD_R2R_MARGIN" not in "".join(F.config_lines(15.0, pregrt=False))


def test_check_kit_reads_config_mk_back(tmp_path):
    (tmp_path / "config.mk").write_text("export OT_HOLD_FF_MARGIN = 40\nexport OT_HOLD_FAMILY_MARGIN_PS = 40\n")
    assert F.check_kit(tmp_path, "qwen_compute") == []
    (tmp_path / "config.mk").write_text("export OT_HOLD_FF_MARGIN = 10\n")
    bad = F.check_kit(tmp_path, "qwen_compute")
    assert len(bad) == 2 and "predates" in bad[1]
    assert F.check_kit(tmp_path, "hbm") == []                    # no family value: nothing expected
    (tmp_path / "config.mk").write_text("export SOMETHING = 1\n")
    assert any("no OT_HOLD_FF_MARGIN" in b for b in F.check_kit(tmp_path, "qwen_kvsys"))


def test_core_flow_apply_carries_the_core_margin(tmp_path):
    import core_flow
    cfg = core_flow.apply(tmp_path, {"tt": 100.0, "ff": 80.0, "tol": 5.0, "basis": "t"}, "unit_core", hold_ff_margin=core_flow.HOLD_FF_MARGIN_DEFAULT)
    assert "export OT_HOLD_FF_MARGIN = 15" in cfg and "export OT_HOLD_FAMILY_MARGIN_PS = 15" in cfg and "export OT_HOLD_SETUP_GUARD_PS = -42" in cfg
    assert "OT_PREGRT_HOLD_R2R_MARGIN" not in "\n".join(cfg)
    cfg2 = core_flow.apply(tmp_path, {"tt": 100.0, "ff": 80.0, "tol": 5.0, "basis": "t"}, "unit_core", hold_ff_margin=25.0)
    assert "export OT_HOLD_FF_MARGIN = 25" in cfg2


def test_core_flow_apply_off_switch(tmp_path, monkeypatch):
    import core_flow
    monkeypatch.setenv("OT_HOLD_FAMILY_MARGIN", "0")
    cfg = core_flow.apply(tmp_path, {"tt": 100.0, "ff": 80.0, "tol": 5.0, "basis": "t"}, "unit_core")
    assert f"export OT_HOLD_FF_MARGIN = {core_flow.HOLD_FF_MARGIN_DEFAULT:g}" in cfg and "OT_HOLD_FAMILY_MARGIN_PS" not in "\n".join(cfg)


def test_gen_phys_reads_the_family_before_building_config():
    src = (HERE / "gen_phys.py").read_text()
    assert "_HMF.family_margin(P.name" in src and "_HMF.config_lines(_fam" in src
    assert src.index("_HMF.family_margin(P.name") < src.index("export OT_HOLD_FF_MARGIN = {hold_ff_margin:g}")


def test_pregrt_tcl_has_the_reg_to_reg_pass_with_ports_excepted_and_restored():
    import pregrt_ff_hold as P
    t = P.TAIL
    assert "OT_PREGRT_HOLD_R2R_MARGIN" in t and "foreach pg_tag {all rr xt}" in t
    rr = t[t.index('if {$pg_tag eq "rr"} {'):]
    assert "set_false_path -hold -from $pg_in" in rr and "set pg_mrg $pg_rm" in rr
    repair = t.index("pg_repair_hold $pg_tag $pg_mrg $pg_inst_before")
    assert "unset_path_exceptions -hold -from $pg_in" in t[t.index('if {$pg_tag eq "rr"} {', repair):]
    assert "pg_repair_hold $pg_tag $pg_pm" not in t


def test_grt_hold_guard_has_the_setup_floor():
    s = (HERE / "hold_guard_grt.tcl").read_text()
    assert "OT_HOLD_SETUP_GUARD_PS" in s and "OT_HOLD_SETUP_GUARD stop" in s and "min($sg0, $sg)" in s
    assert s.index("OT_HOLD_SETUP_GUARD stop") < s.index("if {[lindex $cur 0] >= $hm} { break }")


def test_gen_hold_ff_margin_0_is_raised_to_the_family_floor_but_a_plan_key_is_the_value():
    assert F.grt_margin(0.0, "qwen_compute") == 40.0               # gen.py --hold-ff-margin 0 does not override the family
    assert F.grt_margin(5.0, "qwen_kvsys", None, None) == 40.0
    assert F.grt_margin(0.0, "qwen_compute", {"hold_ff_margin_ps": 20}) == 40.0      # a die key below the table does not lower it
    assert F.grt_margin(0.0, "hbm", {"hold_ff_margin_ps": 25}) == 25.0               # die key = floor on a die without a table value
    assert F.grt_margin(10.0, "hbm", {"hold_ff_margin_ps": 25}) == 25.0              # an item value of 10 does not beat the die's 25 (COORD)
    assert F.grt_margin(30.0, "hbm", {"hold_ff_margin_ps": 25}) == 30.0              # an item may raise it
    assert F.grt_margin(60.0, "qwen_compute") == 60.0              # the floor never lowers a higher caller value
    assert F.grt_margin(0.0, "qwen_compute", env={"OT_HOLD_FAMILY_MARGIN": "0"}) == 0.0
    assert F.explicit({"hold_ff_margin_ps": 0}) is True and F.explicit({}) is False


def test_hold_after_tt_keep_decision():
    import hold_after_tt_keep as K
    assert K.decide((-25.0, -10.0), (2.0, -9.8))[0] is True
    assert K.decide((-25.0, -10.0), (2.0, -12.0))[0] is False        # TT setup fell more than the 0.5 ps guard
    assert K.decide((-25.0, -10.0), (-25.0, -10.0))[0] is False      # no hold gain
    assert K.decide(None, (0.0, 0.0))[0] is False


def test_hold_after_tt_is_wired_after_the_grt_tt_repair_and_before_the_gate():
    g = (HERE / "gen_phys.py").read_text()
    a = g.index("tt_setup_keep.py /work/tt_setup_repair_grt.log")
    b = g.index("bash /work/hold_after_tt.sh")
    c = g.index("O5=\\$(ls /work/run/results/asap7/*/base/5_1_grt.odb")
    assert a < b < c
    assert "grep -q '^export OT_HOLD_AFTER_TT = 1' /work/config.mk" in g and 'env.get("OT_HOLD_AFTER_TT", "1")' in g
    s = (HERE / "hold_after_tt.sh").read_text()
    assert s.index('measure "$G" before') < s.index("OT_VCLK_CORNER=ff $MF grt CORNER=BC CORNERS=bc HOLD_SLACK_MARGIN=$HM") < s.index('python3 -I "$W/hold_after_tt_keep.py"')
    assert s.count("done_restore \"") >= 4 and s.rstrip().endswith("exit 0")


def test_item_env_hold_margin_is_max_not_replace():
    g = (HERE / "gen_phys.py").read_text()
    assert "_fam = None if _hm else" not in g and "_fam = _HMF.family_margin(P.name" in g
    # the item value is read first (hold_ff_margin = float(_hm)), then raised to the floor by grt_margin
    assert g.index("hold_ff_margin = float(_hm)") < g.index("hold_ff_margin = _HMF.grt_margin(hold_ff_margin")


def _tcl_procs(*names):
    src = (HERE.parent / "orfs_hold_mm.tcl").read_text()
    out = []
    for n in names:
        i = src.index("proc %s " % n)
        out.append(src[i:src.index("\n}\n", i) + 3])      # a top-level proc ends at the first line that is a lone closing brace
    return "\n".join(out)


def _tclsh(script):
    import shutil
    import subprocess
    t = shutil.which("tclsh")
    if not t:
        import pytest
        pytest.skip("tclsh required")
    return subprocess.run([t], input=script, capture_output=True, text=True, timeout=60).stdout.split()


def test_area_guard_never_goes_below_the_level_needed_for_hold_met():
    procs = _tcl_procs("ot_hm_decide")
    # hm 30, 20k endpoints in margin (flood), worst real violation -9: 19 (violation + floor); a deep violation -25 raises it to 30 (never above asked)
    out = _tclsh(procs + "\nputs [lindex [ot_hm_decide 30 -9.0 20000 100 1000.0 0.08 10000 8.0 10.0] 0]"
                 "\nputs [lindex [ot_hm_decide 30 -25.0 20000 100 1000.0 0.08 10000 8.0 10.0] 0]"
                 "\nputs [lindex [ot_hm_decide 30 -9.0 20 100 1000.0 0.08 10000 8.0 10.0] 0]"
                 "\nset ::env(OT_HM_GUARD_MIN_CUSHION_PS) 25\nputs [lindex [ot_hm_decide 30 -9.0 20000 100 1000.0 0.08 10000 8.0 5.0] 0]")
    assert out == ["19.0", "30", "30", "30"]
    assert float(out[0]) >= 9.0 + 1.0                    # violation + cushion, strictly met


def test_hold_retry_runs_at_the_asked_margin_with_the_guard_off_and_is_bounded():
    t = (HERE.parent / "orfs_hold_mm.tcl").read_text()
    assert "proc ot_hold_final_retry" in t and "OT_HOLD_REPAIR_RETRIES" in t and "OT_HOLD_MARGINS asked" in t
    assert "ot_hold_final_retry $rt_args0 $hm_asked $hm }" in t                      # after the chunk loop, with the unreduced args
    r = t[t.index("proc ot_hold_final_retry"):t.index("proc ot_repair_hold_guarded")]
    assert "ot_hm_guard" not in r and "lreplace $args" in r and "$gain < 0.5" in r  # asked margin, no area guard, stops on no gain
    assert "OT_HOLD_MARGINS guard applied" in t and "OT_HOLD_MARGINS met-first pass applied margin 0" in t
    # simulate: ws -10.6 after the first pass, retry brings it to +1
    procs = _tcl_procs("ot_env_num", "ot_hold_final_retry")
    script = ("set ::n 0\nproc ot_hold_stats {} {global n; return [list [expr {$n ? 1.0 : -10.6}] 0 0]}\n"
              "proc log_cmd {args} {global n; incr n; puts \"CMD $args\"}\n" + procs +
              "\not_hold_final_retry {-hold_margin 19 -max_buffer_percent 20} 30 19\n")
    out = " ".join(_tclsh(script))
    assert "CMD repair_timing -hold_margin 30 -max_buffer_percent 20 -hold" in out and "applied 19,30" in out and "met" in out


def test_run_kit_passes_r2r_margin_and_skip_to_the_pregrt_tcl():
    """HOLD-MARGIN-1119: config.mk carried OT_PREGRT_HOLD_R2R_MARGIN = 40 but run_kit passed only GUARD and PORT_MARGIN to openroad,
    so the rr pass was skipped (pg_rm 0) and every kit left the pre-route build at margin 5."""
    src = (HERE / "gen_phys.py").read_text()
    i = src.index("openroad -exit /work/pregrt_ff_hold.tcl")
    env = src[src.rindex("OT_PREGRT_HOLD_GUARD=", 0, i):i]
    for k in ("OT_PREGRT_HOLD_GUARD", "OT_PREGRT_HOLD_PORT_MARGIN", "OT_PREGRT_HOLD_R2R_MARGIN",
              "OT_PREGRT_HOLD_R2R_CHUNK_BUFS", "OT_PREGRT_SKIP_SETUP_PS"):
        assert f"{k}=\\$(sed -n 's/^export {k} = //p' /work/config.mk)" in env, k


def test_hold_skipped_on_setup_failure_marker():
    import pregrt_ff_hold as P
    t = P.TAIL
    assert t.index("OT_PREGRT_SKIP_SETUP_PS") < t.index("repair_timing -hold")
    assert "-1000.0" in t and "$pg_s0 < $pg_skip" in t and "/work/HOLD_SKIPPED_SETUP" in t
    assert t.index("exit 0", t.index("SKIP setup")) < t.index("repair_timing -hold")
    src = (HERE / "gen_phys.py").read_text()
    assert "[ ! -f /work/HOLD_SKIPPED_SETUP ]; then HMR=" in src


def test_s81_family_margin_is_30_and_plan_key_can_raise_it():
    assert F.family_margin("s81") == 30.0
    assert F.family_margin("s81", {"hold_ff_margin_ps": 35}) == 35.0
    assert F.family_margin("s81", env={"OT_HOLD_FAMILY_MARGIN": "0"}) is None
    assert "OT_PREGRT_HOLD_R2R_MARGIN = 30" in "".join(F.config_lines(F.family_margin("s81")))


def test_setup_guard_is_the_833ps_gate_everywhere():
    """OWNER 11-20: never fix hold by changing the clock: guard -42 ps (the sign-off gate), no relaxed tier"""
    assert F.SETUP_GUARD_PS == -42.0 and not hasattr(F, "RELAXED_SETUP_GUARD_PS")
    assert F.config_lines(40.0)[-1] == "export OT_HOLD_SETUP_GUARD_PS = -42"


def test_hold_after_tt_keeps_on_internal_reg_to_reg_hold():
    # HOLD-AFTER-TT-INTERNAL: the port-dominated whole-design hold never moves under the nonport (reg -> reg) re-repair, so
    # the keep decision reads the gate's internal hold; an old gate json without it falls back to hold_wns_est_ps
    s = (HERE / "hold_after_tt.sh").read_text()
    assert 'f.get("hold_wns_internal_est_ps", f["hold_wns_est_ps"])' in s
    g = (HERE / "postcts_gate.tcl").read_text()
    assert "-from [all_registers -clock_pins] -to [all_registers -data_pins]" in g
    a = g.index("set hsi $hs"); b = g.index('\\"hold_wns_internal_est_ps\\": %.2f'); c = g.index("$ws $hs $hsi")
    assert a < b < c


# HEAD-HOLDFLIP-R1 11-29 (C-TT-REPAIR-AFTER-HOLD): OT_HOLD_AFTER_TT defaults ON; =0 opts out; multi-VT stays ON
@pytest.mark.parametrize("env, want", [({}, True), ({"OT_HOLD_AFTER_TT": ""}, True), ({"OT_HOLD_AFTER_TT": "1"}, True),
                                       ({"OT_HOLD_AFTER_TT": "0"}, False), ({"OT_HOLD_AFTER_TT": " 0 "}, False),
                                       ({"OT_MULTIVT": "lvt+slvt"}, True), ({"OT_MULTIVT": "lvt", "OT_HOLD_AFTER_TT": "0"}, False)])
def test_hold_after_tt_default_on(env, want):
    import gen_phys
    assert gen_phys._hold_after_tt_on(env) is want


@pytest.mark.parametrize("hat, tt, want", [(None, "grt", True), ("1", "both", True), ("0", "grt", False), (None, "", False)])
def test_hold_after_tt_config_export_by_default(tmp_path, monkeypatch, hat, tt, want):
    import copy
    import gen_phys
    import schema
    from test_g2 import PAIR
    monkeypatch.setenv("OT_RFLOW", "0")
    monkeypatch.setenv("OT_CONS_KIT", "0")
    monkeypatch.delenv("OT_MULTIVT", raising=False)
    monkeypatch.setenv("OT_TT_SETUP_REPAIR", tt)
    if hat is None:
        monkeypatch.delenv("OT_HOLD_AFTER_TT", raising=False)
    else:
        monkeypatch.setenv("OT_HOLD_AFTER_TT", hat)
    gen_phys.write_type_kit(schema.Plan(copy.deepcopy(PAIR)), "fa", str(tmp_path), [], hold_ff_margin=40.0)
    lines = (tmp_path / "fa/config.mk").read_text().splitlines()
    assert ("export OT_HOLD_AFTER_TT = 1" in lines) is want


# HEAD-HOLDFLIP-R1 11-29 (Fable review B1/B2/N2): EXECUTE hold_after_tt.sh with stub openroad / make: the keep script's own exit
# status decides (a RESTORE verdict restores), and restore puts back 5_1_grt.odb, 4_cts.odb and the GRT sidecars (route.guide, segs)
# and removes sidecars the re-run added; a failed backup skips the step with the DB untouched.
def _hat_kit(tmp_path, after, grt_rc=0):
    import os
    import shutil
    import stat
    w = tmp_path / "work"
    r = w / "run/results/asap7/dp_x/base"
    r.mkdir(parents=True)
    (r / "4_cts.odb").write_text("cts\n")
    (r / "5_1_grt.odb").write_text("4.55 96.12\n")            # stub odb = "<FF hold> <TT setup>"
    (r / "route.guide").write_text("guide-before\n")
    (r / "5_1_grt.clock_first.seg").write_text("seg-before\n")
    (r / "5_1_grt-failed.odb").write_text("history\n")
    shutil.copy(HERE / "hold_after_tt_keep.py", w / "hold_after_tt_keep.py")
    (w / "postcts_gate.tcl").write_text("# stub\n")
    b = tmp_path / "bin"
    b.mkdir()
    (b / "openroad").write_text('#!/bin/bash\nread h s < "$ODB"\nif [ "$OT_CORNER" = TT ]; then echo "{\\"setup_wns_est_ps\\": $s}" > "$OT_HAT_WORK/postcts_gate_tt.json"; '
                                'else echo "{\\"hold_wns_est_ps\\": $h}" > "$OT_HAT_WORK/postcts_gate_ff.json"; fi\n')
    (b / "fake_make.sh").write_text(f'#!/bin/bash\nR={r}\necho "{after}" > $R/5_1_grt.odb\necho guide-after > $R/route.guide\n'
                                    f'echo seg-after > $R/5_1_grt.clock_first.seg\necho new > $R/5_1_grt.added.seg\nexit {grt_rc}\n')
    for p in b.iterdir():
        p.chmod(p.stat().st_mode | stat.S_IEXEC)
    env = dict(os.environ, PATH=f"{b}:{os.environ['PATH']}", OT_HAT_WORK=str(w), MF=f"bash {b / 'fake_make.sh'}", HM="40")
    return w, r, env


def _hat_run(env):
    import subprocess
    p = subprocess.run(["bash", str(HERE / "hold_after_tt.sh")], env=env, capture_output=True, text=True, timeout=60)
    assert p.returncode == 0, p.stderr
    return p.stdout


@pytest.mark.parametrize("after, grt_rc, keep", [("29.17 95.99", 0, True),        # pilot numbers: KEEP
                                                 ("29.17 90.00", 0, False),       # TT setup fell 6 ps: RESTORE
                                                 ("4.55 96.12", 0, False),        # no hold gain: RESTORE
                                                 ("29.17 95.99", 2, False)])      # grt step failed: RESTORE
def test_hold_after_tt_sh_keep_or_restore_executes(tmp_path, after, grt_rc, keep):
    w, r, env = _hat_kit(tmp_path, after, grt_rc)
    out = _hat_run(env)
    assert (r / "4_cts.odb").read_text() == "cts\n"                     # always the pre-step CTS DB
    assert (r / "5_1_grt-failed.odb").read_text() == "history\n"
    if keep:
        assert "KEEP re-repaired" in out
        assert (r / "5_1_grt.odb").read_text() == after + "\n" and (r / "route.guide").read_text() == "guide-after\n"
    else:
        assert "OT_HOLD_AFTER_TT RESTORE" in out and "RESTORE-FAILED" not in out, out
        assert (r / "5_1_grt.odb").read_text() == "4.55 96.12\n"
        assert (r / "route.guide").read_text() == "guide-before\n"
        assert (r / "5_1_grt.clock_first.seg").read_text() == "seg-before\n"
        assert not (r / "5_1_grt.added.seg").exists()


def test_hold_after_tt_sh_failed_backup_skips(tmp_path):
    w, r, env = _hat_kit(tmp_path, "29.17 95.99")
    (w / "5_1_grt_pre_hat.odb").mkdir()                                     # cp onto a directory: the backup check fails
    out = _hat_run(env)
    assert "SKIP backup copy failed" in out
    assert (r / "5_1_grt.odb").read_text() == "4.55 96.12\n" and (r / "route.guide").read_text() == "guide-before\n"
