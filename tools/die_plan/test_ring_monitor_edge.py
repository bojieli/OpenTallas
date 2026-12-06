"""QC-SEAMS 12-05: opt-in clock.ring_hold.monitor_write_edge times the seam status monitor pins against their forwarded
clock (and, "fall", writes the monitor ring on the falling edge).  Absent = byte-identical legacy text."""
import copy
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import clock_landings as CL  # noqa: E402
import gen_phys  # noqa: E402
import landing_contract as LC  # noqa: E402
import schema  # noqa: E402
import signoff  # noqa: E402
from test_ring_input_sdc import _ring_kit  # noqa: E402
from test_sdc_lint import _errs  # noqa: E402
import sdc_lint  # noqa: E402

MON = "fclk_in_cland_dn_0"
SEL = ["cland_dn_ready_0", "cland_dn_fault_0"]


def _plan(hold):
    P0, tn, b, _w = _ring_kit()
    raw = copy.deepcopy(P0.raw)
    ck = raw["partition_types"][tn]["clock"]
    x, y = ck["tap_um"]
    ck["edge_clocks"].append({"port": MON, "tap_um": [x + 34.56, y + 8.64]})
    pins = ck["landing_contract"]["pins"]
    pins.append(dict(name=MON, dir="in", kind="clock", epoch=False, layer="M5", xy_um=[x + 34.56, y + 8.64]))
    pins += [dict(name=n, dir="in", kind="ctl", epoch=False, layer="M5", xy_um=[x + 34.56, y + 17.28 + 4.32 * i])
             for i, n in enumerate(SEL)]
    if hold is not None:
        raw["clock"]["ring_hold"] = dict(sender_ps=-85, **hold)
    return schema.Plan(raw), tn, b


def test_absent_key_keeps_monitor_off_the_forwarded_clock():
    P, tn, b = _plan({})
    assert MON not in [c for c, _ in LC.ring_input_ports(P, tn)]
    assert LC.monitor_input_ports(P, tn) == [] and CL.ring_monitor_edge(P.raw) is None


@pytest.mark.parametrize("edge,data_fall", [("rise", False), ("fall", False), ("fall", True)])
def test_opt_in_times_monitor_pins_on_the_forwarded_clock(edge, data_fall):
    hold = dict(monitor_write_edge=edge, **(dict(write_edge="fall") if data_fall else {}))
    P, tn, b = _plan(hold)
    assert (MON, SEL) in LC.ring_input_ports(P, tn)
    fall = LC.ring_fall_clocks(P, tn)
    assert (MON in fall) == (edge == "fall") and (f"fclk_in_{b}" in fall) == data_fall
    txt = gen_phys.sdc(P, tn, gen_phys.type_pins(P, tn))
    for s in SEL:
        assert f"set_input_delay -min -85.0000 -clock {MON} [get_ports {{{s}}}]" in txt
    assert (MON, SEL) in signoff.fwd_ring_inputs(txt)
    assert _errs(txt, sdc_lint.kit_context(P, tn)) == []


def test_type_scope():
    P, tn, _b = _plan(dict(monitor_write_edge="fall", monitor_edge_types=["other_type"]))
    assert LC.monitor_input_ports(P, tn) == []
    plan = {"clock": {"ring_hold": dict(sender_ps=1, monitor_write_edge="fall", monitor_edge_types=["A"])}}
    assert CL.ring_monitor_edge(plan, "A__cl12") == "fall" and CL.ring_monitor_edge(plan, "B") is None


def test_missing_status_pin_fails_closed():
    P, tn, _b = _plan(dict(monitor_write_edge="rise"))
    c = P.types[tn]["clock"]["landing_contract"]
    c["pins"] = [p for p in c["pins"] if p["name"] != SEL[1]]
    with pytest.raises(ValueError, match="without input pins"):
        LC.monitor_input_ports(P, tn)
