"""real_view: die header and pin names, real signal / supply metal, nothing invented."""
import real_view as V

DIE = """VERSION 5.8 ;
MACRO m
  CLASS BLOCK ;
  ORIGIN 0 0 ;
  SIZE 20.0000 BY 20.0000 ;
  PIN a
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M7 ;
        RECT 4.0000 0.0000 4.0800 0.4000 ;
    END
  END a
  PIN gone
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M7 ;
        RECT 9.0000 0.0000 9.0800 0.4000 ;
    END
  END gone
  PIN VDD
    DIRECTION INOUT ;
    USE POWER ;
    PORT
      LAYER M7 ;
        RECT 4.0000 0.0000 4.2000 20.0000 ;
    END
  END VDD
  PIN VSS
    DIRECTION INOUT ;
    USE GROUND ;
    PORT
      LAYER M7 ;
        RECT 4.3680 0.0000 4.6560 20.0000 ;
    END
  END VSS
  OBS
    LAYER M1 ;
      RECT 0 0 20 20 ;
  END
END m
END LIBRARY
"""
RAW = """VERSION 5.8 ;
MACRO block_design
  FOREIGN block_design 0 0 ;
  CLASS BLOCK ;
  SIZE 20 BY 20 ;
  PIN a
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M7 ;
        RECT  4.0 0.0 4.08 0.4 ;
    END
  END a
  PIN spare
    DIRECTION OUTPUT ;
    USE SIGNAL ;
    PORT
      LAYER M5 ;
        RECT  1 1 1.2 1.4 ;
    END
  END spare
  PIN VSS
    DIRECTION INOUT ;
    USE GROUND ;
    PORT
      LAYER M7 ;
        RECT  4.368 0 4.656 20 ;
    END
  END VSS
  OBS
    LAYER M1 ;
      RECT  0 0 1 1 ;
    LAYER M7 ;
      RECT  4.0 0.3 4.08 0.9 ;
      RECT  8 8 9 9 ;
  END
END block_design
END LIBRARY
"""
PG = {"VDD": [[12000, 4311, 12288, 15689]], "VSS": [[4368, 4311, 4656, 15689]]}


def run(tmp_path):
    (tmp_path / "d.lef").write_text(DIE)
    (tmp_path / "r.lef").write_text(RAW)
    r = V.compose(tmp_path / "r.lef", tmp_path / "d.lef", PG, "m", tmp_path / "o.lef")
    return r, (tmp_path / "o.lef").read_text(), tmp_path


def test_header_supply_and_names(tmp_path):
    r, out, d = run(tmp_path)
    assert "MACRO m\n  CLASS BLOCK ;\n  ORIGIN 0 0 ;\n  SIZE 20.0000 BY 20.0000 ;" in out
    assert V.check(d / "o.lef", d / "d.lef", PG, "m") == dict(macro_ok=True, supply_equals_pg=True,
                                                             no_foreign_pin_name=True, signal_on_supply_reread=0)
    assert r["outline_equal"] and r["raw_pg_port_rects_not_special_wire"] == 1


def test_missing_pin_listed_extra_pin_is_obs_stub_moves(tmp_path):
    r, out, _ = run(tmp_path)
    assert r["lists"]["missing"] == ["gone"] and "PIN gone" not in out
    assert r["lists"]["extra"] == ["spare"] and "PIN spare" not in out
    obs = out.split("  OBS\n")[1]
    assert "RECT 1 1 1.2 1.4 ;" in obs                      # the extra pin's metal stays
    assert r["stub_rects_moved"] == 1 and "RECT 4 0.3 4.08 0.9 ;" not in obs
    assert r["pins_exact"] == 1 and r["pins_die_rect_not_in_port"] == 0


def test_signal_on_supply_is_reported(tmp_path):
    (tmp_path / "d.lef").write_text(DIE)
    (tmp_path / "r.lef").write_text(RAW)
    bad = dict(PG, VSS=[[4050, 0, 4300, 2000]])
    r = V.compose(tmp_path / "r.lef", tmp_path / "d.lef", bad, "m", tmp_path / "o.lef")
    assert r["signal_on_supply"] == 1 and r["die_pin_rect_on_supply"] == 1


def test_gate_fails_closed_on_swap_and_phase(tmp_path):
    def lef(vdd, vss):
        pins = "".join(f"  PIN {n}\n    USE {u} ;\n    PORT\n      LAYER M7 ;\n        RECT {x} 0 {x + 0.288:.3f} 20 ;\n"
                       f"    END\n  END {n}\n" for n, u, x in (("VDD", "POWER", vdd), ("VSS", "GROUND", vss)))
        path = tmp_path / f"{vdd}_{vss}.lef"
        path.write_text(f"MACRO m\n  SIZE 20 BY 20 ;\n{pins}END m\n")
        return path
    real = lef(4.368, 3.984)
    assert V.gate(lef(4.368, 3.984), real)["ok"]
    assert V.gate(lef(3.984, 4.368), real) == dict(same_net=0, other_net=2, no_real_metal=0, ok=False)
    assert V.gate(lef(8.688, 8.304), real) == dict(same_net=0, other_net=0, no_real_metal=2, ok=False)


def test_area_shape_over_a_pin_stays_obs(tmp_path):
    (tmp_path / "d.lef").write_text(DIE)
    (tmp_path / "r.lef").write_text(RAW.replace("RECT  4.0 0.3 4.08 0.9 ;", "RECT  3.0 0.3 6.0 2.3 ;"))
    r = V.compose(tmp_path / "r.lef", tmp_path / "d.lef", PG, "m", tmp_path / "o.lef")
    assert r["stub_rects_moved"] == 0 and r["wide_shapes_kept_obs"] == 1
    assert "RECT 3 0.3 6 2.3 ;" in (tmp_path / "o.lef").read_text().split("  OBS\n")[1]
