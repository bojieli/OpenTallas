"""A slice type may not carry a define that changes nothing in its own module tree (lane XS4-RTL 12-25)."""
import json
import shutil
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import xs_define_census as C  # noqa: E402

MASTERS = json.loads(C.MASTERS.read_text())
HAVE_YOSYS = Path(C.YOSYS).exists() or shutil.which(C.YOSYS)
GF, XB = 'OT_S81SL_XS_GFLOCAL', 'OT_S81SL_XS_XBPIPE'
XS4_TYPES = [t for t in MASTERS if t.startswith('dsdv_slice_') and '_C__' in t and 'iq_C' not in t and 'kv512_C' not in t]


class SliceDefineTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = C.Index()

    def verdicts(self, tname, *defines, elab=False):
        return [r['verdict'] for r in C.judge(self.index, MASTERS, tname, defines, elab)]

    def test_x_buffer_unit_of_every_type(self):
        self.assertEqual(len(XS4_TYPES), 14)
        for t in XS4_TYPES:
            self.assertEqual(C.streamer_of(self.index, MASTERS, t), ['ot_s81sl_xs4'], t)
        for t in ('dsdv_slice_iq_C__t1', 'dsdv_slice_kv512_C__t1'):
            self.assertEqual(C.streamer_of(self.index, MASTERS, t), ['ot_s81sl_xs'], t)
        for t in ('gunit__t1', 'bk_sel__t2', 'dsdv_slice_lepw_mu_LP__t2'):
            self.assertEqual(C.streamer_of(self.index, MASTERS, t), [], t)

    def test_define_without_reader_is_reported(self):
        for t in XS4_TYPES:                      # only ot_s81sl_xs reads GFLOCAL; the c1x rows carried it with no effect
            self.assertEqual(self.verdicts(t, GF, XB + '2'), ['NOT_REACHED', 'REACHED'], t)
        self.assertEqual(self.verdicts('dsdv_slice_iq_C__t1', GF, XB + '6', XB + '7'), ['REACHED', 'REACHED', 'NOT_REACHED'])
        self.assertEqual(self.verdicts('gunit__t1', XB + '2'), ['NOT_REACHED'])
        with self.assertRaisesRegex(ValueError, 'no hard children on record'):
            self.verdicts('dsdv_slice_new__t1', GF)

    @unittest.skipUnless(HAVE_YOSYS, 'yosys not installed')
    def test_elaboration_separates_effect_from_mere_reading(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            rtl = Path(d) / 'rtl'; rtl.mkdir()
            (rtl / 'leaf.sv').write_text(
                'module leaf(input wire clk, input wire [7:0] d, output wire [7:0] q);\n'
                '`ifdef STAGE\n reg [7:0] r; always @(posedge clk) r <= d; assign q = r;\n'
                '`elsif SWAP\n assign q = {d[3:0], d[7:4]};\n`elsif EMPTY\n assign q = d;\n`else\n assign q = d;\n`endif\nendmodule\n'
                'module top #(parameter integer P = 0) (input wire clk, input wire [7:0] d, output wire [7:0] q);\n'
                ' generate if (P) begin : g leaf u(.clk(clk), .d(d), .q(q)); end else begin : g assign q = d; end endgenerate\nendmodule\n')
            index, masters = C.Index(d), {'t': {'top': [{'P': '1'}]}, 't0': {'top': [{'P': '0'}]}}

            def one(x, t='t'):
                return C.judge(index, masters, t, [x])[0]
            r = one('STAGE')
            self.assertEqual((r['verdict'], r['flop_bits_without'], r['flop_bits_with']), ('EFFECT', 0, 8))
            self.assertEqual(one('SWAP')['verdict'], 'EFFECT')           # rewired, same cell and flop count
            self.assertEqual(one('EMPTY')['verdict'], 'NO_CHANGE')       # read, but the same logic
            self.assertEqual(one('STAGE', 't0')['verdict'], 'NO_CHANGE')  # the instance parameter switches the reader off
            self.assertEqual(one('OTHER')['verdict'], 'NOT_REACHED')


if __name__ == '__main__':
    unittest.main()
