"""RT-PIN-TRUTH 12-16: `is fix F live for run R?` is answerable from a run's own record, and an empty record set FAILS.

Every test here calls the real predicate against a real git repository and real ot-status record files; none of it greps
a spelling.  The cases that matter:
  - a run pinned to a snapshot cut AFTER the fix reports LIVE, one cut BEFORE reports NOT-LIVE (that is the whole question);
  - a run whose pinned tree was deleted reports GONE, never LIVE -- promotion cannot reach it (43 live processes on three
    hosts were in exactly that state on 12-16);
  - no records, or no record matching the selection, exits 2 and says so.  A check that cannot tell "nothing to check"
    from "the thing is missing" is a failing check.

    python3 -m pytest -q tools/fleet/test_fix_live.py
"""
import importlib.machinery
import importlib.util
import json
import pathlib
import subprocess

import pytest

HERE = pathlib.Path(__file__).resolve().parent


def load():
    loader = importlib.machinery.SourceFileLoader("fix_live", str(HERE / "fix_live.py"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    loader.exec_module(m)
    return m


def git(repo, *a):
    r = subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True)
    assert r.returncode == 0, f"git {a}: {r.stderr}"
    return r.stdout.strip()


@pytest.fixture
def repo(tmp_path):
    """a real repo: base -> fix -> after.  Returns (path, {name: full sha})."""
    p = tmp_path / "repo"
    p.mkdir()
    git(p, "init", "-q", "-b", "main")
    git(p, "config", "user.email", "t@example.invalid")
    git(p, "config", "user.name", "t")
    sha = {}
    for name in ("base", "fix", "after"):
        (p / "f.txt").write_text(name)
        git(p, "add", "f.txt")
        git(p, "commit", "-q", "-m", name)
        sha[name] = git(p, "rev-parse", "HEAD")
    return p, sha


def records(tmp_path, *entries, pid=None, pid_start=None):
    """write ot-status records; each entry is (name, rt_pinned, state). -> the directory.
    pid defaults to this process, which IS alive, so `state=running` records are genuinely running."""
    import os as _os
    d = tmp_path / "status"
    d.mkdir(exist_ok=True)
    mod = load()
    pid = _os.getpid() if pid is None else pid
    ps = mod.pid_start(pid) if pid_start is None else pid_start
    for name, pin, state in entries:
        (d / f"{name}.json").write_text(json.dumps(
            dict(schema="opentallas.ot_status.v1", kind="run", name=name, host="h1", pid=pid, pid_start=ps,
                 cmd="run.sh", state=state, rc=0, rt_pinned=pin)))
    return d


def run(m, *argv):
    rc = m.main(list(argv))
    return rc


def test_snapshot_name_is_the_main_commit_prefix():
    m = load()
    assert m.snapshot_commit("/srv/opentallas-scratch2/claude/rt/5bedadaebd82") == "5bedadaebd82"
    assert m.snapshot_commit("/srv/opentallas-scratch3/claude/rt-data/07ece47e1873/") == "07ece47e1873"
    assert m.snapshot_commit("") == ""
    assert m.snapshot_commit("/srv/opentallas-scratch2/claude/rt/current") == ""      # unresolved: never a commit
    assert m.snapshot_commit("/home/ubuntu/tools-patched/fleet-sweepguard-1214") == ""


def test_a_run_pinned_after_the_fix_is_live_and_one_pinned_before_is_not(tmp_path, repo, capsys):
    m = load()
    p, sha = repo
    rt = tmp_path / "rt"
    for name in ("base", "after"):
        (rt / sha[name][:12] / "tools").mkdir(parents=True)
    d = records(tmp_path,
                ("otrun-h1-1", str(rt / sha["after"][:12]), "running"),
                ("otrun-h1-2", str(rt / sha["base"][:12]), "done"))
    rc = run(m, "--fix", sha["fix"], "--repo", str(p), "--records", str(d))
    out = capsys.readouterr()
    assert "LIVE" in out.out and "NOT-LIVE" in out.out
    assert rc == 1, out.err                       # a NOT-LIVE run is a finding, not a pass
    lines = {l.split()[1 if l.split()[0] != "LIVE" else 1]: l.split()[0] for l in out.out.splitlines() if l.split()}
    assert [l.split()[0] for l in out.out.splitlines() if "otrun-h1-1" in l] == ["LIVE"]
    assert [l.split()[0] for l in out.out.splitlines() if "otrun-h1-2" in l] == ["NOT-LIVE"]
    assert "examined 2 run(s) of 2 record file(s)" in out.err
    assert lines  # the rows carry the run name


def test_the_fix_commit_itself_counts_as_live(tmp_path, repo, capsys):
    m = load()
    p, sha = repo
    rt = tmp_path / "rt"
    (rt / sha["fix"][:12] / "tools").mkdir(parents=True)
    d = records(tmp_path, ("otrun-h1-3", str(rt / sha["fix"][:12]), "running"))
    assert run(m, "--fix", sha["fix"], "--repo", str(p), "--records", str(d)) == 0
    assert "LIVE" in capsys.readouterr().out


def test_a_deleted_pinned_tree_is_GONE_and_never_LIVE(tmp_path, repo, capsys):
    """the snapshot name says the run has the fix, but the tree is gone: promotion cannot reach it, so it is not LIVE."""
    m = load()
    p, sha = repo
    d = records(tmp_path, ("otrun-h1-4", f"/srv/opentallas-scratch2/claude/rt/{sha['after'][:12]}", "running"))
    rc = run(m, "--fix", sha["fix"], "--repo", str(p), "--records", str(d))
    out = capsys.readouterr().out
    assert rc == 1 and "GONE" in out and "LIVE " not in out
    assert "no longer exists" in out


def test_a_record_with_no_pin_is_UNKNOWN_not_live(tmp_path, repo, capsys):
    m = load()
    p, sha = repo
    d = records(tmp_path, ("otrun-h1-5", "", "done"))
    assert run(m, "--fix", sha["fix"], "--repo", str(p), "--records", str(d)) == 0
    out = capsys.readouterr().out
    assert "UNKNOWN" in out and "no rt pin recorded" in out


def test_a_commit_this_repo_does_not_have_is_UNKNOWN_not_live(tmp_path, repo, capsys):
    """the tree is there, but its commit is unknown here: UNKNOWN, never LIVE -- an unresolvable pin is not a pass."""
    m = load()
    p, sha = repo
    rt = tmp_path / "rt"
    (rt / "deadbeefcafe" / "tools").mkdir(parents=True)
    d = records(tmp_path, ("otrun-h1-6", str(rt / "deadbeefcafe"), "running"))
    assert run(m, "--fix", sha["fix"], "--repo", str(p), "--records", str(d)) == 0
    out = capsys.readouterr().out
    assert "UNKNOWN" in out and "not in" in out and "LIVE " not in out


def test_an_empty_record_set_is_an_error_not_a_pass(tmp_path, repo, capsys):
    """THE rule: a check that cannot tell 'nothing to check' from 'the thing is missing' is a failing check."""
    m = load()
    p, sha = repo
    d = tmp_path / "status-empty"
    d.mkdir()
    assert run(m, "--fix", sha["fix"], "--repo", str(p), "--records", str(d)) == 2
    assert "nothing to check is not a pass" in capsys.readouterr().err


def test_a_missing_record_directory_is_an_error(tmp_path, repo, capsys):
    m = load()
    p, sha = repo
    assert run(m, "--fix", sha["fix"], "--repo", str(p), "--records", str(tmp_path / "nope")) == 2
    assert "fix_live:" in capsys.readouterr().err


def test_a_selection_that_matches_no_record_is_an_error_not_a_pass(tmp_path, repo, capsys):
    m = load()
    p, sha = repo
    rt = tmp_path / "rt"
    (rt / sha["after"][:12] / "tools").mkdir(parents=True)
    d = records(tmp_path, ("otrun-h1-7", str(rt / sha["after"][:12]), "running"))
    assert run(m, "--fix", sha["fix"], "--repo", str(p), "--records", str(d), "--run", "no-such-run") == 2
    assert "none matched the selection" in capsys.readouterr().err


def test_every_row_reports_the_size_of_the_record_it_read(tmp_path, repo, capsys):
    m = load()
    p, sha = repo
    rt = tmp_path / "rt"
    (rt / sha["after"][:12] / "tools").mkdir(parents=True)
    d = records(tmp_path, ("otrun-h1-8", str(rt / sha["after"][:12]), "running"))
    assert run(m, "--fix", sha["fix"], "--repo", str(p), "--records", str(d), "--json") == 0
    row = json.loads(capsys.readouterr().out.strip())
    assert row["bytes"] == (d / "otrun-h1-8.json").stat().st_size > 0
    assert row["rt_commit"] == sha["after"][:12] and row["verdict"] == "LIVE"


def test_unparseable_records_are_counted_not_silently_dropped(tmp_path, repo, capsys):
    m = load()
    p, sha = repo
    rt = tmp_path / "rt"
    (rt / sha["after"][:12] / "tools").mkdir(parents=True)
    d = records(tmp_path, ("otrun-h1-9", str(rt / sha["after"][:12]), "running"))
    (d / "broken.json").write_text("{not json")
    (d / "alist.json").write_text("[1,2]")
    assert run(m, "--fix", sha["fix"], "--repo", str(p), "--records", str(d)) == 0
    assert "2 unreadable" in capsys.readouterr().err


def test_a_record_that_only_claims_to_be_running_is_not_taken_at_its_word(tmp_path, repo, capsys):
    """A client that dies hard leaves state=running for ever.  --running-only must mean a LIVE pid, or the whole
    answer is vacuous: on 12-16 that difference was 864 'running' records against 43 live pinned processes."""
    m = load()
    p, sha = repo
    rt = tmp_path / "rt"
    (rt / sha["base"][:12] / "tools").mkdir(parents=True)
    # pid 2 is the kernel's kthreadd with a pid_start that will not match: the record is stale, not running
    d = records(tmp_path, ("otrun-h1-dead", str(rt / sha["base"][:12]), "running"), pid=2, pid_start=-1)
    assert run(m, "--fix", sha["fix"], "--repo", str(p), "--records", str(d), "--running-only") == 2
    err = capsys.readouterr().err
    assert "none matched the selection" in err and "nothing to check is not a pass" in err

    # without --running-only it is still reported, but as stale-record, never as running
    assert run(m, "--fix", sha["fix"], "--repo", str(p), "--records", str(d)) == 1
    o = capsys.readouterr()
    assert "stale-record" in o.out and "1 record(s) say running with no live client" in o.err


def test_a_live_client_is_reported_running(tmp_path, repo, capsys):
    m = load()
    p, sha = repo
    rt = tmp_path / "rt"
    (rt / sha["after"][:12] / "tools").mkdir(parents=True)
    d = records(tmp_path, ("otrun-h1-live", str(rt / sha["after"][:12]), "running"))
    assert run(m, "--fix", sha["fix"], "--repo", str(p), "--records", str(d), "--running-only") == 0
    o = capsys.readouterr()
    assert "LIVE" in o.out and "state=running" in o.out
    assert "0 record(s) say running with no live client" in o.err


def test_alive_is_undecidable_without_a_pid_and_never_reported_alive(tmp_path):
    m = load()
    assert m.alive({}) is None and m.alive({"pid": 0}) is None and m.alive({"pid": "x"}) is None
    assert m.alive({"pid": 10**9, "pid_start": 1}) is False
    import os as _os
    assert m.alive({"pid": _os.getpid(), "pid_start": m.pid_start(_os.getpid())}) is True
    assert m.alive({"pid": _os.getpid(), "pid_start": -1}) is False      # a reused pid is not the original run


def test_bad_repo_or_bad_fix_is_a_usage_error(tmp_path, repo, capsys):
    m = load()
    p, sha = repo
    d = records(tmp_path, ("otrun-h1-a", "/srv/opentallas-scratch2/claude/rt/" + sha["after"][:12], "done"))
    assert run(m, "--fix", "zzzznotasha", "--repo", str(p), "--records", str(d)) == 2
    assert run(m, "--fix", sha["fix"], "--repo", str(tmp_path / "norepo"), "--records", str(d)) == 2
    assert "is not a directory" in capsys.readouterr().err
