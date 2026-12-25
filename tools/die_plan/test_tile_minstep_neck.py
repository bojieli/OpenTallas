import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tile_minstep_neck as N


class T(unittest.TestCase):
    PAD = (15774753, 10358170, 15774939, 10358390)

    def test_real_t26_17_neck(self):
        # ck_rn47816_0: M11 path (…846, 280) -> (…846, 402), pad top 390, wire end 402 + 31 = 433, neck 43 -> ext 31 -> 51 (validated by DIE-QC)
        r = N.fix_ends([(15774846, 10358280), (15774846, 10358402)], [None, None], 31, [self.PAD])
        self.assertEqual(r, {1: 51})

    def test_neck_long_enough_is_untouched(self):
        r = N.fix_ends([(15774846, 10358280), (15774846, 10358440)], [None, None], 31, [self.PAD])    # neck 81
        self.assertEqual(r, {})

    def test_wire_not_over_the_pad_is_untouched(self):
        r = N.fix_ends([(15774846, 10358280), (15774846, 10358402)], [None, None], 31, [(15774753, 10358170, 15774800, 10358390)])
        self.assertEqual(r, {})

    def test_bottom_end(self):
        pad = (15774753, 10358410, 15774939, 10358700)          # pad bottom 410
        r = N.fix_ends([(15774846, 10358500), (15774846, 10358620)], [None, None], 31, [pad])          # wire bottom = 500-31... below pad bottom? not overshooting
        self.assertEqual(r, {})
        r = N.fix_ends([(15774846, 10358460), (15774846, 10358620)], [None, None], 31, [pad])          # bottom 429 > 410: inside pad, none
        self.assertEqual(r, {})
        pad2 = (15774753, 10358460, 15774939, 10358700)          # pad bottom 460, wire bottom 429: neck 31
        r = N.fix_ends([(15774846, 10358460), (15774846, 10358620)], [None, None], 31, [pad2])
        self.assertEqual(r, {0: 31 + 62 - 31 + 1})


if __name__ == '__main__':
    unittest.main()
