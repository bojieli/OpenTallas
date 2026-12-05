import pytest

from t74_body_probe_inputs import specialize


def test_dissolved_vp_is_enabled_in_elaboration():
    plan = {"partition_types": {
        "ot_s81sl_leaf__t74": {
            "verilog_defines": ["OT_S81SL_VP_XSWPRE", "OT_S81SL_VP_XRB"],
            "leaf_params": [{"module": "ot_s81sl_vp", "params": {"RDX": 1, "HIDD": 1}},
                            {"module": "other", "params": {"X": 3}}]},
        "unrelated": {"verilog_defines": ["OTHER"]}}}
    manifest = {"dissolve": ["ot_s81sl_vp"], "defines": ["PREVIOUS", "OT_S81SL_VP_XRB"]}
    specialize(plan, manifest)
    assert manifest["defines"] == ["PREVIOUS", "OT_S81SL_VP_XRB", "OT_S81SL_VP_XSWPRE", "OT_S81SL_VP_HIDD"]
    assert plan["partition_types"]["ot_s81sl_leaf__t74"]["leaf_params"] == [{"module": "other", "params": {"X": 3}}]
    assert plan["partition_types"]["unrelated"] == {"verilog_defines": ["OTHER"]}


def test_refuse_changed_latency():
    plan = {"partition_types": {"ot_s81sl_leaf__t74": {"verilog_defines": ["OT_S81SL_VP_XSWPRE", "OT_S81SL_VP_XRB"]}}}
    manifest = {"dissolve": ["ot_s81sl_vp"], "defines": ["OT_S81SL_VP_RDX"]}
    with pytest.raises(ValueError, match="RDX off"):
        specialize(plan, manifest)
