"""path_census_s81: report parsing and class rules on two minimal path blocks."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import path_census_s81 as P  # noqa: E402
import path_census_s81_collect as C  # noqa: E402

REPORT = """Startpoint: u_a$_DFF_P_
            (rising edge-triggered flip-flop clocked by clk)
Endpoint: u_rr.rst_n[0]$_DFF_PN0_
          (recovery check against rising-edge clock clk)
Path Group: asynchronous
Path Type: max

Fanout     Cap    Slew   Delay    Time   Description
-----------------------------------------------------------------------------
                  0.00    0.00    0.00   clock clk (rise edge)
                        250.00  250.00   clock network delay (ideal)
                  0.00    0.00  250.00 ^ u_a$_DFF_P_/CLK (DFFHQNx1_ASAP7_75t_R)
     1    1.70   27.07   60.00  310.00 v u_a$_DFF_P_/QN (DFFHQNx1_ASAP7_75t_R)
                 27.08    0.13  310.13 v b/A (BUFx6f_ASAP7_75t_R)
     2    1.22   11.04  900.00 1210.13 v b/Y (BUFx6f_ASAP7_75t_R)
                 11.05    0.11 1210.24 v u_rr.rst_n[0]$_DFF_PN0_/RESETN (DFFASRHQNx1_ASAP7_75t_R)
                               1210.24   data arrival time

                  0.00  833.00  833.00   clock clk (rise edge)
                        250.00 1083.00   clock network delay (ideal)
                          0.00 1083.00   clock reconvergence pessimism
                                1083.00 ^ u_rr.rst_n[0]$_DFF_PN0_/CLK (DFFASRHQNx1_ASAP7_75t_R)
                         20.00 1103.00   library recovery time
                               1103.00   data required time
-----------------------------------------------------------------------------
                               1103.00   data required time
                              -1210.24   data arrival time
-----------------------------------------------------------------------------
                               -107.24   slack (VIOLATED)
"""


def path():
    return [C.parse(b) for b in C.blocks(REPORT)][0]


def test_parse_and_features():
    p = path()
    f = P.features(p)
    assert p['slack'] == -107.24 and p['group'] == 'asynchronous'
    assert (f['nlogic'], f['nbuf'], f['window'], f['skew'], f['port']) == (0, 1, 833.0, 0.0, False)
    assert round(f['data']) == 960 and round(f['logicd']) == 60


def test_classes():
    p = path()
    f = P.features(p)
    assert P.classify(p, f, 900, 900)[:2] == ('b', 'reset-dist-far')
    assert P.classify(p, dict(f, skew=80.0), 900, 900)[0] == 'd'
    q = dict(p, check='', startpoint='x', endpoint='y', slack=-500.0)
    g = dict(f, end='y/D')
    assert P.classify(q, g, 900, 900)[:2] == ('a', 'a-far')
    assert P.classify(q, g, 10, 900)[:2] == ('a', 'a-spread')
    assert P.classify(q, dict(g, maxslew=2000), 900, 900)[:2] == ('b', 'unbuffered')
    assert P.classify(q, dict(g, logicd=900.0), 900, 900)[0] == 'e'
