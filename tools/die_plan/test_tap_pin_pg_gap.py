"""--tap-pin-pg-gap-um (DIE-QC2 12-24): with --tap-pins-pg-clear the tap stub keeps GAP um (not the 0.16 um 5-track clock footprint) from the die M8 PG
stripes.  Off (default None): every position and every written line is byte-identical to the 0.16 um form.  The hard M8 rule is the 0.04 um spacing;
the range of the switch is [0.04, 0.16].  Each test runs the changed lines (tap_pin_pg_clear gap=None branch, clock_port_lines, the kit CLI wiring)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_trial as D  # noqa: E402


class P:
    W, H = 200.0, 100.0
    layers = {"M8": {"dir": "H"}, "M9": {"dir": "V"}}
    die = {"pg": {"grid": [{"layer": "M8", "width_um": 0.48, "pitch_um": 4.32, "offset_um": 2.16, "nets": ["VDD", "VSS"]},
                           {"layer": "M9", "width_um": 12.96, "pitch_um": 34.56, "offset_um": 17.28, "nets": ["VDD", "VSS"]}]}}


@pytest.fixture(autouse=True)
def _restore():
    old = (D.TAP_PIN_PG_GAP_OVERRIDE, D.TAP_PIN_PG_CLEAR)
    yield
    D.TAP_PIN_PG_GAP_OVERRIDE, D.TAP_PIN_PG_CLEAR = old


def edge_gap(stripes, x, y):
    """smallest edge-to-edge distance of the 0.32 x 0.08 stub at (x, y) to a stripe spanning its x range"""
    return min(max(a - (y + 0.04), (y - 0.04) - b) for a, b, p, q in stripes if p < x + 0.16 and q > x - 0.16)


def test_default_is_none_and_identical_to_the_footprint_gap():
    assert D.TAP_PIN_PG_GAP_OVERRIDE is None
    s = D.die_m8_stripes(P)
    for px in (12.0, 150.0):
        for k in range(0, 700):
            y = 0.5 + 0.0731 * k
            assert D.tap_pin_pg_clear(s, px, y) == D.tap_pin_pg_clear(s, px, y, gap=D.TAP_PIN_PG_GAP_UM)
    assert D.TAP_PIN_PG_GAP_UM == pytest.approx(0.16)


def test_default_lines_byte_identical_to_the_explicit_footprint_gap():
    ports = [("t_a__clk", 20.0, 2.16, "a", "clk", 1), ("t_b__clk_t1", 33.3, 6.48, "b", "clk_t1", 1), ("t_c__clk", 90.0, 11.0, "c", "clk", 1)]
    D.TAP_PIN_PG_CLEAR = True
    off = D.clock_port_lines(P, (1.0, 3.0), ports)
    D.TAP_PIN_PG_GAP_OVERRIDE = D.TAP_PIN_PG_GAP_UM            # the explicit 0.16 value must give the same lines as None
    explicit = D.clock_port_lines(P, (1.0, 3.0), ports)
    assert off == explicit
    assert "{20.040 1.720}" in off[1] or "{19.960 1.720}" in off[1]


def test_switch_moves_the_stub_nearer_the_rail_with_the_requested_gap():
    s = D.die_m8_stripes(P)
    x = 12.0
    assert D.tap_pin_pg_clear(s, x, 2.16) == (x, 1.72)          # 0.16 um: 0.44 um from the rail centre
    D.TAP_PIN_PG_GAP_OVERRIDE = 0.08
    xs, ys = D.tap_pin_pg_clear(s, x, 2.16)
    assert xs == x and ys == 1.80                              # 0.08 um edge gap: 0.36 um from the rail centre, closer to the 0.768 um pin
    assert edge_gap(s, xs, ys) >= 0.08 - 1e-9
    D.TAP_PIN_PG_GAP_OVERRIDE = 0.04
    xs, ys = D.tap_pin_pg_clear(s, x, 2.16)
    assert ys == 1.80 and edge_gap(s, xs, ys) >= 0.04 - 1e-9     # the 0.08 um track grid has no stop between 0.04 and 0.08
    D.TAP_PIN_PG_GAP_OVERRIDE = 0.12
    assert D.tap_pin_pg_clear(s, x, 2.16)[1] == 1.72           # 0.12 needs the next track out (edge gap 0.16)


def test_switch_never_violates_the_hard_m8_spacing_or_its_own_gap():
    s = D.die_m8_stripes(P)
    for g in (0.04, 0.06, 0.08, 0.10, 0.12, 0.16):
        D.TAP_PIN_PG_GAP_OVERRIDE = g
        for px in (12.0, 150.0):
            for k in range(0, 500):
                x, y = D.tap_pin_pg_clear(s, px, 0.3 + 0.0913 * k)
                assert edge_gap(s, x, y) >= max(g, 0.04) - 1e-9


def test_explicit_gap_argument_beats_the_switch():
    s = D.die_m8_stripes(P)
    D.TAP_PIN_PG_GAP_OVERRIDE = 0.04
    assert D.tap_pin_pg_clear(s, 12.0, 2.16, gap=0.16) == (12.0, 1.72)


def test_clock_port_lines_use_the_switch_and_only_the_y_changes():
    ports = [("t_a__clk", 20.0, 2.16, "a", "clk", 1), ("t_b__clk", 20.0, 3.0, "b", "clk", 1)]
    D.TAP_PIN_PG_CLEAR = True
    off = D.clock_port_lines(P, (1.0, 3.0), ports)
    D.TAP_PIN_PG_GAP_OVERRIDE = 0.08
    on = D.clock_port_lines(P, (1.0, 3.0), ports)
    assert on != off and on[2] == off[2]                       # the already clear port is unchanged
    assert on[1] != off[1] and ("{20.040 1.800}" in on[1] or "{19.960 1.800}" in on[1])
    assert off[1].split("-pin_size")[1] == on[1].split("-pin_size")[1]       # same stub size: the 0.32 x 0.08 stub


def _kit(tmp_path, *extra):
    return D.main(["kit", str(tmp_path / "nonexistent_plan.json"), "--out", str(tmp_path / "o"), *extra])


def test_cli_needs_tap_pins_pg_clear(tmp_path, capsys):
    with pytest.raises(SystemExit) as e:
        _kit(tmp_path, "--tap-pin-pg-gap-um", "0.08")
    assert e.value.code == 2 and "--tap-pin-pg-gap-um needs --tap-pins-pg-clear" in capsys.readouterr().err


@pytest.mark.parametrize("v", ["0.03", "0.0", "0.17", "1.0"])
def test_cli_range_is_the_hard_rule_to_the_footprint(tmp_path, capsys, v):
    with pytest.raises(SystemExit) as e:
        _kit(tmp_path, "--tap-pins-pg-clear", "--tap-pin-pg-gap-um", v)
    assert e.value.code == 2 and "--tap-pin-pg-gap-um must lie in" in capsys.readouterr().err


@pytest.mark.parametrize("v, want", [("0.04", 0.04), ("0.08", 0.08), ("0.16", 0.16)])
def test_cli_sets_the_global_and_default_leaves_it_none(tmp_path, v, want):
    with pytest.raises(Exception) as e:                          # the plan does not exist: the kit stops after the globals are set
        _kit(tmp_path, "--tap-pins-pg-clear", "--tap-pin-pg-gap-um", v)
    assert not isinstance(e.value, SystemExit) or e.value.code != 2
    assert D.TAP_PIN_PG_GAP_OVERRIDE == want
    D.TAP_PIN_PG_GAP_OVERRIDE = 0.123
    with pytest.raises(Exception):
        _kit(tmp_path, "--tap-pins-pg-clear")
    assert D.TAP_PIN_PG_GAP_OVERRIDE is None                     # no switch: the global is reset to None, not left at an earlier value


def test_flag_listed_in_help():
    import subprocess
    out = subprocess.run([sys.executable, "-I", str(Path(D.__file__)), "kit", "--help"], capture_output=True, text=True).stdout
    assert "--tap-pin-pg-gap-um" in out
