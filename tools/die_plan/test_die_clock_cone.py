from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from die_clock_cone import extract


class LoadedTreeConeTest(unittest.TestCase):
    def test_side_load_and_parasitics(self):
        with TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d/"ctree.v").write_text("""module die_ctree(root,t_a__clk,t_b__clk);
  input root;
  output t_a__clk;
  output t_b__clk;
  wire trunk;
  BUFx24 c0 (.A(root), .Y(trunk));
  BUFx24 c1 (.A(trunk), .Y(t_a__clk));
  BUFx24 c2 (.A(trunk), .Y(t_b__clk));
  BUFx24 dummy (.A(trunk));
endmodule
""")
            (d/"ctree.spef").write_text("*SPEF foo\n"+"".join(
                f"*D_NET {n} 2\n*CAP\n1 node 2\n*END\n" for n in ("root","trunk","t_a__clk","t_b__clk")))
            (d/"top.v").write_text("module top(clk);\n    cell a (\n        .clk(clk)\n    );\nendmodule\n")
            extract(d,d/"top.v",d/"out")
            out = (d/"out/ctree.v").read_text()
            self.assertIn("c2 (.A(trunk));",out)
            self.assertIn("dummy (.A(trunk));",out)
            self.assertIn("c1 (.A(trunk), .Y(t_a__clk));",out)
            self.assertNotIn("t_b__clk",out)
            self.assertNotIn("t_b__clk",(d/"out/ctree.spef").read_text())
