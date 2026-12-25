"""C-TAPDERIVE-RAWBRANCH-REPICK: row_normalize.step_raw_repick re-selects landing reset relays of tap_derive-touched types (kv3_pv case).
python3 -m pytest -q tools/die_plan/test_row_raw_repick.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import landing_remap as LM  # noqa: E402
import row_normalize as RN  # noqa: E402


def test_repick_runs_resel_scoped_to_derived_types(monkeypatch, tmp_path):
    seen = {}

    def fake(old, new, root, plan_dir, types=None, *a, **kw):
        seen.update(types=set(types), kw=kw)
        new["partition_types"]["kv3_pv"]["clock"]["landing_raw_branches"] = "repicked"
        return dict(resets=[dict(type="kv3_pv", q="rst_rl_48")], taps=[dict(type="kv3_pv", old="clk_t83", new="clk_t97")], anchors=[])

    monkeypatch.setattr(LM, "remap_plan", fake)
    raw = {"partition_types": {"kv3_pv": {"clock": {}}, "other": {"clock": {}}}}
    out = RN.step_raw_repick({}, raw, str(tmp_path), tmp_path / "plan.json", ["kv3_pv"])
    assert out == {"kv3_pv": 2}
    assert seen["types"] == {"kv3_pv"} and seen["kw"]["resets"] == "resel" and seen["kw"]["keep_xy"] is True
    assert raw["partition_types"]["kv3_pv"]["clock"]["landing_raw_branches"] == "repicked"


def test_repick_failure_restores_plan_and_names_the_type(monkeypatch, tmp_path):
    def boom(*a, **kw):
        raise ValueError("kv3_pv: no relay")
    monkeypatch.setattr(LM, "remap_plan", boom)
    raw = {"partition_types": {"kv3_pv": {"clock": {"x": 1}}}}
    out = RN.step_raw_repick({}, raw, str(tmp_path), tmp_path / "plan.json", ["kv3_pv"])
    assert "failed" in out["kv3_pv"] and raw == {"partition_types": {"kv3_pv": {"clock": {"x": 1}}}}


def test_no_types_is_a_noop():
    assert RN.step_raw_repick({}, {}, ".", "p", []) == {}
