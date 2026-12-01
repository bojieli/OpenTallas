"""view_probe: DEF with the macro at the kit track phase and one die-edge port + net per signal pin."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import view_probe as VP  # noqa: E402

LEF = """VERSION 5.8 ;
MACRO core
  CLASS BLOCK ;
  SIZE 10 BY 10 ;
  PIN a[0]
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT  0 5.000 0.084 5.024 ;
    END
  END a[0]
  PIN VDD
    DIRECTION INOUT ;
    USE POWER ;
    PORT
      LAYER M5 ;
        RECT  1 0 1.1 10 ;
    END
  END VDD
END core
"""


def test_probe_def(tmp_path):
    p = tmp_path / "core.lef"
    p.write_text(LEF)
    assert VP.gen(str(p), str(tmp_path / "o"), 100.0, 200.0) == ("core", 1)
    d = (tmp_path / "o" / "vp.def").read_text()
    x = int(d.split("- u0 core + FIXED ( ")[1].split()[0])
    assert x % 8640 == 100000 % 8640
    assert "PINS 1 ;" in d and "- p0 ( PIN p0 ) ( u0 a[0] )" in d and "VDD" not in d
    assert (tmp_path / "o" / "run.tcl").is_file()
