"""CFG7-CLK 12-08: a merged obstruction block touching an interior pin is not that pin's metal."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abstract_pin_stub as A  # noqa: E402

LEF = """MACRO m
  PIN VDD
    USE POWER ;
    PORT
      LAYER M5 ;
        RECT  15.156 4.0 15.276 29.9 ;
    END
  END VDD
  PIN clk
    USE CLOCK ;
    PORT
      LAYER M5 ;
        RECT  15.108 30 15.156 30.48 ;
    END
  END clk
  PIN a
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT  0 18.96 0.084 18.984 ;
    END
  END a
  OBS
    LAYER M4 ;
      RECT  0.06 18.96 8.237 18.984 ;
    LAYER M5 ;
      RECT  4.464 29.365 15.96 30.899 ;
  END
END m
"""


def run(text):
    head, obs = A.split_lef(text)
    pins = A.pin_rects(head)[0]
    return A.move_stubs(head, obs, pins)


def test_blanket_stays_an_obstruction_and_is_opened_around_the_pin():
    head, obs, moved = run(LEF)
    assert "clk" not in moved and "4.464 29.365 15.96 30.899" not in head
    rects = [tuple(map(float, ln.split()[1:5])) for ln in obs.split("LAYER M5 ;")[1].split("\n") if ln.strip().startswith("RECT")]
    assert rects and not any(A._ov(r, (15.108, 30.0, 15.156, 30.48)) for r in rects)


def test_a_wire_shaped_stub_still_moves_into_its_pin():
    _head, _obs, moved = run(LEF)
    assert [layer for layer, _r in moved["a"]] == ["M4"]


def test_an_exported_view_is_repaired():
    bad = LEF.replace("""        RECT  15.108 30 15.156 30.48 ;
    END
  END clk""", """        RECT  15.108 30 15.156 30.48 ;
    END
    PORT
      LAYER M5 ;
        RECT  4.464 29.365 15.96 30.899 ;
    END
  END clk""")
    assert A.pin_supply_overlaps(bad)
    new, done = A.demote_blankets(bad)
    assert [d[0] for d in done] == ["clk"] and not A.pin_supply_overlaps(new)
    assert [r[1:] for r in A.pin_rects(A.split_lef(new)[0])[0]["clk"]] == [(15.108, 30.0, 15.156, 30.48)]
    assert A.demote_blankets(new)[1] == []
