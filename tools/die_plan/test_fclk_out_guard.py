"""FCLK-OUT-GUARD 12-25: an S81 kit with forwarded clock outputs stops when their balance cannot run or did not run; a port outside its window is a warning, never a stop (fclk_out_guard.py)."""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fclk_out_guard as F  # noqa: E402

T45 = "ot_s81sl_leaf__t45"
FCLK, UP = "fclk_out_ft0_o[0]", "fclk_out_cland_up[0]"
PORTS = [FCLK, "ft0_o[0]", "ft0_o[1]", "cland_fstart_out_ft0_o", UP, "cland_up_ready", "cland_up_fault", "other[0]"]
LOG = f"""OT_STB before clk (placement RC): 32 tree nodes
OT_STB done: 3 delay buffers (BUFx2, placement RC) on 2 clock trees
OT_FWB {UP} skip: status clock, never delayed
OT_FWB DONE {FCLK} buffers=2 steps={{BUFx4_ASAP7_75t_R}} d-f max 300 -> 50 min 20 -> 10 (target max <= 60, min >= -285) window=PASS
OT_FWB SUMMARY ports=1 padded=1 in_target=1 outside=0 window_fail=0 rounds=2 hi=60 lo=-285 win=[-385,171.6]
"""
BUF = {"fclk_out_ft0_o_0_": 2}
LIM = F.read_limits(HERE / F.LIMITS)


HOOKTEXT = {h: "# hook\n" for h in F.BALANCE}
HOOKTEXT["fwdclk_balance.tcl"] = (HERE / "fwdclk_balance.tcl").read_text()


def row(port, data, hi=None, lo=None, bits=2, judged=2):
    return dict(port=port, data=data, bits=bits, judged=judged, max_ps=hi, min_ps=lo)


def pair(data=FCLK, name="ft0_o", tt=(50.0, 10.0), ff=(40.0, 8.0)):
    return [row(data, name, *tt)], [row(data, name, *ff)]


def judge(tt, ff, tn=T45, **k):
    return F.judge(tn, tt, ff, LIM, **k)


@pytest.fixture
def kit(tmp_path):
    k = tmp_path / "kit"
    k.mkdir()
    (k / "config.mk").write_text("export OT_FWDCLK_BALANCE = 1\n")
    (k / "pre_cts.tcl").write_text("puts hello\n")
    for h in F.BALANCE:
        (k / h).write_text(HOOKTEXT[h])
    (k / "io.tcl").write_text("".join(f"place_pin -pin_name {{{p}}} -layer M5 -location {{1 2}}\n" for p in PORTS))
    assert F.install(k, "s81", T45, env={})
    return k


# ---- generation ----
def test_other_dies_get_nothing(tmp_path):
    (tmp_path / "config.mk").write_text("export OT_FWDCLK_BALANCE = 1\n")
    (tmp_path / "pre_cts.tcl").write_text("x\n")
    before = {p.name: p.read_bytes() for p in tmp_path.iterdir()}
    for die in ("s81_head", "qwen_kvsys", "qwen_compute", "hbm"):
        assert F.install(tmp_path, die, "t", env={}) is False
    assert {p.name: p.read_bytes() for p in tmp_path.iterdir()} == before
    assert F.runner("same bytes", [tmp_path]) == "same bytes"


def test_the_kit_gets_target_limits_and_hook(kit):
    assert (kit / "config.mk").read_text().count("export OT_FWB_HI = 60\n") == 1
    assert (kit / "pre_cts.tcl").read_text().index("fclk_out_guard.py pre") < (kit / "pre_cts.tcl").read_text().index("puts hello")
    assert json.loads((kit / F.META).read_text())["limits_sha256"] == F.sha(kit / F.KIT_LIMITS) and F.sha(kit / F.KIT_LIMITS).startswith("2b5d24935863")
    assert not (kit / F.TRIAL).exists()
    for f in F.FILES:
        assert (kit / f).read_bytes() == (HERE / f).read_bytes()


def test_a_chosen_target_stays(tmp_path):
    (tmp_path / "config.mk").write_text("export OT_FWDCLK_BALANCE = 1\nexport OT_FWB_HI = 20\n")
    (tmp_path / "pre_cts.tcl").write_text("")
    F.install(tmp_path, "s81", "t", env={"OT_FCLK_OUT_TRIAL": "1"})
    assert re.findall("OT_FWB_HI.*", (tmp_path / "config.mk").read_text()) == ["OT_FWB_HI = 20"] and (tmp_path / F.TRIAL).exists()


def test_gen_phys_wires_it():
    g = (HERE / "gen_phys.py").read_text()
    assert g.index("(kd / \"config.mk\").write_text(") < g.index("fclk_out_guard.install(kd, P.name, tn)")
    assert g.index("fclk_out_guard.runner(runner, kits)") < g.index('(out / "run_kit.sh").write_text(runner)')


def test_the_runner_checks_between_clock_step_and_global_route(kit):
    import gen_phys
    r = F.runner(gen_phys.RUN_KIT, [kit])
    i = r.index("fclk_out_guard.py check")
    assert r.index("M cts SKIP_CTS_REPAIR_TIMING") < r.index("openroad -exit /work/pregrt_ff_hold.tcl") < i < r.index("MF grt CORNER=BC")
    assert "OT_S1" not in F.RUN_STEP                                  # stage 1 is not exempt
    assert r.replace(F.RUN_STEP, "").replace(F.START_STEP, "").replace(F.ADVISORY_KEEP, "") == gen_phys.RUN_KIT
    assert r.index('python3 -I "$S1F" apply "$K"') < r.index('fclk_out_guard.py" pre') < r.index("docker run --rm --name")      # the stage-1 guards are in the hooks, nothing is spent yet
    assert r.count("rm -f /work/postcts_advisory.log; [ ! -f /work/fclk_out_cts_advisory.log ] || cp ") == 2             # by the step itself and again after the pre-route gate has emptied it
    with pytest.raises(ValueError, match="cannot find the place"):
        F.runner("no anchor", [kit])
    assert subprocess.run(["bash", "-n"], input=r, text=True).returncode == 0


@pytest.mark.parametrize("rc, want", [(0, "RC=0"), (3, "RC=4"), (1, "RC=4")])
def test_the_runner_step_stops_the_kit(kit, tmp_path, rc, want):
    (kit / "fclk_out_guard.py").write_text(f"print('OT_FCLK_OUT STOP x' if {rc} else 'OT_FCLK_OUT PASS'); raise SystemExit({rc})\n")
    step = F.RUN_STEP.replace("/work", str(kit))
    out = subprocess.run(["bash"], input=f'GOAL=route\nbash -c "rc=0; G5X=; M=echo; \\\n{step}  echo RC=\\$rc"\n', capture_output=True, text=True, cwd=tmp_path)
    assert want in out.stdout, out.stdout + out.stderr
    assert (kit / "FAIL_POSTCTS").exists() == bool(rc)


# ---- before the clock step ----
def test_pre_passes_a_good_kit_and_a_kit_without_outputs(kit):
    assert F.pre_errors(kit, PORTS, env={}) == ({FCLK: ["ft0_o[0]", "ft0_o[1]", "cland_fstart_out_ft0_o"]}, [])
    assert F.data_clocks([UP, "cland_up[0]"]) == {}                   # never a data clock, even with a bus of its name
    (kit / "config.mk").write_text("")
    (kit / "fwdclk_balance.tcl").unlink()
    assert F.pre_errors(kit, ["ft0_o[0]", UP, "cland_up_ready"], env={}) == ({}, [])      # a street without a data clock


def test_the_start_check_reads_the_ports_of_io_tcl(kit):
    assert F.kit_ports(kit) == PORTS
    assert F.main(["pre", str(kit)]) == 0
    (kit / "config.mk").write_text("")
    assert F.main(["pre", str(kit)]) == 3
    (kit / "io.tcl").write_text("place_pin -pin_name {ft0_o[0]} -layer M5\n")
    assert F.main(["pre", str(kit)]) == 0


@pytest.mark.parametrize("bad, rc", [(False, 0), (True, 10)])
def test_the_start_step_stops_before_the_container(kit, bad, rc):
    if bad:
        (kit / "config.mk").write_text("")
    r = subprocess.run(["bash"], input=F.START_STEP + "echo CONTAINER\n", capture_output=True, text=True, env=dict(PATH=os.environ["PATH"], K=str(kit), GOAL="route", S1=""))
    assert r.returncode == rc and ("CONTAINER" in r.stdout) == (not bad) and (kit / "FAIL_PREFLOOR").exists() == bad


def test_pre_stops_when_the_status_clock_is_not_left_out(kit):
    h = kit / "fwdclk_balance.tcl"
    h.write_text(h.read_text().replace("if {[ot_fwb_never $x]}", "if {0}"))
    errs = F.pre_errors(kit, PORTS, env={})[1]
    assert len(errs) == 1 and "does not leave fclk_out_cland_up out" in errs[0]


@pytest.mark.parametrize("cfg, word", [("export OT_FWDCLK_BALANCE = 0\nexport OT_FWB_HI = 60\n", "OT_FWDCLK_BALANCE is not 1"), ("export OT_FWB_HI = 60\n", "OT_FWDCLK_BALANCE is not 1"),
                                       ("export OT_FWDCLK_BALANCE = 1\n", "OT_FWB_HI is not set"),
                                       ("export OT_FWDCLK_BALANCE = 1\nexport OT_FWB_HI = 60\nexport OT_CTS_STB = 0\n", "OT_CTS_STB is 0")])
def test_pre_stops_on_a_switch(kit, cfg, word):
    (kit / "config.mk").write_text(cfg)
    errs = F.pre_errors(kit, PORTS, env={})[1]
    assert len(errs) == 1 and word in errs[0]


@pytest.mark.parametrize("hook", F.BALANCE)
def test_pre_stops_on_a_missing_or_skipped_hook(kit, hook):
    (kit / hook).write_text("# STAGE1-FAST-BEGIN\n" + HOOKTEXT[hook])
    (kit / "stage1_fast.on").write_text("")
    assert F.pre_errors(kit, PORTS, env={"OT_S1": ""})[1] == []       # the guard in the hook acts in stage 1 only
    errs = F.pre_errors(kit, PORTS, env={"OT_S1": "1"})[1]
    assert len(errs) == 1 and "skips " + hook in errs[0]
    (kit / "stage1_fast.on").unlink()
    assert F.pre_errors(kit, PORTS, env={"OT_S1": "1"})[1] == []
    (kit / hook).unlink()
    assert [hook + " is not in the kit" in e for e in F.pre_errors(kit, PORTS, env={})[1]] == [True]


def test_the_guard_this_reads_is_the_one_stage1_fast_writes():
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import stage1_fast as S
    for h in F.BALANCE:
        text = S.guard(h, S.HOOKS[h][1], S.HOOKS[h][2])
        assert "# STAGE1-FAST-BEGIN" in text and f'puts "STAGE1-FAST skip {h}' in text and S.FLAG == "stage1_fast.on"


def test_pre_as_a_command_and_the_trial_switch(kit):
    (kit / "config.mk").write_text("")
    (kit / "p.txt").write_text("\n".join(PORTS) + "\n")
    run = lambda: subprocess.run([sys.executable, "-I", str(kit / "fclk_out_guard.py"), "pre", str(kit), "--ports", str(kit / "p.txt")], capture_output=True, text=True, env={"PATH": os.environ["PATH"]})
    r = run()
    assert r.returncode == 3 and "OT_FCLK_OUT STOP before the clock step" in r.stdout and not (kit / "DO_NOT_COUNT").exists()
    (kit / F.TRIAL).write_text("")
    assert run().returncode == run().returncode == 0
    import schema
    for n in (schema.PLAN_ERRORS_MARKER, "DO_NOT_COUNT"):
        assert (kit / n).read_text().count("KNOWN-DEFECT") == 1
    (kit / "probe_through.on").write_text("")
    assert run().returncode == 0 and "FAIL_POSTCTS" in (kit / "PROBE_STOPS.log").read_text()


# ---- limits ----
def test_limits_file():
    assert len(LIM) == 860 and LIM[T45, "ft0_o", "fclk_out_ft0_o"] == dict(status="MEASURED", max_tt=380.2, min_ff=-283.0)
    assert F.limit_of(LIM, T45 + "__cl0a1b2c3d__pv12345678", "ft0_o", "fclk_out_ft0_o")[1] == T45
    assert F.limit_of(LIM, "ot_s81sl_leaf__t4", "ft0_o_x", "fclk_out_ft0_o") == (None, None)


@pytest.mark.parametrize("bad", ["t\tp\tc\t1\topen\topen\topen\tMEASURED", "t\tp\tc\t1\topen\t1\topen\tGUESS", "t\tp\tc\t1\topen\t1\topen\tOPEN\nt\tp\tc\t1\topen\t1\topen\tOPEN"])
def test_bad_limits_are_refused(tmp_path, bad):
    (tmp_path / "l").write_text("type\tport\tclock_output\tmax_TT\tmin_TT\tmin_FF\tmax_FF\tstatus\n" + bad + "\n")
    with pytest.raises(ValueError):
        F.read_limits(tmp_path / "l")


# ---- windows: warnings with port, value, window and distance ----
def test_measured_limit():
    assert judge(*pair())[0] == []
    assert judge(*pair(tt=(380.2, 0), ff=(300, -283.0)))[0] == []
    w, _, rec = judge(*pair(tt=(400.3, 0)))
    assert len(w) == 1 and "TT 400.3 > max 380.2 by 20.1 ps" in w[0] and FCLK in w[0] and "ft0_o" in w[0] and "MEASURED" in w[0]
    assert rec["rows"][0]["verdict"] == "OUTSIDE" and rec["rows"][0]["miss"]
    w = judge(*pair(ff=(300, -285.5)))[0]
    assert len(w) == 1 and "FF -285.5 < min -283 by 2.5 ps" in w[0]
    assert judge(*pair(tt=(300.0, -300.0)))[0] == []                  # the line replaces the stock window (171.6), min_TT is not a limit


def test_provisional_says_so():
    k = next(k for k, v in LIM.items() if v["status"] == "PROVISIONAL" and k[1].startswith("ft"))
    w = judge(*pair(k[2] + "[0]", k[1], tt=(LIM[k]["max_tt"] + 1, 0)), tn=k[0])[0]
    assert len(w) == 1 and "PROVISIONAL" in w[0]


@pytest.mark.parametrize("tn", ["dsdv_slice_x__t1", next(k[0] for k, v in LIM.items() if v["status"] == "OPEN" and k[1:] == ("ft0_o", "fclk_out_ft0_o"))])
def test_stock_window_without_a_value(tn):
    assert judge(*pair(tt=(171.6, -385), ff=(100, -385)), tn=tn)[0] == []
    for tt, ff in (((171.7, 0), (0, 0)), ((0, -385.1), (0, 0)), ((0, 0), (0, -385.1))):
        assert len(judge(*pair(tt=tt, ff=ff), tn=tn)[0]) == 1
    assert "by 10.0 ps" in judge(*pair(tt=(60, 0)), tn=tn, hi=50)[0][0] and "stock window" in judge(*pair(), tn=tn)[1][0]


def test_status_clock_is_compared_with_its_own_line_only():
    k = next(k for k, v in LIM.items() if v["status"] == "MEASURED" and k[2] == F.STATUS_CLOCK)
    w, lines, rec = judge(*pair(UP, k[1], tt=(500.0, 400.0), ff=(400.0, LIM[k]["min_ff"])), tn=k[0])
    assert w == [] and rec["data_clock_outputs"] == [] and "PASS" in lines[0]
    w = judge(*pair(UP, k[1], tt=(300.0, 0.0), ff=(200.0, 0.0)), tn=k[0])[0]      # the clock was delayed until it leaves with the registers: hold
    assert len(w) == 1 and "FF 0.0 < min" in w[0]
    w, lines, _ = judge(*pair(UP, "cland_up_ready", tt=(999.0, 0), ff=(0, -999.0)), tn="dsdv_x")
    assert w == [] and "not checked, no limit" in lines[0] and "PASS" not in lines[0]


def test_unjudged_ports_are_named():
    w = judge([row(FCLK, "ft0_o", judged=0)], [row(FCLK, "ft0_o", judged=0)])[0]
    assert any("none of its data ports was judged" in x for x in w) and any("no arrival measured" in x for x in w)
    assert judge([], [])[0] == [] and judge([row("fclk_out_x", "-", bits=0, judged=0)], [row("fclk_out_x", "-", bits=0, judged=0)])[0] == []
    assert any("same ports" in x for x in judge(pair()[0], [])[0])


# ---- the log of the clock step ----
def test_log_of_the_step():
    assert F.log_errors(LOG, [FCLK], BUF) == ([], [])
    assert F.log_errors("", [], {}) == ([], [])                       # no outputs: nothing to report
    assert F.log_errors("OT_FWB SUMMARY ports=0 (no forwarded clock export with a data bus)\n", [], {}) == ([], [])


@pytest.mark.parametrize("a, b, word", [
    ("OT_FWB SUMMARY ports=1", "OT_FWB SUMMARY ports=0", "no OT_FWB SUMMARY"), ("OT_FWB SUMMARY", "x", "no OT_FWB SUMMARY"), ("OT_STB done", "OT_STB ERROR", "no OT_STB done"),
    ("buffers=2", "buffers=3", "another run"), (f"OT_FWB DONE {FCLK}", "OT_FWB DONE other", "no line for it"),
    *[("OT_STB done", f"STAGE1-FAST skip {h} group=balance t=1\nOT_STB done", h + " was skipped") for h in F.BALANCE]])
def test_every_log_stop(a, b, word):
    stops, warns = F.log_errors(LOG.replace(a, b), [FCLK], BUF)
    assert len(stops) == 1 and word in stops[0] and warns == [], (stops, warns)


@pytest.mark.parametrize("log, buf, word", [
    (LOG + "OT_FWB WARN: not applied (rolled back 3 buffers): x\n", {}, "rolled back"),
    (re.sub(r"OT_FWB DONE.*\n", f"OT_FWB {FCLK} WARN: no data/fclk arrival pair on clk, untouched\n", LOG), {}, "untouched")])
def test_a_step_that_ran_without_effect_is_a_warning(log, buf, word):
    stops, warns = F.log_errors(log, [FCLK], buf)
    assert stops == [] and len(warns) == 1 and word in warns[0]


def test_above_the_target_but_inside_the_window_is_silent():
    """leaf t71, stage 2 (S81-STREET): one port ends just above the 60 ps target, window up to 171.6; window_fail says nothing either: the limits judge the measurement"""
    line = "OT_FWB SUMMARY ports=3 padded=3 in_target=2 outside=1 window_fail={} rounds=16 hi=60 lo=-285 win=[-385,171.6]"
    for fail in (0, 1):
        log = re.sub(r"OT_FWB SUMMARY.*", line.format(fail), LOG)
        assert line.format(fail) in log and F.log_errors(log, [FCLK], BUF) == ([], [])


def test_a_buffer_on_the_status_clock_stops():
    for log, outs, buf in ((LOG, [FCLK], BUF), ("", [], {})):
        stops = F.log_errors(log, outs, {**buf, "fclk_out_cland_up_0_": 1})[0]
        assert len(stops) == 1 and "never be delayed" in stops[0]


# ---- the whole check with a stand-in for OpenROAD ----
FAKE = """#!/bin/sh
[ -n "$FAKE_FAIL" ] && exit 1
{ echo "#corner $FOG_CORNER rc $FOG_RC"; echo "#buffers fclk_out_ft0_o_0_ 2"
printf 'port\\tdata\\tbits\\tjudged\\tmax_ps\\tmax_bit\\tmax_tap\\tmin_ps\\tmin_bit\\tmin_tap\\tclock_tap\\tclock_late\\tclock_early\\n'
printf 'fclk_out_ft0_o[0]\\tft0_o\\t2\\t2\\t%s\\tft0_o[1]\\tclk\\t%s\\tft0_o[0]\\tclk\\tclk\\t70\\t70\\n' "$FAKE_MAX" "$FAKE_MIN"
[ -n "$FAKE_CUT" ] || echo "#END"; } > "$FOG_OUT"
[ -n "$FAKE_TOUCH" ] && echo x >> "$ODB"
exit ${FAKE_RC:-0}
"""


def run_check(kit, tmp_path, monkeypatch, stage="cts", **env):
    odb, sdc, lib, exe = (tmp_path / n for n in ("d.odb", "d.sdc", "a.lib", "or"))
    odb.write_text("db"), sdc.write_text(""), lib.write_text(""), exe.write_text(FAKE)
    exe.chmod(0o755)
    d = kit / "run/logs/asap7/x/base"
    d.mkdir(parents=True, exist_ok=True)
    (d / "4_1_cts.log").write_text(env.pop("log", LOG))
    for k, v in dict(dict(FAKE_MAX="50", FAKE_MIN="10"), **env).items():
        monkeypatch.setenv(k, v)
    rc = F.main(["check", str(kit), "--odb", str(odb), "--sdc", str(sdc), "--tt-libs", str(lib), "--ff-libs", str(lib), "--stage", stage, "--openroad", str(exe)])
    return rc, json.loads((kit / f"fclk_out_{stage}.json").read_text())


def test_check_end_to_end(kit, tmp_path, monkeypatch, capsys):
    rc, rec = run_check(kit, tmp_path, monkeypatch)
    assert rc == 0 and rec["verdict"] == "PASS" and rec["odb_sha256"] == F.sha(tmp_path / "d.odb") and rec["parasitics"] == "placement"
    out = capsys.readouterr().out
    assert "MEASURED max_TT 380.2 min_FF -283" in out and "sha256 2b5d24935863" in out
    rc, rec = run_check(kit, tmp_path, monkeypatch, log="")
    assert rc == 3 and rec["verdict"] == "STOP" and "STOP no OT_FWB SUMMARY" in (kit / "fclk_out_cts_advisory.log").read_text()


@pytest.mark.parametrize("stage", ["cts", "routed"])
def test_outside_the_window_is_reported_and_goes_on(kit, tmp_path, monkeypatch, capsys, stage):
    rc, rec = run_check(kit, tmp_path, monkeypatch, stage=stage, FAKE_MAX="400")
    adv = (kit / f"fclk_out_{stage}_advisory.log").read_text()
    assert rc == 0 and rec["verdict"] == "WARN" and rec["stops"] == [] and not (kit / "DO_NOT_COUNT").exists()
    for text in (rec["warnings"][0], adv, capsys.readouterr().out):
        assert "fclk_out_ft0_o[0] ft0_o outside its window: TT 400.0 > max 380.2 by 19.8 ps" in text
    assert adv.startswith("OT_POSTCTS_ADVISORY ")


def test_routed_does_not_read_the_log(kit, tmp_path, monkeypatch):
    rc, rec = run_check(kit, tmp_path, monkeypatch, stage="routed", log="")
    assert rc == 0 and rec["parasitics"] == "extract" and rec["stage"] == "routed" and rec["verdict"] == "PASS"


@pytest.mark.parametrize("env", [dict(FAKE_FAIL="1"), dict(FAKE_CUT="1"), dict(FAKE_TOUCH="1"), dict(FAKE_RC="1")])
def test_a_measurement_that_fails_is_loud_and_goes_on(kit, tmp_path, monkeypatch, env):
    rc, rec = run_check(kit, tmp_path, monkeypatch, **env)
    assert rc == 0 and rec["verdict"] == "NOT_CHECKED" and "not checked" in rec["warnings"][0]


def test_a_changed_limits_file_is_not_used(kit, tmp_path, monkeypatch):
    (kit / F.KIT_LIMITS).write_text((kit / F.KIT_LIMITS).read_text().replace("380.2", "980.2"))
    rec = run_check(kit, tmp_path, monkeypatch)[1]
    assert rec["verdict"] == "NOT_CHECKED" and "not the file the kit was generated with" in rec["warnings"][0]


def test_signoff_carries_the_result(kit, tmp_path, monkeypatch):
    import signoff
    assert signoff.fclk_out_record(kit) is None
    run_check(kit, tmp_path, monkeypatch, FAKE_MAX="400")
    r = signoff.fclk_out_record(kit)
    assert r["cts"]["verdict"] == "WARN" and "by 19.8 ps" in r["cts"]["warnings"][0] and r["cts"]["odb_sha256"] and "routed" not in r
    (kit / "fclk_out_routed.json").write_text("{")
    assert signoff.fclk_out_record(kit)["routed"]["verdict"] == "UNREADABLE"


# ---- Tcl ----
def tcl(body, lib):
    exe = shutil.which("tclsh")
    if not exe:
        pytest.skip("no tclsh")
    r = subprocess.run([exe], input=f"{lib}\n{body}\n", capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout.split("\n")[:-1]


MEAS = f"set ::fog_lib_only 1; source {HERE / 'fclk_out_measure.tcl'}"


def test_one_arrival_for_the_same_tap_and_both_windows_for_different_ones():
    # clock 70 early .. 100 late; data 300 early .. 420 late
    assert tcl("puts [fog_value tt 1 420 300 100 70]; puts [fog_value tt 0 420 300 100 70]; puts [fog_value ff 1 {} 300 100 70]", MEAS) == ["320 230", "350 200", "{} 230"]
    assert tcl("puts [fog_worst {5 a} 6 b hi]; puts [fog_worst {5 a} 6 b lo]; puts [fog_worst {} 6 b lo]; puts [fog_worst {5 a} {} b hi]", MEAS) == ["6 b", "5 a", "6 b", "5 a"]
    assert tcl("puts [fog_data_names ft0_o]; puts [fog_data_names cland_up]", MEAS) == ["ft0_o cland_fstart_out_ft0_o", "cland_up_ready cland_up_fault"]


def test_the_balance_never_touches_the_status_clock():
    lib = f"set ::ot_fwb_lib_only 1; source {HERE / 'fwdclk_balance.tcl'}"
    assert tcl("puts [ot_fwb_never cland_up][ot_fwb_never ft0_o][ot_fwb_never cland_up2]", lib) == ["100"]
    # ot_fwb_run on a block whose cland_up has a data bus: it is left out by name before any bus is looked for
    body = """
proc bt {m n io} { switch $m { getName { return $n } getIoType { return $io } getNet { return net } } }
foreach {o n} {b1 fclk_out_cland_up[0] b2 cland_up[0]} { proc $o {m} "bt \\$m {$n} OUTPUT" }
proc blk {m args} { switch $m { getCoreArea { return core } getBTerms { return {b1 b2} } } }
namespace eval ord {}; proc ord::get_db_block {} { return blk }
proc get_ports {args} { error "looked for a data bus" }
set ::env(OT_FWB_BUFS) " "
ot_fwb_run"""
    assert tcl(body, lib) == ["OT_FWB fclk_out_cland_up[0] skip: status clock, never delayed", "OT_FWB SUMMARY ports=0 (no forwarded clock export with a data bus)"]
