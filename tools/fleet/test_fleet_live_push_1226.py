"""PUSH 12-26 (FLEET): the approved lists go out in one login, their table after them and only when they landed."""
import os
import sys
from types import SimpleNamespace

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fleet_live_sync as L  # noqa: E402

R = ".local/state/ot-delete-guard/"


def _files(tmp_path, n=5, table_at=2):
    d = tmp_path / "state" / "approved"
    d.mkdir(parents=True)
    names = [f"{i:02d}.paths" for i in range(n)]
    names.insert(table_at, "table.tsv")
    for x in names + ["old.paths", "03.paths.tmp"]:
        (d / x).write_text(x)
    (tmp_path / "state" / "keep_dbs.tsv").write_text("k")
    (tmp_path / "state" / "wave.txt").write_text("w")
    return [(str(tmp_path / "state" / "keep_dbs.tsv"), R + "keep_dbs.tsv"), (str(tmp_path / "state" / "wave.txt"), ".local/state/ot-input-holder/paths.d/wave.txt")] \
        + [(str(d / x), R + "approved/" + x) for x in names]


def _calls(monkeypatch, fail=lambda cmd, inp: False):
    got = []

    def run(cmd, input=None, **kw):
        got.append((cmd, input))
        return SimpleNamespace(returncode=23 if fail(cmd, input) else 0)
    monkeypatch.setattr(L.subprocess, "run", run)
    return got


def test_many_lists_one_login_and_the_table_last(tmp_path, monkeypatch):
    got = _calls(monkeypatch)
    assert L.push("epyc7", _files(tmp_path, n=265)) is True
    assert len(got) == 4                                                    # keep list, wave, all lists, table
    many = [g for g in got if g[1]]
    assert len(many) == 1 and "--files-from=-" in many[0][0] and many[0][1].split() == [f"{i:02d}.paths" for i in range(265)]
    assert got[-1][0][-1] == "epyc7:" + R + "approved/table.tsv" and "--delete" not in sum((g[0] for g in got), [])


def test_the_table_stays_back_when_a_list_did_not_land(tmp_path, monkeypatch):
    got = _calls(monkeypatch, fail=lambda cmd, inp: bool(inp))
    assert L.push("epyc7", _files(tmp_path)) is False
    assert not any("table.tsv" in c[-1] for c, _i in got) and any("keep_dbs.tsv" in c[-1] for c, _i in got)


def test_a_failed_keep_list_does_not_hold_the_approved_lists(tmp_path, monkeypatch):
    got = _calls(monkeypatch, fail=lambda cmd, inp: "keep_dbs" in cmd[-1])
    assert L.push("epyc7", _files(tmp_path)) is False
    assert "table.tsv" in got[-1][0][-1]


@pytest.mark.parametrize("n", [1, 5])
def test_the_real_rsync_writes_exactly_the_named_files(tmp_path, monkeypatch, n):
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    (home / R / "approved").mkdir(parents=True)
    (home / R / "approved" / "kept.paths").write_text("older list on the host")
    assert L.push(L.HUB, _files(tmp_path, n=n)) is True
    have = sorted(os.listdir(home / R / "approved"))
    assert have == sorted([f"{i:02d}.paths" for i in range(n)] + ["table.tsv", "kept.paths"])
    assert (home / R / "approved" / "00.paths").read_text() == "00.paths" and (home / R / "keep_dbs.tsv").read_text() == "k"
    assert (home / ".local/state/ot-input-holder/paths.d/wave.txt").read_text() == "w"


def test_a_renamed_file_never_joins_a_group(tmp_path):
    a = [("/s/x", "d/x"), ("/s/y", "d/other"), ("/s/z", "d/z")]
    assert L.push_groups(a) == [[a[0]], [a[1]], [a[2]]]
