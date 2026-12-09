import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_pvresetrefs as R  # noqa: E402


def _type():
    relays = [dict(q="rst_n_t%d" % i) for i in (0, 1, 2)] + [dict(q="rst_rl_9")]
    src = [dict(name="ft1_i", node="rst_n_t246", tap=246, pin_xy_um=[900.0, 5.0]), dict(name="ok", node="rst_n_t0", tap=0, pin_xy_um=[900.0, 5.0])]
    start = dict(branches=dict(b=dict(stages=[dict(raw_reset="rst_n_t131", xy_um=[10.0, 10.0]), dict(raw_reset="rst_n_t2", xy_um=[900.0, 0.0])])))
    return dict(clock=dict(landing_contract=dict(collector_tree=dict(relays=relays), collector_local_sources=src), landing_reader_start=start))


TAPS = [("clk", 0.0, 0.0), ("clk_t1", 1000.0, 0.0), ("clk_t2", 500.0, 500.0), ("clk_t3", 10.0, 12.0)]   # t3 has no relay


def test_only_absent_references_move_to_the_nearest_tap_with_a_relay():
    t = _type()
    r = R.fix_type(t, TAPS)
    c = t["clock"]["landing_contract"]
    assert (c["collector_local_sources"][0]["node"], c["collector_local_sources"][0]["tap"]) == ("rst_n_t1", 1)
    assert c["collector_local_sources"][1]["node"] == "rst_n_t0"
    st = t["clock"]["landing_reader_start"]["branches"]["b"]["stages"]
    assert st[0]["raw_reset"] == "rst_n_t0" and st[1]["raw_reset"] == "rst_n_t2"      # t3 is nearer but holds no relay
    assert (r["sources_fixed"], r["stages_fixed"]) == (1, 1) and R.check_type(t) == []


def test_check_finds_absent():
    assert len(R.check_type(_type())) == 2
