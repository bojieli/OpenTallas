"""Port discovery on structural netlists with interleaved declarations."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_sta as ds  # noqa: E402


def test_interleaved_internal_net_and_directed_bus_seams(tmp_path):
    src, dst = tmp_path / "src", tmp_path / "dst"
    src.mkdir()
    dst.mkdir()
    (src / "6_final.v").write_text("""module src(o);
 output [0:2] o;
endmodule
""")
    netlist = dst / "6_final.v"
    netlist.write_text(r"""module dst(fclk, start_i, ctrl_ft_i, \tap[0] );
 output fclk;
 wire ot_unique_internal_fclk;
 input start_i;
 reg state;
 input [2:0] ctrl_ft_i;
 input \tap[0] ;
 BUF b (.A(ot_unique_internal_fclk), .Y(fclk));
endmodule
""")
    assert ds.port_dirs(netlist) == {
        "fclk": ("output", None, None),
        "start_i": ("input", None, None),
        "ctrl_ft_i": ("input", 2, 0),
        "tap[0]": ("input", None, None),
    }
    top = tmp_path / "top.v"
    top.write_text("""module top();
 wire [2:0] link;
 src a (.o(link));
 dst b (.ctrl_ft_i(link));
endmodule
""")
    seams = ds.die_seams(ds.read_verilog(top)["top"], {"src": src, "dst": dst})
    assert sorted((s["src_pin"], s["dst_pin"]) for s in seams) == [
        ("o[0]", "ctrl_ft_i[2]"), ("o[1]", "ctrl_ft_i[1]"), ("o[2]", "ctrl_ft_i[0]")]


def test_escaped_comma_and_end_of_module(tmp_path):
    netlist = tmp_path / "6_final.v"
    netlist.write_text(r"""module a(\clk,in , tap);
 input \clk,in , tap;
 wire spare;
endmodule
module b(i);
 input i;
endmodule
""")
    assert ds.port_dirs(netlist) == {"clk,in": ("input", None, None), "tap": ("input", None, None)}


def test_comments_and_declaration_boundaries(tmp_path):
    netlist = tmp_path / "6_final.v"
    netlist.write_text(r"""module a(i, o, x, \a;b );
 /* comment
 input ghost;
 */
 input i; // output ghost;
 wire internal;
 /*
 endmodule
 output i;
 */
 output o /* comment */; input [3 : 0]
 x;
 input \a;b ;
endmodule
""")
    assert ds.port_dirs(netlist) == {
        "i": ("input", None, None), "o": ("output", None, None),
        "x": ("input", 3, 0), "a;b": ("input", None, None),
    }
