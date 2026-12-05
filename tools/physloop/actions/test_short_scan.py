"""short_scan.py: DEF wire geometry and the different-net overlap rule (DRC-INTEG 12-05)"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import short_scan as S

W = {("M2", None): 18, ("M3", None): 18, ("M2", "wide"): 36, ("M3", "wide"): 36}
VIAS = {"VIA23": ([("M2", (-14, -9, 14, 9)), ("V2", (-9, -9, 9, 9)), ("M3", (-9, -14, 9, 14))], ("M2", "M3"))}


def parse(text):
    return [S.wire_shapes(t, lambda l, r: W[(l, r)], lambda n: VIAS[n]) for t in S.net_statements(text.splitlines())]


def test_segments_vias_patches_and_rules():
    (a, sa), (b, sb) = parse("""NETS 2 ;
    - a ( u1 Y ) ( u2 A ) + USE SIGNAL
      + ROUTED M2 ( 100 200 ) ( 500 * ) VIA23 ( * 600 ) NEW M2 ( 100 200 ) RECT ( -5 -9 40 9 ) ;
    - b ( u3 Y ) + NONDEFAULTRULE wide
      + FIXED M3 ( 0 0 0 ) ( 0 100 0 ) NEW M3 TAPER ( 50 0 ) ( 50 100 ) ;
END NETS""")
    assert a == "a" and ("M2", (91, 191, 509, 209)) in sa and ("M2", (95, 191, 140, 209)) in sa
    assert ("M3", (491, 191, 509, 609)) in sa and ("V2", (491, 191, 509, 209)) in sa
    assert b == "b" and ("M3", (-18, 0, 18, 100)) in sb and ("M3", (41, -9, 59, 109)) in sb


def test_only_positive_overlap_of_different_nets_is_a_short():
    pairs, ex = S.overlaps([(0, 0, 9000, 18, 1), (4000, 0, 4100, 18, 2), (9000, 0, 9100, 18, 3), (0, 18, 9000, 36, 4), (100, 0, 200, 18, 1)])
    assert pairs == {(1, 2)} and ex[0][1] == (4000, 0, 4100, 18)
