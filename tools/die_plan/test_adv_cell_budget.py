"""PRECHECK-CELLCAP: adv_cell_budget slot terms calibrated on the S81 kv_leaf t2 bound shell (epyc11 whole3/stat_mapped3.txt, 11-23)."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adv_cell_budget as CB  # noqa: E402
import plan_advisory as PA  # noqa: E402

# the old-plan t2 shell: 111 ft stations (count x width) and 15 ft landings + 4 W=2 monitors (width, padded flops)
T2_STATIONS = [(34, 276), (27, 70), (16, 668), (12, 597), (9, 1104), (5, 594), (4, 265), (4, 2)]
T2_BANDS = [(1104, 5760)] * 2 + [(597, 3200)] * 4 + [(668, 3520)] + [(276, 1600)] * 5 + [(70, 640)] * 3 + [(2, 320)] * 4
T2_MEASURED_STATIONS, T2_MEASURED_LANDINGS, T2_MEASURED_TOTAL = 86_374, 186_608, 658_649


def t2_type(**kw):
    t = {"outline_um": [4380.48, 1226.88],
         "ft_slots": [{"name": f"ft{i}", "width": w, "stations": 1} for i, (n, w) in enumerate(T2_STATIONS) for _ in range(n)],
         "clock": {"landing_contract": {"bands": {f"b{i}": {"width": w, "padded_data_storage_flops": p, "ring_place": "ff"}
                                                 for i, (w, p) in enumerate(T2_BANDS)}}},
         "contents": [{"inst": "u_lf", "module": "ot_s81sl_kv_leaf"}]}
    t.update(kw)
    return t


def test_t2_slot_terms_within_two_percent_of_measured():
    ov = CB.overhead(t2_type())
    assert abs(ov["ft_stations"] / T2_MEASURED_STATIONS - 1) < 0.02
    assert abs(ov["landings"] / T2_MEASURED_LANDINGS - 1) < 0.02
    assert ov["n_landings"] == 19


def test_t2_whole_type_projection_within_15_percent_and_flagged():
    mods = CB.load_modules()
    r = CB.project("ot_s81sl_kv_leaf__t2", t2_type(), mods)
    assert abs(r["est"] / T2_MEASURED_TOTAL - 1) < 0.15
    assert r["est"] > CB.FLAG_SYNTH
    kvx = CB.project("ot_s81sl_kv_leaf__t2", t2_type(verilog_defines=["OT_S81_KVLEAF_EXIT_RELAYS"]), mods)
    assert abs(kvx["est"] / 517_668 - 1) < 0.15        # measured with hard exit relays


def test_findings_name_slot_terms_and_summary():
    raw = {"die": {"name": "s81"}, "partition_types": {"ot_s81sl_kv_leaf__t2": t2_type(), "small": {"outline_um": [10, 10]}},
           "partitions": [{"type": "ot_s81sl_kv_leaf__t2"}, {"type": "small"}]}
    out = CB.findings(raw, "p.json", cells_cache={"cells": {}})
    assert out[0].startswith("WARN ADV-CELL-BUDGET ot_s81sl_kv_leaf__t2: projected ")
    assert "landings" in out[0] and "ft stations" in out[0] and "400,000 cap" in out[0]
    assert out[-1].startswith("WARN ADV-CELL-BUDGET summary: 1 of 2 soft types")


def test_alternating_polarity_drops_the_inverter():
    t = {"ft_slots": [{"width": 100, "stations": 10}]}
    assert CB.overhead(t)["ft_stations"] == 2000
    assert CB.overhead(dict(t, dly_alt_pol=True))["ft_stations"] == 1150
    assert CB.overhead(dict(t, verilog_defines=["OT_ST_QNALT"]))["ft_stations"] == 1150


def test_internal_station_bits_fall_back_to_bus_width_and_relays():
    t = {"buses": [{"name": "x", "width": 64}],
         "internal_stations": [{"conn": "bus:x", "regs_um": [[0, 0], [1, 1]]}, {"conn": "core:a|core:b", "regs_um": [[0, 0]]},
                               {"bits": 8, "regs_um": [[0, 0]] * 3}],
         "relay_depth": [{"bits": [0, 9], "D": 2}]}
    ov = CB.overhead(t)
    assert ov["internal_stations"] == 2 * (128 + 24) and ov["unsized_ist"] == 1 and ov["relays"] == 40


def test_narrow_ring_small_bands_are_lite():
    bands = {"a": {"width": 1, "padded_data_storage_flops": 320}, "b": {"width": 258, "padded_data_storage_flops": 1600, "ring_place": "ff"}}
    t = {"clock": {"landing_ring_narrow": True, "landing_contract": {"bands": bands}}}
    assert CB.overhead(t)["landings"] == 80 + 7500
    t["clock"]["landing_ring_narrow"] = False
    assert CB.overhead(t)["landings"] == 660 + 7500


def test_kit_floor_ages_out_and_type_cells_ignored_with_cores():
    now = time.time()
    cache = {"x__cl1234567": {"last": {"cells": 380_000, "t0": now - 3600, "stage": "geom"}},
             "y": {"last": {"cells": 5_000_000, "t0": now - 5 * 86400}}}       # project() takes the die's {type: record}
    mods = {"modules": {}, "types": {}}
    assert CB.project("x__cl7654321", {}, mods, cache, now)["est"] == 380_000          # base-type kit, fresh
    assert CB.project("y", {}, mods, cache, now)["est"] == 0                            # 5-day-old flat kit ignored
    assert CB.project("z", {"cells": 900_000, "hard_cores": [{"inst": "c"}]}, mods, cache, now)["est"] == 0
    assert CB.project("z", {"cells": 360_000}, mods, cache, now)["est"] == 360_000


def test_registered_in_plan_advisory():
    assert ("CELL-BUDGET", "adv_cell_budget") in PA.CHECKS
    raw = {"die": {"name": "s81"}, "partition_types": {"t": t2_type()}, "partitions": [{"type": "t"}]}
    out = PA.run(raw, "p.json", checks=("CELL-BUDGET",), cells_cache={"cells": {}})
    assert out and all(x.startswith("WARN ADV-CELL-BUDGET") for x in out)


def test_hard_landing_rings_are_not_soft_cells_pv_v1n():
    """KV-SPLIT 11-29: kv3_pv_v1n counted all 30 landing bands, incl. the rings that are hard kv_cland cores (bands[].hard_core),
    and projected 460,106 synth (588,936 place at x1.28) against 214,253 measured at pre_floorplan.  Hard rings cost 0."""
    hard = {f"i_slg_{i}": {"width": 1056, "padded_data_storage_flops": 5440, "ring_place": "ff", "hard_core": f"cl_i_slg_{i}"}
            for i in range(13)}
    soft = {f"ft{i}_i": {"width": 1, "padded_data_storage_flops": 320, "ring_width": 64} for i in range(17)}
    t = {"dly_alt_pol": True, "clock": {"landing_ring_narrow": True, "landing_contract": {"bands": dict(hard, **soft)}},
         "hard_cores": [{"inst": f"cl_i_slg_{i}", "module": "kv_cland_w1057_ew_94a44"} for i in range(13)],
         "internal_stations": [{"bits": 1000, "regs_um": [[0, 0]] * 100}]}
    raw = {"die": {"name": "qwen_kvsys"}, "partition_types": {"kv3_pv_v1n": t}, "partitions": [{"name": "p", "type": "kv3_pv_v1n"}]}
    r = CB.rows(raw, cells_cache={}, modules={"modules": {}, "types": {}})[0]
    assert r["n_landings"] == 17 and r["n_hard_landings"] == 13
    assert r["landings"] == 17 * CB.LITE_K + 17 * CB.LITE_B                 # soft narrow lite bands only
    assert r["est"] == round(1.15 * 100_000) + r["landings"] < CB.FLAG_SYNTH  # was 115,000 + 347,100 + ... > 350k
    assert r["place_growth"] == CB.PLACE_GROWTH_BY_DIE["qwen_kvsys"] and r["place"] == round(r["est"] * r["place_growth"])
    assert not [x for x in CB.findings(raw, "p.json", cells_cache={}) if "kv3_pv_v1n:" in x]
    t["clock"]["landing_contract"]["bands"]["i_slg_0"].pop("hard_core")    # a soft ring still counts
    assert CB.rows(raw, cells_cache={}, modules={"modules": {}, "types": {}})[0]["landings"] > r["landings"] + 20_000


# C-OVERSIZE (S81-INT-R3-BITORDER 11-29): a type whose soft content has no measurement must not read as a clean slot-only estimate.
def _unmeasured_type():
    t = t2_type()
    t["ft_slots"] = t["ft_slots"][:3]
    t["contents"] = [{"inst": "u_soft", "module": "module_with_no_measured_count"}]
    return t


def test_unmeasured_soft_content_is_flagged_as_a_lower_bound():
    r = CB.project("dsdv_slice_x__t1", _unmeasured_type(), {"modules": {}, "types": {}})
    assert r["content"] == 0 and r["lower_bound"] is True
    assert "LOWER BOUND" in r["basis"]
    hard = dict(_unmeasured_type(), hard_cores=[{"inst": "u_soft"}])        # only hard cores: nothing soft to measure
    assert CB.project("x__t1", hard, {"modules": {}, "types": {}})["lower_bound"] is False


def test_state_counts_floor_the_estimate_when_the_cache_misses(tmp_path):
    import json
    now = time.time()
    state = {"items": {"s81|x|a": {"die": "s81", "item": "dsdv_slice_x__t1", "cells": 161421, "t0": now - 3600, "status": "PASS"},
                       "s81|x|b": {"die": "s81", "item": "dsdv_slice_x__t1", "cells": 99999, "t0": now - 90000, "status": "CANCELLED"},
                       "qc|x|c": {"die": "qwen_compute", "item": "dsdv_slice_x__t1", "cells": 5, "t0": now}}}
    p = tmp_path / "kit_wave_state.json"
    p.write_text(json.dumps(state))
    got = CB.state_cells("s81", str(p))
    assert got["dsdv_slice_x__t1"]["last"]["cells"] == 161421                 # newest record of the die only
    small = dict(_unmeasured_type(), ft_slots=[{"name": "ft0", "width": 100, "stations": 1}], clock={})
    r = CB.project("dsdv_slice_x__t1", small, {"modules": {}, "types": {}}, got, now)
    assert r["est"] == 161421 and r["kit"] == 161421 and r["lower_bound"] is False
    assert CB.state_cells("s81", str(tmp_path / "missing.json")) == {}


def test_findings_warn_about_lower_bounds():
    raw = {"die": {"name": "s81"}, "partition_types": {"dsdv_slice_x__t1": _unmeasured_type()}, "partitions": [{"type": "dsdv_slice_x__t1"}]}
    out = CB.findings(raw, "plan.json", cells_cache={"cells": {"s81": {}}})
    assert any("lower-bound" in ln and "cannot clear" in ln for ln in out), out
