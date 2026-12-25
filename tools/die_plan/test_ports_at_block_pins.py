"""DIE-KV 12-22: provisional boundary ports with ONE instance pin sit on that pin (route guide length ~0); nets with >=2 instance pins are untouched."""
import os
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import die_trial as DT  # noqa: E402

LEF = """MACRO blk
  SIZE 100 BY 50 ;
  PIN rraw
    PORT
      LAYER M7 ;
        RECT 10 20 10.08 20.432 ;
    END
  END rraw
  PIN both
    PORT
      LAYER M7 ;
        RECT 30 20 30.08 20.432 ;
    END
  END both
  OBS
    LAYER M7 ;
      RECT 0 0 1 1 ;
  END
END blk
"""
RV = """module top (rraw_a, pst_b, wide_c);
  output rraw_a;
  input pst_b;
  inout wide_c;
  blk a (.rraw(rraw_a), .both(wide_c));
  blk b (.both(wide_c), .rraw(w_x));
endmodule
"""


def kit(orient_b="R0"):
    d = Path(tempfile.mkdtemp())
    (d / "grt").mkdir()
    (d / "abstracts").mkdir()
    (d / "abstracts" / "blk.lef").write_text(LEF)
    (d / "grt" / "route.v").write_text(RV)
    P = SimpleNamespace(parts={"a": {"origin_um": [1000.0, 2000.0], "orient": "R0"}, "b": {"origin_um": [1100.0, 2000.0], "orient": orient_b}})
    return P, d / "grt"


def test_single_pin_port_sits_on_its_pin_and_two_pin_net_is_left_alone():
    P, out = kit()
    lines, rest, rows = DT.ports_at_block_pins(P, out, ["rraw_a", "pst_b", "wide_c"], ["blk.lef"])
    assert [r[0] for r in rows] == ["rraw_a"]                      # (c) the record lists exactly the ports placed this way
    name, inst, pin, layer, x, y = rows[0]
    assert (inst, pin, layer) == ("a", "rraw", "M7")
    assert abs(x - (1000 + 10.04)) < 1e-6 and abs(y - (2000 + 20.216)) < 1e-6        # (a) inside the pin shape: guide length ~0
    assert "place_pin -pin_name {rraw_a} -layer M7" in lines[0] and "-pin_size {0.0800 0.4320}" in lines[0]
    assert rest == ["pst_b", "wide_c"]                             # (b) the 2-pin net and the pin-less port keep the provisional site
    assert not any("wide_c" in l for l in lines)


def test_mirrored_instance_uses_the_die_frame_position():
    P, out = kit()
    (out / "route.v").write_text(RV.replace("blk a (.rraw(rraw_a), .both(wide_c))", "blk a (.rraw(w_y), .both(wide_c))")
                                 .replace("blk b (.both(wide_c), .rraw(w_x))", "blk b (.both(wide_c), .rraw(rraw_a))"))
    P.parts["b"]["orient"] = "MX"
    _, _, rows = DT.ports_at_block_pins(P, out, ["rraw_a"], ["blk.lef"])
    assert abs(rows[0][4] - (1100 + 10.04)) < 1e-6 and abs(rows[0][5] - (2000 + 50 - 20.216)) < 1e-6


PROBE_BASE = """module top (p_mon, p_cat, p_asg, p_sel, p_one);
  output p_mon; output p_cat; output p_asg; output p_sel; output p_one;
  wire [1:0] bus2; wire q;
  blk a (.rraw(p_mon), .both(w1));
  mon m1 (.i(p_mon));
  blk b (.rraw({p_cat, w2}), .both(w3));
  cat c1 (.i({p_cat, w4}));
  blk d (.rraw(p_asg), .both(w5));
  assign q = p_asg;
  mon m2 (.i(q));
  blk e (.rraw(bus2[1]), .both(w6));
  assign p_sel = bus2[1];
  blk f (.rraw(w7), .both(w8));
  blk g (.rraw(p_one), .both(w9));
endmodule
"""


def test_reviewer_probes_second_pin_through_monitor_concat_assign_select():
    """PR-REVIEW-3: a second instance pin that is a monitor/relay instance (not a partition), inside a concatenation, behind an assign chain
    or through a bit-select must keep the port provisional; only p_one (one pin) moves."""
    P, out = kit()
    P.parts.update({n: {"origin_um": [0.0, 0.0], "orient": "R0"} for n in "defg"})
    (out / "route.v").write_text(PROBE_BASE)
    names = ["p_mon", "p_cat", "p_asg", "p_sel", "p_one"]
    lines, rest, rows = DT.ports_at_block_pins(P, out, names, ["blk.lef"])
    assert sorted(r[0] for r in rows) == ["p_one", "p_sel"]
    assert set(rest) >= {"p_mon", "p_cat", "p_asg"}                # every port with a second pin stays provisional
    assert {"p_mon", "p_cat", "p_asg"} <= set(DT.ports_at_block_pins.not_single)   # and is named
