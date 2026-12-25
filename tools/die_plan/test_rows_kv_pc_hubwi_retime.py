import json, sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).parent))
import rows_kv_pc_hubwi_retime as R


def test_row_adds_defines_once():
    p = {"partition_types": {"a": {"verilog_defines": ["OT_KV_PC_HOST_RELEASE20"]}, "b": {}}}
    R.apply(p, ["a"])
    assert p["partition_types"]["a"]["verilog_defines"] == list(R.DEFINES)
    assert "verilog_defines" not in p["partition_types"]["b"]
    with pytest.raises(SystemExit):
        R.apply(p, ["a"])
