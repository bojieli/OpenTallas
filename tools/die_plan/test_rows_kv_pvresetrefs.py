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


def test_sidecar_takes_the_plan_node_even_when_its_own_tree_is_stale():
    t = _type()
    R.fix_type(t, TAPS)
    side = dict(tree=dict(relays=[dict(q="rst_n_t246"), dict(q="rst_n_t130")]),
                local_sources=[dict(name="ft1_i", node="rst_n_t246", tap=246, pin_xy_um=[900.0, 5.0]),
                               dict(name="other", node="rst_n_t130", tap=130, pin_xy_um=[5.0, 5.0]),
                               dict(name="ok", node="rst_n_t0", tap=0, pin_xy_um=[900.0, 5.0])])
    assert R.sidecar_mismatch(side, t) == ["ft1_i"]
    rec = R.fix_sidecar(side, t, TAPS)
    got = {s["name"]: s["node"] for s in side["local_sources"]}
    assert got == {"ft1_i": "rst_n_t1", "other": "rst_n_t0", "ok": "rst_n_t0"} and rec["fixed"] == 2 and rec["not_in_plan"] == 1
    assert R.sidecar_mismatch(side, t) == [] and not rec["left"]


def test_child_collector_and_sidecar_children():
    t = _type()
    t["clock"]["landing_contract"]["collector_children"] = [dict(part="p", node="rst_n_t125", tap=125, xy_um=[900.0, 5.0])]
    r = R.fix_type(t, TAPS)
    ch = t["clock"]["landing_contract"]["collector_children"][0]
    assert ch["node"] == "rst_n_t1" and R.check_type(t) == []
    side = dict(local_sources=[], children=[dict(part="p", node="rst_n_t125", tap=125)])
    assert R.sidecar_mismatch(side, t) == [("child", 0)]
    R.fix_sidecar(side, t, TAPS)
    assert side["children"][0]["node"] == "rst_n_t1" and R.sidecar_mismatch(side, t) == []


class FakeSettle:
    @staticmethod
    def derive(raw, plan_path, side):
        import copy
        s2 = copy.deepcopy(side)
        s2.setdefault("count_aligned", {})["root_settle_cycles"] = 796
        s2.setdefault("collector", {}).setdefault("boot_budget", {})["raw_reset_release_max_cycles"] = 447
        return s2, dict(old=dict(release=414, settle=763), new=dict(release=447, settle=796))

    @staticmethod
    def apply_plan(raw, settle):
        cb = raw.setdefault("clock", {}).setdefault("landing_network", {}).setdefault("count_aligned_bind", {})
        cb["root_settle_cycles"] = settle
        return True


def test_start_settle_sidecar_and_plan_follow_the_derived_numbers():
    raw = {"clock": {"landing_network": {"count_aligned_bind": {"root_settle_cycles": 763}}}}
    side = {"count_aligned": {"root_settle_cycles": 763}, "collector": {"boot_budget": {"raw_reset_release_max_cycles": 414}}}
    side2, rep = R.apply_start_settle(raw, side, "plan.json", mod=FakeSettle)
    assert side2["count_aligned"]["root_settle_cycles"] == 796
    assert side2["collector"]["boot_budget"]["raw_reset_release_max_cycles"] == 447
    assert raw["clock"]["landing_network"]["count_aligned_bind"]["root_settle_cycles"] == 796
    assert side["count_aligned"]["root_settle_cycles"] == 763                      # the input sidecar is not modified
    assert rep["new"]["settle"] == 796
