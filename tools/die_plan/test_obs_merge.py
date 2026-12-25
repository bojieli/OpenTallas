import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import obs_merge as M  # noqa: E402

PIN = "  PIN a\n    PORT\n      LAYER M4 ;\n        RECT 0 1 2 3 ;\n    END\n  END a\n"


def lef(pin=PIN, obs=""):
    o = ("  OBS\n" + obs + "  END\n") if obs is not None else ""
    return "MACRO cx\n  CLASS BLOCK ;\n  SIZE 10 BY 5 ;\n" + pin + o + "END cx\nEND LIBRARY\n"


def run(tmp_path, kit, ref, *extra):
    (tmp_path / "k.lef").write_text(kit)
    (tmp_path / "r.lef").write_text(ref)
    rc = M.main(["--kit-lef", str(tmp_path / "k.lef"), "--ref-lef", str(tmp_path / "r.lef"), "--out", str(tmp_path / "o.lef"), *extra])
    return rc, (tmp_path / "o.lef").read_text() if (tmp_path / "o.lef").exists() else None


def test_missing_cuts_are_appended_pins_untouched(tmp_path, capsys):
    ref = lef(obs="    LAYER V3 ;\n      RECT 1 1 1.1 1.1 ;\n      RECT 2 2 2.1 2.1 ;\n    LAYER V4 ;\n      RECT 3 3 3.1 3.1 ;\n")
    kit = lef(pin=PIN.replace("0 1 2 3", "0 1 2 2.5"), obs="    LAYER V3 ;\n      RECT 1 1 1.1 1.1 ;\n")      # clipped pin, one cut already there
    rc, out = run(tmp_path, kit, ref)
    assert rc == 0 and "added 2 rects on V3:1,V4:1" in capsys.readouterr().out
    assert "RECT 0 1 2 2.5" in out and out.count("RECT 1 1 1.1 1.1") == 1 and "RECT 2 2 2.1 2.1" in out and "LAYER V4" in out
    assert out.index("RECT 3 3 3.1 3.1") < out.index("END cx")


def test_nothing_to_add_exit_1_and_byte_copy(tmp_path):
    ref = lef(obs="    LAYER V3 ;\n      RECT 1 1 1.1 1.1 ;\n")
    rc, out = run(tmp_path, ref, ref)
    assert rc == 1 and out == ref


def test_kit_without_obs_gets_an_obs_section(tmp_path):
    ref = lef(obs="    LAYER V3 ;\n      RECT 1 1 1.1 1.1 ;\n")
    rc, out = run(tmp_path, lef(obs=None), ref)
    assert rc == 0 and out.count("  OBS\n") == 1 and out.index("OBS") < out.index("END cx")


def test_size_or_macro_difference_is_refused_and_layer_filter_works(tmp_path):
    ref = lef(obs="    LAYER V3 ;\n      RECT 1 1 1.1 1.1 ;\n    LAYER V4 ;\n      RECT 3 3 3.1 3.1 ;\n")
    rc, out = run(tmp_path, lef(obs="").replace("10 BY 5", "10 BY 6"), ref)
    assert rc == 2 and out is None
    rc, out = run(tmp_path, lef(obs=""), ref, "--layers", "V4")
    assert rc == 0 and "LAYER V4" in out and "LAYER V3" not in out
