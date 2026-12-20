"""tests for rows_qc_stm1_rxstage.py (STM1-RXSTG): exactly the row's keys change, re-runs are no-ops, conflicts refuse."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_qc_stm1_rxstage as R  # noqa: E402

TYPE = R.TYPE


def plan():
    return {"die": "qwen_compute", "partition_types": {TYPE: {"outline": [1, 2], "role": "stm"},
                                                       "slw_fw_v1": {"landing_relay_rx_stages": 1}}}


def side():
    return {"count_aligned": {"parts": {"sl_W2_stm": dict(R.SIDECAR_BASE), "sl_W2_fw": {"stages": 4}}}, "other": [1]}


def test_row_constants_are_pinned():
    """the row is about ONE type and ONE region: a renamed constant must fail here, not silently retarget the row"""
    assert R.TYPE == "slw_stm_v1__cle34a73c3"
    assert R.REGION == "sl_W2_stm"
    assert R.PLAN_KEYS == {"landing_relay_rx_stages": 1, "landing_relay_rx_pin_plain": True}
    assert R.SIDECAR_BASE == {"region": "sl_W2_stm", "role": "relay", "src": "sl_W2_fw", "stages": 5}
    assert R.SIDECAR_STAGES == 6


def test_lone_sidecar_flag_is_a_usage_error(tmp_path):
    pi = tmp_path / "p.json"
    pi.write_text(json.dumps(plan()))
    for flags in (["--sidecar-in", str(tmp_path / "s.json")], ["--sidecar-out", str(tmp_path / "so.json")]):
        with pytest.raises(SystemExit) as e:
            R.main([str(pi), str(tmp_path / "po.json")] + flags)
        assert e.value.code == 2
        assert not (tmp_path / "po.json").exists()


def test_plan_gets_exactly_the_two_keys():
    p = plan()
    out, changed = R.edit_plan(p)
    assert changed
    assert sorted(R.diff_paths(p, out)) == [f"/partition_types/{TYPE}/landing_relay_rx_pin_plain",
                                            f"/partition_types/{TYPE}/landing_relay_rx_stages"]
    assert out["partition_types"][TYPE]["landing_relay_rx_stages"] == 1
    assert out["partition_types"][TYPE]["landing_relay_rx_pin_plain"] is True
    assert p == plan(), "input must not be mutated"


def test_plan_rerun_is_a_noop():
    out, _ = R.edit_plan(plan())
    out2, changed = R.edit_plan(out)
    assert not changed and out2 == out


def test_plan_conflict_refuses():
    p = plan()
    p["partition_types"][TYPE]["landing_relay_rx_stages"] = 2
    with pytest.raises(ValueError, match="already 2"):
        R.edit_plan(p)


def test_plan_without_the_type_refuses():
    with pytest.raises(ValueError, match="no partition_types"):
        R.edit_plan({"partition_types": {}})


def test_sidecar_5_to_6_only():
    s = side()
    out, changed = R.edit_sidecar(s)
    assert changed
    assert list(R.diff_paths(s, out)) == ["/count_aligned/parts/sl_W2_stm/stages"]
    assert out["count_aligned"]["parts"]["sl_W2_stm"]["stages"] == 6


def test_sidecar_rerun_is_a_noop():
    out, _ = R.edit_sidecar(side())
    out2, changed = R.edit_sidecar(out)
    assert not changed and out2 == out


def test_sidecar_unexpected_row_refuses():
    s = side()
    s["count_aligned"]["parts"]["sl_W2_stm"]["src"] = "sl_W3_fw"
    with pytest.raises(ValueError, match="expected"):
        R.edit_sidecar(s)
    s = side()
    s["count_aligned"]["parts"]["sl_W2_stm"]["stages"] = 7
    with pytest.raises(ValueError, match="expected"):
        R.edit_sidecar(s)


def test_cli_writes_both_and_refuses_cleanly(tmp_path):
    pi, po, si, so = (tmp_path / n for n in ("p.json", "po.json", "s.json", "so.json"))
    pi.write_text(json.dumps(plan()))
    si.write_text(json.dumps(side()))
    assert R.main([str(pi), str(po), "--sidecar-in", str(si), "--sidecar-out", str(so)]) == 0
    assert json.loads(po.read_text())["partition_types"][TYPE]["landing_relay_rx_stages"] == 1
    assert json.loads(so.read_text())["count_aligned"]["parts"]["sl_W2_stm"]["stages"] == 6
    bad = plan()
    bad["partition_types"][TYPE]["landing_relay_rx_pin_plain"] = False
    pi.write_text(json.dumps(bad))
    po2 = tmp_path / "po2.json"
    assert R.main([str(pi), str(po2)]) == 1
    assert not po2.exists(), "a refusal writes nothing"
