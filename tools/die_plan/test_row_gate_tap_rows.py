"""row_gate follow-up of a tap change (derive or script row).   python3 -m pytest -q tools/die_plan/test_row_gate_tap_rows.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import compose_drop_guard as CDG  # noqa: E402
import row_gate as G  # noqa: E402


def test_row_reports_name_their_tap_types(tmp_path):
    (tmp_path / "row_0_report.json").write_text(json.dumps({"tap_types": ["b", "a"]}))
    (tmp_path / "row_1_report.json").write_text("[1]")
    assert G.row_tap_types(tmp_path, 3) == ["a", "b"]


def test_derive_drops_cover_the_reset_tree_and_a_row_type_keeps_its_clock_block_guarded():
    pats = CDG.load_drop_list_lines(G.derived_drop_lines(["kv3_pv"], ["t27"]))
    hit = lambda path: CDG.intended("DROP", path, pats)  # noqa: E731
    assert hit("partition_types.kv3_pv.clock.landing_contract.collector_tree.relays[name=u_rrl_129].tap")
    assert hit("partition_types.t27.clock.landing_contract.collector_tree.tap_roles.249")
    assert hit("clock.tap_offset.per_port_ps.t27.clk_t9")
    assert not hit("partition_types.t27.clock.added_taps")
    assert not hit("partition_types.t27.clock")
    assert not hit("partition_types.other.clock.landing_contract.collector_tree.relays[name=u_rrl_1]")
