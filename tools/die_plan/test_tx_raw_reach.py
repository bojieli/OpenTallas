"""KV-TX300: opt-in partition_types[t].landing_tx_raw_reach_um tightens the start-relay raw-reset copy chain of that type only,
and landing_relay_tx_stages may be up to 16."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clock_landings as CL  # noqa: E402
import count_align_bind as CAB  # noqa: E402
import pytest  # noqa: E402


def _run(type_dict, limit=None):
    gen = CL.__dict__  # the generator class is the one that owns _tx_raw
    cls = next(v for v in gen.values() if isinstance(v, type) and "_tx_raw" in v.__dict__)
    o = cls.__new__(cls)
    o.types = {"t": type_dict}
    o.reset_placements = {"t": {"b": {"xy_um": [0.0, 0.0]}}}
    logic = []
    o._tx_raw("t", "t", "raw_b", {"b": "raw_b"}, logic, at=[380.0, 0.0], limit=limit)
    return o.reset_placements["t"]["count_origin"]["tx_raw"]


def test_default_unchanged():
    for limit in (None, CL.LOCAL_RESET_REACH_UM):
        assert _run({}, limit)["relay"] is False


def test_opt_in_adds_a_stage():
    for limit in (None, CL.LOCAL_RESET_REACH_UM):
        rec = _run({"landing_tx_raw_reach_um": 300}, limit)
        assert rec["relay"] and rec["relay_stages"] == 1 and rec["hop_um"] == 190.0


def test_tx_stage_range():
    assert CAB.relay_tx_stages({"landing_relay_tx_stages": 12}) == 12
    with pytest.raises(CAB.BindError):
        CAB.relay_tx_stages({"landing_relay_tx_stages": 17})
