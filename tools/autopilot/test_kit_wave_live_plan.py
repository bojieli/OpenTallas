"""tests for kit_wave_live_plan.py (no ssh, no network: a throwaway local git repo stands in for the real checkout, and
the live kit_wave.json is injected as text instead of fetched from the hub)."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave_live_plan as L  # noqa: E402


def _git(repo, *args):
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True)


def _commit(repo, path, text, message):
    full = repo / path
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text(text)
    _git(repo, "add", str(path))
    _git(repo, "commit", "-m", message)
    return _git_head(repo)


def _git_head(repo):
    p = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True, check=True)
    return p.stdout.strip()


@pytest.fixture
def repo(tmp_path):
    r = tmp_path / "repo"
    r.mkdir()
    _git(r, "init", "-q", "-b", "main")
    _git(r, "config", "user.email", "t@example.com")
    _git(r, "config", "user.name", "t")
    (r / "README.md").write_text("x")
    _git(r, "add", "README.md")
    _git(r, "commit", "-m", "root")
    return r


def test_relpath_under_src():
    assert L.relpath_under_src("/a/b/physical/die_plan/x/p.json", "/a/b") == "physical/die_plan/x/p.json"
    assert L.relpath_under_src("/elsewhere/p.json", "/a/b") is None
    assert L.relpath_under_src(None, "/a/b") is None
    assert L.relpath_under_src("/a/b", "/a/b") == ""


def test_ok_when_tracked_at_head_and_src_sha_is_current_main(repo):
    sha = _commit(repo, "physical/die_plan/s81/die_plan.json", '{"v":1}', "s81 plan v1")
    rep = L.die_report("s81", {"plan": f"{repo}/physical/die_plan/s81/die_plan.json", "src": str(repo),
                                "gen_host": "h", "src_sha": sha}, str(repo))
    assert rep["verdict"] == "OK", rep["why"]
    assert rep["git_history"]["ever_tracked"] is True
    assert rep["git_history"]["at_head"] is True
    assert rep["commit"]["commits_behind_main_on_die_dir"] == 0


def test_stale_when_main_moved_past_the_pinned_src_sha(repo):
    sha = _commit(repo, "physical/die_plan/s81/die_plan.json", '{"v":1}', "s81 plan v1")
    # a later PR edits the same die's design source after the live wave was pinned at `sha`
    _commit(repo, "physical/die_plan/s81/die_plan.json", '{"v":2}', "s81 plan: hdly-pad-seat fix (PR #7 analogue)")
    rep = L.die_report("s81", {"plan": f"{repo}/physical/die_plan/s81/die_plan.json", "src": str(repo),
                                "gen_host": "h", "src_sha": sha}, str(repo))
    assert rep["verdict"] == "STALE", rep["why"]
    assert rep["commit"]["commits_behind_main_on_die_dir"] == 1
    assert "none of them can have reached the live pipeline" in rep["why"]


def test_not_git_tracked_when_live_plan_was_never_a_commit(repo):
    sha = _commit(repo, "physical/die_plan/qwen_kvsys/plan_of_record/plan_c.json", '{"v":1}', "kv plan v1")
    # the live pointer names a file that only ever existed inside the scratch tree (refloor/private-spec output)
    live_plan = repo / "physical/die_plan/qwen_kvsys/plan_of_record/plan_row_REFLOOR-KV.json"
    live_plan.parent.mkdir(parents=True, exist_ok=True)
    live_plan.write_text('{"v":"refloor"}')
    rep = L.die_report("qwen_kvsys", {"plan": str(live_plan), "src": str(repo), "gen_host": "h", "src_sha": sha}, str(repo))
    assert rep["verdict"] == "NOT-GIT-TRACKED", rep["why"]
    assert rep["git_history"]["ever_tracked"] is False


def test_no_provenance_when_src_sha_absent(repo):
    sha = _commit(repo, "physical/die_plan/s81/die_plan.json", '{"v":1}', "s81 plan v1")
    rep = L.die_report("s81", {"plan": f"{repo}/physical/die_plan/s81/die_plan.json", "src": str(repo),
                                "gen_host": "h"}, str(repo))
    assert rep["verdict"] == "NO-PROVENANCE", rep["why"]
    assert sha  # the commit exists; the die's cfg entry simply never recorded it


def test_sha_unreachable_when_not_present_in_this_checkout(repo):
    _commit(repo, "physical/die_plan/s81/die_plan.json", '{"v":1}', "s81 plan v1")
    rep = L.die_report("s81", {"plan": f"{repo}/physical/die_plan/s81/die_plan.json", "src": str(repo),
                                "gen_host": "h", "src_sha": "0" * 40}, str(repo))
    assert rep["verdict"] == "SHA-UNREACHABLE", rep["why"]


def test_unverifiable_when_plan_is_not_under_src(repo):
    sha = _commit(repo, "physical/die_plan/hbm/die_plan.json", '{"v":1}', "hbm plan v1")
    rep = L.die_report("hbm", {"plan": "/some/other/tree/plan/die_plan.json", "src": str(repo),
                                "gen_host": "h", "src_sha": sha}, str(repo))
    assert rep["verdict"] == "UNVERIFIABLE", rep["why"]
    assert rep["plan_relpath_under_src"] is None


def test_load_live_dies_rejects_unparseable_text():
    dies, err = L.load_live_dies(cfg_text="not json")
    assert dies == {} and "did not parse" in err


def test_load_live_dies_rejects_empty_text():
    dies, err = L.load_live_dies(cfg_text="")
    assert dies == {} and err


def test_load_live_dies_happy_path():
    dies, err = L.load_live_dies(cfg_text=json.dumps({"dies": {"s81": {"plan": "/x"}}}))
    assert err is None
    assert dies == {"s81": {"plan": "/x"}}


def test_main_json_output_and_exit_status(repo, monkeypatch, capsys):
    sha = _commit(repo, "physical/die_plan/s81/die_plan.json", '{"v":1}', "s81 plan v1")
    cfg_text = json.dumps({"dies": {"s81": {"plan": f"{repo}/physical/die_plan/s81/die_plan.json", "src": str(repo),
                                             "gen_host": "h", "src_sha": sha}}})
    original = L.load_live_dies
    monkeypatch.setattr(L, "load_live_dies", lambda: original(cfg_text=cfg_text))
    rc = L.main(["--all", "--json", "--repo", str(repo)])
    out = json.loads(capsys.readouterr().out)
    assert rc == 0
    assert out[0]["verdict"] == "OK"


def test_main_reports_unknown_die(monkeypatch, capsys):
    monkeypatch.setattr(L, "load_live_dies", lambda: ({"s81": {}}, None))
    rc = L.main(["nonexistent_die"])
    assert rc == 2
    assert "nonexistent_die" in capsys.readouterr().err
