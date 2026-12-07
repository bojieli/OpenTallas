"""FAILFAST-1 (2026-11-11): progress-based stop rules (physical/common_flow/failfast_rules.py), the autopilot classes they reach,
and the duplicate-attempt report of the dry-run scanner.  Local, no Docker/OpenROAD.
    python3 -m pytest -q tools/autopilot/test_failfast_rules.py"""
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "physical/common_flow"))
sys.path.insert(0, str(HERE))
import failfast_rules as R  # noqa: E402
import failfast_scan as FS  # noqa: E402
import failfast_hostscan as HS  # noqa: E402

C = R.config_values({}, "")


def rep(total, h=None, layer="-"):
    """congestion report text with `total` overflow: h to the horizontal entry, the rest vertical"""
    h = total // 2 if h is None else h
    s = ""
    for kind, c in (("Horizontal", h), ("Vertical", total - h)):
        if c:
            s += ("violation type: %s congestion\n\tsrcs: net:a net:b\n\tcomment: capacity:20 usage:%d congestion:%d\n"
                  "\tbbox = (1.0, 2.0) - (1.5, 2.5) on Layer %s\n" % (kind, 20 + c, c, layer))
    return s


def log_iters(*rounds):
    """GRT-0102 lines for rounds [len, len, ...]; NDR relaxation between rounds"""
    out = ["[INFO GRT-0101] Running extra iterations to remove congestion."]
    for k, n in enumerate(rounds):
        out += ["[INFO GRT-0102] Start extra iteration %d/30" % i for i in range(1, n + 1)]
        if k < len(rounds) - 1:
            out.append("[WARNING GRT-0273] Disabled NDR (to reduce congestion) for net: clk_t2")
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------------------------------- parsing
def test_report_and_iteration_parsing():
    r = R.parse_report(rep(1500, h=1000, layer="M5"))
    assert (r["total"], r["H"], r["V"], r["layers"]) == (1500, 1000, 500, {"M5": 1500})
    assert R.parse_report(rep(7))["layers"] == {}                      # mid-route reports name no layer
    s = R.scan_lines(log_iters(15, 15, 7).splitlines())
    assert R.iteration_state(s["iters"]) == (37, 7, 15, 2) and s["ndr"] == 2
    assert R.iteration_state([]) == (0, 0, 0, 0)


def test_config_precedence():
    assert R.config_values({}, "export OT_FF_DRT_MAX_VIOL = 500\n")["OT_FF_DRT_MAX_VIOL"] == 500
    assert R.config_values({"OT_FF_DRT_MAX_VIOL": "700"}, "export OT_FF_DRT_MAX_VIOL = 500\n")["OT_FF_DRT_MAX_VIOL"] == 700
    assert R.config_values({"OT_FF_DRT_MAX_VIOL": "x"}, "")["OT_FF_DRT_MAX_VIOL"] == 10000                 # malformed: default
    assert C["OT_FF_DRT_MAX_VIOL"] == 10000 and C["OT_FF_DRT_ITER"] == 20 and C["OT_FF_HOLD_CAPS"] == 0


# ---------------------------------------------------------------------------------------------------- (a) GRT
def entry(cum, total, n=5):
    return {"cum": cum, "n": n, "total": total, "H": total // 2, "V": total - total // 2, "layers": {}, "mtime": float(cum)}


def write_run(k, log, reports, t=None):
    lg = k / "run/logs/asap7/t/base"
    rp = k / "run/reports/asap7/t/base"
    lg.mkdir(parents=True, exist_ok=True)
    rp.mkdir(parents=True, exist_ok=True)
    (lg / "5_1_grt.tmp.log").write_text(log)
    for n, txt in reports.items():
        (rp / ("congestion-%d.rpt" % n)).write_text(txt)
        if t:
            os.utime(rp / ("congestion-%d.rpt" % n), (t, t))
    return lg, rp


# ---------------------------------------------------------------------------------------------------- (b) DRT
def drt(vals):
    return [("%d" % i, v) for i, v in enumerate(vals)]


def test_drt_flat_above_10000_at_iteration_20_stops():
    s = drt([50000] * 16 + [30000, 29950, 29900, 29800])            # 20 iterations, the last 3 fell 0.7 % in all
    d = R.drt_decide(s, C)
    assert d and d["rule"] == "DRT_NO_PROGRESS" and d["iteration"] == 20 and d["violations"] == 29800
    assert R.drt_line(d, stamp=False).startswith("OT_DRT_NO_PROGRESS stage=route class=DRT_NO_PROGRESS: iteration 20 has 29800")


def test_drt_falling_5_percent_per_iteration_is_not_stopped():
    v = [100000 * 0.93 ** i for i in range(40)]                     # 7 % per iteration, > 10,000 for a long time
    for i in range(1, 41):
        assert R.drt_decide(drt([int(x) for x in v[:i]]), C) is None, i


def test_drt_guards():
    assert R.drt_decide(drt([50000] * 19), C) is None                               # before iteration 20
    assert R.drt_decide(drt([9000] * 30), C) is None                                # <= 10,000: flat is fine
    assert R.drt_decide(drt([50000] * 30), R.config_values({"OT_FF_DRT": "0"})) is None
    assert R.drt_decide(drt([50000] * 30), R.config_values({"OT_FF_DRT_ITER": "40"})) is None
    assert R.drt_decide(drt([50000] * 20 + [0, 0, 0]), C) is None                   # clean: zero before = no division


def test_drt_log_parse_and_judge(tmp_path):
    lines = []
    for i in range(25):
        lines += ["[INFO DRT-0195] Start %dth optimization iteration." % i, "    Completing 10%% with 40000 violations.",
                  "[INFO DRT-0199]   Number of violations = 40000."]
    lines += ["[INFO DRT-0195] Start 3rd stubborn tiles iteration.", "[INFO DRT-0199]   Number of violations = 39000."]
    s = R.scan_lines(lines)
    assert len(s["drt"]) == 26 and s["drt"][-1] == ("S3", 39000)
    k = tmp_path / "w"
    lg = k / "run/logs/asap7/t/base"
    lg.mkdir(parents=True)
    (lg / "5_2_route.tmp.log").write_text("\n".join(lines) + "\n")
    out = R.judge(str(k), 0, None, env={})
    assert len(out) == 1 and out[0].startswith("OT_DRT_NO_PROGRESS stage=route")


# ---------------------------------------------------------------------------------------------------- (c) hold
CAP = "OT_HOLD_GUARD chunk %d: buffer cap 4000 reached (RSZ-0060), continuing"
STALL = "OT_HOLD_STALL NEEDS_RTL (hold repair over 3 h): R2R=6544@-101 -> /x/ot_hold_stall_grt.rpt"


def test_hold_two_caps_or_stall():
    s = R.scan_lines([CAP % 1, "[ERROR RSZ-0060] Max buffer count reached", "x", CAP % 2])
    assert s["caps"] == 2                                                       # the caught tool error itself is not a second hit
    assert R.hold_decide(9, None, C) is None                                    # cap clause off by default (COORD 11-11)
    C2 = R.config_values({"OT_FF_HOLD_CAPS": "2"})
    assert R.hold_decide(1, None, C2) is None
    d = R.hold_decide(2, None, C2)
    assert d["rule"] == "HOLD_STRUCTURAL" and "2 times" in d["why"]
    assert R.hold_decide(0, R.scan_lines([STALL])["stall"], C)["why"].startswith("OT_HOLD_STALL")
    assert R.hold_line(d, "cts", stamp=False).startswith("OT_HOLD_STRUCTURAL stage=cts failfast class=HOLD_STRUCTURAL")


def test_hold_exemptions():
    assert R.hold_decide(5, STALL, R.config_values({"OT_FF_HOLD": "0"})) is None
    assert R.hold_decide(5, STALL, C, "export OT_HOLD_STRUCTURAL_ADVISORY = 1\n") is None
    assert R.hold_decide(1, None, R.config_values({"OT_FF_HOLD_CAPS": "1"}))


def test_judge_hold_counts_cts_and_grt_of_this_run_only(tmp_path):
    k = tmp_path / "w"
    lg = k / "run/logs/asap7/t/base"
    lg.mkdir(parents=True)
    (lg / "4_1_cts.log").write_text(CAP % 1 + "\n")
    (lg / "5_1_grt.tmp.log").write_text("x\n" + CAP % 1 + "\n")
    assert R.judge(str(k), 0, None, env={}) == []                                # default: cap clause off
    out = R.judge(str(k), 0, None, env={"OT_FF_HOLD_CAPS": "2"})
    assert len(out) == 1 and out[0].startswith("OT_HOLD_STRUCTURAL stage=grt failfast")
    os.utime(lg / "4_1_cts.log", (100, 100))                                 # the CTS log belongs to an earlier run
    assert R.judge(str(k), time.time() - 5, None, env={"OT_FF_HOLD_CAPS": "2"}) == []


# ---------------------------------------------------------------------------------------------------- autopilot / kit-wave class
def test_autopilot_and_wave_classes():
    import autopilot as AP
    import kit_wave as KW
    grt = "OT_GRT_NO_PROGRESS stage=grt class=GRT_NO_PROGRESS: after 60 extra iterations total overflow 8700"
    drt_l = "OT_DRT_NO_PROGRESS stage=route class=DRT_NO_PROGRESS: iteration 20 has 29800 violations"
    hold = "OT_HOLD_STRUCTURAL stage=cts failfast class=HOLD_STRUCTURAL: hold repair hit the buffer cap (RSZ-0060) 2 times (limit 2)"
    assert AP.classify({"drt_no_progress": drt_l}, {"exit": 21}) == ("STRUCTURAL", "drt-no-progress", drt_l)
    assert AP.classify({"hold_structural": hold}, {"exit": 21})[1] == "hold-structural"
    src = AP.PROBE_CLASSIFY
    i = src.index("pat = {")
    j = src.index("}", src.index('"orfs_error"', i)) + 1
    pat = eval(src[i + len("pat = "):j], {})
    import re
    assert re.search(pat["drt_no_progress"], "x\n" + drt_l + "\n").group(0) == drt_l
    assert re.search(pat["hold_structural"], "x\n" + hold + "\n").group(0) == hold
    for kind, why, cls in (("drt-no-progress", drt_l, "ROUTING"), ("hold-structural", hold, "TIMING")):
        stage, st, c, msg = KW.queue_class({"status": "DONE-STRUCTURAL", "kind": kind, "reasons": why, "signoff": None})
        assert (st, c) == ("FAIL", cls), (kind, c)
        assert why[:40] in msg and msg.startswith(kind)


# ---------------------------------------------------------------------------------------------------- (d) duplicates
def row(host, pid, key, sha, age, kit, att=1):
    return {"pid": pid, "key": key, "plan_sha": sha, "age_h": age, "kit": kit, "attempt": att, "verdicts": []}


def test_duplicate_attempts_reported_older_first():
    w = "wave:s81/ev/ot_s81sl_leaf__t9"
    res = [{"host": "epyc4", "rows": [row("epyc4", 1333254, w, "", 47.0, "/a/attempt_3/gen/x", 3),
                                      row("epyc4", 2111492, w, "", 23.0, "/a/attempt_5/gen/x", 5),
                                      row("epyc4", 7, "wave:s81/ev/other", "", 5.0, "/b")]},
           {"host": "epyc2", "rows": [row("epyc2", 9, "name:lone", "ab12cd34", 3.0, "/c")]}]
    d = FS.duplicates(res)
    assert len(d) == 1 and d[0]["key"] == w and d[0]["older"] == "epyc4:1333254" and d[0]["reaper"] is True
    res[1]["rows"].append(row("epyc2", 10, "name:lone", "ab12cd34", 2.0, "/c2"))
    d = {x["key"]: x for x in FS.duplicates(res)}
    assert d["name:lone"]["reaper"] is False                                    # not a wave row: report only
    res[1]["rows"] = [row("epyc2", 9, "name:lone", "ab12cd34", 3.0, "/c"), row("epyc2", 10, "name:lone", "ff", 2.0, "/c2")]
    assert "name:lone" not in {x["key"] for x in FS.duplicates(res)}            # other plan sha: a variant, not a duplicate


def test_item_key():
    k = HS.item_key("/s/kw/runs/s81/kit-wave/s81/e9/items/ot_s81sl_leaf__t9/attempt_18/gen/x/", "dpkit-ot_s81sl_leaf__t9-1333254")
    assert k == ("wave:s81/e9/ot_s81sl_leaf__t9", "", True, 18)
    k = HS.item_key("/s/ot-jobs/x/work", "dpkit-sle_hc1__cl22c1ff36-138058")
    assert k == ("name:sle_hc1__cl22c1ff36", "22c1ff36", False, 0)


def test_payload_runs_standalone(tmp_path):
    """the ssh payload (rules module + host scan) compiles and executes without docker (an empty job list)"""
    import subprocess
    p = FS.payload()
    r = subprocess.run([sys.executable, "-I", "-c", p], capture_output=True, text=True, timeout=120, cwd=tmp_path)
    assert r.returncode == 0, r.stderr
    assert '"rows"' in r.stdout


def test_grt_overflow_stop_has_one_off_switch(tmp_path):
    """OWNER 11-14 removed the GRT overflow stop; OWNER 12-06 (OVERFLOW-STOP) brought back one (default on, test_grt_overflow_abort.py).
    OT_GRT_ABORT = 0 restores the 11-14 behaviour."""
    k, st = tmp_path / "w", tmp_path / "state.json"
    t0 = time.time() - 1000
    for rounds in ([30], [30, 30], [30, 30, 30]):
        write_run(k, log_iters(*rounds), {n: rep(90000) for n in (5, 10, 15, 20, 25, 30)}, t0 + 100)
        assert R.judge(str(k), t0, str(st), env={"OT_GRT_ABORT": "0"}, settle_s=0) == []
    assert R.judge(str(k), t0, str(st), env={}, settle_s=0)[0].startswith("OT_GRT_OVERFLOW_ABORT")


def test_drt_stall_stops_a_bobbing_route_below_the_10000_floor():
    """FLOW-FIX-2045 (kv3_io_cor: 38 h, iteration 51, violations bobbing around 250): no new best by 1 % in 12 iterations from iteration 40"""
    bob = [4000 - 60 * i for i in range(30)] + [260, 255, 252, 250, 258, 262, 249, 251, 256, 250, 254, 252, 249, 253, 250, 255, 251, 249]
    d = R.drt_decide(drt(bob), C)
    assert d and d["rule"] == "DRT_STALL" and d["window"] == 12 and d["best"] <= 252
    line = R.drt_line(d, stamp=False)
    assert line.startswith("OT_DRT_NO_PROGRESS stage=route class=DRT_STALL") and "FLOW-FIX-2045" in line
    assert R.drt_decide(drt(bob[:36]), C) is None                                    # before iteration 40
    assert R.drt_decide(drt(bob), R.config_values({"OT_FF_DRT_STALL": "0"})) is None
    improving = [4000 - 70 * i for i in range(50)]
    assert R.drt_decide(drt(improving), C) is None                                   # still falling: kept running
    assert R.drt_decide(drt([3000] * 39 + [0] * 5), C) is None                       # converged to zero
    slow = [2000 - 15 * i for i in range(55)]                                         # 15 per iteration: a new best by > 1 % inside every window of 12
    assert R.drt_decide(drt(slow), C) is None


# ---------------------------------------------------------------------------------------------------- (d) GRT restarts without gain
def hist(*rounds, start=1000.0):
    """[[idx, mtime, total]] for rounds [[totals at idx 5, 10, ...], ...] in time order"""
    out, t = [], start
    for r in rounds:
        for k, v in enumerate(r):
            t += 100
            out.append([5 * (k + 1), t, v])
    return out


def test_noconverge_stops_after_two_restarts_without_gain():
    # OWNER 11-20 / MEM-RECLAIM-2200: t7-like job: 3 completed rounds at 60k -> 58k -> 59k, the 4th just started
    h = hist([82000, 60000, 58000], [80000, 59000, 58500], [81000, 60000, 59000], [82000])
    assert R.congestion_rounds(h) == [58000, 58500, 59000, 82000]
    d = R.noconverge_decide(h, C)
    assert d and d["tail"] == [58000, 58500, 59000] and d["restarts"] == 2
    line = R.noconverge_line(d)
    assert line.startswith("OT_GRT_NOCONVERGE stage=grt class=GRT_NOCONVERGE") and "58000 -> 58500 -> 59000" in line


def test_noconverge_keeps_a_round_that_still_gains_or_is_open():
    assert R.noconverge_decide(hist([60000, 50000], [60000, 49000], [70000]), C) is None            # only 2 completed rounds
    h = hist([60000, 50000], [60000, 49000], [60000, 30000], [70000])                               # last restart gained 39 %
    assert R.noconverge_decide(h, C) is None
    h = hist([60000, 30000], [60000, 29000], [60000, 28000], [70000])                               # first restart gained 50 %, last two flat: stop
    assert R.noconverge_decide(h, C)["tail"] == [30000, 29000, 28000]
    assert R.noconverge_decide(hist([5, 0], [5, 0], [5, 0], [7]), C) is None                        # routed (0 overflow) is not a stop
    assert R.noconverge_decide(hist([50, 40], [50, 40], [50, 40], [9]), dict(C, OT_FF_NOCONV=0)) is None
    assert R.noconverge_decide([], C) is None


def test_judge_keeps_history_in_the_state_file_and_stops_the_run(tmp_path):
    k = tmp_path / "w"
    lg, rp = k / "run/logs/asap7/t/base", k / "run/reports/asap7/t/base"
    lg.mkdir(parents=True)
    rp.mkdir(parents=True)
    (lg / "5_1_grt.tmp.log").write_text(log_iters(10, 10, 10, 3))
    st = str(tmp_path / "state.json")
    now = time.time()
    # a round per call: the report file of an index is overwritten by the next round (only the persisted history keeps the earlier ones)
    for r, (a, b) in enumerate([(60000, 58000), (59500, 58500), (60500, 59000), (70000, None)]):
        for n, v in ((5, a), (10, b)):
            if v is not None:
                p = rp / ("congestion-%d.rpt" % n)
                p.write_text(rep(v))
                t = now - 3000 + r * 600 + n
                os.utime(p, (t, t))
        out = R.judge(str(k), now - 4000, st, env={"OT_GRT_ABORT": "0"}, settle_s=0, now=now)
        assert out == [] or r == 3, (r, out)
    assert len(out) == 1 and out[0].startswith("OT_GRT_NOCONVERGE") and "58000 -> 58500 -> 59000" in out[0]
    assert R.judge(str(k), now - 4000, st, env={"OT_FF_NOCONV": "0", "OT_GRT_ABORT": "0"}, settle_s=0, now=now) == []


def test_noconverge_reaches_the_autopilot_and_wave_as_plan_design_grt_flat_overflow():
    import autopilot as AP
    import kit_wave as KW
    import re
    line = R.noconverge_line({"restarts": 2, "min_gain_pct": 20, "rounds": 3, "tail": [3, 3, 3]})
    assert AP.classify({"grt_noconverge": line}, {"exit": 21}) == ("STRUCTURAL", "grt-noconverge", line)
    src = AP.PROBE_CLASSIFY
    i = src.index("pat = {")
    j = src.index("}", src.index('"orfs_error"', i)) + 1
    pat = eval(src[i + len("pat = "):j], {})
    assert re.search(pat["grt_noconverge"], "x\n" + line + "\n").group(0) == line
    stage, st, cls, msg = KW.queue_class({"status": "DONE-STRUCTURAL", "kind": "grt-noconverge", "reasons": line, "signoff": None})
    assert (st, cls) == ("FAIL", "PLAN") and "design:grt_flat_overflow" in msg
    assert KW.typed_class("PLAN", "route", msg) == "design:grt_flat_overflow"
    assert "OT_GRT_NOCONVERGE" in (ROOT / "physical/common_flow/grt183_make.sh").read_text()


# ---------------------------------------------------------------------------------------------------- FLOW-FIX-0100 (f)
def test_round_wall_budget_is_noconverge_evidence_only_when_the_round_is_flat():
    c = dict(C, OT_GRT_ROUND_WALL_S=3600)
    h = [[5, 100, 60000], [10, 200, 58000], [5, 300, 59000]]          # round 2 started at t=200 (end of round 1), best 59000 (no 20 % gain)
    assert R.round_wall_decide(h, 200 + 3599, c) is None
    d = R.round_wall_decide(h, 200 + 3600, c)
    assert d and d["kind"] == "round_wall" and d["tail"] == [58000, 59000]
    line = R.noconverge_line(d)
    assert line.startswith("OT_GRT_NOCONVERGE stage=grt class=GRT_NOCONVERGE") and "round wall budget 3600" in line
    assert R.round_wall_decide([[5, 100, 60000], [10, 200, 58000], [5, 300, 20000]], 99999, c) is None      # falling fast: kept
    assert R.round_wall_decide(h, 99999, dict(c, OT_GRT_ROUND_WALL_S=0)) is None
    assert R.round_wall_decide(h[:2], 99999, c) is None                                                      # round 1 has no baseline


def rt_table(rows):
    out = ["   Iter   | Removed | Resized | Inserted | Cloned |  Pin  |   Area   |    WNS   |   StTNS    |   EnTNS    |  Viol  |  Worst  "]
    for i, (w, t, v) in enumerate(rows):
        out.append("%8d* |       0 |       2 |        0 |      0 |     0 |    +0.0%% | %.3f | %.1f | %.1f | %6d | u_x/D" % (i, w, t, t, v))
    return out


def test_rt_no_progress_stops_after_two_flat_passes():
    c = dict(C, OT_FF_RT_ROWS=10)
    flat = [(-185.3, -100800.4, 1081)] * 30
    assert R.rt_decide(R.rt_rows(rt_table(flat)), c)["kind"] == "repair_timing"
    assert R.rt_decide(R.rt_rows(rt_table(flat[:29])), c) is None                       # only 2 full passes: baseline + 1
    gain = [(-185.3, -100800.4, 1081)] * 10 + [(-185.3, -90000.0, 1000)] * 10 + [(-185.3, -90000.0, 1000)] * 10
    assert R.rt_decide(R.rt_rows(rt_table(gain)), c) is None                            # pass 2 gained 10 % TNS, only one flat pass after
    ok = [(-5.0, -50.0, 3)] * 10 + [(0.0, 0.0, 0)] * 20
    assert R.rt_decide(R.rt_rows(rt_table(ok)), c) is None                              # met
    assert R.rt_decide(R.rt_rows(rt_table(flat)), dict(c, OT_FF_RT=0)) is None
    line = R.noconverge_line(R.rt_decide(R.rt_rows(rt_table(flat)), c))
    assert "repair_timing no progress" in line and line.startswith("OT_GRT_NOCONVERGE")
    # only the last table counts (a new header resets)
    assert R.rt_decide(R.rt_rows(rt_table(flat) + rt_table(flat[:5])), c) is None


def test_judge_stops_a_grt_log_with_a_flat_repair_timing_table(tmp_path):
    k = tmp_path / "w"
    lg = k / "run/logs/asap7/t/base"
    lg.mkdir(parents=True)
    (k / "run/reports/asap7/t/base").mkdir(parents=True)
    (lg / "5_1_grt.tmp.log").write_text("\n".join(rt_table([(-185.3, -100800.4, 1081)] * 300)) + "\n")
    out = R.judge(str(k), 0, None, env={}, settle_s=0)
    assert len(out) == 1 and "repair_timing no progress" in out[0]
    assert R.judge(str(k), 0, None, env={"OT_FF_RT": "0"}, settle_s=0) == []
