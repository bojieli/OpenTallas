from copy import deepcopy
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools/die_plan"))
import landing_place
import row_s81_svc_hi_t3_ring as row


def service_plan():
    band = {"rect_um": row.BASE[0], "rects_um": deepcopy(row.BASE),
            "ring_place": "ff", "instance": "u_cland_attnh_i0"}
    source = {"name": row.BUS, "pin_xy_um": [440.5525, 0.0], "band": deepcopy(band)}
    return {"partition_types": {row.TYPE: {
        "outline_um": [1123.2, 2747.52], "hard_cores": [], "contents": [],
        "clock": {"landing_contract": {"bands": {row.BUS: band},
                                        "collector_local_sources": [source]}}}}}


def test_reseat_updates_both_contracts_and_emitted_rectangles():
    plan = service_plan()
    row.expand(plan)
    typ = plan["partition_types"][row.TYPE]
    contract = typ["clock"]["landing_contract"]
    band = contract["bands"][row.BUS]
    assert contract["collector_local_sources"][0]["band"] == band
    assert band["max_pin_to_band_hop_um"] == pytest.approx(401.8475, abs=0.001)
    assert landing_place.band_rects(row.TYPE, row.BUS, band, typ) == [*row.BASE, row.SOUTH]
    once = deepcopy(plan)
    row.expand(plan)
    assert plan == once


def test_reseat_refuses_occupied_reserve_before_mutating_contracts():
    plan = service_plan()
    plan["partition_types"][row.TYPE]["contents"].append(
        {"inst": "u_memory", "origin_um": list(row.SOUTH[:2]), "outline_um": [1, 1]})
    before = deepcopy(plan)
    with pytest.raises(ValueError, match="overlaps u_memory"):
        row.expand(plan)
    assert plan == before


def test_reseat_refuses_disagreeing_source_alias():
    plan = service_plan()
    band = plan["partition_types"][row.TYPE]["clock"]["landing_contract"]["bands"][row.BUS]
    band["ring_place"] = "all"
    with pytest.raises(ValueError, match="contracts must match"):
        row.expand(plan)
