"""tap stub on the block's own terminal: a stub that misses the M7 terminal moves onto it, a touching one stays, PG clearance holds"""
import die_trial as DT


class P:
    def to_die(self, part, pt):
        return (pt[0] + 10.0, pt[1] + 20.0)             # type frame -> die: a pure shift


def lef(tmp_path, rect=(0.100, 0.000, 0.132, 0.768), layer="M7"):
    f = tmp_path / "m.lef"
    f.write_text("MACRO m\n  PIN clk_t3\n    PORT\n      LAYER %s ;\n        RECT %s ;\n    END\n  END clk_t3\n  OBS\n  END\nEND m\n"
                 % (layer, " ".join(f"{v:.3f}" for v in rect)))
    return str(f)


def overlaps(x, y, r, w=DT.TAP_PIN_W_UM, n=DT.TAP_PIN_LEN_UM):
    return x - n / 2 < r[2] and x + n / 2 > r[0] and y - w / 2 < r[3] and y + w / 2 > r[1]


def test_stub_above_the_terminal_end_moves_onto_it(tmp_path):
    f = lef(tmp_path)
    r = (10.100, 20.0, 10.132, 20.768)                  # the terminal in die coordinates
    x, y = 10.116, 20.768 + 0.1                         # plan tap just above the terminal's end (gap like the START 140)
    sx, sy = DT.tap_pin_pg_clear([], DT.snap_track(x), y)
    assert not overlaps(sx, sy, r)                      # the old stub misses
    nx, ny = DT.stub_on_terminal(P(), [], "p", "clk_t3", x, y, f)
    assert overlaps(nx, ny, r)
    assert abs((ny - 0.04) / 0.08 - round((ny - 0.04) / 0.08)) < 1e-6      # still on an M8 track


def test_touching_stub_stays_and_pg_clearance_holds(tmp_path):
    f = lef(tmp_path)
    x, y = 10.116, 20.40
    assert DT.stub_on_terminal(P(), [], "p", "clk_t3", x, y, f) == DT.tap_pin_pg_clear([], DT.snap_track(x), y)
    stripes = [(20.30, 20.42, 0.0, 99.0)]               # an M8 PG stripe across the terminal's middle (a, b = y range, p, q = x range)
    nx, ny = DT.stub_on_terminal(P(), stripes, "p", "clk_t3", 10.116, 20.768 + 0.1, f)
    assert ny - DT.TAP_PIN_W_UM / 2 - DT.TAP_PIN_PG_GAP_UM >= 20.42 - 1e-9 or ny + DT.TAP_PIN_W_UM / 2 + DT.TAP_PIN_PG_GAP_UM <= 20.30 + 1e-9
    assert overlaps(nx, ny, (10.100, 20.0, 10.132, 20.768))


def test_no_pg_clear_track_on_the_terminal_raises(tmp_path):
    import pytest
    f = lef(tmp_path)
    with pytest.raises(ValueError):
        DT.stub_on_terminal(P(), [(19.0, 21.0, 0.0, 99.0)], "p", "clk_t3", 10.116, 20.868, f)


def test_stub_beside_the_terminal_in_x_moves_in_x_too(tmp_path):
    f = lef(tmp_path)
    r = (10.100, 20.0, 10.132, 20.768)
    x, y = 10.116 + 0.5, 20.4                           # plan tap 0.5 um right of the terminal (stub 0.32 long cannot reach)
    assert not overlaps(*DT.tap_pin_pg_clear([], DT.snap_track(x), y), r)
    nx, ny = DT.stub_on_terminal(P(), [], "p", "clk_t3", x, y, f)
    assert overlaps(nx, ny, r)
