"""netlist_same: equal netlists pass, every kind of change fails (needs yosys)."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOL = Path(__file__).resolve().parent / "netlist_same.py"
YOSYS = os.environ.get("YOSYS") or shutil.which("yosys")
if YOSYS and b"write_rtlil [" not in subprocess.run([YOSYS, "-p", "help write_rtlil"], capture_output=True).stdout:
    YOSYS = None                                                        # too old (0.9 has no write_rtlil)
SRC = """
module sram(input clk, input [2:0] a, output [3:0] q); endmodule
module t(input clk, input rst, input [7:0] a, input [7:0] b, output [7:0] y, output z);
  reg [7:0] r, s, p; reg v; reg [3:0] m [0:7]; reg [3:0] mq; wire [3:0] hq;
  sram u_h(.clk(clk), .a(r[2:0]), .q(hq));
  always @(posedge clk) begin r <= a ^ b; s <= r + b; p <= {hq, mq}; mq <= m[r[2:0]]; if (v) m[a[2:0]] <= b[3:0]; end
  always @(posedge clk or negedge rst) if (!rst) v <= 0; else v <= a[0] && b[1];
  generate if (1) begin : g_x reg w; always @(posedge clk) w <= v; assign z = w; end endgenerate
  assign y = s & p;
endmodule
"""
CHANGES = {
    "data logic": ("r + b", "r - b"), "swapped bit": ("a ^ b", "{a[6], a[7], a[5:0]} ^ b"), "hard macro input": (".a(r[2:0])", ".a(r[3:1])"),
    "reset value": ("v <= 0; else", "v <= 1; else"), "output": ("s & p", "s | p"), "memory address": ("m[a[2:0]]", "m[a[3:1]]"),
    "memory enable": ("if (v) m", "if (z) m"), "read address": ("mq <= m[r[2:0]]", "mq <= m[r[3:1]]"),
    "one stage more": ("s <= r + b", "s <= p + b"), "initial value": ("reg v;", "reg v = 1;"), "clock edge": ("always @(posedge clk) w", "always @(negedge clk) w"),
}


@unittest.skipUnless(YOSYS, "no yosys with write_rtlil (set YOSYS)")
class T(unittest.TestCase):
    def netlist(self, d, name, src):
        Path(d, name + ".v").write_text(src.replace("module sram", "(* blackbox *) module sram").replace("module buf1", "(* blackbox *) module buf1"))
        subprocess.run([YOSYS, "-q", "-p", f"read_verilog {d}/{name}.v; hierarchy -top t; proc; flatten; opt_expr; opt_clean; "
                        f"memory_collect; opt_clean; write_rtlil {d}/{name}.il"], check=True, capture_output=True)

    def same(self, src, *opt, gold=SRC):
        with tempfile.TemporaryDirectory() as d:
            self.netlist(d, "a", gold)
            self.netlist(d, "b", src)
            r = subprocess.run([sys.executable, str(TOOL), d + "/a.il", d + "/b.il", "--top", "t", *opt], capture_output=True, text=True)
        self.assertEqual(r.stderr, "")                                    # a crash also ends with code 1
        return r.returncode, r.stdout + r.stderr

    def test_equal(self):
        rc, o = self.same(SRC)
        self.assertEqual(rc, 0, o)

    def test_equal_through_wires_and_order(self):
        s = SRC.replace("assign y = s & p;", "wire [7:0] k = p; assign y = s & k;").replace("reg [7:0] r, s, p;", "reg [7:0] p; reg [7:0] s; reg [7:0] r;")
        rc, o = self.same(s)
        self.assertEqual(rc, 0, o)

    def test_rename(self):
        rc, o = self.same(SRC.replace("g_x", "g_y"), "--rename", "g_y=g_x")
        self.assertEqual(rc, 0, o)

    def test_order_of_hard_cells(self):
        """a net between two hard cells is named by its driver, whichever cell comes first in the file"""
        two = SRC.replace("module t(", "module buf1(input a, output q); endmodule\nmodule t(").replace(
            "generate if", "wire k0, k1; buf1 u_0(.a(r[0]), .q(k0)); buf1 u_1(.a(k0), .q(k1)); (* keep *) reg kk; always @(posedge clk) kk <= k1;\n  generate if")
        a, b = "buf1 u_0(.a(r[0]), .q(k0)); ", "buf1 u_1(.a(k0), .q(k1)); "
        self.assertEqual(self.same(two.replace(a + b, b + a), gold=two)[0], 0)
        rc, o = self.same(two.replace(a + b, "buf1 u_0(.a(k1), .q(k0)); buf1 u_1(.a(r[0]), .q(k1)); "), gold=two)
        self.assertEqual(rc, 1, o)
        self.assertEqual(self.same(two.replace("u_1(.a(k0)", "u_1(.a(r[0])"), "--sat", YOSYS, gold=two)[0], 1)

    def test_content_of_kept_modules(self):
        kept = SRC.replace("module t(", "(* keep_hierarchy *) module kr(input clk, input d, output reg q); always @(posedge clk) q <= d; endmodule\nmodule t(").replace(
            "generate if", "wire k0; kr u_0(.clk(clk), .d(r[0]), .q(k0)); (* keep *) reg kk; always @(posedge clk) kk <= k0;\n  generate if")
        self.assertEqual(self.same(kept, gold=kept)[0], 0)
        for x in ("q <= !d", "q <= d; initial q = 1"):
            self.assertEqual(self.same(kept.replace("q <= d", x), gold=kept)[0], 1, x)
        self.assertEqual(self.same(kept.replace("(posedge clk) q <= d", "(negedge clk) q <= d"), gold=kept)[0], 1)

    def test_register_without_partner_fails(self):
        rc, o = self.same(SRC.replace("mq", "nq"))
        self.assertEqual(rc, 1, o)
        self.assertIn("pairs with 0 gold registers", o)

    def test_changes_fail(self):
        for k, (a, b) in CHANGES.items():
            self.assertEqual(SRC.count(a), 1, k)
            for opt in ((), ("--sat", YOSYS)):
                rc, o = self.same(SRC.replace(a, b), *opt)
                self.assertEqual(rc, 1, k + "\n" + o)

    def test_rewritten_logic_needs_the_solver(self):
        s = SRC.replace("a ^ b", "(a | b) & ~(a & b)").replace("r + b", "b + r + 8'd0").replace(".a(r[2:0])", ".a(r[2:0] | (r[2:0] & {3{v}}))").replace("s & p", "~(~s | ~p)")
        self.assertEqual(self.same(s)[0], 1)
        rc, o = self.same(s, "--sat", YOSYS)
        self.assertEqual(rc, 0, o)
        one = s.replace("b + r + 8'd0", "b + r + 8'd1")                   # one real change among the rewritten ones
        rc, o = self.same(one, "--sat", YOSYS)
        self.assertEqual(rc, 1, o)
        self.assertIn(".s[", o.replace("\\s[", ".s["))
        self.assertNotIn("hard cell inputs", o)


if __name__ == "__main__":
    unittest.main()
