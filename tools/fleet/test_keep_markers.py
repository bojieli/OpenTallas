"""KEEP-MARKERS (COORD 12-25): ot-delete refuses a path a keep marker holds, in the path, in a parent or below; the one exception is a logged release."""
import importlib.machinery
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import keep_markers as KM  # noqa: E402

_l = importlib.machinery.SourceFileLoader("ot_delete_km", str(HERE / "ot-delete"))
OD = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_delete_km", _l))
_l.exec_module(OD)

_g = importlib.util.spec_from_file_location("real_guard_km", HERE / "ot_delete_guard.py")
REAL = importlib.util.module_from_spec(_g)
_g.loader.exec_module(REAL)

NOW = time.time()
RUNNING = "%d lease of lane X" % (NOW + 86400)
MARKERS = {".keep": "", ".keep_stage_odbs": "", ".keep-this": "note", "KEEP-TREE": "owner=a reason=b", "KEEP": "please", ".ot-keep-until": "%d old lease" % (NOW - 86400), ".fork.json": '{"src": "x"}'}


class Guard:
    """a guard that allows everything: only the markers decide"""
    def refuse(self, t, *a, **k):
        return None

    def live_usage_refusal(self, t, ptext=None, fresh=False):
        return None


@pytest.fixture
def tree(tmp_path, monkeypatch):
    """lane/run/kit/file: the target is lane/run/kit"""
    monkeypatch.setenv("OT_MARKER_RELEASE_LOG", str(tmp_path / "log/releases.jsonl"))
    monkeypatch.setenv("OT_MARKER_REFUSAL_LOG", str(tmp_path / "refused/log.jsonl"))
    monkeypatch.setenv("OT_DELETE_MANIFEST_DIR", str(tmp_path / "manifest"))
    k = tmp_path / "lane/run/kit"
    (k / "deep/er").mkdir(parents=True)
    (k / "deep/er/6_final.odb").write_text("x")
    return k


def delete(capsys, *argv):
    rc = OD.main([str(a) for a in argv], guard=Guard())
    c = capsys.readouterr()
    return rc, c.out + c.err


def test_without_a_marker_it_deletes(tree, capsys):
    (tree.parent / "keep.txt").write_text("no marker")
    rc, out = delete(capsys, tree)
    assert rc == 0 and not tree.exists() and "DELETED" in out and tree.parent.exists()


@pytest.mark.parametrize("where", ["inside", "in the target", "parent", "grandparent"])
@pytest.mark.parametrize("name", MARKERS)
def test_every_marker_type_refuses_everywhere(tree, capsys, name, where):
    m = {"inside": tree / "deep/er", "in the target": tree, "parent": tree.parent, "grandparent": tree.parent.parent}[where] / name
    m.write_text(MARKERS[name])
    for flags in ((), ("--dry",)):
        rc, out = delete(capsys, *flags, tree)
        assert tree.exists() and "SKIP" in out and f"{tree}: " in out and f"keep marker {m} (" in out and "set 20" in out and "WOULD-DELETE" not in out
        assert (MARKERS[name] or "empty") in out and ("date 20" in out and "expired" in out) == (name == ".ot-keep-until")


def test_a_single_file_and_the_marker_itself(tree, capsys):
    m = tree / ".keep"
    m.write_text("")
    assert "keep marker" in delete(capsys, tree / "deep/er/6_final.odb")[1] and "keep marker" in delete(capsys, m)[1]
    assert m.exists() and (tree / "deep/er/6_final.odb").exists()


def test_the_parents_end_at_the_scratch_root():
    assert KM.parents("/srv/opentallas-scratch2/claude/lane/x/y") == ["/srv/opentallas-scratch2/claude/lane/x", "/srv/opentallas-scratch2/claude/lane",
                                                                     "/srv/opentallas-scratch2/claude", "/srv/opentallas-scratch2"]


def test_the_real_path_counts_too(tree, tmp_path, capsys):
    (tree.parent.parent / ".keep").write_text("")
    (tmp_path / "alias").symlink_to(tree.parent)
    assert "keep marker" in delete(capsys, tmp_path / "alias/kit")[1] and tree.exists()


def test_the_repositorys_own_keep_file_is_nobodys_hold(tree, capsys):
    p = Path(str(tree) + KM.TRACKED)
    p.parent.mkdir(parents=True)
    p.write_text("")
    assert "DELETED" in delete(capsys, tree)[1]


# ---- dates --------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("text, want", [
    ("1797490803 COORD lease", 1797490803), ("lease until 2026-12-28", "2026-12-28T23:59:59Z"), ("2026-12-26T03:16:10Z renewed", "2026-12-26T03:16:10Z"),
    ("1797490803 text says 2026-12-30T10:00Z", "2026-12-30T10:00:00Z"), ("2026-12-30T10:00+02:00", "2026-12-30T08:00:00Z"), ("keep until 12-28", "2026-12-28T23:59:59Z"),
    ("until 01-05", "2027-01-05T23:59:59Z"), ("lease-coverage 12-13", None), ("2026-13-45", None), ("", None)])
def test_dates_of_a_marker(text, want):
    t = KM.latest_date(text, 1798000000)                                   # written 2026-12-23
    assert (t if isinstance(want, int) or t is None else KM._stamp(t)) == want


@pytest.mark.parametrize("name, text", [(".ot-keep-until", RUNNING), (".ot-keep-until", "%d renewed; result needed until %s" % (NOW - 9e4, time.strftime("%Y-%m-%d", time.gmtime(NOW + 2e5)))),
                                        (".keep", "hold to " + time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(NOW + 9e4)))])
def test_a_running_date_allows_no_exception(tree, capsys, tmp_path, name, text):
    (tree.parent / name).write_text(text)
    rc, out = delete(capsys, "--release", tree, "S81-COL", "result exported", tree)
    assert tree.exists() and "STILL RUNNING" in out and "the release does not count" in out and not (tmp_path / "log").exists()


def test_a_marker_that_cannot_be_read_allows_no_exception(tree, capsys):
    os.mkfifo(tree.parent / ".keep")
    rc, out = delete(capsys, "--release", tree, "A", "b", tree)
    assert tree.exists() and "cannot be read" in out


def test_a_walk_that_cannot_finish_refuses_even_with_a_release(tree, capsys):
    class G(Guard):
        def run_find(self, *a):
            return None, "did not finish in 900 s"
    OD.main(["--release", str(tree), "A", "b", str(tree)], guard=G())
    assert tree.exists() and "cannot be told" in capsys.readouterr().out


# ---- the release --------------------------------------------------------------------------------------------------
def test_a_release_deletes_and_is_logged_first(tree, capsys, tmp_path):
    (tree.parent.parent / ".keep").write_text("shield 12-22")
    argv = ["--release", tree, "S81-COL", "copies compared, successor signed", tree]
    rc, out = delete(capsys, "--dry", *argv)
    assert tree.exists() and "WOULD-DELETE" in out and not (tmp_path / "log").exists()
    rc, out = delete(capsys, *argv)
    row = json.loads((tmp_path / "log/releases.jsonl").read_text())
    assert not tree.exists() and "RELEASED" in out and (row["path"], row["released_by"], row["reason"]) == (str(tree), "S81-COL", "copies compared, successor signed")
    assert row["markers"][0]["path"].endswith("lane/.keep") and row["markers"][0]["text"] == "shield 12-22"


def test_a_release_that_cannot_be_logged_deletes_nothing(tree, capsys, tmp_path):
    (tree.parent / ".keep").write_text("")
    (tmp_path / "log").write_text("a file where the folder should be")
    assert "cannot be logged" in delete(capsys, "--release", tree, "A", "b", tree)[1] and tree.exists()


def test_a_release_counts_for_its_own_path_only(tree, capsys):
    other = tree.parent / "other"
    other.mkdir()
    (tree.parent / ".keep").write_text("")
    delete(capsys, "--release", tree, "A", "b", tree, other)
    assert not tree.exists() and other.exists()
    rc, out = delete(capsys, "--release", tree.parent, "A", "b", other)
    assert rc == 2 and "not deleted here" in out and other.exists()


@pytest.mark.parametrize("argv", [["--release", "T"], ["--release", "T", "A", "T"][:3], ["--release", "T", "", "b", "T"], ["--release", "T", "A", " ", "T"], ["--release", "T", "--dry", "b", "T"]])
def test_an_incomplete_release_is_refused(tree, capsys, argv):
    rc, out = delete(capsys, *[tree if a == "T" else a for a in argv])
    assert rc == 2 and "PATH WHO REASON" in out and tree.exists()


def test_a_release_never_lifts_the_guards_own_refusal(tree, capsys):
    (tree.parent / ".keep").write_text("")

    class G(Guard):
        def refuse(self, t, *a, **k):
            return "a running process uses it"
    OD.main(["--release", str(tree), "A", "b", str(tree)], guard=G())
    assert tree.exists() and "a running process uses it" in capsys.readouterr().out


@pytest.mark.parametrize("mode", [["--approved", "--execute"], ["--db-copy", "--execute"], ["--sealed-receipt", "/none", "--execute"]])
def test_the_special_modes_ask_too(tree, capsys, mode):
    (tree.parent / ".keep").write_text("")
    rc, out = delete(capsys, *mode, tree / "deep/er/6_final.odb")
    assert rc == 1 and "keep marker" in out and (tree / "deep/er/6_final.odb").exists()


# ---- a gate's own fork ----------------------------------------------------------------------------------------------
RUN = "0123456789abcdef" * 2


class Strict(Guard):
    """the real guard's rule for sealed trees, nothing else: sealed_ok skips EVERY seal at the top"""
    def refuse(self, t, protected=None, sealed_ok=False, **k):
        return None if sealed_ok or not any(os.path.lexists(os.path.join(t, m)) for m in REAL.SEALED_MARKERS) else "sealed source tree"


@pytest.fixture
def gate(tree):
    """gate folder lane/run with the fork `tree`, its launch tree and the run id in both places"""
    f = tree.rename(tree.parent / "tree")
    (f / ".fork.json").write_text(json.dumps({"src": "x", "run": RUN}))
    (tree.parent / "GATE-FORK.json").write_text(json.dumps({"key": "k", "run": RUN}))
    (tree.parent / "launch").mkdir()
    (tree.parent / "launch/.fork.json").symlink_to(f / ".fork.json")
    return f


def own(capsys, t, run=RUN):
    OD.main(["--own-fork", str(t), run, str(t)], guard=Strict())
    return capsys.readouterr().out


def test_the_gate_deletes_its_own_fork_and_launch_tree(gate, capsys, tmp_path):
    for t in (gate.parent / "launch", gate):
        assert "keep marker" in delete(capsys, t)[1] and t.exists()          # without the run id: held as every fork
        assert "DELETED" in own(capsys, t) and not t.exists()


@pytest.mark.parametrize("why", ["wrong run", "copy elsewhere", "gate folder of another run", "fork without a run", "marker is a link elsewhere"])
def test_a_fork_that_is_not_provably_the_gates_stays(gate, capsys, tmp_path, why):
    t, run = gate, RUN
    if why == "wrong run":
        run = "f" * 32
    elif why == "copy elsewhere":
        t = tmp_path / "other/tree"
        shutil.copytree(gate, t)
    elif why == "gate folder of another run":
        (gate.parent / "GATE-FORK.json").write_text(json.dumps({"run": "e" * 32}))
    elif why == "fork without a run":
        (gate / ".fork.json").write_text("{}")
    else:
        (tmp_path / "x.json").write_text(json.dumps({"run": RUN}))
        (gate / ".fork.json").unlink()
        (gate / ".fork.json").symlink_to(tmp_path / "x.json")
    out = own(capsys, t, run)
    assert t.exists() and "not this gate's own fork" in out and "SKIP" in out


@pytest.mark.parametrize("where, name", [("tree/deep", ".keep"), ("tree/deep", ".fork.json"), (".", ".keep"), ("tree", "KEEP-TREE")])
def test_the_run_id_answers_the_forks_own_marker_only(gate, capsys, where, name):
    (gate.parent / where / name).write_text("someone else's")
    assert f"keep marker {(gate.parent / where / name).resolve()}" in own(capsys, gate) and gate.exists()


@pytest.mark.parametrize("link", [False, True])
@pytest.mark.parametrize("name", sorted(set(REAL.SEALED_MARKERS) - {".fork.json"}))
@pytest.mark.parametrize("which", ["tree", "launch"])
def test_the_run_id_answers_no_other_seal(gate, capsys, which, name, link):
    t = gate.parent / which
    (t / name).symlink_to(gate.parent / "gone") if link else (t / name).write_text("x")
    out = own(capsys, t)
    assert t.exists() and "not this gate's own fork" in out and name in out
    (t / name).unlink()
    assert "DELETED" in own(capsys, t) and not t.exists()


def test_every_seal_of_the_guard_is_known_here():
    assert set(KM.OTHER_SEALS) | {".fork.json"} == set(REAL.SEALED_MARKERS)


def test_a_running_process_still_keeps_the_gates_fork(gate, capsys):
    class G(Strict):
        def refuse(self, *a, **k):
            return "a running process uses it"
    OD.main(["--own-fork", str(gate), RUN, str(gate)], guard=G())
    assert gate.exists()


def test_without_the_module_nothing_is_deleted(tree, tmp_path):
    d = tmp_path / "tool"
    d.mkdir()
    shutil.copy(HERE / "ot-delete", d)
    p = subprocess.run([sys.executable, "-I", str(d / "ot-delete"), str(tree)], capture_output=True, text=True)
    assert p.returncode != 0 and "keep_markers.py not found" in p.stderr and tree.exists()


def test_the_log_gets_one_line_per_path_and_day_and_a_marker_above_costs_no_walk(tree, tmp_path, monkeypatch):
    (tree.parent / ".keep").write_text("")

    class G(Guard):
        def refuse(self, *a, **k):
            raise AssertionError("the guard walked the tree")
        run_find = refuse
    for _ in range(3):
        assert OD.main([str(tree)], guard=G()) == 0
    log = tmp_path / "refused/log.jsonl"
    assert len(log.read_text().splitlines()) == 1 and json.loads(log.read_text())["path"] == str(tree)
    assert KM.log_refusal(str(tree), "x", now=time.time() + 86400) is False and KM.log_refusal(str(tree), "x", now=time.time() + 86400) is True
    KM.log_refusal(str(tree) + "2", "x")
    assert len(log.read_text().splitlines()) == 3


def test_the_answer_is_complete_every_time(tree, capsys):
    (tree.parent / ".keep").write_text("shield 12-22")
    first, second = delete(capsys, tree)[1], delete(capsys, tree)[1]
    assert "shield 12-22" in first and KM.AGAIN not in first and second.strip() == first.strip() + KM.AGAIN


@pytest.mark.parametrize("name", [".keep", "KEEP-TREE"])
def test_the_cleaners_read_the_refusal_as_kept(tree, name):
    """ot_wave_retire / ot_mdrc_retire decide by the word SKIP in the output of ot-delete"""
    import ot_wave_retire as W
    (tree.parent / name).write_text("")
    assert W.ot_delete(str(HERE / "ot-delete"), str(tree), True) is False
