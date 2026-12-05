import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("def_track_short", Path(__file__).with_name("def_track_short.py"))
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)

DEF = """NETS 4 ;
- clk ( a CLK ) + USE CLOCK
  + FIXED M2 ( 100 50 ) ( 400 * )
  NEW M3 ( 500 0 ) ( * 90 ) VIA23 ;
- d ( b D ) + USE SIGNAL
  + ROUTED M2 ( 350 50 ) ( 600 * )
  NEW M3 ( 500 90 ) ( * 200 ) ;
- e ( c D ) + USE SIGNAL
  + ROUTED M2 ( 100 86 ) ( 400 * )
  NEW M3 ( 500 150 ) ( * 100 ) ( 700 * ) ;
- f ( c D ) + USE SIGNAL
  + ROUTED M4 ( 10 10 ) ( 20 * ) RECT ( 0 0 5 0 ) ;
END NETS
"""


def test_same_track_overlaps_both_directions():
    seg, seen = M.scan(DEF.splitlines(True))
    got = M.overlaps(seg)
    pairs = {(k[0][0], k[1], k[2]) for k in got}
    assert seen == 4
    assert pairs == {("M2", "clk", "d"), ("M3", "d", "e")}     # abutting M3 ends (clk/d at y=90) are not an overlap
    assert {k[1:] for k in M.overlaps(seg, only={"clk"})} == {("clk", "d")}
