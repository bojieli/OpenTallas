"""SEALED-BELOW 12-25 (COORD, DISK's red controls): `ot-delete --dry` said WOULD-DELETE for a parent of a sealed tree.  The guard looked at the target and above it only."""
import json
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ot_delete_guard as G  # noqa: E402
from test_keep_tree_1222 import MARK, OD, quiet_guard, run_delete  # noqa: E402,F401


@pytest.fixture
def lane(tmp_path):
    """the shape of KV-HGI-WIDE/tree_i2: a sealed fork two levels down, an ordinary folder beside it"""
    d = tmp_path / "srv" / "x" / "claude" / "laneA"
    for x in ("tree_i2/tree_cl/rtl", "tree_i2/rt/tools", "plain/sub"):
        (d / x).mkdir(parents=True)
        (d / x / "f.txt").write_text("x")
    (d / "tree_i2/tree_cl/.fork.json").write_text(json.dumps(dict(src="/srv/x")))
    return d


def test_the_parent_of_a_sealed_tree_is_refused_and_named(lane):
    why = G.refuse(str(lane / "tree_i2"))
    assert "sealed source tree lies below" in why and "tree_i2/tree_cl holds .fork.json" in why
    assert "lies below" in G.refuse(str(lane))                                        # any depth
    assert "sealed source tree (" in G.refuse(str(lane / "tree_i2/tree_cl"))          # the tree itself and a path in it: as before
    assert "sealed source tree (" in G.refuse(str(lane / "tree_i2/tree_cl/rtl"))


def test_what_holds_no_sealed_tree_stays_deletable(lane):
    (lane / "plain/sub/SHA256SUMS").write_text("0  f\n")                               # an ordinary checksum list below a job folder
    assert G.refuse(str(lane / "plain")) is None
    assert G.refuse(str(lane / "tree_i2/rt")) is None                                  # a sibling of the sealed tree


def test_sealed_json_and_a_marker_owned_by_a_directory_name(lane):
    (lane / "plain/sub/sealed.json").write_text("{}")
    assert "holds sealed.json" in G.refuse(str(lane / "plain"))


def test_a_link_to_a_sealed_tree_does_not_hold_the_folder_with_the_link(lane):
    os.symlink(lane / "tree_i2/tree_cl", lane / "plain/sub/link")
    assert G.refuse(str(lane / "plain")) is None                                       # deleting the folder removes the link, not the tree


def test_a_scan_that_cannot_finish_refuses(lane, monkeypatch):
    monkeypatch.setattr(G, "run_find", lambda args, cap, ev: (None, "did not finish in 1 s"))
    assert "cannot tell" in G.below_refusal(str(lane / "plain"))


def test_an_abandoned_replicate_partial_does_not_hold_its_parent_but_a_held_one_does(lane, monkeypatch):
    p = lane / "plain/sub/tree.replicating-4242/in"
    p.mkdir(parents=True)
    (p / ".fork.json").write_text("{}")
    G._PARTIAL_HOLD.clear()
    monkeypatch.setattr(G, "live_usage_refusal", lambda t, ptext=None, fresh=False: None)
    assert G.below_refusal(str(lane / "plain")) is None
    G._PARTIAL_HOLD.clear()
    monkeypatch.setattr(G, "live_usage_refusal", lambda t, ptext=None, fresh=False: "rsync")
    assert "lies below" in G.below_refusal(str(lane / "plain"))


def test_a_verified_receipt_answers_the_own_marker_only(lane):
    t = lane / "tree_i2/tree_cl"
    assert G.below_refusal(str(t), sealed_ok=True) is None
    assert G.below_refusal(str(t)) is not None
    (t / "rtl/.fork.json").write_text("{}")
    assert "rtl holds .fork.json" in G.below_refusal(str(t), sealed_ok=True)
    assert "rtl holds .fork.json" in G.refuse(str(t), sealed_ok=True)                  # refuse() passes the receipt on


def test_keep_tree_below_still_refuses_in_the_same_walk(lane):
    (lane / "plain/sub/KEEP-TREE").write_text(MARK)
    assert "KEEP-TREE marker" in G.refuse(str(lane / "plain"))


def test_ot_delete_skips_the_parent_dry_and_real(lane, tmp_path, capsys):
    for opt in (["--dry"], []):
        rc, gone = run_delete(opt + [str(lane / "tree_i2")], tmp_path)
        out = capsys.readouterr().out
        assert gone == [] and out.startswith("SKIP ") and "lies below" in out and "WOULD-DELETE" not in out
    assert (lane / "tree_i2/tree_cl/rtl/f.txt").exists()


# ---- protected list: a warning, never a refusal (OWNER 12-06)

def test_protected_paths_below_are_named_and_do_not_refuse(lane, tmp_path, capsys, monkeypatch):
    t = lane / "plain"
    hit = G.canon(str(t / "sub"))
    monkeypatch.setattr(G, "load_list", lambda path=None, now=None: ({hit, G.canon(str(t)) + "2/x", "/srv/other"}, None))
    rc, gone = run_delete(["--dry", str(t)], tmp_path)
    c = capsys.readouterr()
    assert c.out.startswith("WOULD-DELETE ") and "WARNING" in c.err and "1 path(s)" in c.err and hit in c.err
    rc, gone = run_delete([str(t)], tmp_path)
    assert gone == [str(t)] and "WARNING" in capsys.readouterr().err
    monkeypatch.setattr(G, "load_list", lambda path=None, now=None: (set(), None))
    run_delete(["--dry", str(lane / "tree_i2/rt")], tmp_path)
    assert "WARNING" not in capsys.readouterr().err


def test_an_unreadable_list_is_said(lane, tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(G, "load_list", lambda path=None, now=None: (None, "protected list missing/unreadable"))
    run_delete(["--dry", str(lane / "plain")], tmp_path)
    assert "not compared" in capsys.readouterr().err
