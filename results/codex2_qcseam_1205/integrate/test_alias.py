import tempfile
import unittest
from pathlib import Path
from fix_alias import fix


class AliasTest(unittest.TestCase):
    def test_cell_pin_rename_preserves_internal_nodes_and_values(self):
        with tempfile.TemporaryDirectory() as t:
            d=Path(t)
            src=d/"in"
            src.mkdir()
            (src/"6_final.v").write_text("module a;\n  wire cland;\n  BUFx24_ASAP7_75t_R cland (.A(clk), .Y(cland));\nendmodule\n")
            (src/"6_final.spef").write_text("*NAME_MAP\n*9 cland\n*19 cland\n*D_NET *9 0.024\n*CONN\n*I *19:Y O\n*CAP\n1 *9:36 0.02\n2 *9:36 *7:10 0.004\n*RES\n1 *19:Y *9:36 20.3\n*END\n")
            out=d/"out"
            r=fix(src,out)
            spef=(out/"6_final.spef").read_text()
            self.assertEqual(r["rewritten_pin_references"],{"ot_seam_rcbuf_cland":2})
            self.assertIn("1 ot_seam_rcbuf_cland:Y *9:36 20.3",spef)
            self.assertIn("2 *9:36 *7:10 0.004",spef)
            self.assertIn("ot_seam_rcbuf_cland (.A(clk), .Y(cland))",(out/"6_final.v").read_text())
