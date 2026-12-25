"""P-PRIVATE-CONT-VISUAL-REGATE: a cts / grt / route flow refresh keeps a kit input that a completed earlier step read
(ot_keep_regs.tcl at synth), so a reviewed (or stock) resume can still reuse the placed checkpoint; later-stage files still refresh"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_flow_refresh as KFR  # noqa: E402


class FakeKR:
    IDX = {s: i for i, s in enumerate(("synth", "floorplan", "place", "cts", "grt", "route"))}
    TEXT_MAX = 1 << 20

    def __init__(self, done):
        self.done = done

    def checkpoint(self, kit):
        return {"steps": {s: {"complete": True, "passed": True} for s in self.done}}

    def input_files(self, kit):
        return ["ot_keep_regs.tcl", "tt_setup_repair.tcl", "config.mk"], "all"

    def parse_config(self, text):
        return {}

    def classify(self, texts, files, config):
        return {"ot_keep_regs.tcl": "synth", "tt_setup_repair.tcl": "cts", "config.mk": "synth"}


def _kit(tmp_path):
    k = tmp_path / "kit"
    k.mkdir()
    for n in ("ot_keep_regs.tcl", "tt_setup_repair.tcl", "config.mk"):
        (k / n).write_text("old\n")
    return k


def test_consumed_only_for_completed_earlier_steps(tmp_path, monkeypatch):
    k = _kit(tmp_path)
    monkeypatch.setattr(KFR, "_kit_resume", lambda kit: FakeKR(("synth", "floorplan", "place")))
    assert KFR.consumed_inputs(str(k), "cts") == {"ot_keep_regs.tcl": "synth", "config.mk": "synth"}
    assert KFR.consumed_inputs(str(k), "place") == {}                       # gen / place stages refresh as before
    monkeypatch.setattr(KFR, "_kit_resume", lambda kit: FakeKR(("synth", "floorplan", "place", "cts")))
    assert "tt_setup_repair.tcl" in KFR.consumed_inputs(str(k), "finish")  # finish = route: cts already ran
    monkeypatch.setattr(KFR, "_kit_resume", lambda kit: FakeKR(()))
    assert KFR.consumed_inputs(str(k), "grt") == {}                         # nothing ran: nothing consumed


def test_refresh_keeps_consumed_file_and_replaces_the_rest(tmp_path, monkeypatch):
    k = _kit(tmp_path)
    monkeypatch.setattr(KFR, "_kit_resume", lambda kit: FakeKR(("synth", "floorplan", "place")))

    def fake_plan(kit, stage, *a, **kw):
        rec = {"replaced": []}
        for n in ("ot_keep_regs.tcl", "tt_setup_repair.tcl"):
            rec["replaced"].append({"file": n})
            KFR._put(str(Path(kit) / n), b"new\n", 0o644, kind="flow")
        return rec
    monkeypatch.setattr(KFR, "_plan", fake_plan)
    rec = KFR.refresh(str(k), "grt")
    assert (k / "ot_keep_regs.tcl").read_text() == "old\n"
    assert (k / "tt_setup_repair.tcl").read_text() == "new\n"
    assert rec["kept_consumed"] == ["ot_keep_regs.tcl (read at synth, already run)"]
    assert [r["file"] for r in rec["replaced"]] == ["tt_setup_repair.tcl"]


def test_no_kit_resume_keeps_old_behaviour(tmp_path, monkeypatch):
    monkeypatch.setattr(KFR, "_kit_resume", lambda kit: None)
    assert KFR.consumed_inputs(str(_kit(tmp_path)), "cts") == {}
