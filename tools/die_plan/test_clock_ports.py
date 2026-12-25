import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_trial as D  # noqa: E402


class P:
    W, H = 200.0, 100.0
    layers = {"M8": {"dir": "H"}, "M9": {"dir": "V"}}
    die = {"pg": {"grid": [{"layer": "M8", "width_um": 0.48, "pitch_um": 4.32, "offset_um": 2.16,
                            "nets": ["VDD", "VSS"]},
                           {"layer": "M9", "width_um": 12.96, "pitch_um": 34.56, "offset_um": 17.28,
                            "nets": ["VDD", "VSS"]}],
                  # a plan domain has nets and an M8 + M9 row (schema; die_m8_stripes now takes the pdngen model of the real PDN)
                  "domains": [{"rect_um": [100.0, 50.0, 200.0, 100.0], "nets": ["VDDPHY", "VSS"],
                               "grid": [{"layer": "M8", "width_um": 1.92, "pitch_um": 8.64, "offset_um": 4.32,
                                         "nets": ["VDDPHY", "VSS"]},
                                        {"layer": "M9", "width_um": 1.92, "pitch_um": 8.64, "offset_um": 4.32,
                                         "nets": ["VDDPHY", "VSS"]}]}]}}


def clear(stripes, x, y):
    return all(not (p < x + 0.16 and q > x - 0.16) or y + 0.04 + 0.16 <= a + 1e-9 or y - 0.04 - 0.16 >= b - 1e-9
               for a, b, p, q in stripes)


def test_port_moves_off_the_m8_stripe_to_the_nearest_track():
    s = D.die_m8_stripes(P)
    for wanted in (2.16, 2.40, 2.50, 3.0, 54.32, 55.0):
        for px in (12.0, 150.0):
            x, y = D.tap_pin_pg_clear(s, px, wanted)
            assert x == px and clear(s, x, y) and abs((y - 0.04) / 0.08 - round((y - 0.04) / 0.08)) < 1e-6
            assert not any(clear(s, px, c) and abs(c - wanted) < abs(y - wanted) - 1e-6
                           for c in (0.04 + 0.08 * k for k in range(1200)))
    assert D.tap_pin_pg_clear(s, 12.0, 3.0) == (12.0, 3.0)          # already clear: only snapped


def test_legacy_lines_unchanged_and_pg_clear_form_on_m8():
    ports = [("t_a__clk", 20.0, 2.16, "a", "clk", 1)]
    old = D.clock_port_lines(P, (1.0, 2.0), ports)
    assert old == ["place_pin -pin_name root -layer M9 -location {1.000 2.000} -pin_size {0.04 0.32}",
                   "place_pin -pin_name t_a__clk -layer M9 -location {20.000 2.160} -pin_size {0.04 0.32}"]
    D.TAP_PIN_PG_CLEAR = True
    try:
        new = D.clock_port_lines(P, (1.0, 3.0), ports)
    finally:
        D.TAP_PIN_PG_CLEAR = False
    assert all("-layer M8 " in ln and "-pin_size {0.32 0.08}" in ln for ln in new)
    assert "{20.040 1.720}" in new[1] or "{19.960 1.720}" in new[1]     # below the rail centred at 2.16
