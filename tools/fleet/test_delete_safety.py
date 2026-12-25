"""DELETE-SAFETY 12-06: "cannot tell" never reads as "idle" (docker, recent-write scan, fleet list); a running client on another host protects the path;
every delete leaves one liveness record written before the delete; the shared-input holder is seen by the guard through its open directories."""
import json, os, re, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_delete_guard as G
import ot_input_holder as H
import ot_sweep as S
import fleet_live_sync as F


def _env(monkeypatch, mounts="", recent=0):
    monkeypatch.setattr(G, "RECENT_MIN", recent)
    monkeypatch.setenv("OT_GUARD_LEGACY", "0")
    monkeypatch.delenv("OT_GUARD_FLEET_LIVE", raising=False)
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=None: mounts)
    monkeypatch.setattr(G, "counted_db_refusal", lambda t, *a, **k: None)      # fail-closed on a missing list; the rule has its own tests


def _dir(tmp_path, name="x"):
    d = tmp_path / "a" / "b" / "kit-wave" / "s81" / "items" / name
    d.mkdir(parents=True)
    return d


def _old(path):
    for dp, dn, fn in os.walk(path):
        for n in dn + fn:
            os.utime(os.path.join(dp, n), (1, 1))
    os.utime(path, (1, 1))


def _later(monkeypatch, days=2):
    """os.utime ages the mtime but its own call moves the ctime to now, and the recent-write guard tests ctime too (FLEET-FIX 12-17): the fixture is idle
    only if the guard's clock has moved on.  Move the guard's clock (the G.CLOCK seam), never the guard's rule."""
    monkeypatch.setattr(G, "CLOCK", lambda: time.time() + days * 86400)


def test_docker_without_an_answer_refuses(monkeypatch, tmp_path):
    _env(monkeypatch, mounts=None)
    d = _dir(tmp_path)
    assert "docker did not answer" in G.refuse(str(d), ptext="")
    _env(monkeypatch, mounts="")
    assert G.refuse(str(d), ptext="") is None


def test_docker_timeout_and_error_are_none_missing_binary_is_empty(monkeypatch):
    def boom(*a, **k):
        raise subprocess.TimeoutExpired("docker", 1)
    monkeypatch.setattr(G.subprocess, "run", boom)
    assert G.container_mount_text() is None
    def nodocker(*a, **k):
        raise FileNotFoundError("docker")
    monkeypatch.setattr(G.subprocess, "run", nodocker)
    assert G.container_mount_text() == ""
    class R:
        returncode = 1; stdout = ""; stderr = "permission denied"
    monkeypatch.setattr(G.subprocess, "run", lambda *a, **k: R())
    assert G.container_mount_text() is None


def test_recent_scan_that_does_not_finish_refuses(monkeypatch, tmp_path):
    _env(monkeypatch, recent=15)
    d = _dir(tmp_path); _old(d); _later(monkeypatch)
    real = subprocess.run
    def slow(cmd, *a, **k):
        if cmd[0] == "find":
            raise subprocess.TimeoutExpired(cmd, k.get("timeout"))
        return real(cmd, *a, **k)
    monkeypatch.setattr(G.subprocess, "run", slow)
    why = G.refuse(str(d), ptext="")
    assert "did not finish" in why and G.EVID["recent"]["result"] == "timeout"
    monkeypatch.setattr(G.subprocess, "run", real)
    assert G.refuse(str(d), ptext="") is None and G.EVID["recent"]["result"] == "none"


def test_client_on_another_host_protects_and_stale_list_fails_closed(monkeypatch, tmp_path):
    _env(monkeypatch)
    d = _dir(tmp_path); other = _dir(tmp_path, "idle")
    fl = tmp_path / "fleet_live.txt"
    monkeypatch.setenv("OT_GUARD_FLEET_LIVE", str(fl))
    assert "missing" in G.refuse(str(d), ptext="")                                   # no list: cannot tell
    fl.write_text("# built %d\n# hosts hub:3s\n%s\n" % (time.time(), d))
    monkeypatch.setattr(G, "SRV", re.compile(r"/[A-Za-z0-9._+/@=-]+"))
    assert "another host" in G.refuse(str(d), ptext="")                             # queued / spilled job elsewhere names the dir
    assert "another host" in G.refuse(str(d / "run"), ptext="")                     # ... and everything below it
    assert G.refuse(str(other), ptext="") is None                                   # an idle sibling still goes
    fl.write_text("# built %d\n%s\n" % (time.time() - 3 * 3600, other))
    assert "older than" in G.refuse(str(other), ptext="")                           # stale list: cannot tell
    monkeypatch.delenv("OT_GUARD_FLEET_LIVE")
    assert G.refuse(str(other), ptext="") is None                                   # non-fleet path without a list: local check decides


def test_live_export_takes_job_clients_only(tmp_path):
    proc = tmp_path / "proc"
    for pid, cmd in ((11, "python3\0ot-run\0--dir\0/srv/opentallas-scratch2/claude/L/kit\0"), (12, "tail\0-f\0/srv/opentallas-scratch2/claude/L/other/log\0"),
                     (13, "ssh\0intel2\0cd / && ot-run --dir /srv/opentallas-scratch3/claude/M/k2 -- x\0")):
        (proc / str(pid)).mkdir(parents=True)
        (proc / str(pid) / "cmdline").write_bytes(cmd.encode())
    orig = G.container_mount_text
    G.container_mount_text = lambda timeout=None: "/srv/opentallas-scratch/claude/N/mnt\n"
    try:
        got = G.live_export(str(proc))
    finally:
        G.container_mount_text = orig
    assert got == ["/srv/opentallas-scratch/claude/N/mnt", "/srv/opentallas-scratch2/claude/L/kit", "/srv/opentallas-scratch3/claude/M/k2"]


def test_sweep_writes_the_liveness_record_before_the_delete_and_rechecks(monkeypatch, tmp_path):
    _env(monkeypatch)
    monkeypatch.setenv("OT_SWEEP_MIN_MB", "0")  # the fixture directories are deliberately empty
    log = tmp_path / "live.jsonl"
    monkeypatch.setenv("OT_LIVENESS_LOG", str(log))
    monkeypatch.setattr(G, "live_text", lambda *a, **k: "")
    root = str(tmp_path / "srv" / "x" / "y" / "claude")
    os.makedirs(root + "/laneA/w9"); os.makedirs(root + "/laneA/w8")
    seen = []
    real_rm = S.rm
    def rm(t):
        seen.append([json.loads(l) for l in open(log)])        # the record is on disk when the delete starts
        real_rm(t)
    monkeypatch.setattr(S, "rm", rm)
    started = []
    def lur(t, ptext=None, *, fresh=False):
        if fresh and t.endswith("w8"):
            started.append(t); return "a running process or container uses it"      # a job started between the first look and the delete
        return None
    monkeypatch.setattr(G, "live_usage_refusal", lur)
    S.main(["--roots", root, "--apply"])
    assert os.path.isdir(root + "/laneA/w8") and started and not os.path.exists(root + "/laneA/w9")
    rows = seen[0]
    assert rows[-1]["path"] == root + "/laneA/w9" and rows[-1]["tool"] == "ot-sweep" and rows[-1]["verdict"] == "delete" and "saw" in rows[-1] and rows[-1]["guard"]
    summ = [json.loads(l) for l in open(log)][-1]
    assert summ["summary"] and summ["deleted"] == 1 and summ["refused_why"] == {"local-live": 1}


def test_sweep_keeps_an_empty_lane_dir_a_process_stands_in(monkeypatch, tmp_path):
    _env(monkeypatch)
    root = str(tmp_path / "srv" / "x" / "y" / "claude")
    os.makedirs(root + "/laneC"); os.makedirs(root + "/laneD")
    monkeypatch.setattr(G, "live_text", lambda *a, **k: root + "/laneC")            # a cwd
    S.main(["--roots", root, "--apply"])
    assert os.path.isdir(root + "/laneC") and not os.path.exists(root + "/laneD")


def test_holder_is_a_running_process_the_guard_sees(monkeypatch, tmp_path):
    _env(monkeypatch)
    monkeypatch.setattr(G, "SRV", re.compile(r"/[A-Za-z0-9._+/@=-]+"))
    tree = tmp_path / "a" / "b" / "kw45" / "snap_die" / "tree"; (tree / "sub").mkdir(parents=True)
    idle = tmp_path / "a" / "b" / "kw45" / "other"; idle.mkdir()
    lists = tmp_path / "paths.d"; lists.mkdir()
    (lists / "wave.txt").write_text("# c\n%s\twave die src\n/nonexistent/zz/yy/xx\n" % tree)
    code = f"""
import re
import sys
sys.path.insert(0, {os.path.dirname(os.path.abspath(__file__))!r})
import ot_input_holder as H

H.OK_PATH = re.compile(r"^/.+")
H.route_kits = lambda: {{}}
H.unexported_kits = lambda: {{}}
H.hold({str(lists)!r}, 0.2, {str(tmp_path / "st")!r})
"""
    p = subprocess.Popen([sys.executable, "-c", code])
    try:
        st = tmp_path / "st" / "status.json"
        for _ in range(100):
            if st.exists():
                break
            time.sleep(0.1)
        s = json.loads(st.read_text())
        assert s["held"] == [str(tree)] and s["absent"] == ["/nonexistent/zz/yy/xx"]
        def holder_text(*a, **k):                                  # exactly what the guard reads of ONE process: its open files (the suite itself may run below a live dir)
            fd = "/proc/%d/fd" % p.pid
            return "\n".join(x for x in (os.readlink(os.path.join(fd, f)) for f in os.listdir(fd)) if x.startswith(str(tmp_path / "a")))   # not the inherited stdio of the runner
        monkeypatch.setattr(G, "live_text", holder_text)
        assert G.refuse(str(tree))                                 # the tree itself
        assert G.refuse(str(tree / "sub"))                         # below it
        assert G.refuse(str(tree.parent))                          # the snapshot dir the sweep works on (one level below the lane)
        assert G.refuse(str(idle)) is None                         # nothing else
        (lists / "wave.txt").write_text("")                        # dropped from the list: no longer protected
        for _ in range(100):
            if not json.loads(st.read_text())["held"]:
                break
            time.sleep(0.1)
        assert G.refuse(str(tree)) is None
    finally:
        p.kill(); p.wait()


def test_holder_list_from_kit_wave():
    cfg = {"dies": {"s81": {"src": "/srv/opentallas-scratch2/claude/L/src_a", "src_prev_kw27": "/srv/opentallas-scratch2/claude/L/old", "queue_src": "x:y",
                            "prov_view_sources": {"m1": [{"dir": "/srv/opentallas-scratch3/claude/kw32-views/s81/ab/m1", "job": "COUNTED m1"},
                                                         {"dir": "/srv/opentallas-scratch3/claude/v/m1b", "job": "SIGNED", "counted": True},
                                                         {"dir": "/srv/opentallas-scratch3/claude/v/m1c", "job": "probe"}]}}}}
    assert H.build(cfg) == {"/srv/opentallas-scratch2/claude/L/src_a": "wave s81 src", "/srv/opentallas-scratch3/claude/kw32-views/s81/ab/m1": "counted view s81/m1",
                            "/srv/opentallas-scratch3/claude/v/m1b": "counted view s81/m1"}


def test_fleet_merge_keeps_silent_hosts_forever(tmp_path):
    now = 1000000
    (tmp_path / "a.txt").write_text("# host a %d docker=ok 3\n/srv/opentallas-scratch2/claude/L/k\n" % (now - 60))
    (tmp_path / "b.txt").write_text("# host b %d docker=ok 0\n/srv/opentallas-scratch2/claude/L/remote_only\n" % (now - 700 * 3600))
    text, ages = F.merge(str(tmp_path), now=now)
    assert text.startswith("# built %d\n" % now) and "/L/k\n" in text and "/L/remote_only\n" in text and ages == {"a": 60, "b": 700 * 3600}
    assert G.fleet_live.__doc__ and re.match(r"# built (\d+)", text)


def test_export_writes_a_dot_lane_dir_only_for_ot_run_clients_of_dot_lanes(tmp_path):
    assert F.DOT_LANES == ("MERGED-DRC",) and repr(F.DOT_LANES) in F.EXPORT_PY
    # unique lane names: the export reads this machine's real /proc, where real clients may name the real lanes
    src = F.EXPORT_PY.replace("DOT = %r" % (F.DOT_LANES,), "DOT = ('ZZT-DOT',)")
    L = "/srv/opentallas-scratch2/claude/ZZT-DOT"
    # argv[0] of each stand-in is the program name given (exec -a); the process itself only sleeps
    stub = ["bash", "-c", 'exec -a "$0" %s -c "import time; time.sleep(60)" "$@"' % sys.executable]
    script = tmp_path / "bin" / "ot-run"                                              # python3 -I .../ot-run: the hub client form
    script.parent.mkdir()
    script.write_text("import time; time.sleep(60)\n")

    def export(*argvs):
        procs = [subprocess.Popen(a[1:] if a[0] == "RAW" else stub + a) for a in argvs]
        try:
            for p in procs:                                                           # every client visible in /proc before the export reads it
                for _ in range(100):
                    try:
                        if b"ZZT-" in open("/proc/%d/cmdline" % p.pid, "rb").read():
                            break
                    except OSError:
                        pass
                    time.sleep(0.05)
            return subprocess.run([sys.executable, "-I", "-"], input=src, capture_output=True, text=True, timeout=300).stdout.split("\n")
        finally:
            for p in procs:
                p.kill()
    lines = export(["RAW", sys.executable, "-I", str(script), "--dir", L, "--", "rec", "--odb", L + "/rec/j1/6_final.odb", "--out", L + "/out/drc/j1"],
                   ["ot-run", "--dir", "/srv/opentallas-scratch3/claude/ZZT-DOT/"],
                   ["ot-run", "--dir", "/srv/opentallas-scratch2/claude/ZZT-OTHER", "/srv/opentallas-scratch2/claude/ZZT-DOT-2"])
    assert L + "/." in lines and L not in lines                                       # ot-run client: the lane dir only
    assert "/srv/opentallas-scratch3/claude/ZZT-DOT/." in lines
    assert L + "/out/drc/j1" in lines and L + "/rec/j1/6_final.odb" in lines            # its own job paths, as before
    assert "/srv/opentallas-scratch2/claude/ZZT-OTHER" in lines and "/srv/opentallas-scratch2/claude/ZZT-DOT-2" in lines    # other lanes: whole tree
    lines = export(["ot-fleet-hold", L])                                               # a deliberate hold of the lane dir stays a whole-tree hold
    assert L in lines and L + "/." not in lines
    lines = export(["ot-run-follow.sh", L])                                           # "ot-run" as a substring only: not a client, bare as before
    assert L in lines and L + "/." not in lines
    lines = export(["/home/u/.local/bin/ot-run-spill", "--dir", L])
    assert L in lines and L + "/." not in lines
    lines = export(["ssh", "intel2", "cd / && OT_RUN_PRIO_ENV= ot-run --dir %s -- x" % L])   # the queue's ssh form is a client
    assert L + "/." in lines and L not in lines
    lines = export(["grep", "ot-run", L])                                             # COORD review: a word match is not a client
    assert L in lines and L + "/." not in lines
    lines = export(["bash", "-c", "tail -f %s/ot-run.log; grep ot-run %s" % (L, L)])
    assert L in lines and L + "/." not in lines


def test_dot_lane_dir_keeps_the_lane_and_named_jobs_frees_idle_children(monkeypatch, tmp_path):
    _env(monkeypatch)
    lane = tmp_path / "srv" / "s" / "claude" / "MERGED-DRC"
    busy, idle = lane / "out" / "drc" / "j1", lane / "out" / "drc" / "j2"
    inp = lane / "rec" / "j1"
    for d in (busy / "mgd", idle / "mgd", inp):
        d.mkdir(parents=True)
    fl = tmp_path / "fleet_live.txt"
    monkeypatch.setenv("OT_GUARD_FLEET_LIVE", str(fl))
    monkeypatch.setattr(G, "SRV", re.compile(r"/[A-Za-z0-9._+/@=-]+"))
    fl.write_text("# built %d\n%s\n%s\n%s\n" % (time.time(), lane, busy, inp / "6_final.odb"))
    assert "another host" in G.refuse(str(idle / "mgd"), ptext="")                    # bare lane dir: every child refused
    fl.write_text("# built %d\n%s/.\n%s\n%s\n" % (time.time(), lane, busy, inp / "6_final.odb"))
    assert "another host" in G.refuse(str(lane), ptext="")                            # the lane dir itself stays refused
    assert "another host" in G.refuse(str(busy / "mgd"), ptext="")                    # a job's named --out keeps its tree
    assert "another host" in G.refuse(str(inp), ptext="")                             # a job's named input keeps its rec dir
    assert "another host" in G.refuse(str(lane / "out"), ptext="")                    # ... and every dir above it
    assert G.refuse(str(idle / "mgd"), ptext="") is None                              # an idle job's tree goes


def test_dot_lane_dir_with_the_queue_staging_hold_keeps_every_staged_input(monkeypatch, tmp_path):
    """COORD repro (PR #24 review): with "<lane>/." a job staged on the build host before its client starts, and per-job files no client names
    (tool/*, rec/<job>/signoff.json), were deletable.  merged_drc_queue.stage_hold names them (exported bare: an ot-fleet-hold)."""
    _env(monkeypatch)
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "autopilot"))
    import merged_drc_queue as Q
    lane = tmp_path / "srv" / "s" / "claude" / "MERGED-DRC"
    monkeypatch.setattr(Q, "WORK", str(lane))
    for d in ("tool", "rec/j1", "out/drc/j1", "core/k1", "out/cores", "rec/j2", "core-exact/j2", "out/drc/old"):
        (lane / d).mkdir(parents=True)
    for f in ("tool/merged_drc_record.py", "tool/merged_gds_drc.py", "tool/stack13.lydrc", "rec/j1/6_final.odb", "rec/j1/signoff.json",
              "rec/j2/6_final.odb", "rec/j2/signoff.json", "out/drc/old/merged.gds"):
        (lane / f).write_text("x")
        os.utime(lane / f, (1, 1))                                                  # pushed with the source's old mtime
    fl = tmp_path / "fleet_live.txt"
    monkeypatch.setenv("OT_GUARD_FLEET_LIVE", str(fl))
    monkeypatch.setattr(G, "SRV", re.compile(r"/[A-Za-z0-9._+/@=-]+"))
    client_j1 = [lane / "tool/merged_drc_record.py", lane / "rec/j1/6_final.odb", lane / "core", lane / "out/cores", lane / "out/drc/j1"]
    held = Q.hold_dirs("j1") + Q.hold_dirs("j2")                                    # j1 running, j2 staged with no client yet
    fl.write_text("# built %d\n%s/.\n%s\n" % (time.time(), lane, "\n".join(map(str, client_j1 + held))))
    for t in ("rec/j2", "rec/j2/6_final.odb", "rec/j2/signoff.json", "rec/j1/signoff.json", "core-exact/j2", "tool/merged_gds_drc.py",
              "tool/stack13.lydrc", "core/k1", "out/drc/j1"):
        assert "another host" in G.refuse(str(lane / t), ptext=""), t
    assert G.refuse(str(lane / "out/drc/old/merged.gds"), ptext="") is None           # a finished, unnamed job's bulk still goes
    fl.write_text("# built %d\n%s/.\n%s\n" % (time.time(), lane, "\n".join(map(str, client_j1))))
    assert G.refuse(str(lane / "rec/j2/6_final.odb"), ptext="") is None               # without the hold: the repro's loss


def test_no_answer_keeps_previous_and_partial_answer_only_adds(tmp_path):
    f = tmp_path / "h.txt"
    f.write_text("# host h 100 docker=ok 1\n/srv/opentallas-scratch2/claude/L/mount\n")
    F.store(str(tmp_path), "h", None)
    assert "/L/mount" in f.read_text()
    F.store(str(tmp_path), "h", "# host h 900 docker=no-answer\n/srv/opentallas-scratch2/claude/L/client\n")
    assert f.read_text().split("\n")[:3] == ["# host h 100 docker=ok 1", "/srv/opentallas-scratch2/claude/L/client", "/srv/opentallas-scratch2/claude/L/mount"]
    F.store(str(tmp_path), "h", "# host h 950 docker=ok 0\n\n")
    assert "/L/" not in f.read_text()


def test_slow_host_does_not_delay_the_sync_and_timeouts_cover_a_loaded_docker(tmp_path):
    done = tmp_path / "done"
    t0 = time.time()
    F.collect(["slow"], str(tmp_path), wait_s=0.5, cmd=lambda h: [sys.executable, "-c", "import time; time.sleep(3); open(%r, 'w')" % str(done)])
    assert time.time() - t0 < 2.5 and not done.exists()
    while not done.exists() and time.time() - t0 < 30:
        time.sleep(0.1)
    assert done.exists()                                    # the straggler was left running
    assert F.DOCKER_TIMEOUT_S >= 180 and F.EXPORT_TIMEOUT_S > 2 * F.DOCKER_TIMEOUT_S
    assert "timeout=%d)" % F.DOCKER_TIMEOUT_S in F.EXPORT_PY and "DOCKER_TIMEOUT" not in F.EXPORT_PY


def test_export_tolerates_a_container_that_just_exited(tmp_path):
    d = tmp_path / "docker"
    for err, want in (("error: no such object: bbb", "docker=ok 2"), ("Cannot connect to the Docker daemon", "docker=no-answer")):
        d.write_text('#!/bin/sh\n[ "$1" = ps ] && { echo aaa; echo bbb; exit 0; }\necho /srv/opentallas-scratch2/claude/L/m\necho "%s" >&2\nexit 1\n' % err)
        d.chmod(0o755)
        r = subprocess.run([sys.executable, "-I", "-"], input=F.EXPORT_PY, capture_output=True, text=True, timeout=120, env=dict(os.environ, PATH=str(tmp_path) + ":" + os.environ["PATH"]))
        assert r.stdout.split("\n")[0].endswith(want) and "/L/m" in r.stdout


def test_export_snippet_runs_on_stock_python():
    r = subprocess.run([sys.executable, "-I", "-"], input=F.EXPORT_PY, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0 and r.stdout.startswith("# host ")


def test_docker_group_missing_in_a_user_service_falls_back_to_sg(monkeypatch):
    """epyc8/9/10 12-06: `docker ps` from the sweep unit = permission denied; `sg docker -c ...` answers"""
    calls = []
    class R:
        def __init__(self, rc, out="", err=""):
            self.returncode, self.stdout, self.stderr = rc, out, err
    def run(cmd, *a, **k):
        calls.append(cmd[0])
        if cmd[0] == "docker":
            return R(1, "", "permission denied while trying to connect to the docker API at unix:///var/run/docker.sock")
        assert cmd[:3] == ["sg", "docker", "-c"]
        return R(0, "abc123\n") if " ps " in cmd[3] + " " else R(0, "/srv/opentallas-scratch2/claude/L/kit\n")
    monkeypatch.setattr(G.subprocess, "run", run)
    assert G.container_mount_text() == "/srv/opentallas-scratch2/claude/L/kit\n"
    assert calls == ["docker", "sg", "docker", "sg"] and G.EVID["docker"] == "ok 1 containers"
