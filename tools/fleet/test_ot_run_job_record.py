"""TOOLFIX 12-24 (COORD): ot-run writes the admitted unit and the container name(s) into --dir (ot-run.job.json)."""
import importlib.machinery
import importlib.util
import ast
import json
import os
import stat
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
_l = importlib.machinery.SourceFileLoader("ot_run_job_record", str(HERE / "ot-run"))
M = importlib.util.module_from_spec(importlib.util.spec_from_loader(_l.name, _l))
_l.exec_module(M)


def test_job_record_writes_unit_tag_and_no_containers_yet(tmp_path):
    rec = M.job_record(str(tmp_path), "epyc8", "ot-heavy-1.scope", "otrun-x-1-2", ["make", "place"])
    got = json.loads((tmp_path / M.JOB_FILE).read_text())
    assert got["unit"] == "ot-heavy-1.scope" and got["tag"] == "otrun-x-1-2" and got["host"] == "epyc8" and got["containers"] == [] and rec["argv"] == "make"
    assert not list(tmp_path.glob(".ot-run.job.json.*.tmp"))


def test_a_missing_dir_or_no_dir_writes_nothing_and_does_not_fail(tmp_path):
    assert M.job_record("", "h", "u", "t", ["x"]) is None
    assert M.job_record(str(tmp_path / "nope"), "h", "u", "t", ["x"]) is None


def test_record_containers_polls_until_a_name_shows_up_then_rewrites_the_file_keeping_the_start_time(tmp_path):
    M.job_record(str(tmp_path), "epyc8", "u1", "otrun-x-1-2", ["make"])
    old = json.loads((tmp_path / M.JOB_FILE).read_text()); old["started"] = first = "2020-01-01T00:00:00Z"
    (tmp_path / M.JOB_FILE).write_text(json.dumps(old))
    answers = iter(["", "dpkit-t4-777\ndpkit-t4-777\nbad name;rm\n"])
    calls = []

    def run(argv, **k):
        calls.append(argv)
        return SimpleNamespace(stdout=next(answers))
    M.record_containers(str(tmp_path), "epyc8", "u1", "otrun-x-1-2", ["make"], run=run, tries=5, pause=0, sleep=lambda s: None)
    got = json.loads((tmp_path / M.JOB_FILE).read_text())
    assert got["containers"] == ["bad", "dpkit-t4-777"]          # listed twice -> once; 'name;rm' is not a container name and is dropped
    assert len(calls) == 2 and calls[0][-2] == "epyc8" and got["started"] == first


def test_record_containers_gives_up_after_the_tries(tmp_path):
    M.job_record(str(tmp_path), "h", "u", "t", ["x"])
    n = []
    r = M.record_containers(str(tmp_path), "h", "u", "t", ["x"], run=lambda a, **k: (n.append(1), SimpleNamespace(stdout=""))[1], tries=3, pause=0, sleep=lambda s: None)
    assert r is None and len(n) == 3 and json.loads((tmp_path / M.JOB_FILE).read_text())["containers"] == []


def test_the_remote_command_looks_for_the_label_and_the_docker_run_name_of_this_tag_only():
    c = M.container_names_cmd("otrun-h-1-2")
    assert "ot.tag" in c and "index($2,t)==1" in c and "--name dpkit-" in c and "otrun-h-1-2" in c


S_ENV, S_PW, S_KEY, S_P = "abc" + "123", "hunter" + "2", "zz" + "z9", "hunter" + "3"
SECRET_CMD = ["API_TOKEN=" + S_ENV, "/opt/kits/bin/make", "--password", S_PW, "--api-key=" + S_KEY, "-p", S_P, "KITDIR"]


def _modes(d):
    return [stat.S_IMODE(os.stat(d / n).st_mode) for n in (M.JOB_FILE, M.JOB_FILE + ".stop")]


def _both_files(tmp_path, monkeypatch):
    """the admission branch (job_record, then the container thread's rewrite) and the stop handler's code (job_stop_record), through a 0o022 umask"""
    old = os.umask(0o022)
    try:
        kit = tmp_path / "KITDIR"
        kit.mkdir()
        cmd = [c if c != "KITDIR" else str(kit) for c in SECRET_CMD]
        M.job_record(str(tmp_path), "epyc8", "u1", "otrun-x-1-2", cmd)                                      # admission
        M.record_containers(str(tmp_path), "epyc8", "u1", "otrun-x-1-2", cmd, run=lambda a, **k: SimpleNamespace(stdout="dpkit-t4-777\n"), tries=1, pause=0, sleep=lambda s: None)
        M.job_stop_record(str(tmp_path), "epyc8", "u1", "otrun-x-1-2", cmd, True, 15, "pid 5 (ot-run --cancel)")   # stop handler
    finally:
        os.umask(old)
    return cmd, kit


def test_stop_keeps_the_containers_in_both_files(tmp_path, monkeypatch):
    _both_files(tmp_path, monkeypatch)
    job = json.loads((tmp_path / M.JOB_FILE).read_text())
    stop = json.loads((tmp_path / (M.JOB_FILE + ".stop")).read_text())
    assert job["containers"] == ["dpkit-t4-777"] and stop["containers"] == ["dpkit-t4-777"]
    assert stop["stop_requested"]["sig"] == 15 and "ot-run --cancel" in stop["stop_requested"]["from"]


def test_no_secret_in_either_file_but_program_and_kit_path_are(tmp_path, monkeypatch):
    cmd, kit = _both_files(tmp_path, monkeypatch)
    for n in (M.JOB_FILE, M.JOB_FILE + ".stop"):
        txt = (tmp_path / n).read_text()
        for secret in ("API_TOKEN=" + S_ENV, S_ENV, "--password " + S_PW, S_PW, S_P, S_KEY):
            assert secret not in txt, (n, secret)
        got = json.loads(txt)["argv"]
        assert "API_TOKEN=***" in got and "make" in got and str(kit) in got and "--password" in got and "/opt/kits" not in got


def test_both_files_are_0600_whatever_the_umask(tmp_path, monkeypatch):
    _both_files(tmp_path, monkeypatch)
    assert _modes(tmp_path) == [0o600, 0o600]
    assert not list(tmp_path.glob(".ot-run.job.json*.tmp"))


def test_redact_argv_cases():
    r = M.redact_argv(["env", "A_SECRET=1", "make", "--token", "x", "--secret=y", "--db=/x"])
    assert r == "env A_SECRET=*** make --token *** --secret=*** --db", r


def _fn(tree, name):
    return next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == name)


def test_run_really_calls_these_helpers_from_the_stop_handler_and_the_admission_branch():
    tree = ast.parse((HERE / "ot-run").read_text())
    run = _fn(tree, "run")
    stop = _fn(run, "stop")
    calls = lambda f: {n.func.id for n in ast.walk(f) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
    assert "job_stop_record" in calls(stop) and "job_record" not in calls(stop)
    assert {"job_record", "Thread"} & calls(run) and "job_record" in calls(run)
    st = next(n for n in ast.walk(stop) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "job_stop_record")
    assert [getattr(a, "id", None) or getattr(a, "attr", None) or getattr(getattr(a, "slice", None), "value", None) for a in st.args[:2]] and len(st.args) == 8


# ---- tmp-name race: the poll thread and the stop handler share the pid ----
def test_two_threads_writing_the_job_file_at_once_lose_nothing_and_leave_valid_json(tmp_path):
    import threading
    res, bad = [], []

    def w(i):
        for n in range(300):
            res.append(M.job_record(str(tmp_path), "h", "u%d" % i, "t", ["x"], ["c%d" % i]))
    th = [threading.Thread(target=w, args=(i,)) for i in range(2)]
    [x.start() for x in th]
    [x.join() for x in th]
    assert all(r is not None for r in res) and len(res) == 600
    assert json.loads((tmp_path / M.JOB_FILE).read_text())["tag"] == "t"
    assert sorted(os.listdir(tmp_path)) == [M.JOB_FILE]


# ---- job_record against an old file ----
def test_an_old_file_of_another_tag_gives_neither_its_start_time_nor_its_containers(tmp_path):
    (tmp_path / M.JOB_FILE).write_text(json.dumps({"tag": "OLD", "started": "2020-01-01T00:00:00Z", "containers": ["dpkit-old"]}))
    r = M.job_record(str(tmp_path), "h", "u", "NEW", ["x"])
    assert r["containers"] == [] and r["started"] != "2020-01-01T00:00:00Z"


def test_an_old_file_of_the_same_tag_keeps_start_time_and_containers_but_an_explicit_list_replaces_them(tmp_path):
    (tmp_path / M.JOB_FILE).write_text(json.dumps({"tag": "T", "started": "2020-01-01T00:00:00Z", "containers": ["dpkit-a"]}))
    r = M.job_record(str(tmp_path), "h", "u", "T", ["x"])
    assert r["containers"] == ["dpkit-a"] and r["started"] == "2020-01-01T00:00:00Z"
    assert M.job_record(str(tmp_path), "h", "u", "T", ["x"], [])["containers"] == []


# ---- stop handler pieces ----
def test_stop_before_admission_writes_no_file(tmp_path):
    M.job_stop_record(str(tmp_path), "h", "?", "t", ["x"], False, 15, "me")
    assert os.listdir(tmp_path) == []


def test_stop_after_admission_refreshes_the_record_and_cuts_who_at_200(tmp_path):
    (tmp_path / M.JOB_FILE).write_text(json.dumps({"tag": "t", "unit": "STALE", "started": "2020-01-01T00:00:00Z", "containers": ["dpkit-a"]}))
    M.job_stop_record(str(tmp_path), "h", "oth-1", "t", ["x"], True, 2, "w" * 300)
    job = json.loads((tmp_path / M.JOB_FILE).read_text())
    stop = json.loads((tmp_path / (M.JOB_FILE + ".stop")).read_text())
    assert job["unit"] == "oth-1" and "stop_requested" not in job and stop["unit"] == "oth-1" and stop["containers"] == ["dpkit-a"]
    assert stop["stop_requested"]["from"] == "w" * 200 and stop["stop_requested"]["sig"] == 2


# ---- the poll's limits ----
def test_record_containers_defaults_and_ssh_limits():
    import inspect
    sg = inspect.signature(M.record_containers).parameters
    assert sg["tries"].default == 30 and sg["pause"].default == 20
    seen = {}

    def run(argv, **k):
        seen["argv"], seen["k"] = argv, k
        return SimpleNamespace(stdout="dpkit-x\n")
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        M.record_containers(d, "epyc8", "u", "t", ["x"], run=run, tries=1, pause=0, sleep=lambda s: None)
    assert "ConnectTimeout=10" in seen["argv"] and "BatchMode=yes" in seen["argv"] and seen["k"]["timeout"] == 40


def test_record_containers_sleeps_pause_between_tries_and_not_after_the_last(tmp_path):
    sl = []
    M.record_containers(str(tmp_path), "h", "u", "t", ["x"], run=lambda a, **k: SimpleNamespace(stdout=""), tries=3, pause=7, sleep=sl.append)
    assert sl == [7, 7, 7]


# ---- redaction cases ----
def test_redaction_key_passwd_with_a_directory_value_and_the_wrappers(tmp_path):
    d = str(tmp_path)
    assert M.redact_argv(["make", "--key", d, "--passwd", d, "--Secret=" + d, d]) == "make --key *** --passwd *** --Secret=*** " + d
    assert M.redact_argv(["nohup", "A=1", "env", "B=2", "time", "make", d]) == "nohup A=*** env B=*** time make " + d
    assert M.redact_argv(["/usr/bin/make", "all", "-j", "8"]) == "make -j"


# ---- run() itself, in a subprocess (signals are blocked / os._exit is stubbed there) ----
HARNESS = r"""
import importlib.machinery, importlib.util, json, os, signal, sys, threading, time, types
spec = json.loads(sys.stdin.read())
l = importlib.machinery.SourceFileLoader("otr", spec["ot_run"])
M = importlib.util.module_from_spec(importlib.util.spec_from_loader(l.name, l)); l.exec_module(M)
M.log_signal = lambda *a, **k: None
M.ticket_touch = lambda *a, **k: None
M.take_cancel_reason = lambda pid: ""
M.stop_remote_unit = lambda *a, **k: (True, "stopped")
M.SSH_CONNFAIL = ()
threads, exits, stopped = [], [], threading.Event()
def _rc(*a, **k):
    M.job_record(*a, ["dpkit-h1"])
    threads.append(a)
M.record_containers = _rc
M.os._exit = lambda rc: (exits.append(rc), stopped.set())
unit_line = "ot-heavy: admitted on epyc8 as oth-u77 after 4 s\n"


class P:
    def __init__(self, argv, **k):
        self.stderr = self.gen()
    def gen(self):
        if spec["stop"] == "before":
            os.kill(os.getpid(), signal.SIGTERM); stopped.wait(10); return
        yield unit_line.encode()
        if spec["stop"] == "after":
            for _ in range(100):
                if threads: break
                time.sleep(0.05)
            os.kill(os.getpid(), signal.SIGTERM); stopped.wait(10)
        yield ("OT_RUN_EXIT %s 0\n" % TAG[0]).encode()
    def wait(self): return 0
    def kill(self): pass
TAG = []
real_run = M.subprocess.Popen
def popen(argv, **k):
    TAG.append(next(w for w in argv[-1].split() if w.startswith("otrun-")))
    return P(argv)
M.subprocess.Popen = popen
M.admission_unit_real = M.admission_unit
M.subprocess.run = lambda *a, **k: types.SimpleNamespace(returncode=0, stdout="", stderr="")
res = M.run("epyc8", 1, spec["cmd"], d=spec["dir"], quiet=True)
json.dump({"res": list(res), "threads": [[str(x) for x in a] for a in threads], "exits": exits}, open(spec["out"], "w"))
"""


def _drive(tmp_path, stop="no", env=None):
    import subprocess
    import sys
    d = tmp_path / "w"
    d.mkdir()
    kit = d / "kit"
    kit.mkdir()
    spec = {"ot_run": str(HERE / "ot-run"), "dir": str(d), "stop": stop, "out": str(tmp_path / "out.json"), "cmd": ["API_TOKEN=" + S_ENV, "make", "--password", S_PW, str(kit)]}
    e = {k: v for k, v in os.environ.items() if not k.startswith("OT_RUN_")}
    e.update(env or {})
    p = subprocess.run([sys.executable, "-I", "-c", HARNESS], input=json.dumps(spec), env=e, capture_output=True, text=True, timeout=120)
    assert p.returncode == 0 and (tmp_path / "out.json").exists(), p.stderr[-2000:]
    return d, json.loads((tmp_path / "out.json").read_text()), kit


def test_run_admission_writes_the_job_file_and_starts_the_container_thread_with_the_unit(tmp_path):
    d, out, kit = _drive(tmp_path)
    job = json.loads((d / M.JOB_FILE).read_text())
    assert job["unit"] == "oth-u77" and job["host"] == "epyc8" and job["tag"].startswith("otrun-") and stat.S_IMODE(os.stat(d / M.JOB_FILE).st_mode) == 0o600
    assert S_ENV not in json.dumps(job) and S_PW not in json.dumps(job) and str(kit) in job["argv"]
    assert len(out["threads"]) == 1 and out["threads"][0][:3] == [str(d), "epyc8", "oth-u77"] and out["threads"][0][3] == job["tag"]
    assert out["res"] == [0, True] and not (d / (M.JOB_FILE + ".stop")).exists()


def test_run_env_switch_values(tmp_path):
    for val, expect in (("", 1), ("0", 1), ("1", 0), ("yes", 0)):
        sub = tmp_path / ("s" + (val or "empty"))
        sub.mkdir()
        d, out, kit = _drive(sub, env={"OT_RUN_NO_CONTAINER_RECORD": val})
        assert len(out["threads"]) == expect, (val, out)
        assert (d / M.JOB_FILE).exists()           # the job file is written either way


def test_run_stop_after_admission_writes_the_stop_file_with_containers_kept_and_the_signal(tmp_path):
    import subprocess
    import sys
    # the harness' poll-thread stub records dpkit-h1 after admission; the stop (SIGTERM) comes after that
    d, out, kit = _drive(tmp_path, stop="after")
    stop = json.loads((d / (M.JOB_FILE + ".stop")).read_text())
    assert stop["unit"] == "oth-u77" and stop["stop_requested"]["sig"] == signal_num() and out["exits"] == [128 + signal_num()]
    assert stat.S_IMODE(os.stat(d / (M.JOB_FILE + ".stop")).st_mode) == 0o600 and S_ENV not in json.dumps(stop) and S_PW not in json.dumps(stop)
    assert stop["containers"] == ["dpkit-h1"]


def test_run_stop_before_admission_writes_no_job_file(tmp_path):
    d, out, kit = _drive(tmp_path, stop="before")
    assert not (d / M.JOB_FILE).exists() and not (d / (M.JOB_FILE + ".stop")).exists() and out["exits"] == [128 + signal_num()]


def signal_num():
    import signal
    return int(signal.SIGTERM)


def test_a_failed_replace_returns_none_and_leaves_no_temp_file(tmp_path):
    (tmp_path / M.JOB_FILE).mkdir()                 # os.replace of a file onto a directory fails
    assert M.job_record(str(tmp_path), "h", "u", "t", ["x"]) is None
    assert os.listdir(tmp_path) == [M.JOB_FILE]


def _argv_of_joined_length(n):
    """a command whose redacted argv (program + flags, all kept as they are) joins to exactly n characters"""
    words = ["make", "-" + "a" * 90, "-" + "b" * 90, "-" + "c" * 90]       # 4 + 91 * 3 + 3 spaces = 280
    base = " ".join(words)
    assert len(base) == 280
    return words + ["-" + "d" * (n - 280 - 2)]                                 # one more space + the flag


def test_redacted_argv_is_cut_at_300_characters_exactly(tmp_path):
    """RULE (redact_argv): the joined redacted argv keeps its first 300 characters; at most 300 characters are written, nothing shorter is padded or cut"""
    for n in (299, 300, 301, 302):
        words = _argv_of_joined_length(n)
        full = " ".join(words)
        assert len(full) == n
        got = M.redact_argv(words)
        assert got == full[:300] and len(got) == min(n, 300), n
    # the stored record follows the same rule
    rec = M.job_record(str(tmp_path), "h", "u", "t", _argv_of_joined_length(301))
    assert len(rec["argv"]) == 300 and json.loads((tmp_path / M.JOB_FILE).read_text())["argv"] == rec["argv"]
    rec = M.job_record(str(tmp_path), "h", "u", "t", _argv_of_joined_length(300))
    assert len(rec["argv"]) == 300 and rec["argv"] == " ".join(_argv_of_joined_length(300))
