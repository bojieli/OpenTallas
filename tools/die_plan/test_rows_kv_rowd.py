#!/usr/bin/env python3
"""rows_kv_rowd: stages and seats the origin -> rstart_tx leg; types without the pin are untouched."""
import copy
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rows_kv_rowd as R  # noqa: E402


def plan():
    ck = dict(landing_reader_start=dict(origin_rect_um=[170.0, 4.0, 190.0, 22.0]),
              landing_contract=dict(pins=[dict(name="cland_rstart_out", xy_um=[993.6, 756.0])]))
    return dict(partition_types=dict(pv=dict(outline_um=[1080.0, 1520.64], hard_cores=[], clock=ck),
                                     other=dict(outline_um=[500.0, 500.0], hard_cores=[], clock={})))


def test_seats_every_hop_within_reach_and_leaves_others():
    p = plan()
    base = copy.deepcopy(p)
    rep = R.apply(p)
    assert list(rep) == ["pv"] and p["partition_types"]["other"] == base["partition_types"]["other"]
    t = p["partition_types"]["pv"]
    n = t["landing_relay_tx_stages"]
    assert n == rep["pv"]["stages"] >= 3 and rep["pv"]["max_hop_um"] <= 405.0 + 1e-6
    assert sorted(t["relay_sites"]) == [f"u_cland_rstart_tx_p{i}/q" for i in range(n)]
    with pytest.raises(ValueError):
        R.apply(p)
