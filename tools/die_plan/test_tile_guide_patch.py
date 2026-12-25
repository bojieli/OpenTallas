import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tile_guide_patch as T


class T1(unittest.TestCase):
    def test_guides_cover_terminals_padded_and_clipped(self):
        tb = [('M10', (9610372, 11427747, 9610620, 11427809)), ('M8', (9628600, 11455680, 9628920, 11455760))]
        g = T.guide_rects(tb, 2160, 2, (9610372, 11405400, 10208152, 12005400))
        self.assertEqual([x[0] for x in g], ['M8', 'M9', 'M10'])
        for _, b in g:
            self.assertEqual(b[0], 9610372)          # clipped to the die on the west
            self.assertLessEqual(b[1], 11427747 - 4320 + 1)
            self.assertGreaterEqual(b[2], 9628920 + 4320 - 1)
            self.assertGreaterEqual(b[3], 11455760)

    def test_terminal_layer_above_guide_layers_is_added(self):
        g = T.guide_rects([('M12', (0, 0, 10, 10)), ('M8', (100, 0, 110, 10))], 100, 1)
        self.assertEqual([x[0] for x in g], ['M8', 'M9', 'M10', 'M12'])


class T3(unittest.TestCase):
    def test_widen_vertical_layer_to_two_pitches(self):
        # t20_19: 569 nm window on M13 (vertical, pitch 720): grown to 1440 around its centre
        b = T.widen_box((1000, 0, 1569, 5000), True, 720)
        self.assertEqual((b[2] - b[0], b[1], b[3]), (1440, 0, 5000))
        self.assertEqual((b[0] + b[2]) // 2, 1284)

    def test_widen_horizontal_layer_and_unchanged_wide_box(self):
        b = T.widen_box((0, 100, 5000, 600), False, 720)
        self.assertEqual((b[3] - b[1], b[0], b[2]), (1440, 0, 5000))
        self.assertEqual(T.widen_box((0, 0, 5000, 5000), True, 720), (0, 0, 5000, 5000))

    def test_widen_clipped_to_die(self):
        self.assertEqual(T.widen_box((0, 0, 100, 5000), True, 720, 2, (0, 0, 10000, 5000))[0], 0)

    def test_patch_guides_are_always_wider_than_every_pitch(self):
        # pad 2 gcells (4320) each side: even a point terminal gets >= 8640 nm >= 2 x 720 on every layer
        for b in ((0, 0, 0, 0), (5, 5, 320, 80)):
            g = T.guide_rects([('M8', b)], 2160, 2)
            for _, bx in g:
                self.assertGreaterEqual(min(bx[2] - bx[0], bx[3] - bx[1]), 2 * 720)


class T2(unittest.TestCase):
    def test_screen_net(self):
        self.assertTrue(T.screen_net(0, 0, 2))
        self.assertFalse(T.screen_net(3, 0, 2))      # guided
        self.assertFalse(T.screen_net(0, 40, 2))     # already has wire
        self.assertFalse(T.screen_net(0, 0, 1))      # single terminal


if __name__ == '__main__':
    unittest.main()
