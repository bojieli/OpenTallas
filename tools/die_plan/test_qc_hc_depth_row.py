"""QC-HCDEPTH 11-29: the plan delta only appends one define to the unsigned hc types; the leaf parameter is off by default."""
import importlib.util
import re
from pathlib import Path

import pytest

R = Path(__file__).resolve().parents[2]


def _row():
    s = importlib.util.spec_from_file_location("hcrow", R / "tools/die_plan/qc_hc_depth_row.py")
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


@pytest.mark.parametrize("row", ["split", "rdbank"])
def test_only_listed_types_change_once(row):
    m = _row()
    define, types = m.ROWS[row]
    signed = "slw_hc1__cl68f9248e__cle683a076"
    raw = {"partition_types": {t: {"verilog_defines": ["A"]} for t in types + (signed,)}}
    out = m.apply(raw, row)["partition_types"]
    assert all(out[t]["verilog_defines"] == ["A", define] for t in types)
    assert out[signed]["verilog_defines"] == ["A"]
    with pytest.raises(SystemExit):
        m.apply(raw, row)
    with pytest.raises(SystemExit):
        m.apply({"partition_types": {}}, row)


def test_both_is_split_then_rdbank():
    m = _row()
    types = m.ROWS["split"][1]
    raw = {"partition_types": {t: {} for t in types}}
    out = m.apply(raw, "both")["partition_types"]
    for t in types:
        want = ["OT_QC_XH_SPLIT_FAULT"] + (["OT_QC_HC_RDBANK"] if t in m.ROWS["rdbank"][1] else [])
        assert out[t]["verilog_defines"] == want


def test_rdbank_is_off_by_default():
    rtl = (R / "rtl/qwen_sys/dvm_20261014/ot_qfd_xslice.sv").read_text()
    m = re.search(r"parameter integer HC_RDBANK =\s*`ifdef OT_QC_HC_RDBANK\s*1\s*`else\s*0\s*`endif", rtl)
    assert m
    assert "HC_RDBANK != 0 && READ_PIN_PIPE != 0 && BANK_PIPE == 0" in rtl
