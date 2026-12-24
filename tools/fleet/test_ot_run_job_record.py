"""TOOLFIX 12-24 (COORD): ot-run writes the admitted unit and the container name(s) into --dir (ot-run.job.json)."""
import importlib.machinery
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
_l = importlib.machinery.SourceFileLoader("ot_run_job_record", str(HERE / "ot-run"))
M = importlib.util.module_from_spec(importlib.util.spec_from_loader(_l.name, _l))
_l.exec_module(M)


def test_job_record_writes_unit_tag_and_no_containers_yet(tmp_path):
    rec = M.job_record(str(tmp_path), "epyc8", "ot-heavy-1.scope", "otrun-x-1-2", ["make", "place"])
    got = json.loads((tmp_path / M.JOB_FILE).read_text())
    assert got["unit"] == "ot-heavy-1.scope" and got["tag"] == "otrun-x-1-2" and got["host"] == "epyc8" and got["containers"] == [] and rec["argv"] == "make place"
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
