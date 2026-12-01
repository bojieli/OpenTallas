import unittest

import region_drt as r


class FullDieRoute(unittest.TestCase):
    def test_guide_strips_cover_the_box_on_the_router_grid(self):
        s = r.guide_strips((0, 0, 108000, 10800), True, 2700)
        self.assertEqual(s, [(0, y, 108000, y + 2700) for y in range(0, 10800, 2700)])
        v = r.guide_strips((10800, 0, 21600, 108000), False, 2700)
        self.assertEqual(v, [(x, 0, x + 2700, 108000) for x in range(10800, 21600, 2700)])

    def test_square_follows_the_layer_direction_and_unaligned_edges_stay(self):
        self.assertEqual(r.guide_strips((0, 0, 5400, 5400), False, 2700),
                         [(0, 0, 2700, 5400), (2700, 0, 5400, 5400)])
        self.assertEqual(r.guide_strips((0, 100, 9000, 3000), True, 2700),
                         [(0, 100, 9000, 2700), (0, 2700, 9000, 3000)])

    def test_checkpoint_script_stops_after_the_guides(self):
        t = r.ckpt_tcl('global_route\n' + r.CKPT_AT + '\nestimate_parasitics\n')
        self.assertLess(t.index('write_db /out/ckpt_grt.odb'), t.index('estimate_parasitics'))
        self.assertIn('exit 0', t)
        with self.assertRaises(SystemExit):
            r.ckpt_tcl('global_route\n')

    def test_route_script_reads_the_prepared_checkpoint(self):
        t = r.full_tcl(8, 3, False)
        self.assertIn('read_db /work/ck/ckpt_drt.odb', t)
        self.assertIn('set_routing_layers -signal M2-M9', t)
        self.assertNotIn('extract_parasitics', t)

    def test_only_clock_reservations_are_removed(self):
        rects = [('M8', 0, 10, 1000, 11),      # PG stripe
                 ('M8', 100, 20, 300, 21),     # clock reservation, horizontal
                 ('M9', 50, 100, 51, 400),     # clock reservation, vertical
                 ('M7', 5, 5, 13, 40)]         # band share on a signal layer
        self.assertEqual(r.clock_reservations(rects, 1000, 1000), [1, 2])

    def test_abutted_pins_join_their_nets_only(self):
        shapes = [('M4', 0, 0, 10, 2, 'a', 'OUTPUT'), ('M4', 10, 0, 20, 2, 'b', 'INPUT'),     # end to end
                  ('M4', 20, 5, 30, 7, 'c', 'INPUT'),                                          # apart
                  ('M6', 10, 0, 20, 2, 'd', 'INPUT'),                                          # other layer
                  ('M4', 19, 1, 25, 3, 'e', 'INPUT')]                                          # overlaps b
        groups, st = r.touching_groups(shapes)
        self.assertEqual(groups, [['a', 'b', 'e']])
        self.assertEqual((st['touching_pairs'], st['driver_pairs']), (2, 0))

    def test_touching_pins_on_two_nets_are_an_error(self):
        class Block:
            def getNets(self):
                return []
        real = r.touching_groups
        r.touching_groups = lambda shapes: ([['a', 'b']], dict(touching_pairs=1, driver_pairs=0))
        try:
            with self.assertRaisesRegex(SystemExit, 'touching pins on different nets'):
                r.check_abutted_nets(None, Block(), merge=False)
        finally:
            r.touching_groups = real
        self.assertEqual(r.check_abutted_nets(None, Block(), merge=False)['nets_removed'], 0)


if __name__ == '__main__':
    unittest.main()
