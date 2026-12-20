import json
import shutil
import subprocess

import pytest

import abstract_db_diff as D


LEF = """MACRO tiny
 SIZE 10 BY 10 ;
 PIN in
   PORT
     LAYER M1 ;
       RECT 0 0.48 0.04 0.52 ;
   END
 END in
 PIN out
   PORT
     LAYER M1 ;
       RECT 9.96 0.48 10 0.52 ;
   END
 END out
 OBS
   LAYER M1 ;
   RECT 0 0.48 10 0.52 ;
 END
END tiny
"""


@pytest.fixture
def lef(tmp_path):
    path = tmp_path / "part.lef"
    path.write_text(LEF)
    return path


@pytest.mark.parametrize("edit,expected", [
    (("10 BY", "9 BY"), "DIFF"),
    (("0.04", "0.03"), "DIFF"),
    ((" in", " wrong"), "DIFF"),
    (("0 0.48 10", "0.041 0.48 10"), "DIFF"),
    (("0 0.48 10", "0 0.48 4 0.52 ;\n RECT 4 0.48 10"), "MATCH"),
    (("0 0.48 10", "0 0.40 10"), "MATCH"),
])
def test_compare(lef, edit, expected):
    actual = D.parse(lef, "tiny")
    lef.write_text(LEF.replace(*edit))
    assert D.compare(actual, D.parse(lef, "tiny"))["status"] == expected


@pytest.mark.parametrize("old,new", [
    ("RECT", "POLYGON"), ("10 BY", "10.0001 BY"), ("MACRO tiny", "MACRO wrong"),
    ("END tiny", ""), ("SIZE", "ORIGIN 1 0 ;\n SIZE"), ("RECT 0 0.48 0.04 0.52 ;", ""),
])
def test_bad_input(lef, old, new):
    lef.write_text(LEF.replace(old, new))
    with pytest.raises(ValueError):
        D.parse(lef, "tiny")


def test_stale(lef):
    assert D.main(["--odb", str(lef), "--sha256", "0"*64, "--lef", str(lef), "--design", "tiny"]) == 2


@pytest.mark.skipif(not shutil.which("openroad"), reason="requires OpenROAD")
def test_real_export(tmp_path, lef, capfd):
    (tmp_path / "tech.lef").write_text("""VERSION 5.8 ;
UNITS
  DATABASE MICRONS 1000 ;
END UNITS
LAYER M1
 TYPE ROUTING ;
 DIRECTION HORIZONTAL ;
 PITCH 0.1 ;
 WIDTH 0.04 ;
END M1
END LIBRARY
""")
    design = """VERSION 5.8 ;
DESIGN tiny ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 10000 10000 ) ;
PINS 2 ;
- in + NET data + DIRECTION INPUT + USE SIGNAL + LAYER M1 ( -20 -20 ) ( 20 20 ) + FIXED ( 20 500 ) N ;
- out + NET data + DIRECTION OUTPUT + USE SIGNAL + LAYER M1 ( -20 -20 ) ( 20 20 ) + FIXED ( 9980 500 ) N ;
END PINS
NETS 1 ;
- data ( PIN in ) ( PIN out ) + ROUTED M1 ( 20 500 ) ( 9980 * ) ;
END NETS
END DESIGN
"""
    (tmp_path / "mk.tcl").write_text("read_lef tech.lef\nread_def tiny.def\nwrite_db tiny.odb\n")
    db = tmp_path / "tiny.odb"
    for routed in (True, False):
        (tmp_path / "tiny.def").write_text(design if routed else design.replace(
            "+ ROUTED M1 ( 20 500 ) ( 9980 * )", ""))
        subprocess.run(["openroad", "-no_init", "-no_splash", "-exit", "mk.tcl"], cwd=tmp_path, check=True)
        args = ["--odb", str(db), "--sha256", D.digest(db), "--design", "tiny", "--lef", str(lef)]
        if routed:
            stale = args.copy()
            stale[3] = "0" * 64
            assert D.main(stale) == 2
            assert D.main(args) == 0
            capfd.readouterr()
            lef.write_text(LEF.replace("0 0.48 10", "0.041 0.48 10"))
            assert D.main(args) == 1
            assert json.loads(capfd.readouterr().out)["uncovered"]["M1"]["examples_nm"] == [[40, 480, 41, 520]]
        else:
            assert D.main(args) == 2
