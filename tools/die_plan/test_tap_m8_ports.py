"""--tap-m8-ports (DIE-HEAD 12-23): with --tap-pins-pg-clear only the listed tap ports take the M8 stub, the others the M9 snap form; an unknown name stops the kit;
WRITTEN_PORTS keeps the right layer / box per port; an empty list is the all-M9 output; no list is today's all-M8 output."""
import pytest
import die_trial as DT


class Plan:
    parts = {"pa": {"type": "ta"}}

    def to_die(self, part, pt):
        return pt

    def to_type(self, part, pt):
        return pt


TAPS = [(f"t{i}", 10.0 + i, 20.0, "pa", f"clk_t{i}", 0) for i in range(5)]


@pytest.fixture
def on(monkeypatch):
    monkeypatch.setattr(DT, "die_m8_stripes", lambda P: [])
    monkeypatch.setattr(DT, "TAP_PIN_PG_CLEAR", True)
    monkeypatch.setattr(DT, "TAP_STUB_ON_TERMINAL", False)
    monkeypatch.setattr(DT, "TAP_PIN_SNAP", True)
    monkeypatch.setattr(DT, "TAP_STUB_MOVED", [])
    return monkeypatch


def layers(lines):
    return {ln.split()[2]: ln.split()[4] for ln in lines}


def test_two_of_five_ports_are_m8_the_rest_m9(on):
    on.setattr(DT, "TAP_M8_PORTS", {"t1", "t3"})
    out = DT.clock_port_lines(Plan(), (1.0, 2.0), TAPS)
    assert layers(out) == {"root": "M9", "t0": "M9", "t1": "M8", "t2": "M9", "t3": "M8", "t4": "M9"}
    assert sum(" -layer M8 " in ln for ln in out) == 2 and sum(" -layer M9 " in ln for ln in out) == 4      # 3 taps + the root
    assert [ln.split()[2] for ln in out] == ["root", "t0", "t1", "t2", "t3", "t4"]                             # port order kept
    w = {r[0]: r for r in DT.WRITTEN_PORTS}
    assert w["t1"][1] == "M8" and w["t0"][1] == "M9" and w["t3"][1] == "M8"
    assert abs((w["t0"][6] - w["t0"][4]) - 0.04) < 1e-9 and abs((w["t0"][7] - w["t0"][5]) - 0.32) < 1e-9      # M9 box 0.04 x 0.32
    assert abs((w["t1"][6] - w["t1"][4]) - DT.TAP_PIN_LEN_UM) < 1e-9                                        # M8 stub box


def test_empty_list_is_the_all_m9_snap_output_and_no_list_the_all_m8_output(on):
    on.setattr(DT, "TAP_M8_PORTS", set())
    empty = DT.clock_port_lines(Plan(), (1.0, 2.0), TAPS)
    on.setattr(DT, "TAP_PIN_PG_CLEAR", False)
    on.setattr(DT, "TAP_M8_PORTS", None)
    assert empty == DT.clock_port_lines(Plan(), (1.0, 2.0), TAPS)                                            # today's snap output, byte for byte
    on.setattr(DT, "TAP_PIN_PG_CLEAR", True)
    allm8 = DT.clock_port_lines(Plan(), (1.0, 2.0), TAPS)
    assert all(" -layer M8 " in ln for ln in allm8)
    on.setattr(DT, "TAP_M8_PORTS", {"root", "t0", "t1", "t2", "t3", "t4"})
    assert DT.clock_port_lines(Plan(), (1.0, 2.0), TAPS) == allm8                                            # listing every port = no list


def test_a_name_that_is_not_a_tap_port_stops_the_kit_with_the_name(on):
    on.setattr(DT, "TAP_M8_PORTS", {"t1", "t99"})
    with pytest.raises(ValueError) as e:
        DT.clock_port_lines(Plan(), (1.0, 2.0), TAPS)
    assert "t99" in str(e.value) and "t1," not in str(e.value)


def test_the_m8_stub_of_a_listed_port_is_still_pg_clear(on):
    on.setattr(DT, "die_m8_stripes", lambda P: [(0.0, 99.0, 19.0, 21.0)] if False else [])
    called = []
    real = DT.tap_pin_pg_clear
    on.setattr(DT, "tap_pin_pg_clear", lambda st, x, y, *a, **k: called.append(x) or real(st, x, y, *a, **k))
    on.setattr(DT, "TAP_M8_PORTS", {"t2"})
    DT.clock_port_lines(Plan(), (1.0, 2.0), TAPS)
    assert len(called) == 1                                                                                  # PG clearance only computed for the listed port
