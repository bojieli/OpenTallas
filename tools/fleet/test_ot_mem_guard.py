"""MEM-GUARD 12-22: ot-run lowers an over-sized --mem of a measured class (route_bind check asked 136 GB, peak 31.8 GB); COORD review rules of #690."""
import os, pathlib, subprocess, sys, tempfile, time
H = pathlib.Path(__file__).parent
sys.path.insert(0, str(H))
import ot_mem_guard as G

T = {"route_bind.py:check": dict(peak_gb=43.5, n=66, suggest_gb=55), "stage#_close.py:run": dict(peak_gb=195, n=84, suggest_gb=244),
     "signoff.py:run": dict(peak_gb=67.1, n=22, suggest_gb=84), "signoff.py:stage#": dict(peak_gb=99.9, n=105, suggest_gb=125),
     "drc_truth.py": dict(peak_gb=52, n=80, suggest_gb=65), "drc_passes.sh": dict(peak_gb=28, n=4, suggest_gb=35)}


def odb(mb):
    f = tempfile.NamedTemporaryFile(suffix=".odb", delete=False)
    f.truncate(int(mb * 1e6)); f.close()
    return f.name


def rb(mb):
    return ["python3", "-I", "/rt/tools/die_plan/route_bind.py", "check", "--odb", odb(mb), "--image", "x"]


def dt(mb):
    return ["env", "OT_LANE=X", "python3", "-I", "/rt/tools/die_plan/drc_truth.py", "--odb", odb(mb), "--threads", "8"]


def so(sub, mb):
    return ["python3", "-I", "/k/signoff.py", sub, "--odb", odb(mb)]


def test_hd_spn_case_is_lowered_by_size():
    mem, msg = G.check(rb(300), 136, env={}, table=T)       # 300 MB: peak 26.52 -> max(1.2x = 32, peak + 8 = 35) = 35; 136 > 52
    assert mem == 35 and msg.startswith("MEM-GUARD") and "lowered to 35" in msg and "threads are not considered" in msg


def test_size_table_never_below_measured_peak_of_that_size():
    for mb, peak in ((40, 4.94), (200, 17.56), (1000, 29.26), (2000, 43.55)):
        assert G.route_bind_peak(mb) >= peak
    assert G.route_bind_peak(3600) > 43.55 * 3600 / 2100 - 1e-6
    assert G.check(rb(2000), 136, env={}, table=T)[0] == 64      # 12-23: route_bind's own demand for 2000 MB is 64 (was the class value 53)


def test_request_within_1p5x_is_kept_and_below_peak_warns():
    assert G.check(rb(300), 52, env={}, table=T) == (52, "")
    mem, msg = G.check(rb(1500), 20, env={}, table=T)
    assert mem == 20 and msg.startswith("MEM-WARN") and "below the measured peak" in msg


def test_force_keeps_the_lane_number_and_prints_the_reason():
    mem, msg = G.check(rb(300), 136, env={"OT_MEM_FORCE": "ECO needs the room"}, table=T)
    assert mem == 136 and "OT_MEM_FORCE=ECO needs the room" in msg


def test_stage2_close_never_below_class_peak():
    cmd = ["python3", "stage2_close.py", "run", "--kit", "k"]
    t = {"stage#_close.py:run": dict(peak_gb=195, n=84, suggest_gb=150)}   # a stale low suggestion
    assert G.check(cmd, 400, env={}, table=t)[0] == 195
    assert G.check(cmd, 256, env={}, table=T) == (256, "")             # 256 <= 1.5 x 244
    assert G.check(cmd, 600, env={}, table=T)[0] == 244
    assert G.check(cmd, 100, env={}, table=T)[1].startswith("MEM-WARN")


# ---- COORD review: the class comes only from the program really run
def test_class_only_from_the_program_really_run():
    P = G.program
    assert P(["env", "A=1", "nohup", "python3", "-I", "-B", "/x/signoff.py", "run", "--odb", "o"]) == ("signoff.py:run", "")
    assert P(["timeout", "3600", "python3", "signoff.py", "stage2", "k"]) == ("signoff.py:stage#", "")
    assert P(["bash", "-c", "python3 -I drc_truth.py --odb x"]) == ("drc_truth.py", "")                     # one simple command inside -c
    assert P(["bash", "drc_passes_seeded.sh"]) == ("drc_passes_seeded.sh", "")
    assert P(["python3", "-I", "/x/route_bind.py", "check"]) == ("route_bind.py:check", "")
    # the class word anywhere else is not the program
    assert P(["python3", "other.py", "--note", "signoff.py", "run"]) == ("", "wrapper")
    assert P(["python3", "mytool.py", "route_bind.py", "check"]) == ("", "wrapper")
    assert P(["python3", "route_bind.py", "digest"]) == ("", "wrapper")          # not the check subcommand
    assert P(["echo", "stage2_close.py", "run"]) == ("", "wrapper")


def test_chain_and_unknown_wrapper_are_never_lowered_only_warned():
    for cmd in (["bash", "-c", "cd /x && python3 -I signoff.py run --odb %s" % odb(300)],
                ["bash", "-c", "python3 signoff.py run --odb %s; echo done" % odb(300)],
                ["python3", "-I", "/x/peak.py", "python3", "-I", "signoff.py", "run", "--odb", odb(300)],
                ["python3", "-m", "signoff", "run"]):
        mem, msg = G.check(cmd, 300, env={}, table=T)
        assert mem == 300, cmd
    mem, msg = G.check(["bash", "-c", "cd /x && python3 signoff.py run --odb %s" % odb(300)], 300, env={}, table=T)
    assert msg.startswith("MEM-WARN") and "NOT lowered" in msg and "shell chain" in msg
    mem, msg = G.check(["python3", "peak.py", "python3", "drc_truth.py", "--odb", odb(300)], 300, env={}, table=T)
    assert msg.startswith("MEM-WARN") and "unknown wrapper" in msg
    assert G.check(["bash", "other.sh"], 500, env={}, table=T) == (500, "")


def test_signoff_and_drc_truth_use_database_size_and_range():
    # inside the measured range: lowered by size (signoff run 300 MB peak 13.23 -> max(16, 22) = 22)
    mem, msg = G.check(so("run", 300), 192, env={}, table=T)
    assert mem == 22 and "MEM-GUARD" in msg
    assert G.check(dt(800), 150, env={}, table=T)[0] == 43                      # peak 34.32 + 8
    assert G.check(so("stage2", 1800), 250, env={}, table=T)[0] == 72           # 59.58 x 1.2
    # above the largest measured size / below the smallest / size unknown: NO lowering, a warning
    for cmd, mem0 in ((so("run", 2600), 192), (dt(3000), 150), (dt(100), 150), (so("stage2", 500), 250),
                      (["python3", "signoff.py", "run", "--kit", "/nonexistent"], 192)):
        mem, msg = G.check(cmd, mem0, env={}, table=T)
        assert mem == mem0 and msg.startswith("MEM-WARN") and "outside the measured range" in msg, cmd


def kit_with(*mbs):
    d = pathlib.Path(tempfile.mkdtemp())
    for i, mb in enumerate(mbs):
        (d / ("r%d" % i)).mkdir()
        f = d / ("r%d" % i) / "6_final.odb"; f.write_bytes(b""); os.truncate(f, int(mb * 1e6))
    return str(d)


def test_largest_database_not_the_first_and_mixed_sizes_only_warn():
    k1 = kit_with(300)                                              # one database in the kit: its size
    assert G.check(["python3", "signoff.py", "run", "--kit", k1], 192, env={}, table=T)[0] == 22
    k2 = kit_with(300, 1900)                                        # the reviewer's case: unclear which is used -> NOT lowered
    assert G.db_mb(["--kit", k2])[0] > 1800 and G.db_mb(["--kit", k2])[1] is True
    mem, msg = G.check(["python3", "signoff.py", "run", "--kit", k2], 192, env={}, table=T)
    assert mem == 192 and msg.startswith("MEM-WARN") and "unclear" in msg
    mem, msg = G.check(["python3", "signoff.py", "run", "--kit", k2], 60, env={}, table=T)      # below the peak of the LARGEST (69 GB)
    assert mem == 60 and msg.startswith("MEM-WARN") and "below the measured peak" in msg
    mem, msg = G.check(["python3", "route_bind.py", "check", "--odb", odb(300), "--kit", k2], 136, env={}, table=T)
    assert mem == 136 and "unclear" in msg
    assert G.check(["python3", "signoff.py", "run", "--kit", kit_with(300, 300)], 192, env={}, table=T)[0] == 22   # equal sizes are not ambiguous


def test_suggestion_has_a_margin_of_at_least_8_gb():
    assert G.suggestion(4.94) == 13 and G.suggestion(13.23) == 22 and G.suggestion(26.52) == 35
    assert G.suggestion(43.55) == 53 and G.suggestion(100) == 120
    assert G.check(rb(40), 100, env={}, table=T)[0] == 24           # 40 MB: peak 4.94 -> 13, but route_bind itself demands 24 (12-23)


def test_thin_class_and_missing_table_are_not_lowered():
    assert G.check(["bash", "drc_passes.sh"], 200, env={}, table=T) == (200, "")       # n=4 < MIN_RUNS
    assert G.check(rb(300), 200, env={"OT_SIZES_FLEET": "/nonexistent"}) == (200, "")


def test_unreadable_odb_falls_back_to_class():
    mem, msg = G.check(["python3", "route_bind.py", "check", "--odb", "/nonexistent/x.odb"], 192, env={}, table=T)
    assert mem == 55


def ot_run_stderr(tmp, cmd, mem, extra=None):
    """run the real ot-run against a host that does not exist: the MEM-GUARD line comes before placement, then ot-run waits and is killed"""
    import json
    t = pathlib.Path(tmp) / "s.json"; t.write_text(json.dumps(T))
    env = dict(os.environ, OT_SIZES_FLEET=str(t), OT_RUN_ALLOW_TMPFS_DIR="1", **(extra or {}))
    p = subprocess.Popen([sys.executable, str(H / "ot-run"), "--hosts", "nosuchhost", "--dir", str(tmp), "--mem", str(mem), "--"] + cmd,
                         stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, env=env, cwd=tmp)
    time.sleep(8)
    p.kill()
    return p.communicate()[1]


def test_ot_run_really_calls_the_guard(tmp_path):
    """fails when the call in ot-run is removed: the real ot-run prints the MEM-GUARD line for a lowerable request, nothing for a kept one"""
    err = ot_run_stderr(tmp_path, so("run", 300), 192)
    assert "ot-run: MEM-GUARD: --mem 192 lowered to 22" in err, err[-600:]
    err = ot_run_stderr(tmp_path, ["bash", "-c", "cd /x && python3 signoff.py run --odb %s" % odb(300)], 192)
    assert "MEM-WARN" in err and "NOT lowered" in err and "MEM-GUARD: --mem" not in err
    err = ot_run_stderr(tmp_path, so("run", 300), 192, {"OT_MEM_FORCE": "owner asked"})
    assert "kept (OT_MEM_FORCE=owner asked)" in err


# ---- ot-heavy (#692): the same guard for direct callers, once
def test_cli_prints_new_mem_and_line(tmp_path):
    import json
    t = tmp_path / "s.json"; t.write_text(json.dumps(T))
    cmd = [sys.executable, "-I", str(H / "ot_mem_guard.py"), "--mem", "300", "--"] + so("run", 300)
    r = subprocess.run(cmd, capture_output=True, text=True, env=dict(os.environ, OT_SIZES_FLEET=str(t)))
    assert r.stdout.strip() == "22" and r.stderr.startswith("MEM-GUARD")
    r = subprocess.run(cmd, capture_output=True, text=True, env=dict(os.environ, OT_SIZES_FLEET=str(t), OT_MEM_FORCE="x"))
    assert r.stdout.strip() == "300"


def test_ot_heavy_calls_guard_once_and_ot_run_marks_it():
    h = (H / "ot-heavy").read_text(); r = (H / "ot-run").read_text()
    assert 'OT_MEM_GUARDED:-}" != 1' in h and "ot_mem_guard.py" in h and h.index("ot_mem_guard.py") < h.index("HEADROOM_GB=32")
    assert "OT_MEM_GUARDED=1 /usr/local/bin/ot-heavy" in r


def test_ot_heavy_end_to_end_lowering(tmp_path):
    """the bash block of ot-heavy, cut out and run against a fake table: one line, new MEM; guarded env skips it"""
    import json
    t = tmp_path / "s.json"; t.write_text(json.dumps(T))
    s = (H / "ot-heavy").read_text()
    blk = s[s.index("_MG=\"${OT_MEM_GUARD_PY"):s.index("HEADROOM_GB=32")]
    script = 'MEM=300; set -- python3 signoff.py run --odb %s\n' % odb(300) + blk + 'echo MEM=$MEM\n'
    def go(env):
        return subprocess.run(["bash", "-c", script], capture_output=True, text=True,
                              env=dict(os.environ, OT_SIZES_FLEET=str(t), OT_MEM_GUARD_PY=str(H / "ot_mem_guard.py"), **env))
    r = go({}); assert "MEM=22" in r.stdout and "ot-heavy: MEM-GUARD" in r.stderr
    r = go({"OT_MEM_GUARDED": "1"}); assert "MEM=300" in r.stdout and "MEM-GUARD" not in r.stderr


def test_drc_truth_parallel_shifts_keep_the_two_pass_ask(tmp_path):
    """TOOLFIX: two shifted passes at once need ~2 x the serial peak the table measured: the flag keeps the lane's ask, serial still lowers"""
    f = tmp_path / "6_final.odb"; f.write_bytes(b""); os.truncate(f, int(800e6))
    base = ["python3", "-I", "/rt/tools/die_plan/drc_truth.py", "--odb", str(f)]
    assert G.check(base, 150, env={}, table=T)[0] == 43                                         # serial: lowered
    for cmd, env in ((base + ["--parallel-shifts"], {}), (["env", "OT_DRC_TRUTH_PAR_SHIFTS=1"] + base, {}), (base, {"OT_DRC_TRUTH_PAR_SHIFTS": "1"})):
        assert G.check(cmd, 150, env=env, table=T) == (150, "")
    assert G.check(base, 150, env={"OT_DRC_TRUTH_PAR_SHIFTS": "0"}, table=T)[0] == 43
