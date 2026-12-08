"""OWNER 12-08: no new block build with MAX_ROUTING_LAYER M12 or above; records, sign-off and die work are not held"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_m12_hold as H


def kit(tmp_path, layer):
    k = tmp_path / ("k%d" % layer)
    k.mkdir()
    (k / "config.mk").write_text("export MIN_ROUTING_LAYER = M2\nexport MAX_ROUTING_LAYER = M9\noverride export MAX_ROUTING_LAYER = M%d\n" % layer)
    return str(k)


def test_m10_and_above_is_held_m9_is_not(tmp_path, monkeypatch):
    monkeypatch.setattr(H, "HOLD_FILE", str(tmp_path / "none"))
    assert "M10" in H.refusal(kit(tmp_path, 10), ["bash", "run_kit.sh", "route"])
    assert H.refusal(kit(tmp_path, 9), ["bash", "run_kit.sh", "route"]) == ""
    assert H.refusal(None, ["bash", kit(tmp_path, 14) + "/run_kit.sh"])


def test_records_and_die_jobs_pass(tmp_path):
    k = kit(tmp_path, 12)
    assert H.refusal(k, ["python3", "signoff.py", "stage1"]) == ""
    assert H.refusal(k, ["make", "do-export"]) == ""
    assert H.refusal(k, ["bash", "run_kit.sh"], die=True) == ""


def test_the_hold_can_be_raised_after_promotion(tmp_path, monkeypatch):
    (tmp_path / "hold").write_text("12\n")
    monkeypatch.setattr(H, "HOLD_FILE", str(tmp_path / "hold"))
    assert H.refusal(kit(tmp_path, 11), ["bash", "run_kit.sh"]) == ""
