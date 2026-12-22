"""R23 L3: OLD-STACK is derived from the routed DEF, not typed."""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import layers_measured as L  # noqa: E402


def run(text):
    return L.parse_awk(subprocess.run(["awk", L.AWK], input=text, capture_output=True, text=True, check=True).stdout)


DEF = """UNITS DISTANCE MICRONS 1000 ;
TRACKS X 40 DO 10 STEP %d LAYER M10 ;
SPECIALNETS 1 ;
- VDD + ROUTED M13 720 ( 0 0 ) ( 0 9 ) ;
END SPECIALNETS
NETS 1 ;
- a ( u0 A ) + ROUTED M2 ( 0 0 ) ( 0 9 )
  NEW %s ( 0 9 ) ( 9 9 ) ;
END NETS
"""


def test_measured_from_signal_nets_only():
    assert run(DEF % (80, "M10")) == (10, 80, 0)
    assert L.classify(10, 80, 0) and L.classify(12, 124, 124) and not L.classify(9, 80, 80)
    # OWNER 12-22: stack13 wire on M10 / M11 at 124 nm is the current stack (counts in NET without an exception row); M9 and below never; M12+ and off-pitch stay
    assert not L.classify(10, 124, 0) and not L.classify(11, 124, 124) and L.classify(11, 124, 0) and not L.classify(9, 124, 124) and not L.classify(8, 0, 0)
    assert L.classify(12, 124, 124) and L.classify(13, 124, 124) and L.classify(11, 124, 80) and L.classify(10, 80, 0)


def test_a_def_without_routed_nets_is_not_measured():
    assert run("UNITS DISTANCE MICRONS 1000 ;\nNETS 0 ;\nEND NETS\n") is None
