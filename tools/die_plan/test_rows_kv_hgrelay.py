import pytest

import rows_kv_hgrelay as R


def plan():
    return {"partition_types": {R.HG: {"internal_stations": []}, "kv3_hg_v1p2": {"keep_duplicate_modules": ["x"]},
                                "kv3_hg": {}, "kv3_hgi": {}},
            "partitions": {"hg_EN_7": {"type": R.HG}, "hg_EN_0": {"type": "kv3_hg"}},
            "ports": [{"id": "L48_0", "src": {"part": "hg_EN_7", "bus": R.BUS}},
                      {"id": "L6_0", "src": {"part": "hg_EN_0", "bus": R.BUS}}],
            "lanes": [{"id": "L48", "ports": ["L48_0"]}, {"id": "L6", "ports": ["L6_0"]}],
            "latency": {"lanes": {k: {"fixed": 0, "natural": 5, "cycles": 5} for k in ("L48", "L6")}}}


def test_parts():
    base = plan()
    new, rep = R.apply(base)
    assert base == plan()
    assert rep["ownq_types"] == ["kv3_hg_v1p2", R.HG]
    assert new["partition_types"]["kv3_hg_v1p2"]["keep_duplicate_modules"] == sorted(R.OWNERS + ["x"])
    assert "keep_duplicate_modules" not in new["partition_types"]["kv3_hg"]
    assert rep["fault"]["lanes_plus_1"] == ["L48"]
    assert new["latency"]["lanes"]["L48"] == {"fixed": 1, "natural": 6, "cycles": 6}
    assert new["latency"]["lanes"]["L6"] == base["latency"]["lanes"]["L6"]
    assert new["lanes"][0]["fixed_cycles"] == 1 and "fixed_cycles" not in new["lanes"][1]
    assert new["partition_types"][R.HG]["relay_sites"][R.SI0] == R.SI0_AT


def test_refuses_twice():
    new, _ = R.apply(plan())
    with pytest.raises(ValueError):
        R.apply(new, ("fault",))
