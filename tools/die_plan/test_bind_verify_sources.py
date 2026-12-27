"""PAIR-CELL-SRC / VERIFY-TYPE-DEFINES: what bind verify hands yosys for a plan with bind-added pair cells and typed defines."""
import pytest

import bind_verify as BV


def test_pair_cells_come_from_asbuilt_files_then_qwen_split(tmp_path):
    for f in ("x/ot_pair_ckrst_rx.sv", "rtl/qwen_split/ot_pair_ckrst_rx.sv", "rtl/qwen_split/ot_qc_start_out.sv"):
        (tmp_path / f).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / f).write_text("")
    raw = dict(asbuilt=dict(files=["x/ot_pair_ckrst_rx.sv", "rtl/other.sv"]))
    got = BV.pair_cell_sources(raw, tmp_path, [])
    assert [g[len(str(tmp_path.resolve())) + 1:] for g in got] == ["x/ot_pair_ckrst_rx.sv", "rtl/qwen_split/ot_qc_start_out.sv"]
    assert BV.pair_cell_sources(raw, tmp_path, ["/a/ot_pair_ckrst_rx.sv", "/a/ot_qc_start_out.sv"]) == []


def test_type_defines_join_the_asbuilt_ones_and_a_clash_stops():
    raw = dict(asbuilt=dict(defines=["A"]), partition_types=dict(t=dict(verilog_defines=["B", "A"]), u=dict()))
    assert BV.verify_defines(raw) == ["A", "B"]
    raw["partition_types"]["u"] = dict(verilog_defines=["B=2"])
    with pytest.raises(ValueError):
        BV.verify_defines(raw)
