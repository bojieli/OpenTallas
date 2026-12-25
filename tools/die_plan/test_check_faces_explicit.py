"""COL-PLAN 12-05: a port with declared per-pin coordinates (PIN-NORM pin_um) is not judged by the spread-pin track estimate."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check as C  # noqa: E402
import schema as S  # noqa: E402

LAYERS = {L["name"]: L for L in S.ASAP7_LAYERS}


class R:
    def __init__(self):
        self.errs = []

    def err(self, check, msg, **kw):
        self.errs.append((check, msg))


class P:
    """the part of schema.Plan check_faces reads"""
    budgets = dict(S.DEFAULT_BUDGETS)
    layers = LAYERS
    parts = {"w0": {"type": "T"}}

    def __init__(self, port, bus_pin_um=None):
        self.ports = {port["id"]: port}
        self._pin_um = bus_pin_um

    def ptype(self, part):
        return {}

    def type_face(self, part, df):
        return df

    def port_pg_free(self, pr):
        return True

    def type_pin_um(self, tn, bus):
        return self._pin_um if (tn, bus) == ("T", "a") else None


def port(**kw):
    # 28 M4 pins on the envelope of 28 neighbouring-but-one tracks would be 0.5; a 1.2-um envelope holds 25 tracks: 28 / 25 > 0.6
    d = dict(id="p_a", kind="data", width=28, layers=["M4"], face="E", window_um=[10.008, 11.208],
             src={"part": "@die", "bus": "a"}, dst={"part": "w0", "bus": "a"})
    d.update(kw)
    return d


def faces(p):
    r = R()
    C.check_faces(p, r, {})
    return [m for c, m in r.errs if c == "faces"]


def test_spread_port_keeps_the_track_estimate():
    e = faces(P(port()))
    assert len(e) == 1 and "pins on" in e[0] and "> 0.6" in e[0]


def test_port_pin_um_is_exempt():
    assert faces(P(port(pin_um=[10.008 + 0.048 * i for i in range(28)]))) == []


def test_type_bus_pin_um_is_exempt():
    assert faces(P(port(), bus_pin_um=[1.0])) == []
    assert C.explicit_pins(P(port(), bus_pin_um=[1.0]), port()) is True
    assert C.explicit_pins(P(port()), port()) is False


def test_die_end_and_unknown_part_do_not_raise():
    pr = port(src={"part": "@die", "bus": "a"}, dst={"part": "gone", "bus": "a"})
    assert C.explicit_pins(P(pr), pr) is False
