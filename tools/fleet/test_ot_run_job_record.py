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


SECRET_CMD = ["API_TOKEN=abc123", "/opt/kits/bin/make", "--password", "hunter2", "--api-key=zzz9", "-p", "hunter3", "KITDIR"]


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
        for secret in ("API_TOKEN=abc123", "abc123", "--password hunter2", "hunter2", "hunter3", "zzz9"):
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
