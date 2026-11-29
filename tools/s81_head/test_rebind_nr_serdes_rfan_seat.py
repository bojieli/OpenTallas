"""C-RSTFAN-COPY-UNSEATED (HEAD-INT-R3 option A 11-29): fwd_only_delta accepts ONLY plan FIRM seats of RING-RSTFAN-1
reset copies (relay_sites 'u_cland_rfan_<bus>_<k>/q' or '.q'); every other relay_sites key and every net / RTL / port
change still refuses as 'HEAD native reset type changed'."""
import copy
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rebind_nr_serdes as R  # noqa: E402

SEAT = [1679.076, 52.38]


def base():
    return {
        "module": "ot_s81hd_serdes",
        "verilog_defines": ["OT_A"],
        "note": "n",
        "pads": [{"name": "pma_rx", "dir": "in", "width": 2, "layer": "M7", "sites_um": [[1, 2]]}],
        "hard_cores": [{"inst": "u_phy.u_link.u_dec.u_chn", "module": "ot_s81_kp4_dchn", "origin_um": [1548.0, 109.44]}],
        "clock": {"landing_contract": {"pins": [{"name": "coll_i0_v", "dir": "in", "kind": "data", "bus": "coll_i0"}]},
                  "reserved_sites_um": []},
    }


def run(a, b):
    return R.fwd_only_delta(copy.deepcopy(a), copy.deepcopy(b))


@pytest.mark.parametrize("key", ["u_cland_rfan_coll_i0_1/q", "u_cland_rfan_coll_i0_1.q"])
def test_rfan_seat_allowed(key, capsys):
    a, b = base(), base()
    b["relay_sites"] = {key: SEAT}
    run(a, b)
    assert "FWD_ONLY_DELTA" in capsys.readouterr().out


def test_rfan_seat_allowed_beside_identical_other_rows(capsys):
    a, b = base(), base()
    a["relay_sites"] = {"u_rrl_136/q": [1906.2, 27.0]}
    b["relay_sites"] = {"u_rrl_136/q": [1906.2, 27.0], "u_cland_rfan_coll_i0_1/q": SEAT}
    run(a, b)
    assert "FWD_ONLY_DELTA" in capsys.readouterr().out


def test_rfan_seat_moved_allowed_and_empty_dict_equals_missing(capsys):
    a, b = base(), base()
    a["relay_sites"] = {"u_cland_rfan_coll_i0_1/q": [1.0, 2.0]}
    b["relay_sites"] = {"u_cland_rfan_coll_i0_1/q": SEAT}
    run(a, b)
    a["relay_sites"] = {}
    run(a, b)
    assert capsys.readouterr().out.count("FWD_ONLY_DELTA") == 2


@pytest.mark.parametrize("key", ["u_rrl_136/q", "u_cland_rst_coll_i0/q", "u_cland_rfan_x/d", "u_cland_rfan_x/q/x",
                                 "pre_u_cland_rfan_x/q", "u_cland_rfan_/q", "u_cland_rfan_x\n/q"])
def test_other_relay_key_refused(key):
    a, b = base(), base()
    b["relay_sites"] = {key: SEAT}
    with pytest.raises(ValueError, match="HEAD native reset type changed"):
        run(a, b)


def test_other_relay_key_refused_beside_allowed_seat():
    a, b = base(), base()
    b["relay_sites"] = {"u_cland_rfan_coll_i0_1/q": SEAT, "u_rrl_136/q": [1.0, 2.0]}
    with pytest.raises(ValueError, match="HEAD native reset type changed"):
        run(a, b)


def test_relay_sites_non_dict_refused():
    a, b = base(), base()
    b["relay_sites"] = []
    with pytest.raises(ValueError, match="HEAD native reset type changed"):
        run(a, b)


def _pin(t):
    t["clock"]["landing_contract"]["pins"][0]["bus"] = "coll_i1"


def _core(t):
    t["hard_cores"][0]["module"] = "ot_s81_kp4_dchn_v2"


def _defines(t):
    t["verilog_defines"] = ["OT_A", "OT_B"]


def _module(t):
    t["module"] = "ot_s81hd_serdes_x"


@pytest.mark.parametrize("mut", [_pin, _core, _defines, _module])
def test_net_rtl_port_change_with_allowed_seat_refused(mut):
    a, b = base(), base()
    b["relay_sites"] = {"u_cland_rfan_coll_i0_1/q": SEAT}
    mut(b)
    with pytest.raises(ValueError, match="HEAD native reset type changed"):
        run(a, b)


def test_inputs_not_mutated():
    a, b = base(), base()
    b["relay_sites"] = {"u_cland_rfan_coll_i0_1/q": SEAT}
    b0 = copy.deepcopy(b)
    R.fwd_only_delta(a, b)
    assert b == b0
