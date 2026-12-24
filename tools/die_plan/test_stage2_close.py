import json
import os
import re
"""AUTO-CLOSE 12-06: stage2_close.py (pure planner) + post_route_drv/clk_trim_insert.tcl (pure helpers) + the --insert-tcl runner hook."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hold_eco_internal_run as HR  # noqa: E402
import stage2_close as S2  # noqa: E402

TCL = HERE / "post_route_drv" / "clk_trim_insert.tcl"


def ffrow(end, start, ff, sk="reg", ek="reg"):
    return dict(end=end, start=start, sk=sk, ek=ek, ff=ff)


def test_classify_ports_are_the_parents():
    ff = [ffrow("a/D", "arst_n", -47.5, sk="port"), ffrow("b/D", "c/QN", -11.6), ffrow("o[1]", "d/Q", -3.0, ek="port"), ffrow("e/D", "f/Q", 4.0)]
    c = S2.classify(ff, {"a/D": 300.0, "b/D": 200.0, "z/D": -11.2})
    assert [r["end"] for r in c["hold_internal"]] == ["b/D"] and len(c["hold_port"]) == 2
    assert c["setup_fail"] == [] and c["hold_wns"] == -11.6 and not c["passed"]
    assert S2.classify([ff[0]], {"z/D": -41.9})["passed"]            # port-start hold never blocks; -41.9 is inside the -42 gate
    assert not S2.classify([], {"z/D": -42.1})["passed"]
    assert not S2.classify([], {})["passed"]                         # no setup table = not measured, never a pass


def test_hidden_register_path_blocks_close_and_is_pad_eligible(tmp_path):
    ff_dir, tt_dir = tmp_path / "ff", tmp_path / "tt"
    ff_dir.mkdir()
    tt_dir.mkdir()
    header = "endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\n"
    (ff_dir / "ep_ff.tsv").write_text(header + "sink/D\tstart_i\tport\treg\t-118.0\n")
    (tt_dir / "ep_tt.tsv").write_text("endpoint\ttt_setup_slack_ps\nsink/D\t500.0\n")
    (tmp_path / "signoff.json").write_text(json.dumps({"internal_hold": {"complete": True, "violators": 1}}))

    prior_ff, tt = S2.read_signoff(tmp_path)
    prior = S2.classify(prior_ff, tt)
    assert prior["passed"]
    assert S2.measurement_gap(tmp_path, len(prior["hold_internal"])) == (
        "internal FF hold census found 1 violating capture(s); endpoint tables expose 0"
    )

    (ff_dir / "ep_ff_reg.tsv").write_text(header + "sink/D\tsource/Q\treg\treg\t-25.84\n")
    ff, tt = S2.read_signoff(tmp_path)
    result = S2.classify(ff, tt)
    assert not result["passed"]
    assert result["hold_port"] == [ffrow("sink/D", "start_i", -118.0, sk="port")]
    assert result["hold_internal"] == [ffrow("sink/D", "source/Q", -25.84)]
    rows, unpaid = S2.pad_plan(result["hold_internal"], tt)
    assert rows and rows[0][0] == "sink/D" and not unpaid
    assert not S2.measurement_gap(tmp_path, len(result["hold_internal"]))


def test_pad_plan_is_cut_to_the_setup_room():
    hold = [ffrow("b/D", "c/Q", -11.6), ffrow("m/D", "n/Q", -100.0), ffrow("k/D", "l/Q", -5.0), ffrow("x/Y", "y/Q", -5.0)]
    rows, unpaid = S2.pad_plan(hold, {"b/D": 500.0, "m/D": 250.0, "k/D": -30.0}, target=10.0, hb4_ff=30.0, hb4_tt=133.0)
    assert ("b/D", 1) in rows                                       # need 21.6 ps -> one cell
    assert ("m/D", 2) in rows                                       # need 110 -> 4 cells, 292 ps of room pays 2
    assert [u["end"] for u in unpaid] == ["m/D", "k/D", "x/Y"]
    assert unpaid[1]["pay"] == 0 and "pays 0 of 1" in unpaid[1]["why"] and unpaid[2]["why"] == "not a data capture pin"
    rows2, unpaid2 = S2.pad_plan([ffrow("q/D", "r/Q", -400.0)], {}, hb4_ff=30.0)      # no TT path: any count, up to the cap
    assert rows2 == [("q/D", S2.PAD_CAP)] and "pad cap" in unpaid2[0]["why"]


def test_choose_clock_first_only_when_pads_cannot_pay():
    c = S2.classify([ffrow("b/D", "c/Q", -11.6)], {"b/D": 500.0})
    rows, unpaid = S2.pad_plan(c["hold_internal"], {"b/D": 500.0})
    assert S2.choose(c, rows, unpaid, set()) == "pads"
    assert S2.choose(c, rows, unpaid, set(), clock_first=True) == "clock" and S2.choose(c, rows, unpaid, {"clock"}, clock_first=True) == "pads"
    c2 = S2.classify([ffrow("b/D", "c/Q", -11.6)], {"b/D": 500.0, "s/D": -80.0})
    assert S2.choose(c2, rows, [], set()) == "clock" and S2.choose(c2, rows, [], {"clock"}) == "pads"
    assert S2.choose(c, rows, unpaid, {"pads"}) == "clock"          # a refused pad step falls through to the clock
    assert S2.choose(c2, [], [], {"clock", "pads"}) == "register" and S2.choose(c2, [], [], {"clock", "pads", "register"}) is None
    assert S2.choose(S2.classify([], {"b/D": 1.0}), [], [], set()) is None


def test_gain_keeps_only_real_gain():
    base = S2.classify([ffrow("b/D", "c/Q", -11.6), ffrow("e/D", "c/Q", -3.0)], {"b/D": -11.2})
    closed = S2.classify([], {"b/D": -30.0})
    assert S2.gain(base, closed)[0]
    broke_setup = S2.classify([], {"b/D": -50.0})
    assert not S2.gain(base, broke_setup)[0] and "setup gate passed before" in S2.gain(base, broke_setup)[1]
    fewer = S2.classify([ffrow("b/D", "c/Q", -11.0)], {"b/D": -11.2})
    assert S2.gain(base, fewer)[0]
    same = S2.classify([ffrow("b/D", "c/Q", -11.6), ffrow("e/D", "c/Q", -2.0)], {"b/D": -11.2})
    assert not S2.gain(base, same)[0]
    worse = S2.classify([ffrow("b/D", "c/Q", -40.0)], {"b/D": -11.2})
    assert not S2.gain(base, worse)[0]                               # fewer ends but the worst one 28 ps worse


def test_residual_names_every_open_end_with_a_reason():
    c = S2.classify([ffrow("k/D", "l/Q", -5.0)], {"k/D": -30.0, "s/D": -226.0})
    _rows, unpaid = S2.pad_plan(c["hold_internal"], {"k/D": -30.0})
    r = S2.residual(c, unpaid, {"margin_predicted": -180.0, "limit": "cycle"}, {"pads": "step failed: X"})
    assert all("pads: step failed: X" in x["why"] for x in r)
    assert {x["end"] for x in r} == {"k/D", "s/D"}
    assert "register stage" in [x for x in r if x["end"] == "s/D"][0]["why"] and "pays 0 of 1" in [x for x in r if x["end"] == "k/D"][0]["why"]


def test_clock_plan_solves_setup_and_hold_together(tmp_path):
    # u -> v fails hold by 20 with 300 of setup room (delay u's clock); v -> w fails setup by 60 below the gate and has hold room
    # (delay w's clock).  Ports are not in the solve.
    (tmp_path / "pairs_TT_max.tsv").write_text("u/Q\tv/D\t300.00\nv/Q\tw/D\t-102.00\nin1\tu/D\t-500.00\n")
    (tmp_path / "pairs_FF_min.tsv").write_text("u/Q\tv/D\t-20.00\nv/Q\tw/D\t200.00\nin1\tu/D\t-40.00\n")
    for c, k in (("TT", 1.3), ("FF", 1.0)):
        (tmp_path / ("sinks_%s.tsv" % c)).write_text("".join("%s/CLK\tleaf%d\troot\t%.1f\t%.1f\n" % (n, i, 100 * k, 100 * k) for i, n in enumerate("uvw")))
    rows, info = S2.clock_plan(tmp_path, amax=300.0, target=8.0, dmin=0.0)
    add = dict(rows)
    assert info["margin_before"] < 0 and info["margin_predicted"] == pytest.approx(8.0, abs=0.5)
    assert set(add) <= {"u/CLK", "v/CLK", "w/CLK"}
    dv, du, dw = add.get("v/CLK", 0.0), add.get("u/CLK", 0.0), add.get("w/CLK", 0.0)
    assert -20.0 - (dv - du) >= 8.0 - 0.6                              # hold of u -> v closed (FF frame)
    assert -102.0 + info["ratio_tt_over_ff"] * (dw - dv) >= -42.0 + 8.0 - 1.0      # setup of v -> w closed (TT frame)


def test_small_offsets_are_raised_to_the_smallest_chain_or_dropped():
    # u -> v hold -3 with 400 of setup: the solve asks ~11 ps on u; the smallest chain is 20: raising keeps hold, setup pays 26
    pairs = {("u", "v"): (400.0, -3.0, True, True), ("v", "w"): (300.0, 50.0, True, True)}
    x, raised, dropped = S2.realizable(pairs, {"u": 11.0}, 1.3, dmin=20.0)
    assert x == {"u": 20.0} and (raised, dropped) == (1, 0) and S2.margin_of(pairs, x, 1.3) >= 8.0
    # t -> u has only 6 ps of hold left: delaying u by 20 would break it, so the offset is dropped (a pad takes u -> v)
    pairs2 = dict(pairs)
    pairs2[("t", "u")] = (400.0, 6.0, True, True)
    x2, raised2, dropped2 = S2.realizable(pairs2, {"u": 4.5}, 1.3, dmin=20.0)
    assert x2 == {} and (raised2, dropped2) == (0, 1)
    # offsets at or above the smallest chain pass through untouched
    assert S2.realizable(pairs, {"u": 35.0}, 1.3, dmin=20.0) == ({"u": 35.0}, 0, 0)


def test_pairs_dump_needs_the_base_under_the_kit(tmp_path):
    (tmp_path / "kit").mkdir(); (tmp_path / "elsewhere").mkdir()
    ok, info = S2.pairs_dump(tmp_path / "kit", tmp_path / "elsewhere", tmp_path, tmp_path / "o")
    assert not ok and "not under the kit" in info["error"]


def test_runner_custom_insert_swaps_only_the_insert():
    t = HR.custom_drv_tcl("clk_trim_insert.tcl")
    assert "source /ins_tcl/clk_trim_insert.tcl" in t and "hold_eco_internal_insert.tcl" not in t and "netcheck" not in t
    assert "set ::env(S2_SDC) /out/in.sdc" in t and "write_db /out/ins.odb" in t and "check_placement" in t
    assert "hold_eco_internal_insert.tcl" in HR.drv_tcl() and "netcheck" in HR.drv_tcl()          # default unchanged
    with pytest.raises(SystemExit):
        HR.main(["--base", "/x", "--kit", "/x", "--name", "n", "--out", "/x/o", "--insert-tcl", str(TCL)])


def tcl(script):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    r = subprocess.run(["tclsh"], input="set ::env(S2_TEST_ONLY) 1\nsource %s\n%s\n" % (TCL, script), capture_output=True, text=True)
    assert not r.stderr, r.stderr
    return r.stdout.split()


def test_tcl_pick_never_passes_the_target():
    menu = "[::s2::parse_menu {b2:10 h1:18 h2:26 h3:32 h4:38}]"
    out = tcl("puts [::s2::pick %s 95 6 6]; puts [::s2::pick %s 30 6 6]; puts [::s2::pick %s 12 6 6]; puts [::s2::pick %s 6 6 6]|" % ((menu,) * 4))
    assert out == ["h4", "h3", "h1", "|"]          # 30 left: h3 (32 <= 36), not h4; 12 left: h1 (18 <= 18); inside tol: nothing
    # a measured (load dependent) 166 ps HB4 is never picked for a 95 ps target
    assert tcl("puts [::s2::pick [::s2::parse_menu {b2:14 h4:166}] 95 6 6]") == ["b2"]


def test_tcl_verdict_and_driver():
    assert tcl("puts [::s2::verdict 101 95 6 6]; puts [::s2::verdict 101.1 95 6 6]; puts [::s2::verdict 88.9 95 6 6]") == ["OK", "OVER", "UNDER"]
    assert tcl("puts [::s2::driver_for 1]; puts [::s2::driver_for 16]; puts [::s2::driver_for 30]; puts [::s2::quantise 33 5]") == [
        "BUFx4_ASAP7_75t_R", "BUFx8_ASAP7_75t_R", "BUFx12_ASAP7_75t_R", "35"]


def test_tcl_plan_rows_fail_closed(tmp_path):
    p = tmp_path / "plan.tsv"
    p.write_text("# c\na/CLK\t35.0\nb/CLK\t-3\n")
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    r = subprocess.run(["tclsh"], input="set ::env(S2_TEST_ONLY) 1\nsource %s\n::s2::read_plan %s\n" % (TCL, p), capture_output=True, text=True)
    assert "S2_BAD_PLAN_ROW" in r.stderr              # tclsh on stdin exits 0 after an error: the message is the proof
    p.write_text("# c\na/CLK\t35.0\n")
    assert tcl("puts [llength [::s2::read_plan %s]]" % p) == ["1"]


def test_runner_input_db_is_linked_not_copied(tmp_path):
    src = tmp_path / "6_final.odb"
    src.write_bytes(b"x" * 10)
    src.chmod(0o444)
    dst = HR.link_readonly(src, tmp_path / "in.odb")
    assert dst.read_bytes() == b"x" * 10 and dst.stat().st_ino == src.stat().st_ino and (src.stat().st_mode & 0o777) == 0o444
    assert 'link_readonly(routed, out / "in" / "6_final.odb")' in Path(HR.__file__).read_text()


def test_run_kit_queues_stage2_after_the_stage1_record():
    import gen_phys
    rk = gen_phys.RUN_KIT
    i, j = rk.index('python3 -I "$K/signoff.py" stage1'), rk.index("stage2_queue.sh")
    assert i < j < rk.index('SO="$K/signoff"')                     # stage-1 branch only, after its record
    assert 'OT_STAGE2_CLOSE:-1}" != 0' in rk and "systemd-run" not in rk and rk.rstrip().endswith("exit $rc")
    assert (HERE / "stage2_queue.sh").is_file()
    assert subprocess.run(["bash", "-n", str(HERE / "stage2_queue.sh")]).returncode == 0
    assert "systemd-run --user --scope" in (HERE / "stage2_queue.sh").read_text()


def test_queue_lets_the_kit_go_on_a_full_disk(tmp_path):
    kit = tmp_path / "kit"
    base = kit / "run" / "results" / "asap7" / "dp_x" / "base"
    base.mkdir(parents=True)
    (base / "6_final.odb").write_bytes(b"x")
    b = _fake_tools(tmp_path, '{"waiting": 3, "admit_gb": 0}')
    r = subprocess.run(["bash", str(HERE / "stage2_queue.sh"), str(kit)], capture_output=True, text=True, timeout=60,
                       env={"PATH": "%s:/usr/bin:/bin" % b, "OT_STAGE2_POLL_S": "1", "OT_S2Q_SCOPED": "1", "OT_S2Q_SG": "1", "FAKE_DF_AVAIL_GB": "10", "HOME": str(tmp_path / "home")})
    assert r.returncode == 4 and "STAGE2-QUEUE-DISK-FREE" in r.stdout and "10 GB free" in r.stdout and not (tmp_path / "heavy.txt").exists()
    row = (tmp_path / "home" / ".local" / "state" / "ot-stage2" / "results.tsv").read_text().splitlines()[-1].split("\t")
    assert row[1] == "4" and row[2] == "dp_x" and row[3] == str(kit) and row[4:] == ["GIVEN-UP-DISK", "free_gb=10", "floor_gb=20"]       # the loss is a row in the host ledger


def test_queue_keeps_a_waiting_kit_on_a_99_percent_full_disk_with_much_free_space(tmp_path):
    import time
    b = _fake_tools(tmp_path, '{"waiting": 3, "admit_gb": 0, "avail_gb": 10}')      # no memory: the kit waits
    env = {"PATH": "%s:/usr/bin:/bin" % b, "OT_STAGE2_POLL_S": "1", "OT_S2Q_SCOPED": "1", "OT_S2Q_SG": "1", "HOME": str(tmp_path / "home"), "OT_STAGE2_POST": "0"}

    def run(n, **extra):
        kit = tmp_path / ("k%d" % n)                                                  # one kit name each: a second holder of a name is dropped as a duplicate
        base = kit / "run" / "results" / "asap7" / ("dp_x%d" % n) / "base"
        base.mkdir(parents=True)
        (base / "6_final.odb").write_bytes(b"x")
        p = subprocess.Popen(["bash", str(HERE / "stage2_queue.sh"), str(kit)], stdout=subprocess.PIPE, text=True, env=dict(env, **extra))
        time.sleep(3)
        rc = p.poll()
        p.kill()
        p.wait()
        return rc
    assert run(1, FAKE_DF_AVAIL_GB="500") is None and run(2, FAKE_DF_AVAIL_GB="40") is None and run(3, FAKE_DF_AVAIL_GB="100000") is None and run(6, FAKE_DF_AVAIL_GB="20") is None   # waits
    assert run(4, FAKE_DF_AVAIL_GB="19") == 4                                          # under 20 GB free (nearly full): given up
    assert run(5, FAKE_DF_AVAIL_GB="500", OT_STAGE2_DISK_GIVEUP_GB="1000") == 4        # the threshold is the variable


def test_a_kit_with_its_slot_and_memory_starts_only_with_the_room_for_stage_2(tmp_path):
    """s2close folders reach 71 GB: slot + memory but under 80 GB free = no start and no drop (keeps waiting); with the room it starts"""
    import time
    b = _fake_tools(tmp_path, '{"waiting": 0, "admit_gb": 500, "avail_gb": 900}')
    env = {"PATH": "%s:/usr/bin:/bin" % b, "OT_STAGE2_POLL_S": "1", "OT_S2Q_SCOPED": "1", "OT_S2Q_SG": "1", "HOME": str(tmp_path / "home"), "OT_STAGE2_POST": "0"}

    def run(n, **extra):
        kit = tmp_path / ("k%d" % n)
        base = kit / "run" / "results" / "asap7" / ("dp_y%d" % n) / "base"
        base.mkdir(parents=True)
        (base / "6_final.odb").write_bytes(b"x")
        p = subprocess.Popen(["bash", str(HERE / "stage2_queue.sh"), str(kit)], stdout=subprocess.PIPE, text=True, env=dict(env, **extra))
        time.sleep(3)
        rc, started = p.poll(), (tmp_path / "heavy.txt").exists()
        p.kill()
        p.wait()
        return rc, started
    assert run(1, FAKE_DF_AVAIL_GB="79") == (None, False)                              # slot + memory, 79 GB free: waits, not started, not dropped
    assert run(2, FAKE_DF_AVAIL_GB="500")[1] is True                                    # room: starts
    (tmp_path / "heavy.txt").unlink()
    assert run(3, FAKE_DF_AVAIL_GB="60", OT_STAGE2_DISK_FREE_GB="50")[1] is True       # the floor is the variable


def _fake_tools(tmp_path, free_json):
    b = tmp_path / "bin"
    b.mkdir()
    (b / "ot-heavy-reconcile").write_text("#!/bin/bash\ncat %s\n" % (tmp_path / "free.json"))
    (tmp_path / "free.json").write_text(free_json)
    (b / "ot-heavy").write_text('#!/bin/bash\necho "HEAVY $OT_HEAVY_STAGE $*" > %s\nexit 7\n' % (tmp_path / "heavy.txt"))
    # the disk guard reads `df`: a fake one, 99 % full with FAKE_DF_AVAIL_GB (default 500) GB free, so no test depends on the disk of the machine it runs on
    (b / "df").write_text('#!/bin/bash\necho "Avail"\necho "${FAKE_DF_AVAIL_GB:-500}G"\n')
    for f in b.iterdir():
        f.chmod(0o755)
    return b


def test_queue_runs_when_the_host_has_no_waiter(tmp_path):
    kit = tmp_path / "kit"
    base = kit / "run" / "results" / "asap7" / "dp_x" / "base"
    base.mkdir(parents=True)
    (base / "6_final.odb").write_bytes(b"x")
    b = _fake_tools(tmp_path, '{"waiting": 0, "admit_gb": 60, "avail_gb": 500}')
    r = subprocess.run(["bash", str(HERE / "stage2_queue.sh"), str(kit), "48", "8"], capture_output=True, text=True, timeout=60,
                       env={"PATH": "%s:/usr/bin:/bin" % b, "OT_STAGE2_POLL_S": "1", "OT_S2Q_SCOPED": "1", "OT_S2Q_SG": "1"})
    assert r.returncode == 7 and "dp_x starts" in r.stdout and "stage2_close exit 7" in r.stdout
    h = (tmp_path / "heavy.txt").read_text()
    assert h.startswith("HEAVY 2 --mem 48 -- env OT_HEAVY_STAGE=2 python3 -I") and "--name dp_x --threads 8" in h and "--first-signoff" not in h


def test_queue_yields_while_stage1_waits_for_memory(tmp_path):
    kit = tmp_path / "kit"
    base = kit / "run" / "results" / "asap7" / "dp_x" / "base"
    base.mkdir(parents=True)
    (base / "5_route.odb").write_bytes(b"x")
    b = _fake_tools(tmp_path, '{"waiting": 2, "admit_gb": 200, "avail_gb": 500}')
    p = subprocess.Popen(["bash", str(HERE / "stage2_queue.sh"), str(kit)], stdout=subprocess.PIPE, text=True,
                         env={"PATH": "%s:/usr/bin:/bin" % b, "OT_STAGE2_POLL_S": "1", "OT_S2Q_SCOPED": "1", "OT_S2Q_SG": "1", "OT_STAGE2_SLOT": "0",
                              "HOME": str(tmp_path / "home"), "OT_STAGE2_POST": "0"})
    import time
    time.sleep(4)
    assert p.poll() is None and not (tmp_path / "heavy.txt").exists()          # waiters and no reserved slot: it holds the dir and asks for nothing
    (tmp_path / "free.json").write_text('{"waiting": 0, "admit_gb": 200, "avail_gb": 100}')    # no waiter but the memory is not really there (48 + 64)
    time.sleep(3)
    assert p.poll() is None and not (tmp_path / "heavy.txt").exists()
    (tmp_path / "free.json").write_text('{"waiting": 0, "admit_gb": 0, "avail_gb": 112}')
    assert p.wait(timeout=30) == 7 and (tmp_path / "heavy.txt").exists()
    assert "slot 0 of this host" in p.stdout.read()


def test_at_most_two_stage2_jobs_per_host(tmp_path):
    import time
    b = _fake_tools(tmp_path, '{"waiting": 0, "admit_gb": 900, "avail_gb": 900}')
    (b / "ot-heavy").write_text('#!/bin/bash\necho "HEAVY --mem $2" >> %s\nsleep 25\nexit 0\n' % (tmp_path / "heavy.txt"))
    env = {"PATH": "%s:/usr/bin:/bin" % b, "OT_STAGE2_POLL_S": "1", "OT_S2Q_SCOPED": "1", "OT_S2Q_SG": "1", "HOME": str(tmp_path / "home"), "OT_STAGE2_POST": "0",
           "OT_STAGE2_MAX_PER_HOST": "2"}          # the default is memory only (12-09); an explicit cap still holds
    ps = []
    for n in "abc":
        base = tmp_path / n / "run" / "results" / "asap7" / ("dp_" + n) / "base"
        base.mkdir(parents=True)
        (base / "6_final.odb").write_bytes(b"x")
        ps.append(subprocess.Popen(["bash", str(HERE / "stage2_queue.sh"), str(tmp_path / n)], stdout=subprocess.DEVNULL, env=env))
        time.sleep(1.5)
    time.sleep(4)
    assert (tmp_path / "heavy.txt").read_text().count("HEAVY --mem") == 2 and ps[2].poll() is None
    for p in ps:
        p.kill()


def test_queue_releases_duplicate_and_observes_completion_while_waiting(tmp_path):
    kit = tmp_path / "kit"
    base = kit / "run/results/asap7/dp_x/base"
    base.mkdir(parents=True)
    (base / "6_final.odb").write_bytes(b"routed")
    b = _fake_tools(tmp_path, '{"waiting": 1, "admit_gb": 0, "avail_gb": 60}')
    env = {
        "PATH": "%s:/usr/bin:/bin" % b,
        "HOME": str(tmp_path / "home"),
        "OT_STAGE2_POLL_S": "0.05",
        "OT_S2Q_SCOPED": "1",
        "OT_S2Q_SG": "1",
    }
    cmd = ["bash", str(HERE / "stage2_queue.sh"), str(kit)]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE, text=True, env=env) as waiter:
        assert "waits" in waiter.stdout.readline()
        duplicate = subprocess.run(cmd, capture_output=True, text=True, timeout=5, env=env)
        assert duplicate.returncode == 0 and "already has a stage-2 holder" in duplicate.stdout
        result = kit / "s2close/S2CLOSE.json"
        result.parent.mkdir()
        result.write_text("{}")
        output, _ = waiter.communicate(timeout=5)
        assert waiter.returncode == 0 and "already went through stage 2" in output
    assert not (tmp_path / "heavy.txt").exists()


def test_queue_refuses_a_kit_without_a_routed_database(tmp_path):
    (tmp_path / "kit").mkdir()
    b = _fake_tools(tmp_path, '{"waiting": 0, "admit_gb": 60, "avail_gb": 500}')
    r = subprocess.run(["bash", str(HERE / "stage2_queue.sh"), str(tmp_path / "kit")], capture_output=True, text=True, env={"PATH": "%s:/usr/bin:/bin" % b, "OT_S2Q_SCOPED": "1", "OT_S2Q_SG": "1"})
    assert r.returncode == 2 and "no routed database" in r.stdout


def test_tcl_reads_arrivals_only_after_a_timing_update_and_with_wire_rc():
    # first real session (hd_serdes 6_final, 12-06): get_property arrival_min_rise before any search = signal 11 in
    # Properties::pinArrival, and EST-0018 "wire capacitance ... is zero" without a setRC file
    s = TCL.read_text()
    body = s[s.index("proc arrivals {pins prop}"):s.index("proc added {g}")]
    assert body.index("timing_update") < body.index("get_property")
    run = s[s.index("proc run {} {"):]
    assert run.index("set_propagated_clock") < run.index("wire_rc") < run.index("estimate_parasitics -placement")
    assert "S2_NO_WIRE_RC" in s and "/work/setRC_rcx.tcl" in s


def test_scan_selects_routed_unsigned_kits_only():
    import stage2_scan as SC
    assert SC.kit_of("/s/claude/L/k/run/results/asap7/dp_x/base/6_final.odb") == "/s/claude/L/k"
    assert SC.kit_of("/s/claude/autopilot/closed/qc/x__1/base/6_final.odb") is None
    assert SC.decide("/s/claude/L/k", True, False, "NOT SIGNED", False) == (True, "routed, not signed off")
    assert SC.decide("/s/claude/L/k", True, False, None, False)[0]                       # stage-1 kit: no timing sign-off yet
    assert not SC.decide("/s/claude/L/k", True, False, "SIGNED", False)[0]
    assert not SC.decide("/s/claude/L/k", True, True, "NOT SIGNED", False)[0]
    assert not SC.decide("/s/claude/L/k", True, False, "NOT SIGNED", True)[0]
    assert not SC.decide("/s/claude/L/k", False, False, None, False)[0]
    assert not SC.decide("/s/claude/GATE-HOLES/tmp3/popen-gw0/test_x0/claude/k/work", True, False, None, False)[0]
    ps = "bash /rt/tools/die_plan/stage2_queue.sh /s/claude/L/k 48\npython3 -I /rt/tools/die_plan/stage2_close.py run --kit /s/claude/M/k2 --base /b\nsleep 5\n"
    assert SC.live_kits(ps) == {"/s/claude/L/k", "/s/claude/M/k2"}


def test_scan_dry_run_finds_and_starts_nothing(tmp_path, capsys):
    import stage2_scan as SC
    base = tmp_path / "L" / "k" / "run" / "results" / "asap7" / "dp_x" / "base"
    base.mkdir(parents=True)
    (base / "6_final.odb").write_bytes(b"x" * (2 << 20))
    (tmp_path / "L" / "k" / "config.mk").write_text("x\n")
    assert SC.find_routed(str(tmp_path), 9) == [str(tmp_path / "L" / "k")]
    assert SC.main(["--root", str(tmp_path), "--dry"]) == 0
    out = capsys.readouterr().out
    assert "STAGE2-SCAN would queue" in out and not (tmp_path / "L" / "k" / "s2close.queue.log").exists()


def _mini_kit(tmp_path):
    kit = tmp_path / "k"
    (kit / "macros").mkdir(parents=True); (kit / "run" / "results").mkdir(parents=True); (kit / "signoff").mkdir()
    (kit / "config.mk").write_text("export DESIGN_NAME = x\nexport ADDITIONAL_GDS = /work/core_gds/m.gds\n"); (kit / "constraint.sdc").write_text("# sdc\n")
    (kit / "core_gds").mkdir(); (kit / "core_gds" / "m.gds").write_bytes(b"g" * 10)
    (kit / "macros" / "m_tt.lib").write_text("lib\n"); (kit / "setRC_rcx.tcl").write_text("# rc\n")
    (kit / "run" / "results" / "big.v").write_text("v\n"); (kit / "4_cts.odb").write_bytes(b"o"); (kit / "x.log").write_text("l\n")
    return kit


def test_capsule_holds_the_kit_inputs_and_nothing_heavy(tmp_path):
    import tarfile
    import signoff
    kit = _mini_kit(tmp_path)
    out = signoff.stage2_kit_capsule(kit, kit / "signoff" / signoff.STAGE2_CAPSULE)
    names = set(tarfile.open(out).getnames())
    assert names == {"config.mk", "constraint.sdc", "macros/m_tt.lib", "setRC_rcx.tcl"}
    assert signoff.stage2_kit_capsule(tmp_path / "nokit", tmp_path / "c.tar.gz") is None            # never raises
    src = (HERE.parent / "autopilot" / "auto_export.py").read_text()
    assert 'f == "stage2_kit.tar.gz"' in src and "auto_export_enqueue" in Path(signoff.__file__).read_text()
    assert "stage2_kit_capsule((rec.get(\"inputs\") or {}).get(\"kit\"), report / STAGE2_CAPSULE)" in Path(signoff.__file__).read_text()


def test_restore_rebuilds_a_kit_from_the_export_unit(tmp_path):
    import hashlib
    import signoff
    import stage2_restore as SR
    kit = _mini_kit(tmp_path)
    unit = tmp_path / "arch" / "KV" / "u__ax_1"
    unit.mkdir(parents=True)
    (unit / "6_final.odb").write_bytes(b"routed-db"); (unit / "6_final.spef").write_text("spef\n"); (unit / "6_final.sdc").write_text("sdc\n")
    (unit / "constraint.sdc").write_text("# export sdc\n")
    sha = hashlib.sha256(b"routed-db").hexdigest()
    (unit / "signoff.json").write_text('{"inputs": {"design": "dp_x", "odb_sha256": "%s"}}' % sha)
    signoff.stage2_kit_capsule(kit, unit / "stage2_kit.tar.gz")
    code, info = SR.restore("KV/u__ax_1", tmp_path / "d", SR.fetcher(str(tmp_path / "arch"), "hub"))
    k = tmp_path / "d" / "kit"
    assert code == 0 and info["kit_inputs"].startswith("capsule") and (k / "config.mk").is_file() and (k / "macros" / "m_tt.lib").is_file()
    assert info["gds_placeholders"] == ["/work/core_gds/m.gds"] and (k / "core_gds" / "m.gds").stat().st_size == 0
    assert (k / "constraint.sdc").read_text() == "# export sdc\n"                                  # the export's own SDC wins
    b = k / "run" / "results" / "asap7" / "dp_x" / "base"
    assert (b / "6_final.odb").read_bytes() == b"routed-db" and (b / "6_final.spef").is_file() and not (b / "6_final.v").exists()
    import stage2_scan as SC
    assert SC.kit_of(str(b / "6_final.odb")) == str(k)                                                # the scan / queue layout
    # a wrong database is refused; a unit without a capsule needs a sibling kit
    (unit / "signoff.json").write_text('{"inputs": {"design": "dp_x", "odb_sha256": "00"}}')
    assert SR.restore("KV/u__ax_1", tmp_path / "d2", SR.fetcher(str(tmp_path / "arch"), "hub"))[0] == 3
    (unit / "signoff.json").write_text('{"inputs": {"design": "dp_x", "odb_sha256": "%s"}}' % sha)
    (unit / "stage2_kit.tar.gz").unlink()
    assert SR.restore("KV/u__ax_1", tmp_path / "d3", SR.fetcher(str(tmp_path / "arch"), "hub"))[0] == 4
    code, info = SR.restore("KV/u__ax_1", tmp_path / "d4", SR.fetcher(str(tmp_path / "arch"), "hub"), kit_from=kit)
    assert code == 0 and "SIBLING" in info["kit_inputs"] and not (tmp_path / "d4" / "kit" / "4_cts.odb").exists()


def test_restore_refuses_an_unsafe_capsule(tmp_path):
    import io
    import tarfile
    import stage2_restore as SR
    p = tmp_path / "c.tar.gz"
    with tarfile.open(p, "w:gz") as tf:
        ti = tarfile.TarInfo("../evil"); ti.size = 1
        tf.addfile(ti, io.BytesIO(b"x"))
    with pytest.raises(ValueError):
        SR.safe_extract(p, tmp_path / "o")


def test_register_fork_swaps_the_stage_db_and_resumes_the_route(tmp_path):
    gen = tmp_path / "gen"
    kit = gen / "typ"
    base = kit / "run" / "results" / "asap7" / "dp_typ" / "base"
    base.mkdir(parents=True)
    (gen / "run_kit.sh").write_text("#!/bin/bash\n")
    for f in ("3_place.odb", "4_cts.odb", "5_1_grt.odb", "5_route.odb", "6_final.odb", "6_final.spef"):
        (base / f).write_text("orig " + f)
    (kit / "config.mk").write_text("x\n"); (kit / "s2close").mkdir(); (kit / "s2close" / "S2CLOSE.json").write_text("{}")
    (gen / "other_kit").mkdir()
    acl = tmp_path / "acl.odb"
    acl.write_text("with registers")
    assert S2.stage_db(base) == "4_cts.odb"
    r = S2.reroute_fork(kit, base, "4_cts.odb", acl, 2, launch=False)
    fk = tmp_path / "gen__s2r2" / "typ"
    fb = fk / "run" / "results" / "asap7" / "dp_typ" / "base"
    assert r["fork"] == str(fk) and r["resume_from"] == "grt" and "stage1_resume.py" in r["cmd"] and r["cmd"].endswith("--from grt --priority none --launch")
    assert (fb / "4_cts.odb").read_text() == "with registers" and (base / "4_cts.odb").read_text() == "orig 4_cts.odb"   # original untouched
    assert (fb / "3_place.odb").is_file() and not any((fb / f).exists() for f in ("5_1_grt.odb", "5_route.odb", "6_final.odb", "6_final.spef"))
    assert (base / "6_final.odb").is_file() and not (fk / "s2close").exists() and (tmp_path / "gen__s2r2" / "run_kit.sh").is_file()
    assert not (tmp_path / "gen__s2r2" / "other_kit").exists() and (fk / "EQUIVALENCE_PENDING.json").is_file()
    assert "exists" in S2.reroute_fork(kit, base, "4_cts.odb", acl, 2, launch=False)["why"]
    (base / "4_cts.odb").unlink()
    assert S2.stage_db(base) == "5_1_grt.odb"                                 # no CTS database kept: cut on the GRT one, resume at detail route
    r5 = S2.reroute_fork(kit, base, "5_1_grt.odb", acl, 5, launch=False)
    fb5 = tmp_path / "gen__s2r5" / "typ" / "run" / "results" / "asap7" / "dp_typ" / "base"
    assert r5["resume_from"] == "route" and (fb5 / "5_1_grt.odb").read_text() == "with registers" and not (fb5 / "5_route.odb").exists()
    (gen / "run_kit.sh").unlink()
    assert "no run_kit.sh" in S2.reroute_fork(kit, base, "4_cts.odb", acl, 3, launch=False)["why"]


def test_register_target_and_iters(tmp_path):
    assert S2.register_target(3.58, -61.28) == pytest.approx(-42 + 64.86 + 10)
    assert S2.register_target(-80.0, -61.28) == -32.0                       # the frame already sees it: plain gate + guard
    p = tmp_path / "iters.tsv"
    p.write_text("iter\twns\ttns\tn_fail\tflops_added\tcells_added\tloop_bound\twall_s\n0\t3.58\t0.0\t0\t0\t0\t0\t13\n")
    assert S2.acl_iters(p) == (3.58, 0)
    p.write_text("iter\twns\ttns\tn_fail\tflops_added\tcells_added\tloop_bound\twall_s\n0\t-70.1\t-300\t9\t0\t0\t0\t13\n1\t-10.0\t-10\t1\t96\t192\t0\t20\n")
    assert S2.acl_iters(p) == (-70.1, 96) and S2.acl_iters(tmp_path / "none.tsv") == (None, 0)


def test_first_signoff_must_be_of_this_database(tmp_path):
    kit = tmp_path / "k"
    db = kit / "6_final.odb"
    kit.mkdir(); db.write_bytes(b"routed now")
    sha = S2.odb_sha256(db)
    for name, s, age in (("signoff", "0" * 64, 100), ("signoff2", sha, 50), ("signoff3", sha, 10)):
        d = kit / name
        (d / "tt").mkdir(parents=True); (d / "ff").mkdir()
        (d / "tt" / "ep_tt.tsv").write_text("endpoint\ttt_setup_slack_ps\n"); (d / "ff" / "ep_ff.tsv").write_text("h\n")
        (d / "signoff.json").write_text('{"inputs": {"odb_sha256": "%s"}}' % s)
        import os, time
        os.utime(d / "signoff.json", (time.time() - age, time.time() - age)); os.utime(d, (time.time() - age, time.time() - age))
    assert S2.matching_signoff(kit, db).name == "signoff3"                    # newest record of this database
    assert S2.matching_signoff(kit, db, kit / "signoff") is None              # the old record of another database is refused
    (kit / "signoff3" / "tt" / "ep_tt.tsv").unlink()
    assert S2.matching_signoff(kit, db).name == "signoff2"


def test_clock_pairs_reuse_the_same_database_signoff_spefs(tmp_path, monkeypatch):
    import json

    kit = tmp_path / "kit with space"
    base, so = kit / "eco" / "base", kit / "eco" / "so_out"
    base.mkdir(parents=True)
    routed = base / "6_final.odb"
    routed.write_text("routed input")
    for corner in ("tt", "ff"):
        corner_dir = so / corner
        corner_dir.mkdir(parents=True)
        (corner_dir / "rcx.spef").write_text(corner)
    record = so / "signoff.json"
    record.write_text(json.dumps({"inputs": {"odb_sha256": S2.odb_sha256(routed)}}))
    out = kit / "pairs"
    monkeypatch.setattr(S2, "sh", lambda *args, **kw: 0)
    _, info = S2.pairs_dump(kit, base, so, out)
    spec = (out / "spec").read_text()
    assert info["spef"]
    assert f"K='{kit}'" in spec
    assert "SPEF_TT=eco/so_out/tt/rcx.spef" in spec and "SPEF_FF=eco/so_out/ff/rcx.spef" in spec

    routed.write_text("new database")
    assert not S2.pairs_dump(kit, base, so, out)[1]["spef"]
    (base / "6_final.spef").write_text("normal routed SPEF")
    assert S2.pairs_dump(kit, base, so, out)[1]["spef"]
    assert "SPEF=eco/base/6_final.spef" in (out / "spec").read_text()


def test_clock_pair_frame_uses_the_ff_overlay_only_when_signoff_read_it(tmp_path):
    kit = tmp_path / "kit"
    so = kit / "signoff"
    golden = so / "tt/sdcdir/golden.sdc"
    overlay = so / "ff/sdcdir/core_taps_ff.sdc"
    for f in (golden, overlay):
        f.parent.mkdir(parents=True)
        f.write_text("candidate SDC")
    session = so / "ff/session.tcl"
    session.write_text("read_sdc /sdc/golden.sdc\n# read_sdc /sdc/core_taps_ff.sdc\n")
    assert S2.pair_sdc_frame(kit, so) == {"SDC": golden.relative_to(kit)}
    session.write_text("read_sdc /sdc/golden.sdc\nread_sdc /sdc/core_taps_ff.sdc\n")
    assert S2.pair_sdc_frame(kit, so) == {
        "SDC": golden.relative_to(kit), "CR_OVERLAY": overlay.relative_to(kit),
    }


def test_tcl_final_trim_replaces_the_fatal_overshoot():
    s = TCL.read_text()
    assert "S2_OVERSHOOT_LEFT" not in s and "final trim" in s and "min_exceeds $nmin over $nover" in s
    assert "OT_STAGE2_POST" in (HERE / "stage2_queue.sh").read_text() and "--first-signoff $K/signoff" not in (HERE / "stage2_queue.sh").read_text()


def test_queue_takes_the_docker_group_and_driver_refuses_without_docker(tmp_path):
    import stage2_scan as SC
    q = (HERE / "stage2_queue.sh").read_text()
    assert 'exec sg docker -c' in q and q.index("sg docker") < q.index("until ot_s2_take")
    assert not SC.decide("/s/claude/AUTO-CLOSE/t74/kit", True, False, None, False)[0]
    b = tmp_path / "bin"; b.mkdir()
    (b / "docker").write_text("#!/bin/bash\nexit 1\n"); (b / "docker").chmod(0o755)
    import os
    old = os.environ["PATH"]
    os.environ["PATH"] = "%s:%s" % (b, old)
    try:
        rc = S2.main(["run", "--kit", str(tmp_path), "--base", str(tmp_path), "--name", "n", "--out", str(tmp_path / "o")])
    finally:
        os.environ["PATH"] = old
    assert rc == 3 and not (tmp_path / "o" / "S2CLOSE.json").exists()


@pytest.mark.parametrize("scenario,verdict", [("undo", "MIN-EXCEEDS(98.0)"), ("keep", "OK"), ("final", "OK"), ("retry", "OK")])
def test_tcl_clock_rollback(tmp_path, scenario, verdict):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    subprocess.run(["tclsh", TCL.with_name("test_clk_trim_rollback.tcl"), TCL, scenario], cwd=tmp_path, check=True)
    groups = (tmp_path / "clk_trim_groups.tsv").read_text().splitlines()
    assert [row.split("\t")[8] for row in groups[1:]] == [verdict, "OK"]


def test_queue_memory_follows_the_database_size(tmp_path):
    kit = tmp_path / "kit"
    base = kit / "run" / "results" / "asap7" / "dp_x" / "base"
    base.mkdir(parents=True)
    with open(base / "6_final.odb", "wb") as f:
        f.truncate(2 << 30)                                       # sparse 2 GiB
    b = _fake_tools(tmp_path, '{"waiting": 0, "admit_gb": 500, "avail_gb": 500}')
    env = {"PATH": "%s:/usr/bin:/bin" % b, "OT_STAGE2_POLL_S": "1", "OT_S2Q_SCOPED": "1", "OT_S2Q_SG": "1"}
    subprocess.run(["bash", str(HERE / "stage2_queue.sh"), str(kit)], capture_output=True, text=True, timeout=60, env=env)
    assert "--mem 80 --" in (tmp_path / "heavy.txt").read_text()
    (tmp_path / "heavy.txt").unlink(); (base / "6_final.odb").write_bytes(b"x")
    subprocess.run(["bash", str(HERE / "stage2_queue.sh"), str(kit)], capture_output=True, text=True, timeout=60, env=env)
    assert "--mem 48 --" in (tmp_path / "heavy.txt").read_text()


def test_reserved_slot_runs_one_stage2_job_while_stage1_waits(tmp_path):
    import time
    kits = []
    for n in ("a", "b"):
        kit = tmp_path / n
        base = kit / "run" / "results" / "asap7" / ("dp_" + n) / "base"
        base.mkdir(parents=True)
        (base / "6_final.odb").write_bytes(b"x")
        kits.append(kit)
    b = _fake_tools(tmp_path, '{"waiting": 3, "admit_gb": 0, "avail_gb": 200}')
    # the job of the slot holder runs for a while, so the second holder must find the slot taken
    (b / "ot-heavy").write_text('#!/bin/bash\necho "HEAVY $*" >> %s\nsleep 20\nexit 0\n' % (tmp_path / "heavy.txt"))
    env = {"PATH": "%s:/usr/bin:/bin" % b, "OT_STAGE2_POLL_S": "1", "OT_S2Q_SCOPED": "1", "OT_S2Q_SG": "1", "HOME": str(tmp_path / "home"), "OT_STAGE2_POST": "0"}
    p1 = subprocess.Popen(["bash", str(HERE / "stage2_queue.sh"), str(kits[0])], stdout=subprocess.PIPE, text=True, env=env)
    time.sleep(2.5)
    p2 = subprocess.Popen(["bash", str(HERE / "stage2_queue.sh"), str(kits[1])], stdout=subprocess.PIPE, text=True, env=env)
    time.sleep(2.5)
    h = (tmp_path / "heavy.txt").read_text()
    assert h.count("HEAVY --mem") == 2 and "--name dp_a" in h and "--name dp_b" in h          # 12-09: stage 1 waiting no longer clamps stage 2 to one job; memory (200 GB) decides
    assert p1.wait(timeout=60) == 0 and p2.wait(timeout=90) == 0
    # without real memory the slot stays closed
    (tmp_path / "free.json").write_text('{"waiting": 3, "admit_gb": 0, "avail_gb": 100}')
    (tmp_path / "heavy.txt").unlink()
    p3 = subprocess.Popen(["bash", str(HERE / "stage2_queue.sh"), str(kits[0]), "48"], stdout=subprocess.PIPE, text=True, env=env)
    time.sleep(3)
    assert p3.poll() is None and not (tmp_path / "heavy.txt").exists()
    p3.kill()


def test_killed_route_is_retried_after_memory_is_back(tmp_path, monkeypatch):
    calls = []

    def fake_once(kit, base, name, so, out, threads, plan_file, insert_tcl=None):
        calls.append(out.name)
        (out / "ins").mkdir(parents=True)
        if len(calls) < 3:
            (out / "ins" / "route.log").write_text("    Completing 30% with 11 violations.\n    elapsed time = 00:04:07, memory = 9706.12 (MB).\n")
            return 3, {"why": "incremental route failed (ins/route.log)"}
        return 1, {"why": "NOT SIGNED (so.log)"}
    monkeypatch.setattr(S2, "eco_once", fake_once)
    monkeypatch.setattr(S2, "wait_for_memory", lambda need_gb: 0)
    rc, res = S2.eco(tmp_path, tmp_path, "n", tmp_path, tmp_path / "eco", 4, tmp_path / "p")
    assert rc == 1 and calls == ["eco", "eco_try2", "eco_try3"] and res["attempt"] == 3 and res["dir"].endswith("eco_try3")
    # a route that failed with its own error is not retried
    calls.clear()

    def fake_err(kit, base, name, so, out, threads, plan_file, insert_tcl=None):
        calls.append(out.name)
        (out / "ins").mkdir(parents=True)
        (out / "ins" / "route.log").write_text("[ERROR DRT-0255] Maze Route cannot find path\n")
        return 3, {"why": "incremental route failed (ins/route.log)"}
    monkeypatch.setattr(S2, "eco_once", fake_err)
    rc, res = S2.eco(tmp_path, tmp_path, "n", tmp_path, tmp_path / "e2", 4, tmp_path / "p")
    assert rc == 3 and calls == ["e2"]


def test_killed_route_reuses_the_legal_insert_and_saved_guides(tmp_path, monkeypatch):
    import json

    calls = []
    base, kit = tmp_path / "base", tmp_path / "kit"
    base.mkdir()
    kit.mkdir()
    routed = base / "6_final.odb"
    routed.write_text("input")
    out = tmp_path / "eco"

    def fake_once(_kit, _base, name, so, child, threads, plan, insert_tcl=None, resume_from=None):
        calls.append(resume_from)
        (child / "in").mkdir(parents=True)
        (child / "ins/route").mkdir(parents=True)
        (child / "ins/route.log").write_text("OT_HEI_ROUTE_EXIT rc 137 SIGKILL\n")
        if resume_from is None:
            (child / "in/6_final.odb").hardlink_to(routed)
            for f in S2.HR.RESUME_FILES[1:]:
                (child / f).write_text("DRV check_placement OK")
            (child / "ins/route/hei_grt.odb").write_text("saved global route")
            (child / "ins/route/selected_nets.txt").write_text("data_net\n")
            (child / "INSERTED.json").write_text(json.dumps(
                dict(base=str(base), kit=str(kit), routed=str(routed), name=name)))
        else:
            assert resume_from == out
        return 3, {"why": "incremental route failed (ins/route.log)"}

    monkeypatch.setattr(S2, "eco_once", fake_once)
    monkeypatch.setattr(S2, "wait_for_memory", lambda need_gb: 0)
    S2.eco(kit, base, "design", tmp_path, out, 4, tmp_path / "plan")
    assert calls == [None, out, out]

    replacement = base / "replacement.odb"
    replacement.write_text("different input")
    replacement.replace(routed)
    assert S2.HR.route_checkpoint(out, base, kit, "design", routed) is None


def test_wait_for_memory_holds_until_the_host_has_it():
    seq = iter([10.0, 30.0, 80.0])
    slept = []
    assert S2.wait_for_memory(64, poll_s=60, read=lambda: next(seq), sleep=slept.append) == 120 and slept == [60, 60]
    assert S2.wait_for_memory(64, poll_s=60, max_s=120, read=lambda: 1.0, sleep=slept.append) == 120      # gives up, lets the step try
    assert S2.wait_for_memory(64, read=lambda: None) == 0


def test_route_exit_note_names_the_kill_and_keeps_it_retryable(tmp_path):
    note = HR.route_exit_note(137, "MemTotal: 1 kB\nMemAvailable:   52428800 kB\n")
    assert note == "rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 50 GB"
    (tmp_path / "ins").mkdir()
    (tmp_path / "ins" / "route.log").write_text("Completing 30%%\nOT_HEI_ROUTE_EXIT %s\n" % note)
    assert S2.killed_route(dict(why="incremental route failed (ins/route.log)"), tmp_path)
    (tmp_path / "ins" / "route.log").write_text("OT_HEI_ROUTE_EXIT rc 139 SIGSEGV\n")
    assert not S2.killed_route(dict(why="incremental route failed (ins/route.log)"), tmp_path)


def test_scan_requeues_only_a_killed_route(tmp_path):
    import json
    import stage2_scan as SC
    ins = tmp_path / "s2close" / "i0_pads" / "eco" / "ins"
    ins.mkdir(parents=True)
    (tmp_path / "s2close" / "S2CLOSE.json").write_text(json.dumps(dict(final=dict(passed=False), steps=[dict(iter=0, step="pads", eco_why="incremental route failed (ins/route.log)")])))
    (ins / "route.log").write_text("[ERROR DRT-0206] checkConnectivity error.")
    assert not SC.requeue_killed(str(tmp_path))
    (ins / "route.log").write_text("    Completing 30 with 11 violations.")
    assert SC.requeue_killed(str(tmp_path))
    assert (tmp_path / "s2close_killed1" / "S2CLOSE.json").is_file() and not (tmp_path / "s2close").exists()


def test_broken_nets_only_for_drt0206():
    log = "Error: clk 1 pin not visited\nError: checkConnectivity break, net clk\nError: checkConnectivity break, net ck[0]\n[ERROR DRT-0206] checkConnectivity error."
    assert HR.broken_nets(log) == ["ck[0]", "clk"]
    assert HR.broken_nets("Completing 10") == []


def test_eco_route_ceiling_is_the_kits():
    assert HR.max_routing_layer("export MIN_ROUTING_LAYER = M2\nexport MAX_ROUTING_LAYER = M7\noverride export MAX_ROUTING_LAYER = M5\n") == "M5"
    assert HR.max_routing_layer("export OT_MAXWIRE_UM ?= $(MAX_ROUTING_LAYER)") is None


def test_queue_snapshots_a_sealed_job_kit(tmp_path):
    kit = tmp_path / "ot-jobs" / "job-1" / "work"
    base = kit / "run" / "results" / "asap7" / "d" / "base"
    base.mkdir(parents=True)
    (kit / "config.mk").write_text("x")
    (base / "6_final.odb").write_text("db")
    (kit / "s2close").mkdir()
    (kit / "s2close" / "S2CLOSE.json").write_text("{}")
    r = subprocess.run(["bash", str(HERE / "stage2_queue.sh"), str(kit)], capture_output=True, text=True, timeout=60,
                       env={"PATH": "/usr/bin:/bin", "OT_S2Q_SCOPED": "1", "OT_S2Q_SG": "1", "HOME": str(tmp_path)})
    snap = tmp_path / "AUTO-CLOSE" / "snap" / "job-1"
    assert r.returncode == 0 and str(snap) in r.stdout
    shutil.rmtree(kit)
    assert (snap / "config.mk").is_file() and (snap / "run/results/asap7/d/base/6_final.odb").read_text() == "db"


def test_link_tree_copies_the_kit_and_checks_the_results(tmp_path):
    b = tmp_path / "k" / "run" / "results" / "p" / "d" / "base"
    b.mkdir(parents=True)
    (b / "4_cts.odb").write_text("x")
    assert S2.link_tree(tmp_path / "k", tmp_path / "f")
    assert (tmp_path / "f" / "run/results/p/d/base/4_cts.odb").read_text() == "x"


def test_write_baseline_covers_inputs_not_run(tmp_path):
    (tmp_path / "run").mkdir()
    (tmp_path / "run" / "x.odb").write_text("r")
    (tmp_path / "config.mk").write_text("c")
    assert S2.write_baseline(tmp_path) == 1


def test_signoff_reuses_the_stage1_scan_of_the_same_database(tmp_path):
    import json
    import signoff as SO
    odb = tmp_path / "6_final.odb"
    odb.write_text("db")
    sha = SO._sha_file(odb)
    (tmp_path / "stage1").mkdir()
    (tmp_path / "stage1" / "signoff.json").write_text(json.dumps(dict(inputs=dict(odb_sha256=sha), checks=dict(short_scan=dict(verdict="PASS", shorts=0, odb_sha256=sha, macro_pin_landing=dict(rule=2), macro_pin_contact=dict(rule=1), scanner_version=SO.SHORT_SCAN_SCANNER_VERSION)),
                                                                   pg_connectivity=dict(verdict="PASS", odb_sha256=sha,
                                                                                        tcl_sha256=SO.PG_CONNECTIVITY_TCL_SHA256))))
    got = SO.prior_geometry_results(dict(kit=str(tmp_path), odb=str(odb)))
    assert got["short_scan"]["shorts"] == 0 and got["pg_connectivity"]["verdict"] == "PASS"
    rec = tmp_path / "stage1" / "signoff.json"
    old = json.loads(rec.read_text()); del old["checks"]["short_scan"]["macro_pin_landing"]; rec.write_text(json.dumps(old))
    assert "short_scan" not in SO.prior_geometry_results(dict(kit=str(tmp_path), odb=str(odb)))   # a scan from before that rule is run again
    odb.write_text("another db")
    assert SO.prior_geometry_results(dict(kit=str(tmp_path), odb=str(odb))) == {}


def test_queue_drops_a_marked_kit(tmp_path):
    (tmp_path / ".no_stage2").write_text("")
    r = subprocess.run(["bash", str(HERE / "stage2_queue.sh"), str(tmp_path)], capture_output=True, text=True, timeout=60,
                       env={"PATH": "/usr/bin:/bin", "OT_S2Q_SCOPED": "1", "OT_S2Q_SG": "1", "HOME": str(tmp_path)})
    assert r.returncode == 0 and "dropped from stage 2" in r.stdout


def test_output_port_setup_ends_get_the_port_steps_first():
    c = S2.classify([], {"o_x[3]": -150.0, "u/r/D": 10.0})
    assert S2.port_setup(c) == ["o_x[3]"]
    assert S2.choose(c, [], [], set()) == "port" and S2.choose(c, [], [], {"port"}) == "portreg"
    assert S2.choose(c, [], [], {"port", "portreg"}) == "clock"


def test_port_repeaters_sit_between_driver_and_port(tmp_path):
    tcl = HERE / "post_route_drv" / "port_fix_insert.tcl"
    body = tcl.read_text()
    proc = body[body.index("  proc points"):body.index("  proc centre")]
    script = tmp_path / "t.tcl"
    script.write_text(proc + "puts [points 0 0 300000 100000 80000]\n")
    if shutil.which("tclsh"):
        out = subprocess.run(["tclsh", str(script)], capture_output=True, text=True, check=True).stdout.split()
        xs = [int(x.strip("{}")) for x in out[0::2]]
        assert len(xs) == 5 and xs == sorted(xs) and 0 < xs[0] and xs[-1] < 300000


def test_gain_keeps_a_closed_setup_under_a_larger_open_hold():
    before = S2.classify([ffrow("b/D", "c/Q", -194.7)], {"o_x": -154.96})
    after = S2.classify([ffrow("b/D", "c/Q", -195.8)], {"o_x": -30.81})
    keep, why = S2.gain(before, after)
    assert keep and why.startswith("setup")
    assert not S2.gain(before, S2.classify([ffrow("b/D", "c/Q", -230.0)], {"o_x": -30.81}))[0]     # hold really worse


def test_queue_keeps_a_sealed_kit_that_vanishes_while_waiting_for_the_stage1_record(tmp_path):
    import time
    kit = tmp_path / "ot-jobs" / "job-2" / "work"
    base = kit / "run" / "results" / "asap7" / "d" / "base"
    base.mkdir(parents=True)
    (kit / "config.mk").write_text("x")
    (base / "6_final.odb").write_text("db")
    (kit / "s2close").mkdir()
    (kit / "s2close" / "S2CLOSE.json").write_text("{}")
    runner = tmp_path / "run_kit.sh"
    runner.write_text("sleep 4\n")
    r = subprocess.Popen(["bash", str(runner), str(kit)])
    q = subprocess.Popen(["bash", str(HERE / "stage2_queue.sh"), str(kit)], stdout=subprocess.PIPE, text=True,
                         env={"PATH": "/usr/bin:/bin", "OT_S2Q_SCOPED": "1", "OT_S2Q_SG": "1", "HOME": str(tmp_path), "OT_STAGE2_POLL_S": "1"})
    time.sleep(2)
    shutil.rmtree(kit)
    r.wait()
    out = q.communicate(timeout=60)[0]
    assert q.returncode == 0 and "snapshot" in out


def test_one_unplaceable_end_is_skipped_not_fatal():
    tcl = (HERE / "post_route_drv" / "hold_eco_internal_insert.tcl").read_text()
    assert 'OT_HEI skip no_site' in tcl and 'error "OT_HEI no free site' not in tcl
    run = (HERE / "hold_eco_internal_run.py").read_text()
    assert "len(skipped) >= len(supplied)" in run


def test_a_rolled_back_register_cut_counts_as_nothing(tmp_path):
    f = tmp_path / "iters.tsv"
    f.write_text("iter\twns\ttns\tn_fail\tflops_added\n0\t-81.3\t-464\t6\t0\n1\t-578\t-371169\t1032\t2169\nrollback\t-81.3\t-464\t6\t0\n")
    assert S2.acl_iters(f) == (-81.3, 0)


def test_halfcycle_ring_ends_need_an_rtl_stage():
    ring = "u_bound.u_cland_ft1_i/u_ring.dch[0].sd_c[111]$_DFFE_NP_/D"
    other = "u_bound.u_d14_u_r0_u_cf_rs_r35_s0/q$_DFF_P_/D"
    assert S2.rtl_stage_ends([(ring, -440.5), (other, -124.6)]) == [(ring, -440.5)]
    assert S2.rtl_stage_ends([("u_a/u_ring.dch[1].sd_c[2]$_DFFE_PP_/D", -50.0)]) == []


def test_freg_goes_only_on_port_fed_falling_edge_rings():
    import s81_spine_recipe as R
    text = ("ot_dp_clk_landing_cas #(.W(71), .WFALL(1), .WREG(1)) u_a (.fclk(i_f[0]), .d({i_ft0[1], i_ft0[0]}), .q(w));\n"
            "ot_dp_clk_landing_cas #(.W(71), .WFALL(1), .FREG(1)) u_b (.d({i_ft1[0]}), .q(w));\n"
            "ot_dp_clk_landing_cas #(.W(71), .WFALL(1)) u_c (.d({w_int[0]}), .q(w));\n")
    new, names = R.add_freg(text)
    assert names == ["u_a"] and new.count(".FREG(1)") == 2 and R.halfcycle_rings(new) == []
    assert new.replace(", .FREG(1)) u_a", ") u_a") == text


def test_spines_are_not_queued():
    import stage2_scan as SC
    ok, why = SC.decide("/x/gen/ot_s81_spine_h9r0c__t1", True, False, None, False)
    assert not ok and "not a counted unit" in why
    assert SC.decide("/x/gen/col_h9_r1__t1", True, False, None, False)[0]


def test_incremental_route_container_ranks_as_late_eco():
    import hold_eco_internal_run as HR
    n = HR.eco_container("dp_col_h9_r1__t1/x", 42)
    assert n.startswith("prd-s2eco-") and n.endswith("-42") and "/" not in n
    assert '"--name", eco_container(a.name, os.getpid())' in (HERE / "hold_eco_internal_run.py").read_text()


def test_missing_nomcap_is_staged_and_signoff_errors_are_named(tmp_path):
    lib = sorted(f.name for f in (HERE / "nomcap_libs").iterdir() if f.name.endswith(".lib.gz"))[0]
    (tmp_path / "config.mk").write_text("export TC_NLDM_LIB_FILES = /work/nomcap/%s\n" % lib)
    assert S2.stage_nomcap(tmp_path) == 1 and (tmp_path / "nomcap" / lib).is_file()
    assert S2.stage_nomcap(tmp_path) == 0
    log = tmp_path / "so0.log"
    log.write_text("running\n")
    assert S2.signoff_error(log, tmp_path / "so0") == ""
    log.write_text("running\nValueError: signoff: container preflight FAILED (tt)\n")
    assert S2.signoff_error(log, tmp_path / "so0").startswith("ValueError")


def test_register_goes_first_when_it_can_run_and_internal_setup_fails():
    c = S2.classify([], {"u_a/q$_DFF_P_/D": -120.0})
    assert S2.choose(c, [], [], set()) == "clock"
    assert S2.choose(c, [], [], set(), can_register=True) == "register"
    assert S2.choose(c, [], [], {"register"}, can_register=True) == "clock"
    assert S2.choose(S2.classify([], {"o_x[1]": -120.0}), [], [], set(), can_register=True) == "port"


def test_affinity_rebuild_only_for_head_qc_blocks_that_skipped_it():
    log = ["STAGE1-FAST skip leaf_affinity.tcl t=1"]
    assert S2.affinity_skipped("cbn_q00", "/x/k", "export A = 1\n", log)
    assert not S2.affinity_skipped("col_h9_r1__t1", "/x/k", "", log)
    assert not S2.affinity_skipped("cbn_q00", "/x/k", "export OT_LEAF_AFFINITY = 1\n", log)
    assert not S2.affinity_skipped("cbn_q00", "/x/k", "", ["ran affinity"])
    c = S2.classify([("a/D", "reg", -50.0)], {"a/D": 5.0}) if False else {"passed": False, "setup_fail": [], "hold_internal": [1]}
    assert S2.choose(c, [("a", 1)], [], set(), can_affinity=True) == "pads"      # R35 4.3: the hold pad first, the CTS rebuild when it cannot do it
    assert S2.choose(c, [("a", 1)], [], {"pads"}, can_affinity=True) == "affinity"
    assert S2.choose(c, [], [], set(), can_affinity=True) == "affinity"
    assert S2.choose(c, [("a", 1)], [], {"affinity"}, can_affinity=True) == "pads"


def test_own_copy_breaks_the_hard_link(tmp_path):
    a = tmp_path / "config.mk"; a.write_text("x\n"); b = tmp_path / "copy.mk"; os.link(a, b)
    S2.own_copy(b); b.write_text("y\n")
    assert a.read_text() == "x\n"


def test_resign_only_pin_kits_are_not_queued():
    import stage2_scan as SC
    assert not SC.decide("/srv/x/claude/SIGN-QC-HEAD/pin/sle_fw/ownkit/sle_fw", True, False, None, False)[0]


def test_a_second_clock_pass_takes_free_instance_names():
    tcl = (HERE / "post_route_drv" / "clk_trim_insert.tcl").read_text()
    assert 'S2_EXISTING_NAME' not in tcl.split("proc cell ", 1)[1].split("return", 1)[0] and "set name ${base}_r$k" in tcl


def test_refilled_fillers_get_supply_and_shorts_never_close(tmp_path):
    import json
    import hold_eco_internal_run as HR
    tcl = HR.refill_tcl("/d/x.odb")
    assert "filler_placement" in tcl and "FILL_PG_CONNECTED" in tcl and "string match FILLER_ECO_*" in tcl
    assert tcl.index("filler_placement") < tcl.index("FILL_PG_CONNECTED") < tcl.index("write_db")
    assert S2.short_fail(tmp_path) == 0
    (tmp_path / "signoff.json").write_text(json.dumps({"short_scan": {"verdict": "FAIL", "shorts": 70}}))
    assert S2.short_fail(tmp_path) == 70


def test_unmeasured_record_never_closes(tmp_path):
    import json
    assert S2.measurement_gap(tmp_path) == ""
    (tmp_path / "signoff.json").write_text(json.dumps({"short_scan": {"verdict": "NOT RUN"}, "internal_hold": {"complete": True}}))
    assert "short scan" in S2.measurement_gap(tmp_path)
    (tmp_path / "signoff.json").write_text(json.dumps({"short_scan": {"verdict": "PASS"}, "internal_hold": {"complete": False, "reason": "missing"}}))
    assert "incomplete" in S2.measurement_gap(tmp_path)
    (tmp_path / "signoff.json").write_text(json.dumps({"short_scan": {"verdict": "PASS"}, "internal_hold": {"complete": True}}))
    assert S2.measurement_gap(tmp_path) == ""


def test_route_script_blocks_spots_only_for_its_own_route():
    tcl = (HERE / "post_route_drv" / "hold_eco_internal_route.tcl").read_text()
    # the route's own removal statement (the CKPT-BLOCKS procs above the route also name dbObstruction_destroy: test_hei_ckpt_blocks.py)
    assert tcl.index("dbObstruction_create") < tcl.index("global_route -guide_file") < tcl.index("foreach hei_o $hei_blocks { odb::dbObstruction_destroy $hei_o }") < tcl.rindex("write_db $out/hei_routed.odb")


def _nodb_line():
    for ln in (HERE / "autoclose_run.sh").read_text().splitlines():
        if "AUTOCLOSE-NO-DB" in ln:
            return ln
    raise AssertionError("autoclose_run.sh lost its no-database check")


def _run_nodb(tmp_path, acl_write, make_db):
    if make_db:
        (tmp_path / "acl.odb").write_text("db")
    env = dict(os.environ, O=str(tmp_path), VERDICT="PASS-NOCHANGE")
    if acl_write is None:
        env.pop("ACL_WRITE", None)
    else:
        env["ACL_WRITE"] = acl_write
    return subprocess.run(["bash", "-c", _nodb_line() + "\necho CONTINUED"], env=env, capture_output=True, text=True)


def test_register_loop_that_wrote_no_database_exits_3(tmp_path):                       # R34: rc 0 PASS-NOCHANGE with no acl.odb was a quiet loop
    r = _run_nodb(tmp_path, None, False)
    assert r.returncode == 3 and "AUTOCLOSE-NO-DB" in r.stdout and "CONTINUED" not in r.stdout


def test_register_loop_with_a_database_or_acl_write_0_still_exits_0(tmp_path):
    assert _run_nodb(tmp_path, None, True).returncode == 0
    assert _run_nodb(tmp_path / "x" if (tmp_path / "x").mkdir() is None else tmp_path, "0", False).returncode == 0


def test_missing_constraint_sdc_is_failed_input_naming_the_path(tmp_path, monkeypatch):
    import argparse
    kit, base = tmp_path / "kit", tmp_path / "kit" / "run" / "base"
    base.mkdir(parents=True)
    monkeypatch.setattr(S2, "sh", lambda *a, **k: 0)
    monkeypatch.setattr(S2, "stage_nomcap", lambda k: 0)
    monkeypatch.setattr(S2, "wait_for_memory", lambda *a, **k: None)
    monkeypatch.setattr(HR, "signoff_cmd", lambda *a, **k: ["true"])
    a = argparse.Namespace(kit=str(kit), base=str(base), name="x", out=str(tmp_path / "out"), first_signoff=None, max_iter=1, threads=1,
                           amax=300.0, target=8.0, steps="register", sign_image="img", no_docker_check=True, no_reroute=True, clock_first=False)
    assert S2.run(a) == 3
    rec = json.loads((tmp_path / "out" / "S2CLOSE.json").read_text())
    assert rec["verdict"].startswith("FAILED-INPUT: missing ") and str(kit / "constraint.sdc") in rec["verdict"]

def test_printed_negative_zero_is_a_hold_violation():
    """the sign-off census counts a printed -0.00 as a violator; the closer must too (hd_lep0N_w export refusal 12-09)"""
    import stage2_close as S
    assert S.neg_zero(float("-0.00")) < 0 and S.neg_zero(0.0) == 0.0 and S.neg_zero(1.5) == 1.5
    c = S.classify([dict(end="a/D", start="b/QN", sk="reg", ek="reg", ff=S.neg_zero(float("-0.00")))], {"a/D": 10.0})
    assert len(c["hold_internal"]) == 1 and not c["passed"]


def test_setup_repair_goes_before_register_and_is_tried_once():
    """COORD 12-09: internal setup ends get the data-path repair (no RTL change) before the register stage; a port-only failure never does"""
    c = {"passed": False, "setup_fail": [("u/a/D", -60.0)], "hold_internal": [], "hold_port": [], "tt_wns": -60.0, "hold_wns": 0.0}
    assert S2.choose(c, [], [], set(), can_register=True, can_setup=True) == "setup"
    assert S2.choose(c, [], [], {"setup"}, can_register=True, can_setup=True) == "register"
    assert S2.choose(c, [], [], {"setup", "register", "clock"}, can_setup=True) is None
    cp = dict(c, setup_fail=[("out_port", -60.0)])
    assert S2.choose(cp, [], [], set(), can_setup=True) != "setup"


def test_setup_changes_lists_every_vt_change(tmp_path):
    ins = tmp_path / "ins"
    ins.mkdir()
    (ins / "setup_repair.tsv").write_text("inst\tchange\tmaster_before\tmaster_after\tvt_before\tvt_after\n"
                                         "a\tSIZED\tINVx2_ASAP7_75t_R\tINVx2_ASAP7_75t_L\tR\tL\n"
                                         "b\tSIZED\tINVx2_ASAP7_75t_R\tINVx3_ASAP7_75t_R\tR\tR\n"
                                         "c\tNEW\t-\tBUFx2_ASAP7_75t_R\t-\tR\n")
    r = S2.setup_changes(tmp_path)
    assert r["changes"] == {"SIZED": 2, "NEW": 1} and r["vt_changes"] == [{"inst": "a", "from": "INVx2_ASAP7_75t_R", "to": "INVx2_ASAP7_75t_L"}]


def test_cts_rebuild_waits_for_the_hold_pad():
    """R35 4.3: affinity (a CTS rebuild) is not chosen while a pad can still be tried"""
    c = {"passed": False, "setup_fail": [], "hold_internal": [dict(end="u/a/D", start="b/QN", sk="reg", ek="reg", ff=-115.7)], "hold_port": [], "tt_wns": 187.0, "hold_wns": -115.7}
    assert S2.choose(c, [("u/a/D", 20)], [], set(), can_affinity=True) != "affinity"
    assert S2.choose(c, [("u/a/D", 20)], [], {"pads"}, can_affinity=True) == "affinity"
    assert S2.choose(c, [], [], set(), can_affinity=True) == "affinity"


def test_pad_first_only_when_pads_can_pay():
    one = dict(end="u/a/D", start="b/QN", sk="reg", ek="reg", ff=-115.7)
    c = {"passed": False, "setup_fail": [], "hold_internal": [one] * 12, "hold_port": [], "tt_wns": 187.0, "hold_wns": -115.7}
    rows = [("u/a/D", 8)] * 12
    assert S2.pad_first_ok(c, rows, []) and S2.choose(c, rows, [], set(), can_affinity=True) == "pads"
    assert not S2.pad_first_ok(c, rows, [{"end": "u/a/D"}])                                   # an end the TT room cannot pay for
    big = dict(c, hold_internal=[one] * 585)
    assert not S2.pad_first_ok(big, [("u/a/D", 8)] * 585, [])                                  # hd_st_str: straight to the rebuild
    assert S2.choose(big, [("u/a/D", 8)] * 585, [], set(), can_affinity=True) == "affinity"


def test_pad_first_covers_hd_st_n4_but_not_hd_st_str():
    """COORD 12-10: hd_st_n4 (76 ends) tries pads before the CTS rebuild; hd_st_str (585) does not"""
    one = dict(end="u/a/D", start="b/QN", sk="reg", ek="reg", ff=-50.0)
    c76 = {"passed": False, "setup_fail": [], "hold_internal": [one] * 76, "hold_port": [], "tt_wns": 100.0, "hold_wns": -50.0}
    assert S2.pad_first_ok(c76, [("u/a/D", 4)] * 76, [])
    assert not S2.pad_first_ok(c76, [("u/a/D", 6)] * 76, [])          # 456 cells: more than the 400 a pad round is allowed


def test_wide_hold_table_pads_marginal_ends_and_reports_unpaid(tmp_path):
    """COORD 12-10: a table cut at +guard lists the marginal ends; the one at +3 ps is padded (guard 4), the one with less than ~91 ps of TT room
    above the -42 floor is unpaid, guard 0 keeps the old failing-only behaviour"""
    d = tmp_path / "wide_ff"
    d.mkdir()
    (d / "ep_ff.tsv").write_text("endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\n"
                                 "u/a/D\tb/QN\treg\treg\t3.00\n"
                                 "u/c/D\tb/QN\treg\treg\t2.00\n"
                                 "u/n/D\tb/QN\treg\treg\t-0.00\n"
                                 "in_x\tp\tport\treg\t1.00\n")
    rows = S2.wide_hold_table(tmp_path / "unused_so", d, 4.0)      # the table exists: no sign-off session is run
    assert rows and len(rows) == 4
    tt = {"u/a/D": 300.0, "u/c/D": 20.0, "u/n/D": 300.0, "in_x": 300.0}      # u/c: 62 ps above -42, a 133 ps pad cannot be paid
    wide = S2.classify(rows, tt, gh=4.0)
    assert [r["end"] for r in wide["hold_internal"]] == ["u/n/D", "u/c/D", "u/a/D"]       # the port-start end is the parent's
    pr, unpaid = S2.pad_plan(wide["hold_internal"], tt)
    assert dict(pr).get("u/a/D") and dict(pr).get("u/n/D") and "u/c/D" not in dict(pr)
    assert [x["end"] for x in unpaid] == ["u/c/D"]
    old = S2.classify(rows, tt)                                       # guard 0: only the printed -0.00 end fails
    assert [r["end"] for r in old["hold_internal"]] == ["u/n/D"]


def test_stage2_queue_gives_head_qc_priority_over_other_kits():
    """R37 T2: while a HEAD/QC kit waits on this host an S81/KV kit needs OT_STAGE2_LOW_EXTRA_GB more memory; with none waiting the extra is off"""
    txt = (HERE / "stage2_queue.sh").read_text()
    assert 'extra=${OT_STAGE2_LOW_EXTRA_GB:-200}' in txt and "hq_waiting" in txt and "*hd_*|*HEAD*" in txt and '"$extra"' in txt
    assert 'if [ "$IS_HQ" = 0 ] && hq_waiting' in txt


def test_setup_repair_binds_supplies_and_takes_a_target():
    """core_tx 12-10: a resizer-created buffer had open VDD/VSS pins (2 M1 shorts): the repair connects every unconnected supply pin; the plan can carry the target"""
    tcl = (HERE / "post_route_drv" / "setup_repair_insert.tcl").read_text()
    assert "bind_changed_supplies" in tcl and "ni {POWER GROUND}" in tcl and "target_ps" in tcl
    assert "--setup-target-ps" in (HERE / "stage2_close.py").read_text()


def test_setup_repair_retries_a_pass_stopped_by_rsz_0074():
    """core_tx 12-10 (target -7): RSZ-0074 stopped the whole repair on one stale net; the pass is kept and run again, other errors still fail"""
    tcl = (HERE / "post_route_drv" / "setup_repair_insert.tcl").read_text()
    assert "S2S_RETRIES" in tcl and '"*RSZ-0074*"' in tcl and "error $s2s_msg" in tcl


def test_setup_repair_skips_a_large_gap_on_few_ends():
    """t60n 12-10: one end, gap -158.8 ps, OpenROAD SIGSEGV: the step skips (S2S_SKIP) when fewer than 5 ends carry a gap above 50 ps"""
    tcl = (HERE / "post_route_drv" / "setup_repair_insert.tcl").read_text()
    assert "S2S_SKIP" in tcl and "S2S_MIN_GAP_ENDS 5" in tcl and "S2S_MAX_FEW_GAP_PS 50.0" in tcl


def test_read_signoff_keeps_the_worst_of_a_duplicated_endpoint(tmp_path):
    """hd_spn_wshim_rx 12-10: an endpoint listed twice (179.44 and 552.66) must count at 179.44, not at the last row"""
    (tmp_path / "tt").mkdir()
    (tmp_path / "ff").mkdir()
    (tmp_path / "tt" / "ep_tt.tsv").write_text("endpoint\ttt_setup_slack_ps\nu/a/D\t179.44\nu/b/D\t204.58\nu/a/D\t552.66\n")
    ff, tt = S2.read_signoff(tmp_path)
    assert tt == {"u/a/D": 179.44, "u/b/D": 204.58}


def test_die_spots_file_is_found_for_head_units_only(tmp_path, monkeypatch):
    d = tmp_path / "s81_head"
    d.mkdir()
    (d / "hd_x.tsv").write_text("x0\ty0\tx1\ty1\n1.0\t2.0\t3.0\t4.0\n")
    monkeypatch.setenv("OT_DIE_SPOTS_DIR", str(tmp_path))
    assert S2.die_spots_file("dp_hd_x") == d / "hd_x.tsv"
    assert S2.die_spots_file("dp_ot_s81sl_leaf__t1") is None and S2.die_spots_file("dp_hd_nolist") is None
    monkeypatch.setenv("OT_S2_DIE_SPOTS", "0")
    assert S2.die_spots_file("dp_hd_x") is None


def test_die_spot_route_obstructions_cover_every_signal_layer():
    """COORD 12-10: the spot check counts wires on any layer (hd_mesh_e_r2 hits were M2 / M3), so the ECO route obstructs M1-M9, not only the top layers"""
    assert HR.DIE_SPOT_LAYERS.split() == ["M%d" % i for i in range(1, 10)]


def _hold_c(slacks, tt=100.0):
    rows = [dict(end="u/%d/D" % i, start="s/QN", sk="reg", ek="reg", ff=v) for i, v in enumerate(slacks)]
    return S2.classify(rows, {r["end"]: tt for r in rows})


def test_accept_sum_better_keeps_a_round_that_lowers_the_total_hold_violation():
    """hd_st_m 12-10: worst -29.38 -> -1.91 with 2 -> 5 failing ends: restored by the old rule, accepted with sum_better; a worse total is still restored"""
    before = _hold_c([-29.38, -0.5])
    after = _hold_c([-1.91, -1.5, -1.2, -1.0, -0.6])
    keep_default, why_default = S2.gain(before, after)
    keep_new, why = S2.gain(before, after, sum_better=True)
    # CLOSURE-TIMING 12-19 (COORD): the default rule now keeps this shape too (worst slack better, total not larger), with its own reason
    assert keep_default and "worst slacks not worse" in why_default
    assert keep_new and "accept-sum-better" in why
    worse = _hold_c([-10.0, -9.0, -8.0, -7.0, -6.0, -5.0])          # worst better, total worse
    assert not S2.gain(before, worse, sum_better=True)[0] and not S2.gain(before, worse)[0]
    setup_new = _hold_c([-1.0, -1.0], tt=-50.0)                         # a new setup failure is never accepted
    assert not S2.gain(before, setup_new, sum_better=True)[0]


def test_hei_allow_congestion_option_reaches_the_eco_command(tmp_path, monkeypatch):
    """AUTO-CLOSE2 12-11: --hei-allow-congestion N (default 0 = off) is passed on as hold_eco_internal_run.py --allow-congestion N"""
    seen = []
    monkeypatch.setattr(S2, "sh", lambda cmd, log, **kw: seen.append([str(c) for c in cmd]) or 1)
    monkeypatch.setattr(S2, "HEI_ALLOW_CONGESTION", 0)
    S2.eco_once("k", "b", "dp_x", "so", tmp_path / "o", 4, "plan")
    assert "--allow-congestion" not in seen[-1]
    monkeypatch.setattr(S2, "HEI_ALLOW_CONGESTION", 3)
    S2.eco_once("k", "b", "dp_x", "so", tmp_path / "o", 4, "plan")
    assert seen[-1][seen[-1].index("--allow-congestion") + 1] == "3"
    assert "--hei-allow-congestion" in (Path(S2.__file__)).read_text()


def _empty_setup_outputs(ins):
    (ins / "hold_eco_internal_cells.tsv").write_text("capture\tstage\tname\tx_um\ty_um\torient\n")
    (ins / "setup_repair.tsv").write_text("inst\tchange\tmaster_before\tmaster_after\tvt_before\tvt_after\n")
    return ("OT_HEI inserted 0 new, 0 resized, 0 moved cells by setup repair (0 of them changed VT), "
            "removed 4127496 filler cells (setup_repair_insert)\n"
            "OT_SETUPREP placement and connectivity unchanged\nDRV check_placement OK\n")


def test_empty_setup_needs_consistent_reports(tmp_path):
    log = _empty_setup_outputs(tmp_path)
    assert HR.empty_setup_repair(tmp_path, log)
    assert not HR.empty_setup_repair(tmp_path, "")
    assert not HR.empty_setup_repair(tmp_path, log + log)
    assert not HR.empty_setup_repair(tmp_path, log.replace("OT_SETUPREP placement and connectivity unchanged", ""))
    assert not HR.empty_setup_repair(tmp_path, log.replace("0 moved", "1 moved"))
    for f, change in (("setup_repair.tsv", "buf1\tREMOVED"), ("hold_eco_internal_cells.tsv", "setup\t0\tu1")):
        path = tmp_path / f
        path.write_text(path.read_text() + change + "\n")
        assert not HR.empty_setup_repair(tmp_path, log)
        path.unlink()
        assert not HR.empty_setup_repair(tmp_path, log)
        _empty_setup_outputs(tmp_path)


def test_empty_setup_refused_before_route_and_closer_tries_clock(tmp_path, monkeypatch):
    kit = tmp_path
    base, so, out = kit / "base", kit / "so0", kit / "s2close"
    base.mkdir()
    odb = base / "6_final.odb"
    odb.write_bytes(b"original filled database")
    (kit / "constraint.sdc").touch()
    for corner in ("tt", "ff"):
        d = so / corner
        d.mkdir(parents=True)
        (d / "session.tcl").touch()
        (d / "sta.log").write_text(f"SO EP_DUMP {corner} 1\n")
    (so / "signoff.json").write_text(json.dumps({"inputs": {"odb_sha256": S2.odb_sha256(odb)}}))
    (so / "tt/libraries.json").write_text(json.dumps({"libraries": [{"path": "/nomcap/tt.lib"}]}))
    (so / "tt/ep_tt.tsv").write_text("endpoint\ttt_setup_slack_ps\nu1/D\t-47.74\n")
    (so / "ff/ep_ff.tsv").write_text("endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\n")

    def insert(cmd, log, *args, **kwargs):
        assert log.name == "drv.log"  # A route or new signoff is a test failure.
        log.write_text(_empty_setup_outputs(log.parent))
        return 0

    def launch(cmd, log):
        assert Path(cmd[2]).name == "hold_eco_internal_run.py"
        return HR.main(list(map(str, cmd[3:])))

    def clock(kit_, base_, so_, pairs):
        assert base_ == base and so_ == so
        return False, {"rc": 1}

    monkeypatch.setattr(HR, "run", insert)
    monkeypatch.setattr(S2, "sh", launch)
    monkeypatch.setattr(S2, "wait_for_memory", lambda need: 0)
    monkeypatch.setattr(S2, "pairs_dump", clock)
    rc = S2.main(["run", "--kit", str(kit), "--base", str(base), "--name", "dp_u", "--out", str(out),
                  "--steps", "setup,clock", "--max-iter", "2", "--no-docker-check", "--first-signoff", str(so)])
    record = json.loads((out / "S2CLOSE.json").read_text())
    assert rc == 3 and not record["final"]["passed"]
    setup, next_step = record["steps"]
    assert setup["step"] == "setup" and setup["eco_rc"] == 4 and setup["eco_attempts"] == 1
    assert "no cell edits" in setup["eco_why"]
    assert next_step["step"] == "clock"
    assert record["final_base"] == str(base) and odb.read_bytes() == b"original filled database"
    assert not (out / "i0_setup/eco/INSERTED.json").exists()


def test_empty_setup_pure_pin_swap_still_routes(tmp_path):
    """Two nets trade pins on the same gate. Neither cell manifest has any rows."""
    tcl = HERE / "post_route_drv/setup_repair_insert.tcl"
    text = tcl.read_text()
    check = text[text.index("if {$k == 0 && $before eq $after"):]
    script = tmp_path / "pins.tcl"
    script.write_text("""
namespace eval ::s2s { proc __test_only {} {} }
source [lindex $argv 0]
proc blk {op} { return {n1 n2} }
proc net {id op} {
    switch $op {
        getName { return $id }
        getITerms { return $::pin($id) }
        getBTerms { return {} }
    }
}
proc term {name op} {
    switch $op {
        getInst { return gate }
        getMTerm { return $name }
        getName { return $name }
    }
}
foreach n {n1 n2} { interp alias {} $n {} net $n }
foreach p {A B gate} { interp alias {} $p {} term $p }
set blk blk
set before {gate {NAND 20 30 R0}}
set after $before
set k 0
set pin(n1) A
set pin(n2) B
set s2s_have_wiring 1
set s2s_wiring [::s2s::wiring $blk]
switch [lindex $argv 1] {
    swap { set pin(n1) B; set pin(n2) A }
    missing { rename n2 {} }
    flip { set after {gate {NAND 20 30 MX}} }
}
""" + check)
    marker = "OT_SETUPREP placement and connectivity unchanged"
    log = _empty_setup_outputs(tmp_path)
    for mode in ("unchanged", "swap", "missing", "flip"):
        proof = subprocess.check_output(["tclsh", script, tcl, mode], text=True).strip()
        assert HR.empty_setup_repair(tmp_path, log.replace(marker, proof)) == (mode == "unchanged")


# ---- CLOSURE-TIMING 12-19 (COORD): the keep rule judges the two worst slacks, not the number of failing ends ----
def _c(hold, setup, ok_tt=100.0):
    """hold: internal FF hold slacks (ps, < 0); setup: TT setup slacks below the gate; one more TT end (ok_tt) keeps tt non-empty"""
    rows = [dict(end="h/%d/D" % i, start="s/QN", sk="reg", ek="reg", ff=v) for i, v in enumerate(hold)]
    tt = {"t/%d/D" % i: v for i, v in enumerate(setup)}
    tt["ok/D"] = ok_tt
    return S2.classify(rows, tt)


# hd_lep0N_w clock step 12-16 (intel2 SIGN-QC-HEAD-R2/agi_stage_1218/epyc7__hd_lep0N_w_k2/kit/s2c_1clock/S2CLOSE.json): TT -52.03 (1 end
# below the gate) -> -38.38 (0 ends); internal hold -16.38 / 5 ends -> -1.83 / 10 ends.  The slacks are the S2CLOSE residual list (before)
# and so_out/ff/ep_ff.tsv (after: 8 listed; the census counts 10, so the 2 unlisted ends are set to the worst value, the upper bound).
LEP_BEFORE = dict(hold=[-16.38, -1.21, -0.04, -0.03, -0.005], setup=[-52.03])
LEP_AFTER = dict(hold=[-1.83, -1.64, -1.55, -0.51, -0.45, -0.30, -0.19, -0.04, -1.83, -1.83], setup=[], ok_tt=-38.38)


def test_keep_rule_keeps_the_hd_lep0n_w_clock_step_that_was_restored():
    before, after = _c(**LEP_BEFORE), _c(**LEP_AFTER)
    sb, sa = S2.summary(before), S2.summary(after)
    assert sb["tt_wns_ps"] == -52.03 and sb["setup_ends_below_gate"] == 1 and sb["internal_hold_ends"] == 5
    assert sa["tt_wns_ps"] == -38.38 and sa["setup_ends_below_gate"] == 0 and sa["internal_hold_ends"] == 10
    keep, why = S2.gain(before, after)
    assert keep and "worst slacks not worse" in why and "hold -16.38/5 -> -1.83/10" in why


T44 = json.loads((Path(__file__).parent / "testdata" / "stage2_keep_t44.json").read_text())


def _t44(step, side, extra_hold=()):
    """the classify() dict of one real sign-off of the t44 record: every TT setup slack below the gate and every internal FF hold slack
    below 0 (endpoint names dropped; the rule does not read them).  ok_tt = the record's TT WNS when no end is below the gate, else any
    value above it"""
    r = T44[step][side]
    return _c(hold=r["internal_hold_ps"] + list(extra_hold), setup=r["setup_below_gate_ps"],
              ok_tt=r["tt_wns_ps"] if not r["setup_below_gate_ps"] else 100.0)


# CLOSURE-TIMING 12-19 (SPEC-389-T44-REAL-ENDLISTS): ot_s81sl_leaf__t44__clf4ea6d4b, counted db b587cf5c10a6; both clock steps were
# RESTORED by the old rule and are KEPT by the merged one, on the real per-end slacks (fixture testdata/stage2_keep_t44.json)
T44_STEPS = {  # step: (tt_wns, setup ends, hold wns, hold ends) before, after
    "step2_clock": ((-280.13, 237, -318.78, 11887), (-85.53, 35, -144.97, 14489)),
    "step4_clock": ((-276.98, 272, -126.63, 405), (-89.82, 270, -56.29, 465)),
}


@pytest.mark.parametrize("step", sorted(T44_STEPS))
def test_keep_rule_keeps_the_leaf_t44_clock_step_on_the_real_end_lists(step):
    before, after = _t44(step, "before"), _t44(step, "after")
    for c, want in ((before, T44_STEPS[step][0]), (after, T44_STEPS[step][1])):
        s = S2.summary(c)
        assert (s["tt_wns_ps"], s["setup_ends_below_gate"], s["internal_hold_wns_ps"], s["internal_hold_ends"]) == want
    keep, why = S2.gain(before, after)
    assert keep and why.startswith("worst slacks not worse and one better"), why
    m = re.search(r"totals setup (-?[\d.]+) -> (-?[\d.]+), hold (-?[\d.]+) -> (-?[\d.]+) ps", why)
    want = [T44[step][side]["%s_total_ps" % k] for k in ("setup", "hold") for side in ("before", "after")]
    assert [float(x) for x in m.groups()] == pytest.approx(want, abs=0.01), why
    # the hold END count rises while the hold total shrinks: the case the rule exists for
    assert len(after["hold_internal"]) > len(before["hold_internal"]) and S2.neg_sum(after) > S2.neg_sum(before)


def test_keep_rule_restores_the_leaf_t44_step4_when_extra_hold_ends_make_the_total_larger():
    """built from the real step 4 'after' list: append hold ends at -56.29 ps (the real worst, so the worst slack is unchanged) until the
    hold total is below the 'before' total (-10,030.03): more ends with a larger total is not progress even with the same worst slacks"""
    before = _t44("step4_clock", "before")
    extra = []
    while S2.neg_sum(_t44("step4_clock", "after", extra)) >= T44["step4_clock"]["before"]["hold_total_ps"]:
        extra.append(-56.29)
    after = _t44("step4_clock", "after", extra)
    assert len(extra) == 37 and S2.summary(after)["internal_hold_wns_ps"] == -56.29
    assert S2.neg_sum(after) < S2.neg_sum(before)
    keep, why = S2.gain(before, after)
    assert not keep and why.startswith("no gain"), why
    # one end fewer and the total is still better than before: kept again (the boundary is the total, nothing else)
    assert S2.gain(before, _t44("step4_clock", "after", extra[:-1]))[0]


def test_keep_rule_restores_when_either_worst_slack_is_worse():
    before = _c(**LEP_BEFORE)
    hold_worse = _c(hold=[-20.0], setup=[], ok_tt=-38.38)                   # setup closed, fewer ends, but the worst hold 3.6 ps worse
    assert not S2.gain(before, hold_worse)[0]
    setup_worse = _c(hold=[-1.83] * 3, setup=[-60.0])                       # hold much better on fewer ends, setup 8 ps worse
    assert not S2.gain(before, setup_worse)[0]
    # coll_core pads step 12-19 (epyc14 s2q/coll_core_regen/s2.log): margin -433.02 -> -442.80 with 4,929 -> 368 ends stays restored
    assert not S2.gain(_c(hold=[-100.0] * 4672, setup=[-433.02] * 257), _c(hold=[-100.0] * 300, setup=[-442.80] * 68))[0]


def test_keep_rule_more_ends_need_a_better_worst_slack_and_no_larger_total():
    before = _c(**LEP_BEFORE)
    same_worst_more_ends = _c(hold=[-16.38] * 9, setup=[-52.03])           # nothing better, more ends
    assert not S2.gain(before, same_worst_more_ends)[0]
    setup_better_hold_ends_up = _c(hold=[-16.38, -1.21, -0.04, -0.03, -0.005, -0.5], setup=[], ok_tt=-38.38)
    assert not S2.gain(before, setup_better_hold_ends_up)[0]               # hold ends 5 -> 6 with the same worst hold: not kept
    worse_total = _c(hold=[-9.0] * 10, setup=[], ok_tt=-38.38)             # worst hold better (-16.38 -> -9), total -17.67 -> -90
    assert not S2.gain(before, worse_total)[0]
    passed_before_fails_now = _c(hold=[-1.0], setup=[-50.0])
    assert not S2.gain(_c(hold=[-16.38], setup=[], ok_tt=-30.0), passed_before_fails_now)[0]     # the setup gate that passed must still pass


# ---- review of #389 (COORD 12-19): the SETUP side of the rule, mirror of the hold tests (three surviving mutants) ----
SETUP_BASE = dict(hold=[-5.0, -4.0, -3.0], setup=[-60.0])                  # setup depth -18 (the worst margin), hold -5 on 3 ends


def test_keep_rule_setup_may_not_worsen_beyond_the_noise_tolerance():
    """setup 3 ps worse (-60 -> -63) while hold improves on the same ends: restored.  3 ps is above eps (0.5) and above the 2 ps the older
    per-dimension branch grants the other dimension, so only the new branch's own setup clause decides (a 5 ps tolerance there keeps it)"""
    before = _c(**SETUP_BASE)
    assert not S2.gain(before, _c(hold=[-1.0, -0.8, -0.6], setup=[-63.0]))[0]
    assert S2.gain(before, _c(hold=[-1.0, -0.8, -0.6], setup=[-60.3]))[0]   # inside the 0.5 ps noise tolerance: kept


def test_keep_rule_more_setup_ends_need_a_better_worst_setup():
    """setup ends 1 -> 2 at the same worst setup slack, hold better: restored (the end-count clause on the setup side)"""
    before = _c(**SETUP_BASE)
    assert not S2.gain(before, _c(hold=[-1.0, -0.8, -0.6], setup=[-60.0, -50.0]))[0]


def test_keep_rule_more_setup_ends_need_no_larger_setup_total():
    """setup worst better with more ends: kept when the total setup violation shrinks, restored when it grows (hold unchanged)"""
    before = _c(hold=[-5.0, -4.0, -3.0], setup=[-60.0, -59.0])            # total below the gate -35
    smaller_total = _c(hold=[-5.0, -4.0, -3.0], setup=[-45.0, -44.0, -43.0])          # worst +15, 2 -> 3 ends, total -6
    keep, why = S2.gain(before, smaller_total)
    assert keep and "totals setup -35.00 -> -6.00" in why
    larger_total = _c(hold=[-5.0, -4.0, -3.0], setup=[-55.0] * 5)          # worst +5, 2 -> 5 ends, total -65
    assert not S2.gain(before, larger_total)[0]


@pytest.mark.parametrize("checkpoint", ["3_place.odb", "4_cts.odb", "5_1_grt.odb", "affinity"])
def test_stage2_writes_cannot_change_source_kit(tmp_path, checkpoint):
    gen = tmp_path / "gen"
    kit = gen / "typ"
    base = kit / "run/results/asap7/dp_typ/base"
    base.mkdir(parents=True)
    (gen / "run_kit.sh").write_text("#!/bin/bash\n")
    acl = tmp_path / "acl.odb"
    acl.write_text("cut")
    srcs = ["config.mk", ".kit_resume_inputs.json", "run_route.log", "stage_odb_cap.log",
            "run/reports/asap7/dp_typ/base/5_route_drc.rpt", "run/reports/asap7/dp_typ/base/6_finish.rpt",
            "run/logs/asap7/dp_typ/base/3_place.log", "run/results/asap7/dp_typ/base/route.guide",
            "run/results/asap7/dp_typ/base/1_synth.odb", "run/results/asap7/dp_typ/base/part_tt.lib"]
    for name in srcs:
        p = kit / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("baseline")
    (kit / "extra.log").symlink_to(kit / "run_route.log")
    for name in S2.RESUME_AFTER:
        (base / name).write_text("old")
    stamp = (base / "1_synth.odb").stat().st_mtime_ns
    if checkpoint == "affinity":
        result = S2.affinity_fork(kit, base, launch=False)
    else:
        result = S2.reroute_fork(kit, base, checkpoint, acl, 1, launch=False)
    fork = Path(result["fork"])
    assert (fork / "run/results/asap7/dp_typ/base/1_synth.odb").stat().st_mtime_ns == stamp
    for name in srcs + ["extra.log"]:
        p = fork / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("changed")
    assert [(name, (kit / name).read_text()) for name in srcs] == [(name, "baseline") for name in srcs]


def test_stage2_incomplete_fork_is_rejected(tmp_path):
    kit = tmp_path / "kit"
    kit.mkdir()
    (kit / "config.mk").write_text("good")
    (kit / "lost.sdc").symlink_to("missing")
    assert not S2.link_tree(kit, tmp_path / "fork")


def test_stage2_large_checkpoint_keeps_mtime_and_private_inode(tmp_path):
    kit = tmp_path / "kit"
    kit.mkdir()
    source = kit / "1_synth.odb"
    source.write_bytes(b"a" * (1 << 20))
    os.utime(source, ns=(1_600_000_000_000_000_000,) * 2)
    os.link(source, kit / "other.odb")
    fork = tmp_path / "fork"
    assert S2.link_tree(kit, fork)
    assert (fork / source.name).stat().st_mtime_ns == source.stat().st_mtime_ns
    (fork / source.name).write_text("fork")
    assert (fork / "other.odb").read_bytes() == source.read_bytes() == b"a" * (1 << 20)


def test_stage2_copy_failure_never_launches(tmp_path, monkeypatch):
    kit = tmp_path / "gen/kit"
    base = kit / "run/results/asap7/dp_kit/base"
    base.mkdir(parents=True)
    (base / "1_synth.odb").write_bytes(b"a" * (1 << 20))
    (kit.parent / "run_kit.sh").touch()
    (base / "4_cts.odb").touch()

    def no_space(*args, **kwargs):
        raise subprocess.CalledProcessError(1, "cp")

    monkeypatch.setattr(S2.subprocess, "run", no_space)
    monkeypatch.setattr(S2.subprocess, "Popen", lambda *a, **kw: pytest.fail("launched incomplete copy"))
    for result in (S2.affinity_fork(kit, base), S2.reroute_fork(kit, base, "4_cts.odb", tmp_path / "acl", 1)):
        assert result == {"why": "copy of the kit failed"}


def test_killed_insert_truth_table():
    killed = "insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 26 GB; cause not classified"
    assert S2.killed_insert(dict(why=killed))
    assert S2.killed_insert(dict(why=killed.replace("rc 137 SIGKILL (memory kill or docker kill)", "rc 143 SIGTERM (earlyoom / stop)")))
    assert not S2.killed_insert(dict(why=killed.replace("SIGKILL", "SIGSEGV")))                                          # a crash is not a kill
    assert not S2.killed_insert(dict(why="insert failed (ins/drv.log): rc 137 SIGKILL; cause (b) S2S_FRAME_UNRELIABLE: the setup-repair frame guard refused, not a crash"))
    assert not S2.killed_insert(dict(why="incremental route failed (ins/route.log)"))                                    # the route has its own rule
    assert not S2.killed_insert(dict(why="NOT SIGNED (so.log): SIGKILL"))
    assert not S2.killed_insert({}) and not S2.killed_insert(dict(why=None))


def test_a_killed_insert_is_run_again_from_scratch_after_memory_is_back(tmp_path, monkeypatch):
    calls, resumed = [], []
    killed = "insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 26 GB; cause not classified"

    def fake_once(kit, base, name, so, out, threads, plan_file, insert_tcl=None, **kw):
        calls.append(out.name)
        resumed.append(kw.get("resume_from"))
        (out / "ins").mkdir(parents=True)
        if len(calls) < 3:
            return 3, {"why": killed}
        return 1, {"why": "NOT SIGNED (so.log)"}
    monkeypatch.setattr(S2, "eco_once", fake_once)
    waits = []
    monkeypatch.setattr(S2, "wait_for_memory", lambda need_gb: waits.append(need_gb) or 0)
    rc, res = S2.eco(tmp_path, tmp_path, "n", tmp_path, tmp_path / "eco", 4, tmp_path / "p")
    assert rc == 1 and calls == ["eco", "eco_try2", "eco_try3"] and res["attempt"] == 3 and res["dir"].endswith("eco_try3")
    assert len(waits) == 3                                                                    # the host has room again before EVERY attempt, the retries included
    assert resumed == [None, None, None]                                                    # an insert has no checkpoint: never resumed from the killed directory
    # the third kill is final (3 tries), the result keeps the kill text
    calls.clear()
    resumed.clear()
    monkeypatch.setattr(S2, "eco_once", lambda *a, **k: (calls.append(a[4].name), (3, {"why": killed}))[1])
    for d in ("e2", "e2_try2", "e2_try3"):
        (tmp_path / d / "ins").mkdir(parents=True)
    rc, res = S2.eco(tmp_path, tmp_path, "n", tmp_path, tmp_path / "e2", 4, tmp_path / "p")
    assert rc == 3 and calls == ["e2", "e2_try2", "e2_try3"] and res["why"] == killed and res["attempt"] == 3


def test_an_insert_that_failed_with_its_own_error_or_the_frame_guard_is_not_retried(tmp_path, monkeypatch):
    calls = []

    def fake_once(kit, base, name, so, out, threads, plan_file, insert_tcl=None, **kw):
        calls.append(out.name)
        (out / "ins").mkdir(parents=True)
        return 3, {"why": "insert failed (ins/drv.log): rc 1 error; cause (b) S2S_FRAME_UNRELIABLE: refused, not a crash"}
    monkeypatch.setattr(S2, "eco_once", fake_once)
    monkeypatch.setattr(S2, "wait_for_memory", lambda need_gb: 0)
    rc, res = S2.eco(tmp_path, tmp_path, "n", tmp_path, tmp_path / "eco", 4, tmp_path / "p")
    assert rc == 3 and calls == ["eco"]
    calls.clear()
    monkeypatch.setattr(S2, "eco_once", lambda *a, **k: (calls.append(a[4].name), (1, {"why": "insert failed (x): rc 137 SIGKILL"}))[1])
    rc, res = S2.eco(tmp_path, tmp_path, "n", tmp_path, tmp_path / "e3", 4, tmp_path / "p")
    assert rc == 1 and calls == ["e3"]                                                      # only rc 3 (a failed step) is retried


def test_freeze_unrelated_is_default_for_s81_flat_columns_only():
    """S81-COL-STAGE2 12-22: column ECO routes freeze kept nets (else DRT plateaus and leaves shorts); other types keep today's route"""
    for n in ("dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191", "col_h10_r0_p4__t1__pvc9270d09", "/x/kits/col_h9_r0_p5__t1__pvee6f8140"):
        assert S2.freeze_default(n)
        assert not S2.freeze_default(n, off=True)              # --hei-no-freeze-unrelated wins
    for n in ("dp_hd_serdes", "dp_kv3_pv_v3e", "dp_qfd_tile_nl_a0c", "dp_dsdv_col_h9_x", "", None):
        assert not S2.freeze_default(n)                       # not a column: default stays off
        assert S2.freeze_default(n, on=True) is True           # explicit flag still forces it
        assert not S2.freeze_default(n, on=True, off=True)


def _main_setting(monkeypatch, name, *flags):
    """the HEI_FREEZE_UNRELATED setting main() leaves for `run` of this unit (run() itself is stubbed)"""
    monkeypatch.setattr(S2, "HEI_FREEZE_UNRELATED", None)
    monkeypatch.setattr(S2, "run", lambda a: 0)
    assert S2.main(["run", "--kit", "/k/" + name, "--base", "/k/b", "--name", name, "--steps", "pads", *flags]) == 0
    return S2.HEI_FREEZE_UNRELATED


def test_main_sets_freeze_default_for_columns_and_honours_both_flags(monkeypatch):
    """no flag at all (the new default, not the explicit flag the proofs used), other units, and the explicit opposite flag"""
    for n in ("dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191", "dp_col_h10_r0_p4__t1__pvc9270d09"):
        assert _main_setting(monkeypatch, n) is True
        assert _main_setting(monkeypatch, n, "--hei-no-freeze-unrelated") is False
        assert _main_setting(monkeypatch, n, "--hei-freeze-unrelated") is True
    for n in ("dp_hd_serdes", "dp_kv3_pv_v3e"):
        assert _main_setting(monkeypatch, n) is False
        assert _main_setting(monkeypatch, n, "--hei-freeze-unrelated") is True
        assert _main_setting(monkeypatch, n, "--hei-no-freeze-unrelated") is False


def test_eco_command_carries_freeze_only_when_set(monkeypatch, tmp_path):
    seen = []
    monkeypatch.setattr(S2, "sh", lambda cmd, log, **kw: seen.append(list(map(str, cmd))) or 0)
    monkeypatch.setattr(S2, "read_step_result", lambda out, rc: (rc, {}))
    for on in (True, False):
        monkeypatch.setattr(S2, "HEI_FREEZE_UNRELATED", on)
        S2.eco_once(tmp_path / "kit", tmp_path / "b", "dp_col_h9_x", tmp_path / "so", tmp_path / "o", 8, tmp_path / "p.tsv")
    assert "--freeze-unrelated" in seen[0] and "--freeze-unrelated" not in seen[1]


def test_main_sets_drt_end_iter_16_for_columns(monkeypatch):
    def setting(name, *flags):
        monkeypatch.setattr(S2, "HEI_DRT_END_ITER", None)
        monkeypatch.setattr(S2, "run", lambda a: 0)
        assert S2.main(["run", "--kit", "/k/" + name, "--base", "/k/b", "--name", name, "--steps", "pads", *flags]) == 0
        return S2.HEI_DRT_END_ITER
    assert setting("dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191") == 16
    assert setting("dp_col_h10_r0_p4__t1__pvc9270d09") == 16
    assert setting("dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191", "--hei-drt-end-iter", "12") == 12
    assert setting("dp_col_h9_r1__t1__cl49d7a23e__pv0a45e191", "--hei-drt-end-iter", "0") == 0
    assert setting("dp_hd_serdes") == 0 and setting("dp_kv3_pv_v3e") == 0


def test_eco_command_carries_the_end_iteration_and_the_runner_turns_it_into_router_env(monkeypatch, tmp_path):
    seen = []
    monkeypatch.setattr(S2, "sh", lambda cmd, log, **kw: seen.append(list(map(str, cmd))) or 0)
    monkeypatch.setattr(S2, "read_step_result", lambda out, rc: (rc, {}))
    for n in (16, 0):
        monkeypatch.setattr(S2, "HEI_DRT_END_ITER", n)
        S2.eco_once(tmp_path / "kit", tmp_path / "b", "dp_col_h9_x", tmp_path / "so", tmp_path / "o", 8, tmp_path / "p.tsv")
    i = seen[0].index("--drt-end-iter")
    assert seen[0][i + 1] == "16" and "--drt-end-iter" not in seen[1]
    assert HR.drt_end_iter_env(16) == ["-e", "OT_ECO_DRT_MAX_ITER=16"]      # the value the router guard reads
    assert HR.drt_end_iter_env(0) == [] and HR.drt_end_iter_env(None) == []
    assert "env += drt_end_iter_env(a.drt_end_iter)" in (HERE / "hold_eco_internal_run.py").read_text()


def test_eco_command_carries_the_release_pass_with_the_freeze_unless_switched_off(monkeypatch, tmp_path):
    """S81-COL-STAGE2 12-22: the released-net second route pass is on wherever the freeze is on; --hei-no-release-pass and no freeze both drop it"""
    seen = []
    monkeypatch.setattr(S2, "sh", lambda cmd, log, **kw: seen.append(list(map(str, cmd))) or 0)
    monkeypatch.setattr(S2, "read_step_result", lambda out, rc: (rc, {}))
    for freeze, rel in ((True, True), (True, False), (False, True)):
        monkeypatch.setattr(S2, "HEI_FREEZE_UNRELATED", freeze)
        monkeypatch.setattr(S2, "HEI_RELEASE_PASS", rel)
        S2.eco_once(tmp_path / "kit", tmp_path / "b", "dp_col_h9_x", tmp_path / "so", tmp_path / "o", 8, tmp_path / "p.tsv")
    assert "--release-pass" in seen[0] and "--release-pass" not in seen[1] and "--release-pass" not in seen[2]


def test_main_release_pass_default_is_for_s81_columns_only(monkeypatch):
    def setting(name, *flags):
        monkeypatch.setattr(S2, "HEI_RELEASE_PASS", None)
        monkeypatch.setattr(S2, "run", lambda a: 0)
        assert S2.main(["run", "--kit", "/k/" + name, "--base", "/k/b", "--name", name, "--steps", "pads", *flags]) == 0
        return S2.HEI_RELEASE_PASS
    col = "dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd"
    assert setting(col) is True and setting(col, "--hei-no-release-pass") is False
    assert setting("dp_hd_serdes") is False and setting("dp_hd_serdes", "--hei-freeze-unrelated") is False
    assert setting("dp_hd_serdes", "--hei-release-pass") is True


def test_no_freeze_switch_restores_the_old_route_completely(monkeypatch):
    """PR-REVIEW 12-22: --hei-no-freeze-unrelated on a column = no freeze, no end iteration 16, no released-net pass; an explicit end iteration still wins"""
    def setting(*flags):
        monkeypatch.setattr(S2, "HEI_DRT_END_ITER", None)
        monkeypatch.setattr(S2, "HEI_RELEASE_PASS", None)
        monkeypatch.setattr(S2, "HEI_FREEZE_UNRELATED", None)
        monkeypatch.setattr(S2, "run", lambda a: 0)
        name = "dp_col_h9_r1__t1__cl49d7a23e__pva2370bfd"
        assert S2.main(["run", "--kit", "/k/" + name, "--base", "/k/b", "--name", name, "--steps", "pads", *flags]) == 0
        return S2.HEI_FREEZE_UNRELATED, S2.HEI_DRT_END_ITER, S2.HEI_RELEASE_PASS
    assert setting("--hei-no-freeze-unrelated") == (False, 0, False)
    assert setting() == (True, 16, True)
    assert setting("--hei-no-freeze-unrelated", "--hei-drt-end-iter", "12")[1] == 12


# ---- NOT-RUN MEMORY (S81-COL-STAGE2 12-24): a step that needs 64 GB must not start with 19 to 47 GB free ----

def _eco_fixture(tmp_path, monkeypatch, mem_gb, waited, result=None, rc=0):
    """eco() with the memory wait and the runner replaced; -> the list of eco_once starts"""
    started = []

    def fake_wait(need, **kw):
        return waited

    def fake_once(kit, base, name, so, out, *a, **kw):
        started.append(out)
        out.mkdir(parents=True, exist_ok=True)
        if result is not None:
            (out / "RESULT.json").write_text(json.dumps(result))
        return rc, dict(result or {})

    monkeypatch.setattr(S2, "wait_for_memory", fake_wait)
    monkeypatch.setattr(S2, "mem_available_gb", lambda *a, **k: mem_gb)
    monkeypatch.setattr(S2, "eco_once", fake_once)
    monkeypatch.setattr(S2, "memory_wait", lambda need, **k: _mw(mem_gb, waited, need))
    monkeypatch.setattr(S2, "cgroup_memory_peak_gb", lambda *a, **k: 39.7)
    return started


def _mw(mem_gb, waited, need):
    return {"need_gb": need, "mem_available_start_gb": mem_gb, "mem_available_end_gb": mem_gb, "waited_for_memory_s": waited,
            "enough": waited < S2.MEMORY_WAIT_MAX_S or mem_gb is None or mem_gb >= need}


def test_memory_wait_that_ran_out_does_not_start_the_step(tmp_path, monkeypatch):
    started = _eco_fixture(tmp_path, monkeypatch, 26.0, S2.MEMORY_WAIT_MAX_S)
    rc, res = S2.eco(tmp_path, tmp_path, "dp_u", tmp_path, tmp_path / "eco", 8, tmp_path / "plan")
    assert started == [], "the step was started with 26 GB free against a 64 GB need"
    assert rc == S2.NOT_RUN_MEMORY_RC and S2.not_run_memory(res) and res["why"].startswith("NOT-RUN MEMORY")
    rec = json.loads((tmp_path / "eco" / "RESULT.json").read_text())
    assert rec["waited_for_memory_s"] == S2.MEMORY_WAIT_MAX_S and rec["mem_available_start_gb"] == 26.0 and rec["memory_peak_gb"] == 39.7
    assert not S2.killed_insert(res)                       # not an insert kill: the retry loop must not treat it as one


def test_memory_that_arrives_starts_the_step_and_records_the_wait(tmp_path, monkeypatch):
    started = _eco_fixture(tmp_path, monkeypatch, 120.0, 180, result={"verdict": "ok"})
    rc, res = S2.eco(tmp_path, tmp_path, "dp_u", tmp_path, tmp_path / "eco", 8, tmp_path / "plan")
    assert rc == 0 and len(started) == 1 and res["waited_for_memory_s"] == 180
    rec = json.loads((tmp_path / "eco" / "RESULT.json").read_text())
    assert (rec["verdict"], rec["waited_for_memory_s"], rec["mem_available_start_gb"], rec["memory_peak_gb"]) == ("ok", 180, 120.0, 39.7)


def test_failed_step_without_a_result_records_the_memory_facts_beside_it(tmp_path, monkeypatch):
    _eco_fixture(tmp_path, monkeypatch, 90.0, 60, result=None, rc=3)
    rc, res = S2.eco(tmp_path, tmp_path, "dp_u", tmp_path, tmp_path / "eco", 8, tmp_path / "plan")
    assert not (tmp_path / "eco" / "RESULT.json").exists()          # "no RESULT.json" keeps its meaning; the facts go beside it
    rec = json.loads((tmp_path / "eco" / "MEMORY.json").read_text())
    assert rec["waited_for_memory_s"] == 60 and rec["mem_available_start_gb"] == 90.0 and rec["memory_peak_gb"] == 39.7


def test_driver_stops_with_not_run_memory_and_keeps_the_kit(tmp_path, monkeypatch):
    kit = tmp_path
    base, so, out = kit / "base", kit / "so0", kit / "s2close"
    base.mkdir()
    odb = base / "6_final.odb"
    odb.write_bytes(b"original filled database")
    (kit / "constraint.sdc").touch()
    for corner in ("tt", "ff"):
        d = so / corner
        d.mkdir(parents=True)
        (d / "session.tcl").touch()
        (d / "sta.log").write_text(f"SO EP_DUMP {corner} 1\n")
    (so / "signoff.json").write_text(json.dumps({"inputs": {"odb_sha256": S2.odb_sha256(odb)}}))
    (so / "tt/libraries.json").write_text(json.dumps({"libraries": [{"path": "/nomcap/tt.lib"}]}))
    (so / "tt/ep_tt.tsv").write_text("endpoint\ttt_setup_slack_ps\nu1/D\t-47.74\n")
    (so / "ff/ep_ff.tsv").write_text("endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\n")
    calls = []

    def eco(*a, **k):
        calls.append(a[3])
        return S2.NOT_RUN_MEMORY_RC, {"why": "NOT-RUN MEMORY: 26 GB free, needs 64", "not_run_memory": True}

    monkeypatch.setattr(S2, "eco", eco)
    rc = S2.main(["run", "--kit", str(kit), "--base", str(base), "--name", "dp_u", "--out", str(out),
                  "--steps", "setup,clock", "--max-iter", "2", "--no-docker-check", "--first-signoff", str(so)])
    assert rc == S2.NOT_RUN_MEMORY_RC and len(calls) == 1, "the run went on after a step that was not run"
    assert not (out / "S2CLOSE.json").exists(), "S2CLOSE.json means stage 2 done to the queue, the scan and the delete guard"
    record = json.loads((out / "S2CLOSE.notrun.json").read_text())
    assert record["verdict"].startswith("NOT-RUN MEMORY") and record["steps"][-1]["step"] == "setup"
    import stage2_scan as SCAN
    done = (out / "S2CLOSE.json").is_file()                        # the scan's own test of "done" (stage2_scan.py line 158)
    assert SCAN.decide("/x/kitA", True, done, None, False) == (True, "routed, not signed off")
    assert odb.read_bytes() == b"original filled database"


# ---- --slot-radius-um (S81-COL-STAGE2 12-24): pv0a45e191 / pvd9381c1d were refused 'no_site ... within 20 um' ----

def test_main_sets_slot_radius_default_20_and_honours_the_flag(monkeypatch):
    def setting(*flags):
        monkeypatch.setattr(S2, "SLOT_RADIUS_UM", None)
        monkeypatch.setattr(S2, "run", lambda a: 0)
        assert S2.main(["run", "--kit", "/k/u", "--base", "/k/b", "--name", "dp_u", "--steps", "pads", *flags]) == 0
        return S2.SLOT_RADIUS_UM
    assert setting() == 20.0                                   # unchanged default: every earlier run and pin
    assert setting("--slot-radius-um", "60") == 60.0


def test_eco_command_carries_the_slot_radius(monkeypatch, tmp_path):
    seen = []
    monkeypatch.setattr(S2, "sh", lambda cmd, log, **kw: seen.append(list(map(str, cmd))) or 0)
    monkeypatch.setattr(S2, "read_step_result", lambda out, rc: (rc, {}))
    for r in (20.0, 60.0):
        monkeypatch.setattr(S2, "SLOT_RADIUS_UM", r)
        S2.eco_once(tmp_path / "kit", tmp_path / "b", "dp_u", tmp_path / "so", tmp_path / "o", 8, tmp_path / "p.tsv")
    assert [c[c.index("--slot-radius-um") + 1] for c in seen] == ["20.0", "60.0"]


def test_record_states_the_slot_radius_used(tmp_path, monkeypatch):
    kit = tmp_path
    base, so, out = kit / "base", kit / "so0", kit / "s2close"
    base.mkdir()
    odb = base / "6_final.odb"
    odb.write_bytes(b"db")
    (kit / "constraint.sdc").touch()
    for corner in ("tt", "ff"):
        d = so / corner
        d.mkdir(parents=True)
        (d / "session.tcl").touch()
        (d / "sta.log").write_text(f"SO EP_DUMP {corner} 1\n")
    (so / "signoff.json").write_text(json.dumps({"inputs": {"odb_sha256": S2.odb_sha256(odb)}}))
    (so / "tt/libraries.json").write_text(json.dumps({"libraries": [{"path": "/nomcap/tt.lib"}]}))
    (so / "tt/ep_tt.tsv").write_text("endpoint\ttt_setup_slack_ps\nu1/D\t-47.74\n")
    (so / "ff/ep_ff.tsv").write_text("endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\n")
    monkeypatch.setattr(S2, "eco", lambda *a, **k: (S2.NOT_RUN_MEMORY_RC, {"why": "NOT-RUN MEMORY: t", "not_run_memory": True}))
    S2.main(["run", "--kit", str(kit), "--base", str(base), "--name", "dp_u", "--out", str(out), "--steps", "setup", "--max-iter", "1",
             "--no-docker-check", "--first-signoff", str(so), "--slot-radius-um", "60"])
    assert json.loads((out / "S2CLOSE.notrun.json").read_text())["slot_radius_um"] == 60.0
