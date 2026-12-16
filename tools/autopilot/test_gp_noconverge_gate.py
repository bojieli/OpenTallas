"""KW-FIX-44 PLACE-NOCONVERGE gate: gp_noconverge.py --gate verdicts, the PRE_RESIZE Tcl hook, gen_phys install,\nand agreement with the DIE-HBM-97 classifier (kit_wave.gpl_cap_noconverge)."""
import os, shutil, subprocess, sys, tempfile
from pathlib import Path
import pytest
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gp_noconverge as G

CAP = "[WARNING GPL-1010] GPL reached the maximum number of iterations for nesterov 5000. Placement may have failed to converge.\n"
TAIL = "[INFO GPL-1014] Final placement area: 19569.01 (+0.00%)\n"


def log(last, cap=True, n=50):
    rows = "".join(f"     {10 * (i + 1):5d} |   {0.9 - (0.9 - last) * i / (n - 1):.4f} |  6.43e+07 |   -0.04% |  2.67e+11 |      \n"
                   for i in range(n))
    return "[INFO GPL-0084] ---- Execute Nesterov Global Placement.\n" + rows + (CAP if cap else "") + TAIL


def test_kv_line_vc_shape_stops():
    v, why = G.gate(log(0.3704))
    assert v == "STOP" and why.startswith("PLACE-NOCONVERGE: ") and "0.3704 > 0.1" in why and "5000" in why


def test_converged_run_passes():
    assert G.gate(log(0.0990, cap=False))[0] == "OK"


def test_cap_at_or_below_limit_passes():
    assert G.gate(log(0.1000))[0] == "OK"
    assert G.gate(log(0.0950))[0] == "OK"


def test_rows_after_the_cap_line_are_ignored():
    # only the overflow at the cap decides; a later pass's rows do not mask it
    t = log(0.37) + "     10 |   0.0500 |  6.4e+07 |  0% |  1e+11 |\n"
    assert G.gate(t)[0] == "STOP"


def test_threshold_is_configurable():
    assert G.gate(log(0.37), overflow=0.4)[0] == "OK"


def test_cli_exit_codes_and_marker(tmp_path):
    lg, mk = tmp_path / "3_3_place_gp.log", tmp_path / "FAIL_PLACE_NOCONVERGE"
    lg.write_text(log(0.37))
    assert G.main(["--gate", str(lg), "--marker", str(mk)]) == 3
    assert mk.read_text().startswith("PLACE-NOCONVERGE: global placement stopped")
    lg.write_text(log(0.05, cap=False))
    assert G.main(["--gate", str(lg)]) == 0
    assert G.main(["--gate", str(tmp_path / "missing.log")]) == 0


def run_hook(kit, env):
    """a script file, as OpenROAD sources the hook: a Tcl error ends it (stdin tclsh would go on to the next line)"""
    drv = kit / "drv.tcl"
    drv.write_text(f"source {kit}/gp_noconverge_gate.tcl\nputs HOOK_DONE\n")
    return subprocess.run(["tclsh", str(drv)], text=True, capture_output=True, env=env)


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh")
@pytest.mark.parametrize("last,cap,env,stops", [(0.37, True, {}, True), (0.05, False, {}, False),
                                                (0.37, True, {"OT_GPL_NOCONV": "0"}, False),
                                                (0.37, True, {"OT_GPL_NOCONV_OVERFLOW": "0.5"}, False)])
def test_tcl_hook(tmp_path, last, cap, env, stops):
    kit = tmp_path / "kit"; logs = kit / "run" / "logs"; logs.mkdir(parents=True)
    shutil.copy(HERE.parent / "die_plan" / "gp_noconverge_gate.tcl", kit)
    shutil.copy(HERE / "gp_noconverge.py", kit)
    (logs / "3_3_place_gp.log").write_text(log(last, cap))
    e = dict(os.environ, LOG_DIR=str(logs), **env)
    r = run_hook(kit, e)
    out = r.stdout + r.stderr
    assert ("HOOK_DONE" not in out) == stops, out
    assert (kit / "FAIL_PLACE_NOCONVERGE").exists() == stops
    if stops:
        assert "PLACE-NOCONVERGE: global placement stopped" in out


def test_tcl_hook_without_log_is_inert(tmp_path):
    if shutil.which("tclsh") is None:
        pytest.skip("tclsh")
    kit = tmp_path / "kit"; kit.mkdir()
    shutil.copy(HERE.parent / "die_plan" / "gp_noconverge_gate.tcl", kit)
    r = run_hook(kit, dict(os.environ, LOG_DIR=str(kit / "none")))
    assert "HOOK_DONE" in r.stdout and "NOT RUN" in r.stdout


def test_restarted_passes_first_capped_pass_above_limit_decides():
    ok_pass = log(0.05)                     # capped at 0.05: not this class
    assert G.gate(ok_pass)[0] == "OK"
    assert G.gate(ok_pass + log(0.30))[0] == "STOP"
    assert G.gate(log(0.30) + log(0.05, cap=False))[0] == "STOP"


@pytest.mark.parametrize("text", [log(0.3704), log(0.0990, cap=False), log(0.1000), log(0.05) + log(0.30),
                                  log(0.30) + log(0.05, cap=False), "", "no table\n" + CAP])
def test_gate_agrees_with_the_wave_classifier(text):
    """the stop (this gate) and the label (kit_wave.gpl_cap_noconverge, DIE-HBM-97) read a log the same way"""
    import kit_wave as KW
    assert (G.gate(text)[0] == "STOP") == bool(KW.gpl_cap_noconverge(text))


def test_stopped_run_still_carries_the_classifier_evidence(tmp_path):
    """the gate stops at 3_4, so 3_3_place_gp.log is complete: the wave/autopilot probes still see GPL-1010 + its row"""
    import kit_wave as KW
    assert KW.gpl_cap_noconverge(log(0.37)).startswith("GPL-1010 Nesterov pass cap hit at iteration 500 with overflow 0.370")


def test_gen_installs_the_gate_once(tmp_path, monkeypatch):
    sys.path.insert(0, str(HERE.parent / "die_plan"))
    import gen_phys
    monkeypatch.delenv("OT_PLACE_MAX_TRANSITION", raising=False)
    got = gen_phys.install_gp_noconverge_gate(tmp_path, ["export PLACE_DENSITY = 0.5"])
    assert got[:2] == [
        "# KW-FIX-44 PLACE-NOCONVERGE: GPL at its iteration cap with overflow > 0.1 ends the run before resize",
        "export PRE_RESIZE_TCL = /work/gp_noconverge_gate.tcl"]
    # R-FLOW 11-13 (RULEBOOK-1113): the same hook carries the place fanout limit of an R-FLOW kit class
    if not os.environ.get("OT_PLACE_MAX_FANOUT") and os.environ.get("OT_RFLOW") != "1":
        assert "export OT_PLACE_MAX_TRANSITION = 320" in got[2:]
        assert not any(line.startswith("export OT_PLACE_MAX_FANOUT") for line in got[2:])
        if os.environ.get("OT_RFLOW") != "0":
            assert "export OT_PLACE_MAX_FANOUT = 32" in gen_phys.install_gp_noconverge_gate(tmp_path, [], "s81")
    assert (tmp_path / "gp_noconverge_gate.tcl").is_file() and (tmp_path / "gp_noconverge.py").is_file()
    other = tmp_path / "o"; other.mkdir()
    assert gen_phys.install_gp_noconverge_gate(other, ["export PRE_RESIZE_TCL = /work/mine.tcl"]) == []
    assert not (other / "gp_noconverge_gate.tcl").exists()


def test_hpwl_growth_takes_the_repair_step_out():
    """S81 leaf t37 attempt 8: buffers of the non-virtual repair add 3 % (6.671e6 -> 6.914e6).  The repair step is not
    growth, and (11-19) neither is the spread before the placement converged: the pre-repair rows are all above overflow
    0.30, so only the 1.133 after the repair counts."""
    import gp_noconverge as G
    row = lambda i, o, h: "%9d |   %.4f |  %.6e |   +0.00%% |  1.0e-08 |      " % (i, o, h)
    pre = [row(0, 0.7515, 5.578922e6), row(310, 0.5144, 5.660772e6), row(360, 0.3358, 6.671055e6)]
    rep = "[INFO GPL-0100] Timing-driven iteration 2/2, virtual: false."
    virt = "[INFO GPL-0100] Timing-driven iteration 1/2, virtual: true."
    post = [row(370, 0.3872, 6.913760e6), row(385, 0.2393, 7.834546e6)]
    log = "\n".join(pre[:2] + [virt] + pre[2:] + [rep] + post) + "\n"
    r, parts = G.hpwl_growth(log, 7.8347e6)
    assert len(parts) == 1 and abs(parts[0] - 1.1332) < 1e-3 and abs(r - 1.1332) < 1e-3
    assert G.hpwl_gate(log, 7.8347e6)[0] == "OK"                         # was STOP at 1.36 x on pre-convergence spreading
    assert G.hpwl_gate(log, 9.2e6)[0] == "STOP"                          # 9.2 / 6.914 = 1.33 after the repair: still caught
    old = G.hpwl_segments(log, conv=None)                                # the reading before 11-19, kept for reference
    assert len(old) == 2 and abs(old[0][-1] / min(old[0]) - 1.1958) < 1e-3
    one = "\n".join(pre + post) + "\n"                                  # no repair: converged at the 0.2393 row only
    assert abs(G.hpwl_growth(one, 7.8347e6)[0] - 7.8347e6 / 7.834546e6) < 1e-9
    assert G.hpwl_growth("\n".join(pre) + "\n", 7.8347e6) == (1.0, []) and G.hpwl_gate("\n".join(pre) + "\n", 9e9)[0] == "OK"
    drift = "\n".join(pre[:2] + [rep, row(370, 0.39, 5.8e6), row(400, 0.25, 9.0e6)]) + "\n"
    assert G.hpwl_gate(drift, 9.0e6)[0] == "STOP"                        # drift after the last repair is still caught


def test_hpwl_growth_counts_only_converged_rows_t27():
    """FABLE-FIX-S81-LEAF 11-19, S81 leaf t27 proof kits (D8e): HPWL is flat at 4.33e6 um from iteration 0 to overflow 0.41 and
    reaches 6.0e6 at 0.19; the old reading (exit / run minimum) gave 1.39 (STOP) on one kit and 1.275 (OK) on its twin 300
    flops smaller, all of it before the repair.  From the first row at overflow <= 0.30 the growth is 1.18 and 1.10."""
    import gp_noconverge as G
    row = lambda i, o, h: "%9d |   %.4f |  %.6e |   +0.00%% |  1.0e-08 |      " % (i, o, h)
    virt = "[INFO GPL-0100] Timing-driven iteration 1/2, virtual: true."
    rep = "[INFO GPL-0100] Timing-driven iteration 2/2, virtual: false."
    relay = [row(0, 0.8036, 4.331097e6), row(80, 0.7728, 4.317853e6), row(300, 0.6580, 4.341851e6), virt, row(340, 0.4149, 4.385265e6),
             row(350, 0.3573, 4.761265e6), row(360, 0.2494, 5.154157e6), row(370, 0.2707, 5.414911e6), row(380, 0.2594, 5.684366e6),
             row(390, 0.1861, 6.002058e6), rep, row(390, 0.1861, 6.064049e6)]
    log = "\n".join(relay) + "\n"
    assert abs(6.0639e6 / G.hpwl_min(log) - 1.404) < 2e-3                 # the old reading: over 1.3 on spreading alone
    r, parts = G.hpwl_growth(log, 6.0639e6)
    assert len(parts) == 2 and abs(parts[0] - 6.002058e6 / 5.154157e6) < 1e-9 and parts[1] <= 1.0 and abs(r - 1.1645) < 1e-3
    v, why = G.hpwl_gate(log, 6.0639e6)
    assert v == "OK" and "converged minimum" in why and "run minimum 4.3179e+06" in why
    assert G.hpwl_gate(log, 8.2e6)[0] == "STOP"                           # 1.1645 x (8.2 / 6.064) = 1.57 after the repair
    # a row that bounces back over 0.30 after convergence still counts (370: 0.2707 here; t37 0.3872 after its repair).
    # FLEET-OPS-R5 12-15: only a routability REVERT re-arms the latch, and there is none here, so this is exactly 11-19
    bounce = "\n".join([row(0, 0.80, 4.0e6), row(100, 0.29, 5.0e6), row(110, 0.45, 5.2e6), row(120, 0.20, 7.0e6)]) + "\n"
    assert abs(G.hpwl_growth(bounce, 7.0e6)[0] - 1.4) < 1e-9 and G.hpwl_gate(bounce, 7.0e6)[0] == "STOP"
    assert G.hpwl_segments(bounce) == [[5.0e6, 5.2e6, 7.0e6]]


def test_routability_revert_rows_are_not_the_converged_minimum():
    """FLEET-OPS-R5 12-15 (S81-SVC-HPWL census).  A routability-driven run reverts to its snapshot at every routability
    iteration (GPL-0087) and prints the restored, overlapping placement as a table row at overflow 0.59-0.74.  The 11-19
    latch counted those rows once any earlier row had converged, so they could become the "converged minimum":

      svc_lo_dsdv_svc_rs_w__t1 (epyc10 w_t1_cp2, 12-15 06:49, 25 routability iterations) divided its 8.1127e7 um exit by
      the iteration-2890 revert row, 5.168317e7 um at overflow 0.7365 -> 1.570 (STOP).  Its lowest CONVERGED row is
      iteration 650, 5.219314e7 um at overflow 0.2966 -> 1.554: still a STOP, and now on a real placement.

      The same latch stopped four marginal svc_lo kits on rows at overflow 0.6-0.7: t3 dens_lot3c 1.310 -> 1.145,
      t7 dens_lot7 and dens_gpl_lo7 1.330 -> 1.161, t5 dens_lot5_v2 1.330 -> 1.210, all inside the 1.3 limit."""
    row = lambda i, o, h: "%9d |   %.4f |  %.6e |   +0.00%% |  1.0e-08 |      " % (i, o, h)
    revert = "[INFO GPL-0087] Routability end iteration: increase inflation and revert back to snapshot."
    log = "\n".join([row(0, 0.9139, 4.968805e7),            # compressed start, above conv: never counted
                     row(650, 0.2966, 5.219314e7),          # the lowest converged row
                     revert,
                     row(2890, 0.7365, 5.168317e7),         # restored snapshot: lower HPWL, not a placement
                     row(3130, 0.2945, 6.343449e7),
                     row(3182, 0.1982, 8.112602e7)]) + "\n"
    assert G.hpwl_segments(log) == [[5.219314e7, 6.343449e7, 8.112602e7]]
    r, parts = G.hpwl_growth(log, 8.1127e7)
    assert len(parts) == 1 and abs(r - 8.1127e7 / 5.219314e7) < 1e-9 and abs(r - 1.554) < 1e-3
    v, why = G.hpwl_gate(log, 8.1127e7)
    assert v == "STOP" and "1.55 x" in why and "run minimum 4.9688e+07" in why
    # svc_lo t5 dens_lot5_v2 (epyc13, 15 reverts): the latch divided its 7.9675e7 um exit by iteration 1510, overflow
    # 0.6948, 6.011110e7 um -> 1.325 (STOP); its lowest converged row is iteration 1000, overflow 0.2990, 6.583577e7 um
    # -> 1.210 (OK).  Rows quoted from that run's table.
    marginal = "\n".join([row(0, 0.9008, 5.839551e7), row(1000, 0.2990, 6.583577e7), revert,
                          row(1510, 0.6948, 6.011110e7), row(1859, 0.1993, 7.967217e7)]) + "\n"
    assert G.hpwl_gate(marginal, 7.9675e7)[0] == "OK" and abs(G.hpwl_growth(marginal, 7.9675e7)[0] - 1.210) < 2e-3
    assert abs(7.9675e7 / 6.011110e7 - 1.325) < 2e-3          # what the latch read on the same rows


ROW = lambda i, o, h: "%9d |   %.4f |  %.6e |   +0.00%% |  1.0e-08 |      " % (i, o, h)
REVERT_LINE = "[INFO GPL-0087] Routability end iteration: increase inflation and revert back to snapshot."
REPAIR_LINE = "[INFO GPL-0100] Timing-driven iteration 2/2, virtual: false."


def _latched(text, conv=G.HPWL_CONV_OVERFLOW):
    """the 11-19 reading, kept here as the reference the new one is compared against"""
    segs, ok = [[]], conv is None
    for line in text.splitlines():
        if G.REPAIR.search(line):
            segs.append([])
            ok = True
            continue
        m = G.ROW_OVF_HPWL.match(line)
        if m:
            ok = ok or float(m.group(1)) <= conv
            if ok:
                segs[-1].append(float(m.group(2)))
    return [s for s in segs if s]


def _product(segs, exit_hpwl):
    r = 1.0
    for k, s in enumerate(segs):
        r *= max((exit_hpwl if k == len(segs) - 1 else s[-1]) / min(s), 1.0)
    return r


def test_pre_repair_blowup_above_conv_is_still_caught():
    """A kit with -keep_resize_below_overflow 0.35-0.4 leaves its pre-repair rows in the 0.30-0.40 band.  A blow-up there
    is the t47-class defect this gate exists for and must still stop: with no revert this is exactly 11-19, and each
    segment ends on the row 11-19 ended it on."""
    log = "\n".join([ROW(0, 0.28, 1.00e7), ROW(100, 0.33, 1.80e7), ROW(200, 0.38, 2.40e7), REPAIR_LINE,
                     ROW(300, 0.25, 2.50e7), ROW(400, 0.19, 2.55e7)]) + "\n"
    assert G.hpwl_segments(log) == [[1.00e7, 1.80e7, 2.40e7], [2.50e7, 2.55e7]]
    r, parts = G.hpwl_growth(log, 2.55e7)
    assert abs(parts[0] - 2.4) < 1e-9 and abs(r - 2.448) < 1e-9
    assert G.hpwl_gate(log, 2.55e7)[0] == "STOP"
    assert abs(_product(_latched(log), 2.55e7) - r) < 1e-9        # the same reading the latch gave


def _sweep_log(rnd, n):
    lines = []
    for i in range(n):
        p = rnd.random()
        if p < 0.12:
            lines.append(REVERT_LINE)
        elif p < 0.22:
            lines.append(REPAIR_LINE)
        elif p < 0.30:
            lines.append("%9d |   %.4f |  %.6e |   +0.00%% |  1.0e-08 |  (grp_a)"
                         % (i * 10, round(rnd.uniform(0.05, 0.95), 4), round(rnd.uniform(3e6, 9e6))))
        else:
            lines.append(ROW(i * 10, round(rnd.uniform(0.05, 0.95), 4), round(rnd.uniform(3e6, 9e6))))
    return "\n".join(lines) + "\n"


def test_new_reading_never_reports_more_growth_than_the_latch():
    """By construction (hpwl_segments): the same segments as 11-19, each ending on the 11-19 end row, over a subset of the
    11-19 rows.  So the reading is at or below the latch for ANY exit HPWL -- no assumption about the exit, about how a
    log ends, or about group rows.  Swept over 20,000 seeded logs mixing rows, group rows, reverts and repairs in any
    order, with the exit drawn independently of the rows."""
    tricky = "\n".join([ROW(0, 0.29, 5.0e7), ROW(100, 0.20, 6.5e7), REVERT_LINE, ROW(200, 0.70, 5.2e7),
                        ROW(300, 0.35, 6.0e7), REPAIR_LINE, ROW(400, 0.25, 6.2e7), ROW(500, 0.19, 6.6e7)]) + "\n"
    assert G.hpwl_gate(tricky, 6.70e7)[0] == "OK"                 # a per-row filter read 1.405 and stopped it
    assert abs(G.hpwl_growth(tricky, 6.70e7)[0] - _product(_latched(tricky), 6.70e7)) < 1e-9
    assert 5.2e7 not in G.hpwl_segments(tricky)[0]                # the revert row stays out of the minimum

    import random
    rnd = random.Random(7)
    checked = 0
    for _ in range(20000):
        text = _sweep_log(rnd, rnd.randint(2, 12))
        exit_hpwl = rnd.uniform(1e6, 1.5e7)
        new, old = G.hpwl_segments(text), _latched(text)
        assert len(new) == len(old), text                        # the same segments, always
        if not old:
            continue
        checked += 1
        assert _product(new, exit_hpwl) <= _product(old, exit_hpwl) + 1e-9, text
    assert checked > 12000


def test_a_revert_after_the_repair_re_arms_the_converged_test():
    """A revert re-arms the latch once the segment holds a row converged on its own overflow, also after a repair.  On 18
    of 356 fleet logs the first repair comes before the first revert: hc_qkd_ectlk_q0__216x172_8 (ECTLK-REHARDEN/k19/q0)
    repairs at log line 135 and reverts at 203 / 235 / 268, 8 reverts in all.  86 rows follow its first revert, 74 of them
    above overflow 0.30; the lowest of those is iteration 430 at overflow 0.5135, HPWL 188976.5, while the lowest genuinely
    converged row is iteration 1150 at overflow 0.1135, HPWL 192034.1.  Exit 192095.4 reads 1.0165 against the revert row
    and 1.0003 against the converged one."""
    log = "\n".join([ROW(0, 0.90, 2.1e5), REPAIR_LINE, ROW(120, 0.2800, 1.930000e5), REVERT_LINE,
                     ROW(430, 0.5135, 1.889765e5), ROW(1150, 0.1135, 1.920341e5),
                     ROW(1159, 0.0995, 1.920954e5)]) + "\n"
    assert G.hpwl_segments(log) == [[1.930000e5, 1.920341e5, 1.920954e5]]
    r, _ = G.hpwl_growth(log, 1.920954e5)
    assert abs(r - 1.920954e5 / 1.920341e5) < 1e-9 and abs(r - 1.0003) < 1e-3
    assert abs(1.920954e5 / 1.889765e5 - 1.0165) < 1e-3            # what counting the revert row would have read
    assert 1.889765e5 not in G.hpwl_segments(log)[0]


def test_per_group_rows_never_define_the_converged_minimum():
    """GPL prints one row per placement region when a kit has groups: the Group field names the region and the row
    carries THAT region's overflow beside the whole design's HPWL.  kv3_hub_Wo (AUTO-CLOSE/snap) prints both for
    iteration 0 -- overall 0.4453 and group (ot_region_seq_xs_grp) 0.9811, the same 1.267256e+07 um -- and 127 of its
    181 rows are group rows, 24 of them at a group overflow <= 0.30 while the design sat at 0.63-0.70.  16 of 356 fleet
    logs print them (kv3_hub_Wo, hd_host_e, dsdv_slice_*, bk_sel__t2, serdes__t14)."""
    grp = lambda i, o, h, g: "%9d |   %.4f |  %.6e |   +0.00%% |  1.0e-08 |  (%s)" % (i, o, h, g)
    log = "\n".join([ROW(0, 0.4453, 1.267256e7), grp(0, 0.9811, 1.267256e7, "ot_region_seq_xs_grp"),
                     ROW(260, 0.6279, 1.712020e7), grp(260, 0.2995, 1.712020e7, "ot_region_seq_xs_grp"),
                     ROW(300, 0.2800, 1.800000e7), ROW(320, 0.1990, 1.900000e7)]) + "\n"
    assert G.hpwl_segments(log) == [[1.800000e7, 1.900000e7]]      # the 0.6279 row and both group rows are out
    r, _ = G.hpwl_growth(log, 1.9e7)
    assert abs(r - 1.9 / 1.8) < 1e-9
    assert abs(1.9e7 / 1.712020e7 - 1.1098) < 1e-3                 # what the group row would have read


def test_a_log_that_ends_on_a_repair_reads_as_11_19():
    """A log cut off right after a non-virtual repair: the segment set is the latch's, so the exit is never handed to an
    earlier netlist than 11-19 handed it to."""
    log = "\n".join([ROW(0, 0.25, 5.0e6), ROW(100, 0.20, 9.0e6), REPAIR_LINE]) + "\n"
    assert G.hpwl_segments(log) == _latched(log) == [[5.0e6, 9.0e6]]
    assert G.hpwl_growth(log, 9.0e6) == (1.8, [1.8])
    none_conv = "\n".join([ROW(0, 0.90, 5.0e6), ROW(100, 0.80, 9.0e6), REPAIR_LINE]) + "\n"
    assert G.hpwl_segments(none_conv) == [] and G.hpwl_growth(none_conv, 9.0e6) == (1.0, [])


# PR #19 independent review (12-16): each of these is a diverged placement the second version of this reading let through.
GRP = lambda i, o, h, g="grp_a": "%9d |   %.4f |  %.6e |   +0.00%% |  1.0e-08 |  (%s)" % (i, o, h, g)


def test_review_a_a_table_of_group_rows_only_is_still_judged():
    """A table of per-group rows only (kv3_hub_Wo has iterations like this).  The new reading trusts none of them, so the
    segment is read on the 11-19 rows -- said in the verdict -- instead of being skipped: 3.0 x stays a STOP."""
    log = "\n".join([GRP(0, 0.9, 1e7), GRP(100, 0.25, 1e7), GRP(200, 0.2, 2e7), GRP(300, 0.09, 3e7)]) + "\n"
    assert G.hpwl_segments_info(log) == ([[1e7, 2e7, 3e7]], 1)
    v, why = G.hpwl_gate(log, 3e7)
    assert v == "STOP" and "3.00 x" in why and "1 segment(s) read on the 11-19 rows" in why


def test_review_b_a_repair_directly_followed_by_a_revert_keeps_its_growth():
    """Repair, then a revert with no row between, then a blow-up above 0.30, then a second repair.  The segment opened by
    the repair holds no row converged on its own overflow when the revert arrives, so there is no baseline to protect and
    the revert does not re-arm: 1e7 -> 3e7 counts, as in 11-19 (3.05 x, was read 1.016)."""
    log = "\n".join([ROW(0, 0.9, 1e7), ROW(50, 0.28, 1e7), REPAIR_LINE, REVERT_LINE, ROW(100, 0.7, 1e7), ROW(200, 0.5, 2e7),
                     ROW(300, 0.38, 3e7), REPAIR_LINE, ROW(400, 0.2, 3.05e7), ROW(500, 0.09, 3.1e7)]) + "\n"
    r = G.hpwl_growth(log, 3.1e7)[0]
    assert G.hpwl_gate(log, 3.1e7)[0] == "STOP" and abs(r - 3.0 * 3.1 / 3.05) < 1e-9 and abs(r - 3.049) < 1e-3
    assert abs(r - _product(_latched(log), 3.1e7)) < 1e-9


def test_review_c_a_bounce_with_no_revert_still_counts():
    """No revert, no repair: a row back above 0.30 with a LOWER HPWL than the converged rows.  Only a revert re-arms the
    latch, so this is exactly 11-19 (1.429 x STOP, was read 1.000)."""
    log = "\n".join([ROW(0, 0.9, 6e6), ROW(100, 0.29, 5e6), ROW(110, 0.45, 3.5e6), ROW(120, 0.09, 5e6)]) + "\n"
    assert G.hpwl_segments(log) == _latched(log) == [[5e6, 3.5e6, 5e6]]
    assert G.hpwl_gate(log, 5e6)[0] == "STOP" and abs(G.hpwl_growth(log, 5e6)[0] - 5 / 3.5) < 1e-9


def test_review_d_a_repair_licence_is_not_re_armed_by_a_revert():
    """Nothing converged before the repair (0.45), then a revert, then a divergence above 0.30.  The repair is the only
    convergence licence and the segment has no row of its own yet, so the revert does not re-arm (3.0 x STOP, was 1.034)."""
    log = "\n".join([ROW(0, 0.9, 1e7), ROW(50, 0.45, 1e7), REPAIR_LINE, REVERT_LINE, ROW(100, 0.7, 1.0e7),
                     ROW(200, 0.45, 2.5e7), ROW(300, 0.29, 2.9e7), ROW(400, 0.09, 3e7)]) + "\n"
    assert G.hpwl_gate(log, 3e7)[0] == "STOP" and abs(G.hpwl_growth(log, 3e7)[0] - 3.0) < 1e-9


def test_review_e_an_unknown_sixth_column_is_not_a_group():
    """A table with an extra non-group sixth field (a future OpenROAD column).  ROW_GROUP is anchored on the "(name)" form
    OpenROAD prints, so these are ordinary rows and the 3.0 x blow-up stops (was read 1.000: every row was skipped)."""
    log = "\n".join("%9d |   %.4f |  %.6e |   +0.00%% |  1.0e-08 |  0.12 |" % t
                    for t in [(0, 0.9, 1e7), (100, 0.25, 1e7), (200, 0.09, 3e7)]) + "\n"
    assert not any(G.ROW_GROUP.match(line) for line in log.splitlines())
    assert G.ROW_GROUP.match(GRP(0, 0.5, 1e7, "ot_region_seq_xs_grp"))
    assert G.hpwl_gate(log, 3e7)[0] == "STOP" and abs(G.hpwl_growth(log, 3e7)[0] - 3.0) < 1e-9
