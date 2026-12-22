import datapin_fit as F

LEF = """MACRO m
  ORIGIN 0 0 ;
  SIZE 10 BY 20 ;
  PIN d[0]
    DIRECTION OUTPUT ;
    PORT
      LAYER M5 ;
        RECT 9.9 4.0 10.0 4.2 ;
    END
  END d[0]
END m
"""


def view():
    import abut_netlist as AN
    return next(iter(AN.lef_macros(LEF).values()))


def test_pin_name_and_overlap():
    assert F.pin_name("b", 1, 0) == "b" and F.pin_name("b", 4, 3) == "b[3]"
    a, b = ("M5", 0, 0, 10, 10), ("M5", 10, 5, 20, 8)
    assert F.overlap(a, b) and not F.overlap(a, ("M6", 10, 5, 20, 8)) and not F.overlap(a, ("M5", 11, 5, 20, 8))


def test_shapes_follow_orientation_and_origin():
    v = view()
    assert F.shapes_die(v, "d[0]", (0, 0), "R0") == [("M5", 9900, 4000, 10000, 4200)]
    assert F.shapes_die(v, "d[0]", (1000, 2000), "MX") == [("M5", 10900, 2000 + 20000 - 4200, 11000, 2000 + 20000 - 4000)]
    assert F.shapes_die(v, "d[0]", (0, 0), "MY") == [("M5", 0, 4000, 100, 4200)]
    assert F.shapes_die(v, "nope", (0, 0), "R0") is None


def test_abuts_gap_is_routed_not_open():
    class P:
        def __init__(s, gap):
            s.gap = gap

        def rect(s, part):
            return (0, 0, 10, 20) if part == "a" else (10 + s.gap, 0, 20 + s.gap, 20)

        def face_part(s, pid):
            return "a"
    pr = dict(id="p", face="E", src=dict(part="a"), dst=dict(part="b"))
    assert F.abuts(P(0), pr, 1) == (True, "E")
    assert F.abuts(P(5), pr, 1) == (False, "E")


# ---- run() gates (PR-REVIEW 12-22): unknown --types, port bits without a plan pin, 0 checked bits, face coordinate
import pytest
import schema as SC
import abut_netlist as AN


class StubPlan:
    def __init__(self, raw, path=None):
        self.types = {"T": dict(outline_um=[10.0, 20.0])}
        self.parts = {"a": dict(type="T", origin_um=[0.0, 0.0], orient="R0"),
                      "b": dict(type="T", origin_um=[10.0, 0.0], orient=ORI["b"])}
        self.ports = {"p": dict(id="p", face="E", src=dict(part="a", bus="d"), dst=dict(part="b", bus="d"), width=WIDTH[0])}
        self.pins = PINS[0]

    def rect(self, part):
        o = self.parts[part]["origin_um"]
        return (o[0], o[1], o[0] + 10.0, o[1] + 20.0)

    def face_part(self, pid):
        return "a"

    def port_pins(self, pid):
        return self.pins


ORI, WIDTH, PINS = {"b": "MY"}, [1], [[(0, "M5", 4.1)]]


def lef(pin_y="4.0 4.2"):
    y0, y1 = pin_y.split()
    return f"""MACRO T
  ORIGIN 0 0 ;
  SIZE 10 BY 20 ;
  PIN d
    DIRECTION OUTPUT ;
    PORT
      LAYER M5 ;
        RECT 9.9 {y0} 10.0 {y1} ;
    END
  END d
END T
"""


def go(monkeypatch, text=None, only=None, width=1, pins=None, orient="MY"):
    ORI["b"], WIDTH[0], PINS[0] = orient, width, pins if pins is not None else [(i, "M5", 4.1) for i in range(width)]
    monkeypatch.setattr(F.SC, "Plan", StubPlan)
    monkeypatch.setattr(F.SC, "load", lambda p: {})
    monkeypatch.setattr(F.SC, "port_pins_count", lambda pr: pr["width"])
    monkeypatch.setattr(F, "view_path", lambda vd, t: "x.lef")
    mac = AN.lef_macros(text or lef())
    monkeypatch.setattr(F, "load_view", lambda p: next(iter(mac.values())))
    return F.run("plan.json", "vd", only)


def test_clean_pair_has_bits_and_no_findings(monkeypatch):
    c = go(monkeypatch)["T"]["counts"]
    assert c["bits"] == 2 and c["abut_bits"] == 2 and not any(c.get(k) for k in "APLFTN")


def test_unknown_types_name_is_an_error(monkeypatch):
    with pytest.raises(SystemExit, match="not a placed type"):
        go(monkeypatch, only={"nope"})


def test_port_bit_without_plan_pin_is_counted(monkeypatch):
    c = go(monkeypatch, width=2, pins=[(0, "M5", 4.1)])["T"]["counts"]
    assert c.get("N") == 1   # one missing plan pin (bit 1), counted once for the type


def test_zero_checked_bits_is_not_a_pass(monkeypatch, tmp_path, capsys):
    # a type that no port of the plan reaches (nothing checked, nothing flagged) must not pass silently
    out = {"T": dict(view=dict(S=None), counts={}, p_by_face={}, examples={})}
    monkeypatch.setattr(F, "run", lambda *a, **k: out)
    assert F.main(["plan.json", "vd", str(tmp_path / "o.json")]) == 1 and "NOT-CHECKED(0 bits)" in capsys.readouterr().out


def test_pin_must_reach_the_face_line(monkeypatch):
    # the a-side pin ends 0.5 um short of the E face line x = 10 (10.0 -> 9.5)
    c = go(monkeypatch, text=lef().replace("RECT 9.9 4.0 10.0 4.2", "RECT 9.0 4.0 9.5 4.2"))["T"]["counts"]
    assert c.get("F", 0) >= 1
