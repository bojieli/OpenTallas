"""TAPOFF-NOROW: a clocked type with no per-port clock row on a die that has an offsets table is named."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_gate_pre as G


def plan(off, win=None):
    clk = {"tap_offset": {"per_port_ps": off}}
    if win is not None:
        clk["tap_window"] = {"per_port_ps": win}
    return {"clock": clk, "partition_types": {"a": {"clock": {"taps": [1]}}, "ae": {"clock": {"taps": [1]}}, "x": {}}}


def test_missing_type_named():
    assert G.tapoff_norow(plan({"a": {}})) == ["ae"]


def test_window_row_counts():
    assert G.tapoff_norow(plan({"a": {}}, {"ae": {}})) == []


def test_die_without_table_is_silent():
    assert G.tapoff_norow(plan({})) == []
