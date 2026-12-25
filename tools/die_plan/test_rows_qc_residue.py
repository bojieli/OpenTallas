import copy

import pytest

import compose_drop_guard as CDG
import rows_qc_residue as R


def plan():
    pt = {}
    for n in R.SUC:
        pt[n] = {"reset": {"inst_taps": [1]}, "reset_pin_relay": [{"inst": "u_u_red.u_core"}],
                 "relay_sites": {R.PREFIX + "rst_n.g_r.r[0]": [1, 2], R.PREFIX + "rst_n.g_r.r[1]": [3, 4], "u_keep.r[0]": [5, 6]}}
    pt[R.SUL1] = {"internal_stations": [{"conn": "bus:x_su_c_i", "core": ["u_lane4", "u_lane5"], "leaf_um": [443.8, 328.159742],
                                         "from_um": [621.98, 233.802581], "regs_um": [[0, 0]] * 4}]}
    return {"partition_types": pt}


def test_apply_and_idempotent():
    p = plan()
    before = copy.deepcopy(p)
    rep = R.apply(p)
    assert len(rep) == 5
    # every path the row removes is declared, by the gate own rule (CDG literal match)
    pats = CDG.load_drop_list_lines(rep["intended_drops"])
    step = CDG.step_drops(before, p)
    assert len(step) == 9 and all(CDG.intended("DROP", d, pats) for d in step)
    for n in R.SUC:
        t = p["partition_types"][n]
        assert "reset_pin_relay" not in t and list(t["relay_sites"]) == ["u_keep.r[0]"] and t["reset"] == {"inst_taps": [1]}
    e = p["partition_types"][R.SUL1]["internal_stations"][0]
    assert e["leg_order"] == "channel" and e["regs_um"][-1] == [468.72, 298.572]
    q = copy.deepcopy(p)
    assert R.apply(p) == {} and p == q


def test_refuses_other_relay_row():
    p = plan()
    p["partition_types"]["sle_su_c"]["reset_pin_relay"] = [{"inst": "u_other"}]
    with pytest.raises(SystemExit):
        R.apply(p)


def test_refuses_moved_chain():
    p = plan()
    p["partition_types"][R.SUL1]["internal_stations"][0]["leaf_um"] = [1, 1]
    with pytest.raises(SystemExit):
        R.apply(p)
