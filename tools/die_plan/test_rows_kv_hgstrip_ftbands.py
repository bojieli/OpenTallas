import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_hgstrip as R  # noqa: E402


def _p(w, bands):
    return {"partition_types": {"a": {"outline_um": [w, 10.0], "die_ft_bands": bands}}}


def test_full_width_ns_band_follows_the_new_width():
    base = _p(1278.72, [{"dir": "NS", "span_um": [0.0, 1278.72]}, {"dir": "EW", "span_um": [0.0, 5.0]}])
    plan = _p(1494.72, [{"dir": "NS", "span_um": [0.0, 1278.72]}, {"dir": "EW", "span_um": [0.0, 5.0]}])
    rep, viol = R.widen_die_ft_bands(plan, base, {"a"})
    b = plan["partition_types"]["a"]["die_ft_bands"]
    assert not viol and b[0]["span_um"] == [0.0, 1494.72] and b[1]["span_um"] == [0.0, 5.0] and list(rep) == ["a"]


def test_partial_ns_band_in_a_grown_type_is_a_violation():
    base = _p(1278.72, [{"dir": "NS", "span_um": [100.0, 200.0]}])
    plan = _p(1494.72, [{"dir": "NS", "span_um": [100.0, 200.0]}])
    _, viol = R.widen_die_ft_bands(plan, base, {"a"})
    assert viol and "partial NS die_ft_band" in viol[0]


def test_unmoved_relay_sites_in_a_grown_type_are_a_violation():
    def p(x):
        return {"partition_types": {"a": {"relay_sites": {"k": [x, 5.0]}, "hard_cores": [{"origin_um": [20.0, 0.0], "outline_um": [10.0, 10.0]}]}}}
    base = p(15.0)
    assert R.relay_sites_in_cores(p(15.0), base, {"a"})[1]                       # unmoved
    assert R.relay_sites_in_cores(p(25.0), base, {"a"})[1]                       # moved into a core
    assert not R.relay_sites_in_cores(p(40.0), base, {"a"})[1]
