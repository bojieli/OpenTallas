"""OVERFLOW-STOP (OWNER 12-06): global route is aborted on huge overflow, a congested global route never reaches repair / detailed route
(with or without -allow_congestion), and each stop writes a NEXT-ITERATION record.  Local, no OpenROAD.
    python3 -m pytest -q tools/die_plan/test_grt_overflow_abort.py"""
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CF = HERE.parents[1] / "physical/common_flow"
sys.path.insert(0, str(CF))
sys.path.insert(0, str(HERE.parents[0] / "autopilot"))
import failfast_rules as R  # noqa: E402

C = R.config_values({}, "")


def it(n, v, of=10):
    return "[INFO GRT-9130] OT congestion iteration %d/%d: 2D overflow %d (H 1 V 1) max 3 on 4 edges, delta -1." % (n, of, v)


def total(v):
    return "Total        1000       500           50.00%%             1 /  2 / %d" % v


def rpt(entries):
    return "".join("violation type: Horizontal congestion\n\tsrcs: net:u.a[%d]\n\tcomment: capacity:20 usage:%d congestion:%d\n"
                   "\tbbox = (%s, %s) - (%s, %s) on Layer M3\n" % (i, 20 + ov, ov, x, y, x + 1, y + 1) for i, (ov, x, y) in enumerate(entries))


def kit(tmp_path, log, name="5_1_grt.tmp.log", reports=None, config=""):
    k = tmp_path / "work"
    lg, rp = k / "run/logs/asap7/dp_leaf__t1/base", k / "run/reports/asap7/dp_leaf__t1/base"
    lg.mkdir(parents=True)
    rp.mkdir(parents=True)
    (lg / name).write_text("\n".join(log) + "\n")
    for n, text in (reports or {}).items():
        (rp / n).write_text(text)
    (k / "config.mk").write_text(config)
    return k


def test_thresholds_and_residual_clamp():
    assert (C["OT_GRT_ABORT"], C["OT_GRT_ABORT_ITER"], C["OT_GRT_ABORT_ITER_OVF"], C["OT_GRT_ABORT_FINAL_OVF"]) == (1, 10, 20000, 1000)
    assert R.config_values({"OT_GRT_RESID_MAX": "5000"}, "")["OT_GRT_RESID_MAX"] == 999
    assert R.config_values({"OT_GRT_RESID_MAX": "5000", "OT_GRT_ABORT": "0"}, "")["OT_GRT_RESID_MAX"] == 5000


def test_iteration_rule():
    assert R.ovf_iter_decide([(9, 90000)], C) is None                                  # before iteration 10
    assert R.ovf_iter_decide([(10, 20001)], C)["rule"] == "ITER_OVERFLOW"
    assert R.ovf_iter_decide([(5, 40000), (10, 8000)], C) is None                      # falling fast
    assert R.ovf_iter_decide([(5, 9000), (10, 8000)], C)["rule"] == "NOT_FALLING"
    assert R.ovf_iter_decide([(5, 900), (10, 900)], C) is None                         # under the final limit
    assert R.ovf_iter_decide([(10, 90000)], R.config_values({"OT_GRT_ABORT": "0"}, "")) is None


def test_scan_takes_the_running_pass_and_last_table():
    pts, final = R.ovf_scan([it(9, 50), it(10, 40), total(0), it(0, 70000), it(1, 60000)])
    assert pts == [(0, 70000), (1, 60000)] and final == 0
    assert R.ovf_scan([it(10, 1200), total(500)]) == ([], 500) and R.ovf_scan([it(10, 5000), total(1965)])[1] == 1965


def test_final_overflow_blocks_even_with_allow_congestion(tmp_path):
    k = kit(tmp_path, ["global_route -allow_congestion -congestion_iterations 10", total(0), total(1294)],
            reports={"congestion.rpt": rpt([(1294, 100.0, 100.0)])}, config="export GLOBAL_ROUTE_ARGS = -allow_congestion\n")
    line = R.ovf_judge(str(k), 0.0, env={"OT_GRT_ALLOW_CONGESTION": "1"})
    assert line.startswith("OT_GRT_OVERFLOW_ABORT stage=grt") and "type=leaf__t1" in line and "overflow=1294" in line
    rec = json.loads((k / "NEXT_ITERATION.json").read_text())
    assert rec["type"] == "leaf__t1" and rec["rule"] == "FINAL_OVERFLOW" and rec["hotspot"]["box_um"] == [86.0, 86.0, 129.0, 129.0]
    assert rec["hotspot"]["nets"] == ["u.a#"]


def test_small_final_overflow_continues(tmp_path):
    k = kit(tmp_path, [total(999)])
    assert R.ovf_judge(str(k), 0.0, env={}) is None and not (k / "NEXT_ITERATION.json").exists()


def test_judge_stops_a_running_route_also_with_failfast_off(tmp_path):
    k = kit(tmp_path, [it(0, 90000, of=15), it(10, 30000, of=15)])
    lines = R.judge(str(k), 0.0, env={"OT_FAILFAST": "0"}, settle_s=0)
    assert lines and "rule=ITER_OVERFLOW" in lines[0]


def test_stock_image_reads_the_iteration_reports(tmp_path):
    k = kit(tmp_path, ["[INFO GRT-0102] Start extra iteration 10/10"], reports={"congestion-10.rpt": rpt([(25000, 10.0, 10.0)])})
    assert "overflow=25000" in R.ovf_judge(str(k), 0.0, env={}, settle_s=0)
    assert R.ovf_judge(str(k), time.time() + 60, env={}, settle_s=0) is None           # an earlier run's report never counts


def test_route_gate_exit_status(tmp_path):
    k = kit(tmp_path, [total(2627)], name="5_1_grt.log")
    ff = str(CF / "failfast_rules.py")
    p = subprocess.run([sys.executable, "-I", ff, "ovf-route-gate", str(k)], capture_output=True, text=True)
    assert p.returncode == 3 and "OT_GRT_OVERFLOW_ABORT" in p.stdout
    k2 = kit(tmp_path / "b", [total(12)], name="5_1_grt.log")
    assert subprocess.run([sys.executable, "-I", ff, "ovf-route-gate", str(k2)]).returncode == 0


# ---- clock-first GRT (grt_clock_first.tcl): the clock-only pass is not the signal route (KV-OVF 12-16, kv3_pc_v1__cl7f648944__r8f64f1de3)
GCF_ON = "OT_GRT_CLOCK_FIRST installed: the first full global_route routes the clock nets first and keeps them"
GCF_SIG = "OT_GRT_CLOCK_FIRST phase 1: 4767 clock nets routed in 227 s; phase 2: 376463 other nets, 110729 clock runs reserved"
# the measured clock-only pass of the false stop (14 single-NDR-clock edges at iteration 10); NOT_FALLING fires on it without the markers
CLOCK_PASS = [it(0, 10148), it(1, 4191), it(2, 2407), it(3, 2663), it(4, 4750), it(5, 2679), it(6, 1192), it(7, 298), it(8, 6203),
              it(9, 6814), it(10, 4158)]


def test_scan_skips_the_clock_only_pass():
    assert R.ovf_scan([GCF_ON, "global_route -allow_congestion"] + CLOCK_PASS) == ([], None)
    assert R.ovf_scan([GCF_ON] + CLOCK_PASS + [total(0), GCF_SIG, it(0, 82691), it(1, 27951)], detail=True) == \
        ([(0, 82691), (1, 27951)], 0, True, False)          # signal pass running: the last table is still the clock pass's own
    assert R.ovf_scan([GCF_ON] + CLOCK_PASS + [total(1500)], detail=True) == ([], 1500, True, False)
    assert R.ovf_scan([GCF_ON] + CLOCK_PASS + [total(0), GCF_SIG, it(10, 174), total(174)], detail=True) == ([], 174, False, False)
    assert R.ovf_scan([GCF_ON] + CLOCK_PASS, detail=True) == ([], None, False, True)
    assert R.ovf_scan(CLOCK_PASS)[0][-1] == (10, 4158)                                  # no markers: read as before


def test_clock_first_transient_clock_pass_overflow_does_not_stop(tmp_path):
    k = kit(tmp_path, [GCF_ON, "global_route -congestion_iterations 10 -allow_congestion"] + CLOCK_PASS)
    assert R.ovf_judge(str(k), 0.0, env={}, settle_s=0) is None and not (k / "NEXT_ITERATION.json").exists()
    assert R.judge(str(k), 0.0, env={}, settle_s=0) == []
    k2 = kit(tmp_path / "b", [GCF_ON] + CLOCK_PASS + [total(0), GCF_SIG, it(0, 82691), it(5, 558), it(10, 174), total(174)])
    assert R.ovf_judge(str(k2), 0.0, env={}, settle_s=0) is None
    assert R.ovf_judge(str(k2), 0.0, env={}, route=True) is None


def test_clock_first_diverging_signal_pass_still_stops(tmp_path):
    k = kit(tmp_path, [GCF_ON] + CLOCK_PASS + [total(0), GCF_SIG, it(0, 90000, of=15), it(5, 9000, of=15), it(10, 8000, of=15)])
    line = R.ovf_judge(str(k), 0.0, env={}, settle_s=0)
    assert line and "rule=NOT_FALLING" in line and "overflow=8000" in line
    k2 = kit(tmp_path / "b", [GCF_ON] + CLOCK_PASS + [total(0), GCF_SIG, it(0, 90000, of=15), it(10, 30000, of=15)])
    assert "rule=ITER_OVERFLOW" in R.ovf_judge(str(k2), 0.0, env={}, settle_s=0)
    k3 = kit(tmp_path / "c", [GCF_ON] + CLOCK_PASS + [total(0), GCF_SIG, it(10, 900), total(1965)], name="5_1_grt.log")
    assert "rule=FINAL_OVERFLOW" in R.ovf_judge(str(k3), 0.0, env={}, route=True)      # the signal FINAL gate is unchanged


def test_clock_first_clock_pass_judged_on_its_own_final_table(tmp_path):
    k = kit(tmp_path, [GCF_ON] + CLOCK_PASS + [total(1500), GCF_SIG, it(0, 500)],
            reports={"congestion_clock_first.rpt": rpt([(1500, 300.0, 300.0)]), "congestion-0.rpt": rpt([(500, 10.0, 10.0)])})
    line = R.ovf_judge(str(k), 0.0, env={}, settle_s=0)
    assert "rule=FINAL_OVERFLOW" in line and "overflow=1500" in line and "clock-only pass" in line
    rec = json.loads((k / "NEXT_ITERATION.json").read_text())
    assert rec["pass"] == "clock" and rec["hotspot"]["box_um"] == [258.0, 258.0, 301.0, 301.0]    # the clock pass's report, not iteration 0's
    k2 = kit(tmp_path / "b", [GCF_ON] + CLOCK_PASS + [total(1500)], reports={"congestion-0.rpt": rpt([(500, 10.0, 10.0)])})
    assert "clock-only pass" in R.ovf_judge(str(k2), 0.0, env={}, settle_s=0)
    assert json.loads((k2 / "NEXT_ITERATION.json").read_text())["hotspot"] is None                 # unlocated rather than borrowed


def test_clock_first_open_clock_pass_skips_iteration_reports(tmp_path):
    reps = {"congestion-5.rpt": rpt([(2679, 10.0, 10.0)]), "congestion-10.rpt": rpt([(25000, 10.0, 10.0)])}
    k = kit(tmp_path, [GCF_ON] + CLOCK_PASS, reports=reps)
    assert R.ovf_judge(str(k), 0.0, env={}, settle_s=0) is None
    k2 = kit(tmp_path / "b", [GCF_ON] + CLOCK_PASS + [total(0), GCF_SIG, "[INFO GRT-0102] Start extra iteration 10/10"], reports=reps)
    assert "overflow=25000" in R.ovf_judge(str(k2), 0.0, env={}, settle_s=0)                      # signal pass: the fallback reads them


def test_non_clock_first_log_unchanged(tmp_path):
    k = kit(tmp_path, ["global_route -congestion_iterations 10"] + CLOCK_PASS)
    # At the final iteration wait for the uncapped table, then stop if it never arrives.
    now = time.time()
    assert R.ovf_judge(str(k), 0.0, env={}, settle_s=0, now=now) is None
    rec_line = R.ovf_judge(str(k), 0.0, env={}, settle_s=0, now=now + C["OT_GRT_ABORT_LAST_WAIT"] + 1)
    assert "rule=NOT_FALLING" in rec_line and "overflow=4158" in rec_line
    rec = json.loads((k / "NEXT_ITERATION.json").read_text())
    assert rec["rule"] == "NOT_FALLING" and rec["pass"] == "signal"


def _wrapper_kit(tmp_path, log):
    """kit dir + fake ORFS scripts dir for grt183_make.sh"""
    k = kit(tmp_path, ["old"], name="1_synth.log")
    shutil.copyfile(CF / "failfast_rules.py", k / "failfast_rules.py")
    (k / "grt183_resume.tcl").write_text("# hook\n")
    s = tmp_path / "scripts"
    s.mkdir()
    (s / "global_route.tcl").write_text("source_step_tcl PRE GLOBAL_ROUTE\nglobal_route\nset_propagated_clock [all_clocks]\n")
    (s / "detail_route.tcl").write_text("detailed_route\n")
    out = k / "run/logs/asap7/dp_leaf__t1/base/5_1_grt.tmp.log"
    body = "printf '%%s\\n' %s >> %s" % (" ".join("'%s'" % x for x in log), out)
    return k, s, out, body


def run_wrapper(k, s, body, env=None):
    e = dict(os.environ, OT_GRT183_WORK=str(k), OT_GRT183_SCRIPTS=str(s), OT_GRT_STALL_POLL="1", OT_GRT_STALL_KILL_WAIT="1")
    e.update(env or {})
    return subprocess.run(["bash", str(CF / "grt183_make.sh"), "bash", "-c", body], env=e, capture_output=True, text=True, timeout=120)


def test_wrapper_kills_a_running_route_and_writes_the_record(tmp_path):
    k, s, _out, body = _wrapper_kit(tmp_path, [it(0, 90000, of=15), it(10, 30000, of=15)])
    t = time.time()
    p = run_wrapper(k, s, body + "; sleep 60", env={"OT_GRT_EARLY_SETTLE_S": "0"})
    assert p.returncode == 21 and time.time() - t < 45, p.stdout + p.stderr
    assert "OT_GRT_STOP grt_overflow" in p.stdout and (k / "NEXT_ITERATION.json").is_file()
    assert "OT_GRT_ABORT gate" in (s / "global_route.tcl").read_text()
    assert (s / "detail_route.tcl").read_text().splitlines()[0].startswith("source %s/grt_ovf_route_gate.tcl" % k)


def test_wrapper_does_not_stop_the_clock_only_pass(tmp_path):
    k, s, _out, body = _wrapper_kit(tmp_path, [GCF_ON] + CLOCK_PASS)
    p = run_wrapper(k, s, body + "; sleep 4", env={"OT_GRT_EARLY_SETTLE_S": "0"})
    assert p.returncode == 0 and "OT_GRT_STOP" not in p.stdout, p.stdout + p.stderr
    assert not (k / "NEXT_ITERATION.json").exists()


def test_wrapper_no_residual_retry_for_a_congested_route(tmp_path):
    k, s, _out, body = _wrapper_kit(tmp_path, [total(3000), "[ERROR GRT-0116] Global routing finished with congestion."])
    p = run_wrapper(k, s, body + "; exit 2", env={"OT_GRT_RESID_MAX": "5000"})
    assert p.returncode == 21 and "re-running once" not in p.stdout, p.stdout


def test_wrapper_off_switch(tmp_path):
    k, s, _out, body = _wrapper_kit(tmp_path, [total(3000)])
    p = run_wrapper(k, s, body, env={"OT_GRT_ABORT": "0"})
    assert p.returncode == 0 and not (k / "NEXT_ITERATION.json").exists(), p.stdout


def test_autopilot_class_and_record(tmp_path):
    import autopilot as AP
    line = R.ovf_line({"type": "leaf__t1", "rule": "FINAL_OVERFLOW", "overflow": 2627, "why": "x", "hotspot": None})
    assert AP.classify({"grt_overflow_abort": line, "oom": "Killed"}, {"exit": 21}) == ("STRUCTURAL", "grt-overflow", line)
    out = tmp_path / "NEXT-ITERATION.tsv"
    j = {"ran_on": "epyc8", "path": "/srv/k", "id": "j1"}
    assert AP.record_next_iteration(j, line, out) and not AP.record_next_iteration(j, line, out)
    assert "leaf__t1\tepyc8\t2627" in out.read_text()


# ------------------------------------------------------------------ S1-RESID-CEILING 12-16
def test_config_mk_settles_the_residual_ceiling_above_the_driver_env():
    """Every kit runner passes `-e OT_GRT_RESID_MAX=...` as a generic stage-1 DEFAULT.  The environment used to beat config.mk, so that
    default silently overrode a lane's deliberate per-kit waiver value -- upward.  config.mk is the kit's own recorded decision and wins."""
    f5 = "export OT_GRT_ABORT_FINAL_OVF = 4000\nexport OT_GRT_RESID_MAX = 2000\n"      # F5 pv4cfde03b, the measured case
    assert R.config_values({}, f5)["OT_GRT_RESID_MAX"] == 2000
    assert R.config_values({"OT_GRT_RESID_MAX": "5000"}, f5)["OT_GRT_RESID_MAX"] == 2000   # was 3999 before this change
    assert R.config_values({"OT_GRT_RESID_MAX": "999"}, f5)["OT_GRT_RESID_MAX"] == 2000    # and a 999 driver may not lower it either
    # a lane that leaves config.mk silent still steers through the environment on purpose: QC-PLACE cl622 arm A passed 1999 that way
    qc = "export OT_GRT_ABORT_FINAL_OVF = 2000\n"
    assert R.config_values({"OT_GRT_RESID_MAX": "1999"}, qc)["OT_GRT_RESID_MAX"] == 1999
    assert R.config_values({"OT_GRT_RESID_MAX": "5000"}, qc)["OT_GRT_RESID_MAX"] == 1999   # still clamped by FINAL_OVF - 1
    # config.mk may also turn the residual continue OFF, and a driver default may not turn it back on
    assert R.config_values({"OT_GRT_RESID_MAX": "5000"}, "export OT_GRT_RESID_MAX = 0\n")["OT_GRT_RESID_MAX"] == 0
    # every other key keeps env-over-config: lanes set those from the process env deliberately
    assert R.config_values({"OT_GRT_ABORT_FINAL_OVF": "4000"}, "export OT_GRT_ABORT_FINAL_OVF = 2000\n")["OT_GRT_ABORT_FINAL_OVF"] == 4000
    assert "OT_GRT_RESID_MAX" in R.CONFIG_WINS and "OT_GRT_ABORT_FINAL_OVF" not in R.CONFIG_WINS


# The pv3d0d4d97 M9 r3 NEXT_ITERATION decision recorded these two counts in
# 4_2_tapbal_grt.log, before the first real signal GRT of the balanced tree.
TAP_PRE = "OT_TAP_GRT_PRE global_route -congestion_iterations 30 -allow_congestion -congestion_report_iter_step 5 -verbose"
TAP_COUNTS = [it(5, 1983, of=30), it(10, 1921, of=30)]


def test_tapbal_estimate_does_not_stop_on_transient_or_final_overflow(tmp_path):
    for name in ("4_2_tapbal_grt.log", "4_2_tapbal_grt.tmp.log"):
        k = kit(tmp_path / name, [TAP_PRE] + TAP_COUNTS, name=name)
        assert R.judge(str(k), 0, env={}) == []
        log = next(k.rglob(name))
        with log.open("a") as f:
            f.write("\n" + total(1921) + "\n")
        assert R.judge(str(k), 0, env={}) == []
        assert not (k / "NEXT_ITERATION.json").exists()


def test_tapbal_scope_requires_both_the_stage_and_the_allow_marker(tmp_path):
    for i, (name, marker) in enumerate([
        ("4_2_tapbal_grt.log", TAP_PRE.replace("-allow_congestion", "")),
        ("4_2_tapbal_grt.log", "global_route -allow_congestion"),
        ("5_1_grt.tmp.log", TAP_PRE),
        ("other_tapbal_grt.log", TAP_PRE),
    ]):
        k = kit(tmp_path / str(i), [marker] + TAP_COUNTS, name=name)
        assert "rule=NOT_FALLING" in R.judge(str(k), 0, env={})[0]
        rec = json.loads((k / "NEXT_ITERATION.json").read_text())
        assert (rec["log"], rec["iteration"], rec["overflow"]) == (name, 10, 1921)


def test_tapbal_estimate_cannot_mask_the_subsequent_real_route(tmp_path):
    k = kit(tmp_path, [TAP_PRE] + TAP_COUNTS + [total(1921)], name="4_2_tapbal_grt.log")
    main = next(k.rglob("4_2_tapbal_grt.log")).with_name("5_1_grt.log")
    main.write_text("\n".join(TAP_COUNTS))
    assert "rule=NOT_FALLING" in R.judge(str(k), 0, env={})[0]
    assert json.loads((k / "NEXT_ITERATION.json").read_text())["log"] == main.name
    main.write_text(total(2001))
    for route in (False, True):
        assert "overflow=2001" in R.ovf_judge(str(k), 0, env={}, route=route)
    main.write_text(total(0))
    assert R.judge(str(k), 0, env={}) == []
