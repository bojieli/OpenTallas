"""TOOL-ECO 11-29: eco_loop.run_loop engine switch OT_ECO_ENGINE (prd default | eco2 = tools/die_plan/eco2/eco2.py)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eco_loop as E  # noqa: E402


def test_engine_default_is_prd_and_rejects_unknown():
    assert E.engine({}) == "prd" and E.engine({"OT_ECO_ENGINE": ""}) == "prd"
    assert E.engine({"OT_ECO_ENGINE": "ECO2"}) == "eco2"
    with pytest.raises(ValueError):
        E.engine({"OT_ECO_ENGINE": "fast"})


def test_eco2_engine_module_loads_and_shares_eco_loop_rules():
    m = E.eco2_engine()
    assert m.SCHEMA == "opentallas.eco2.v1" and m.EL.MAX_ITER == E.MAX_ITER


def test_run_loop_delegates_to_eco2_only_when_selected(monkeypatch, tmp_path):
    seen = []

    class Fake:
        @staticmethod
        def run_loop(kit, base_signoff, **kw):
            seen.append(kw)
            return dict(verdict="PASS", engine="eco2")
    monkeypatch.setattr(E, "eco2_engine", lambda: Fake)
    monkeypatch.setenv("OT_ECO_ENGINE", "eco2")
    assert E.run_loop(tmp_path, tmp_path / "s.json", max_iter=2, mem=40)["engine"] == "eco2"
    assert seen[0]["max_iter"] == 2 and seen[0]["mem"] == 40
    # declared one-pass forms and explicit seeds stay on the prd engine
    monkeypatch.setattr(E, "_run_loop", lambda **kw: dict(verdict="X", engine="prd"))
    monkeypatch.setattr(E, "late_hold_scope", lambda kit: None)
    monkeypatch.setattr(E, "targeted_hold_case", lambda p: False)
    assert E.run_loop(tmp_path, tmp_path / "s.json", strict_one_pass=True, max_iter=1)["engine"] == "prd"
    assert E.run_loop(tmp_path, tmp_path / "s.json", from_mode="grt")["engine"] == "prd"
    assert len(seen) == 1


def test_die_default_engine_from_the_kit_path():
    k = "/srv/x/runs/s81_head/kit-wave/s81_head/head_r/private/L/hd_tile_1/gen/hd_tile"
    assert E.die_of(k) == "s81_head" and E.die_of("/tmp/kit") == ""
    assert E.engine({}, kit=k) == ("eco2" if "s81_head" in E.ECO2_DEFAULT_DIES else "prd")
    assert E.engine({"OT_ECO_ENGINE": "prd"}, kit=k) == "prd"
    assert E.engine({}, kit="/tmp/kit") == "prd" and E.engine({}) == "prd"
    kv = "/srv/x/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV/private/L/a/gen/a"
    assert E.engine({}, kit=kv) == ("eco2" if "qwen_kvsys" in E.ECO2_DEFAULT_DIES else "prd")
