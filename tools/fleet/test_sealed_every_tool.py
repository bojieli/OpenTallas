"""COORD 12-25: ot-sweep removed QC-IDLE-5/coll_core_swdp on epyc10 (12-24 19:20 PST) with tree/.fork.json one level below it, half an hour before the guard looked
below a folder.  Every tool that deletes on its own is run here with the REAL guard on real folders: a sealed tree, and a kit whose
step databases are kept (.keep_stage_odbs; four such folders went the same night), holds in the folder, above it and below it."""
import importlib.machinery
import importlib.util
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import auto_retire as AR  # noqa: E402
import ot_delete_guard as G  # noqa: E402
import ot_sweep as S  # noqa: E402
import ot_wave_retire as W  # noqa: E402

_l = importlib.machinery.SourceFileLoader("ot_delete_every", str(HERE / "ot-delete"))
OD = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_delete_every", _l))
_l.exec_module(OD)


@pytest.fixture
def lane(tmp_path, monkeypatch):
    """claude/lane/job: a job folder with a source tree in job/tree; no process, nothing recent, no list names it"""
    for k, v in dict(OT_SWEEP_MIN_MB="0", OT_GUARD_LEGACY="0", OT_GUARD_RECENT_MIN="0", HOME=str(tmp_path / "home"), OT_DELETE_MANIFEST_DIR=str(tmp_path / "manifest"),
                     OT_MARKER_REFUSAL_LOG=str(tmp_path / "refused.jsonl")).items():
        monkeypatch.setenv(k, v)
    monkeypatch.setattr(G, "RECENT_MIN", 0)
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=8: "")
    monkeypatch.setattr(G, "live_text", lambda *a, **k: "")
    monkeypatch.setattr(G, "MARKERS_CHECKED", False)
    job = tmp_path / "srv/x/y/claude/lane/job"
    (job / "tree/rtl").mkdir(parents=True)
    (job / "tree/rtl/a.sv").write_text("module a; endmodule\n")
    (tmp_path / "home").mkdir()
    return job.parent


def ot_delete(lane):
    OD.main([str(lane / "job")], guard=G)


def ot_sweep(lane):
    S.main(["--roots", str(lane.parent), "--apply"])


def ot_wave_retire(lane):
    W.ot_delete(str(HERE / "ot-delete"), str(lane / "job"), False)


def ot_auto_clean(lane):
    AR.run_lanes(str(lane.parent), set(), lambda t: G.refuse(t), lambda r: None, 1e9, apply=True, idle_h=0.0, mtime=lambda *a, **k: 0.0, git_check=None, links=set(), recrefs=set())


TOOLS = [ot_delete, ot_sweep, ot_wave_retire, ot_auto_clean]
WHERE = {"in the folder": "job", "above it": ".", "below it": "job/tree"}


@pytest.mark.parametrize("tool", TOOLS, ids=lambda f: f.__name__)
def test_without_a_marker_the_tool_deletes(lane, tool):
    tool(lane)
    assert not (lane / "job").exists()


@pytest.mark.parametrize("where", WHERE)
@pytest.mark.parametrize("name", [*G.SEALED_MARKERS, G.STAGE_KEEP])
@pytest.mark.parametrize("tool", TOOLS, ids=lambda f: f.__name__)
def test_a_sealed_tree_holds_against_every_tool(lane, tool, name, where):
    if name == "SHA256SUMS" and where == "in the folder":
        (lane / "job/rtl").mkdir()
    (lane / WHERE[where] / name).write_text("" if name == G.STAGE_KEEP else "{}")
    tool(lane)
    assert (lane / "job/tree/rtl/a.sv").is_file() and (lane / WHERE[where] / name).is_file()


def test_only_ot_delete_says_that_the_keep_markers_are_checked():
    """every other tool gets the guard as it is loaded; the lane fixture above sets the flag itself and would hide another default"""
    sp = importlib.util.spec_from_file_location("ot_delete_guard_fresh", HERE / "ot_delete_guard.py")
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    assert m.MARKERS_CHECKED is False
    setters = [p.name for p in HERE.iterdir() if p.is_file() and not p.name.startswith("test_") and "MARKERS_CHECKED = True" in p.read_text(errors="replace")]
    assert setters == ["ot-delete"]


def test_the_wave_retirer_deletes_through_ot_delete_only():
    src = (HERE / "ot_wave_retire.py").read_text()
    assert "rmtree" not in src and "os.remove" not in src and "ot_delete(args.ot_delete, d, False)" in src


def test_a_released_stage_marker_does_not_hold_ot_delete_only(lane):
    (lane / "job/tree" / G.STAGE_KEEP).write_text("")
    ot_sweep(lane)
    ot_auto_clean(lane)
    assert (lane / "job/tree/rtl/a.sv").is_file()
    OD.main(["--release", str(lane / "job"), "tester", "kit is archived", str(lane / "job")], guard=G)
    assert not (lane / "job").exists()


@pytest.mark.parametrize("where", ["job", "job/tree"])
def test_a_stage_marker_in_an_abandoned_copy_holds_nothing(lane, where):
    (lane / where / G.STAGE_KEEP).write_text("")
    os.rename(lane / "job", lane / "job.replicating-99999999")
    assert G.stage_keep_up(str(lane / "job.replicating-99999999/tree")) is None and G.below_refusal(str(lane)) is None
