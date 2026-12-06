"""Rule from the measured hd_host_e V5.S.1-2-3 marker: a parent via on a core pin beside the core's own via of that net."""
import core_cut_keepout as K


def test_only_cuts_near_a_signal_pin_are_obstructions():
    got = K.cut_obs({"V5": [[200172, 272, 200196, 304], [100000, 100000, 100024, 100032]]}, {"M5": [(200172, 0, 200196, 315)]})
    assert got == {"V5": [(200172, 272, 200196, 304)]}


def test_splice_only_adds_to_obs(tmp_path):
    lef = tmp_path / "a.lef"
    lef.write_text("MACRO m\n  SIZE 1.000 BY 1.000 ;\n  PIN a\n    PORT\n      LAYER M5 ;\n        RECT 0.500 0.000 0.524 0.300 ;\n"
                   "    END\n  END a\n  PIN VDD\n    USE POWER ;\n    PORT\n      LAYER M5 ;\n        RECT 0.700 0.000 0.724 0.900 ;\n    END\n  END VDD\n"
                   "  OBS\n      LAYER M1 ;\n        RECT 0 0 1 1 ;\n  END\nEND m\n")
    W, H, pins, sig = K.lef_pins(lef)
    assert (W, H) == (1000, 1000) and sig == {"M5": [(500, 0, 524, 300)]} and len(pins["M5"]) == 2
    K.splice(lef, tmp_path / "b.lef", K.cut_obs({"V5": [[500, 272, 524, 304], [700, 500, 724, 532]]}, sig))
    new = (tmp_path / "b.lef").read_text()
    assert "LAYER V5 ;\n        RECT 0.500 0.272 0.524 0.304 ;" in new and "RECT 0.700 0.500" not in new
    assert all(ln in new for ln in lef.read_text().splitlines())


def test_cut_across_diagonal_bin_boundary():
    cuts = {"V4": [(970, 970, 1030, 1030)]}
    pins = {"M4": [(1060, 910, 1070, 925)]}
    assert K.cut_obs(cuts, pins) == cuts


def test_existing_obstructions_exclude_pins():
    lines = """PIN ck
    PORT
      LAYER V4 ;
      RECT 1 1 2 2 ;
    END
  END ck
  OBS
    LAYER V4 ;
    RECT MASK 1 0.002 0.003 0.026 0.027 ;
  END"""
    assert K.existing_cut_obs(lines.splitlines()) == {"V4": {(2, 3, 26, 27)}}


def test_form_preserves_prior_output_on_invalid_input_and_skips_existing_cuts(tmp_path):
    import pytest

    a, b, c = [tmp_path / (name + ".lef") for name in "abc"]
    a.write_text("MACRO m\n  OBS\n  END\nEND m\n")
    cut = {"V4": [(101, 202, 125, 226)]}
    assert K.splice(a, b, cut) == cut
    assert K.splice(b, c, cut) == {}
    previous = c.read_bytes()
    assert previous == b.read_bytes()
    a.write_text("MACRO m\nEND m\n")
    with pytest.raises(ValueError, match="no OBS"):
        K.splice(a, c, cut)
    assert c.read_bytes() == previous
    with pytest.raises(ValueError, match="separate derived view"):
        K.splice(b, b, cut)
    assert b.read_bytes() == previous
