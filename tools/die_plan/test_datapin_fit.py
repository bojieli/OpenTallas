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
