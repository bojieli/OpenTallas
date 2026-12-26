"""DIE-PAD-SNAP 12-26: the generated die-pad keepout covers the pad of every clock pin even when the plan tap is a few nm off the pin."""
import json
import re

import die_pads_block as D
import stack13 as S
from test_stack13 import make_kit

# (plan tap, snapped pin) as read from a C3X kit on 12-26: 1.7, 2.7 and 5 nm apart
NEAR = [((12.0, 1178.2063), (12.0, 1178.208)), ((999.6453, 1992.48), (999.648, 1992.48)), ((1474.533, 1992.48), (1474.528, 1992.48))]


def keepout_boxes(kit):
    """the clock / reset pad obstructions of the kit's pdn.tcl, in nm, as s14_obs draws them"""
    pts = re.search(r"foreach p \{(.*)\} \{\n  lassign", (kit / "pdn.tcl").read_text())[1]
    return [(round((x - S.TAP_HALF) * 1000), round((y - S.TAP_HALF) * 1000), round((x + S.TAP_HALF) * 1000), round((y + S.TAP_HALF) * 1000))
            for x, y in (map(float, m) for m in re.findall(r"\{([\d.]+) ([\d.]+)\}", pts))]


def pin_pad(x, y):
    """the pad odb_short_scan.die_pads_of asks for over a pin"""
    return (round(x * 1000) - 200, round(y * 1000) - 200, round(x * 1000) + 200, round(y * 1000) + 200, "tap", None, None)


def test_every_clock_pin_pad_is_covered_when_the_plan_tap_is_nm_off(tmp_path):
    k = make_kit(tmp_path)
    pins = [dict(name="clk_t%d" % i, layer="M7", x=p[0], y=p[1]) for i, (_, p) in enumerate(NEAR)]
    (k / "plan_pins.json").write_text(json.dumps({"pins": pins}))
    rec = S.patch(k, [t for t, _ in NEAR])
    pads = [pin_pad(*p) for _, p in NEAR]
    assert D.missing(pads, {"M8": keepout_boxes(k)}, ["M8"]) == {"M8": []}
    assert rec["clock_taps"] == len(NEAR)          # moved onto the pin, not listed twice


def test_two_pins_within_5nm_and_a_far_tap(tmp_path):
    a, b, far = (10.0, 20.0), (10.003, 20.0), (50.0, 60.0)
    assert S.snap_to_pins([(10.001, 20.0), far], [a, b]) == [a, far, b]
    assert S.snap_to_pins([a, far], [a]) == [a, far]
