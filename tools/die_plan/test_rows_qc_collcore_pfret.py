"""QC-REBUILD row C-COLLCORE-PFRET: defines (+1 cycle PFPIPE and the zero-cycle copies), reset-copy repair, refusals."""
import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rows_qc_collcore_pfret as R  # noqa: E402

BASE = {"partition_types": {"coll_core": {
    "verilog_defines": ["OT_TP8S_SRDREG", "OT_TP8S_SWDREG", "OT_TP8S_ODPRE", "OT_TP8S_INLOCK", "OT_TP8S_RRWD", "OT_TP8S_XRPIPE",
                        "OT_TP8S_RDPIPE", "OT_TP8S_XEPRE"],
    "clock": {"tap_reset_split": True, "tap_reset_split_launch": True}}}}


def test_row_sets_defines_and_repair():
    p = R.apply(copy.deepcopy(BASE), 250)
    t = p["partition_types"]["coll_core"]
    assert "OT_TP8S_INLOCK" not in t["verilog_defines"]
    assert "OT_TP8S_PFPIPE" in t["verilog_defines"] and "OT_TP8S_RDQREG" in t["verilog_defines"]
    assert {"OT_TP8S_SRDREG", "OT_TP8S_XRPIPE", "OT_TP8S_RDPIPE"} <= set(t["verilog_defines"])
    assert t["clock"]["tap_reset_split_repair"] is True and t["clock"]["tap_reset_split_repair_wire_um"] == 250
    assert t["clock"]["tap_reset_split"] is True


def test_row_touches_nothing_else():
    p = R.apply(copy.deepcopy(BASE))
    q = copy.deepcopy(BASE)
    for k in ("verilog_defines",):
        p["partition_types"]["coll_core"].pop(k); q["partition_types"]["coll_core"].pop(k)
    for k in ("tap_reset_split_repair", "tap_reset_split_repair_wire_um"):
        p["partition_types"]["coll_core"]["clock"].pop(k)
    assert p == q


def test_row_refuses_twice_and_foreign_base():
    p = R.apply(copy.deepcopy(BASE))
    for bad in (p, {"partition_types": {"coll_core": {"verilog_defines": ["OT_TP8S_SRDREG"], "clock": {"tap_reset_split": True}}}},
                {"partition_types": {"coll_core": {**BASE["partition_types"]["coll_core"], "clock": {}}}}):
        try:
            R.apply(copy.deepcopy(bad))
        except ValueError:
            continue
        raise AssertionError("row accepted a base it must refuse")
