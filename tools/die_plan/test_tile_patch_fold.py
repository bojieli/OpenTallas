import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tile_patch_fold as F

HW = lambda ln: 180


class T(unittest.TestCase):
    def ops(self, rect):
        return [('path', 'M12', 'ROUTED', None), ('pt', 14512402, 11871000, -1), ('pt', 14513400, 11871000, -2), ('rect',) + rect]

    def test_left_prolongation_is_folded_into_the_point_extension(self):
        # patch after the LAST point extends left?  here it follows the last point (east end): extends east
        o = [('path', 'M12', 'ROUTED', None), ('pt', 14513400, 11871000, -2), ('pt', 14512402, 11871000, -1), ('rect', -262, -180, 0, 180)]
        new, n = F.fold_patches(o, HW)
        self.assertEqual(n, 1)
        self.assertEqual(new[-1], ('ptx', 14512402, 11871000, 262, -1))
        self.assertNotIn('rect', [x[0] for x in new])

    def test_patch_on_the_far_side_is_not_folded(self):
        o = [('path', 'M12', 'ROUTED', None), ('pt', 14513400, 11871000, -2), ('pt', 14512402, 11871000, -1), ('rect', 0, -180, 262, 180)]
        new, n = F.fold_patches(o, HW)
        self.assertEqual(n, 0)
        self.assertEqual(new, o)

    def test_wrong_width_patch_is_kept(self):
        o = [('path', 'M12', 'ROUTED', None), ('pt', 14513400, 11871000, -2), ('pt', 14512402, 11871000, -1), ('rect', -262, -100, 0, 100)]
        self.assertEqual(F.fold_patches(o, HW)[1], 0)

    def test_vertical(self):
        o = [('path', 'M11', 'ROUTED', None), ('pt', 100, 5000, -1), ('pt', 100, 1000, -2), ('rect', -90, -300, 90, 0)]
        new, n = F.fold_patches(o, lambda ln: 90)
        self.assertEqual((n, new[-1]), (1, ('ptx', 100, 1000, 300, -2)))


    def test_single_point_path_patch_becomes_short_segment(self):
        # the real t24_19 ck_rn20696_0 shape: via landing point + patch (-262,-180,0,180), half width 180
        o = [('path', 'M12', 'ROUTED', None), ('pt', 14512402, 11871000, 290), ('rect', -262, -180, 0, 180), ('path', 'M12', 'ROUTED', None)]
        new, n = F.fold_patches(o, HW)
        self.assertEqual(n, 1)
        self.assertEqual(new[2][:3], ('pt', 14512320, 11871000))     # segment 14512320..14512402: caps give box 14512140..14512582
        self.assertNotIn('rect', [x[0] for x in new])
        # box check: left cap = x - hw = patch left edge
        self.assertEqual(new[2][1] - 180, 14512402 - 262)

    def test_short_patch_on_single_point_is_kept(self):
        o = [('path', 'M12', 'ROUTED', None), ('pt', 1000, 1000, 1), ('rect', -100, -180, 0, 180)]
        self.assertEqual(F.fold_patches(o, HW)[1], 0)


if __name__ == '__main__':
    unittest.main()
