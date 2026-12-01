"""kv_path_census.py: path parsing, per-path measures and classes on a hand-written OpenSTA report (no docker)."""
import kv_path_census as pc

REPORT = """Startpoint: a$_DFF_P_
            (rising edge-triggered flip-flop clocked by clk)
Endpoint: b$_DFF_P_
          (rising edge-triggered flip-flop clocked by clk)
Path Group: clk
Path Type: max

Fanout     Cap    Slew   Delay    Time   Description
-----------------------------------------------------------------------------
                          0.00    0.00   clock clk (rise edge)
                        250.00  250.00   clock network delay (propagated)
                 17.00    0.00  250.00 ^ a$_DFF_P_/CLK (DFFHQNx1_ASAP7_75t_R)
     1    1.00   26.00   70.00  320.00 v a$_DFF_P_/QN (DFFHQNx1_ASAP7_75t_R)
                 26.00  400.00  720.00 v r1/A (BUFx6f_ASAP7_75t_R)
     1    2.00    8.00  300.00 1020.00 v r1/Y (BUFx6f_ASAP7_75t_R)
                  8.00  400.00 1420.00 v b$_DFF_P_/D (DFFHQNx1_ASAP7_75t_R)
                               1420.00   data arrival time

                        833.00  833.00   clock clk (rise edge)
                        250.00 1083.00   clock network delay (propagated)
                        -20.00 1063.00   library setup time
                               1063.00   data required time
-----------------------------------------------------------------------------
                               -357.00   slack (VIOLATED)
"""


def test_parse_measure_classify(tmp_path):
    f = tmp_path / "r.rpt"
    f.write_text(REPORT)
    (p,) = list(pc.parse_paths(str(f)))
    loc = {"a$_DFF_P_/CLK": (0, 0), "a$_DFF_P_/QN": (0, 0), "r1/A": (900, 0), "r1/Y": (900, 0), "b$_DFF_P_/D": (0, 100)}
    r = pc.measure(p, loc)
    assert (r["levels"], r["nbuf"], r["wire"], r["cell"], r["slack"], r["skew"]) == (0, 1, 800, 370, -357, 0)
    assert r["span"] == 100 and r["length"] == 1900 and r["loop"] == 1800 and r["loop_direct"] == 100
    cls, sub = pc.classify(r)
    assert cls in ("a-FAR", "b-UNBUF") and sub


def test_skew_decides():
    r = dict(data=300, wire=100, buf_ps=0, skew=-250, avail=833, slack=-200, latch=False, levels=0, logic_ps=0, maxslew=10,
             stage_ps=100, maxfan=1, stage_fan=1, length=100, span=100, maxhop=100, macro_end=False, setup=0, reset=False)
    assert pc.classify(r) == ("d-SKEW", "cross-tap")


def test_time_borrowing_table_is_not_path_data(tmp_path):
    f = tmp_path / "r.rpt"
    f.write_text(REPORT.replace("Path Type: max\n", "Path Type: max\n\nTime Borrowing Information\n  clock network delay   1.00\n"
                                "  library setup time    -5.00\n"))
    (p,) = list(pc.parse_paths(str(f)))
    assert p["setup"] == -20 and p["slack"] == -357
