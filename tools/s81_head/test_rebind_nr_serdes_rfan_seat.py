"""C-RSTFAN-COPY-UNSEATED (HEAD-INT-R3 option A 11-29): fwd_only_delta accepts ONLY plan FIRM seats of RING-RSTFAN-1
reset copies (relay_sites 'u_cland_rfan_<bus>_<k>/q' or '.q' = [x, y] finite numbers); every other relay_sites key and
every net / RTL / port / reset change still refuses as 'HEAD native reset type changed'."""
import copy
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rebind_nr_serdes as R  # noqa: E402

KEY = "u_cland_rfan_coll_i0_1/q"
SEAT = [1679.076, 52.38]
REFUSED = "HEAD native reset type changed"


def base():
    return {
        "module": "ot_s81hd_serdes",
        "verilog_defines": ["OT_A"],
        "note": "n",
        "pads": [{"name": "pma_rx", "dir": "in", "width": 2, "layer": "M7", "sites_um": [[1, 2]]}],
        "contents": [{"inst": "u_phy", "module": "ot_s81hd_serdes_link_ls", "params": {"LANES": 6},
                      "bind": {"clk": "clk", "rst_n": "rst_n"}}],
        "hard_cores": [{"inst": "u_phy.u_link.u_dec.u_chn", "module": "ot_s81_kp4_dchn", "origin_um": [1548.0, 109.44]}],
        "reset": {"sync_stages": 2, "obstacle_model": "lef_origin", "pin_entry_phase": True},
        "clock": {"landing_contract": {"pins": [{"name": "coll_i0_v", "dir": "in", "kind": "data", "bus": "coll_i0"}]},
                  "reserved_sites_um": []},
    }


_DEFAULT = object()


def seated(key=KEY, val=_DEFAULT):
    t = base()
    t["relay_sites"] = {key: list(SEAT) if val is _DEFAULT else val}
    return t


def run(a, b):
    return R.fwd_only_delta(copy.deepcopy(a), copy.deepcopy(b))


def refused(a, b):
    with pytest.raises(ValueError, match=REFUSED):
        run(a, b)


# ---- accepted -------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("key", ["u_cland_rfan_coll_i0_1/q", "u_cland_rfan_coll_i0_1.q", "u_cland_rfan_x_12/q"])
def test_rfan_seat_allowed(key, capsys):
    run(base(), seated(key))
    assert "FWD_ONLY_DELTA" in capsys.readouterr().out


def test_unseat_direction_allowed(capsys):
    run(seated(), base())
    assert "FWD_ONLY_DELTA" in capsys.readouterr().out


def test_seat_beside_identical_other_rows(capsys):
    a, b = base(), base()
    a["relay_sites"] = {"u_rrl_136/q": [1906.2, 27.0]}
    b["relay_sites"] = {"u_rrl_136/q": [1906.2, 27.0], KEY: SEAT}
    run(a, b)
    assert "FWD_ONLY_DELTA" in capsys.readouterr().out


def test_moved_seat_and_empty_other_side_with_popped_seat(capsys):
    run(seated(val=[1.0, 2.0]), seated())
    a = base()
    a["relay_sites"] = {}                       # {} counts as missing only because the other side popped a seat
    run(a, seated())
    run(seated(), a)
    assert capsys.readouterr().out.count("FWD_ONLY_DELTA") == 3


def test_empty_vs_missing_without_seat_refused():
    a = base()
    a["relay_sites"] = {}
    refused(a, base())
    refused(base(), a)


def test_physical_and_seat_inputs_not_mutated():
    a, b = seated(val=[1.0, 2.0]), seated()
    for t in (a, b):
        t["clock"]["reserved_sites_um"] = [{"rect_um": [0, 0, 1, 1]}]
    b["pads"][0]["sites_um"] = [[5, 6]]
    a0, b0 = copy.deepcopy(a), copy.deepcopy(b)
    R.fwd_only_delta(a, b)
    assert a == a0 and b == b0


# ---- refused relay_sites keys / values --------------------------------------------------------------------------------
@pytest.mark.parametrize("key", [
    "u_rrl_136/q", "u_cland_rst_coll_i0/q", "u_cland_rfan_x_1/d", "u_cland_rfan_x/q", "u_cland_rfan_x_1/q/x",
    "pre_u_cland_rfan_x_1/q", "u_cland_rfan__1/q", "u_cland_rfan_x_/q",
    "u_cland_rfan_x_1_q", "u_cland_rfan_x_1:q", "u_cland_rfan_x_1/Q", "u_cland_rfan_x_1/q[0]",
    "u_cland_rfan_é_1/q", "u_cland_rfan_x_1/q\n", "u_cland_rfan_x\n_1/q"])
def test_other_relay_key_refused(key):
    refused(base(), seated(key))


@pytest.mark.parametrize("val", [[1.0], [1.0, 2.0, 3.0], [True, 2.0], [1.0, False], [float("nan"), 1.0],
                                 [float("inf"), 1.0], ["1", 2.0], (1.0, 2.0), {"x": 1.0, "y": 2.0}, None])
def test_bad_seat_value_refused(val):
    refused(base(), seated(val=val))


def test_two_forms_of_one_copy_refused():
    b = base()
    b["relay_sites"] = {"u_cland_rfan_coll_i0_1/q": SEAT, "u_cland_rfan_coll_i0_1.q": SEAT}
    refused(base(), b)


def test_other_relay_key_beside_seat_refused():
    b = seated()
    b["relay_sites"]["u_rrl_136/q"] = [1.0, 2.0]
    refused(base(), b)


def test_changed_non_exempt_relay_value_beside_seat_refused():
    a, b = base(), seated()
    a["relay_sites"] = {"u_rrl_136/q": [1.0, 2.0]}
    b["relay_sites"]["u_rrl_136/q"] = [1.0, 3.0]
    refused(a, b)


def test_relay_sites_none_refused():
    b = base()
    b["relay_sites"] = None
    refused(base(), b)
    refused(seated(), b)


def test_relay_sites_list_of_names_refused():
    b = base()
    b["relay_sites"] = [KEY]
    refused(base(), b)


# ---- net / RTL / port / reset changes beside an allowed seat ----------------------------------------------------------
def _pin(t):
    t["clock"]["landing_contract"]["pins"][0]["bus"] = "coll_i1"


def _pin_count(t):
    t["clock"]["landing_contract"]["pins"].append({"name": "coll_i0_x", "dir": "in", "kind": "data", "bus": "coll_i0"})


def _core(t):
    t["hard_cores"][0]["module"] = "ot_s81_kp4_dchn_v2"


def _defines(t):
    t["verilog_defines"] = ["OT_A", "OT_B"]


def _module(t):
    t["module"] = "ot_s81hd_serdes_x"


def _param(t):
    t["contents"][0]["params"]["LANES"] = 4


def _bind(t):
    t["contents"][0]["bind"]["rst_n"] = "rst_x"


def _relay_sites_win(t):
    t["reset"]["relay_sites_win"] = False


def _relay_split(t):
    t["relay_split"] = [{"inst": "u_rrl_136", "n": 2}]


def _pad_width(t):
    t["pads"][0]["width"] = 4


def _pad_name(t):
    t["pads"][0]["name"] = "pma_rx2"


def _reset_value(t):
    t["reset"]["sync_stages"] = 3


def _removed_key(t):
    del t["verilog_defines"]


@pytest.mark.parametrize("mut", [_pin, _pin_count, _core, _defines, _module, _param, _bind, _relay_sites_win,
                                 _relay_split, _pad_width, _pad_name, _reset_value, _removed_key])
def test_net_rtl_port_reset_change_beside_seat_refused(mut):
    b = seated()
    mut(b)
    refused(base(), b)


def test_real_shape_seat_key_is_generator_form():
    assert R.RFAN_SEAT.fullmatch(KEY) and not R.RFAN_SEAT.fullmatch("u_cland_rfan_coll_i0/q")
