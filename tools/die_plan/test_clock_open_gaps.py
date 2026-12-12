import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clock_open_gaps as G

SEAMS = G.seam_lines([0, 1000000, 2000000], [0, 1000000, 2000000, 3000000, 4000000])


def via(box, lo, hi, g):
    return [(lo, box, ('V', g)), (hi, box, ('V', g))]


class T(unittest.TestCase):
    def test_connected_net_has_no_edges(self):
        sh = [('M5', (0, 0, 500, 40), None)]
        r = G.analyse_net(sh, [[('M5', (0, 0, 50, 40))], [('M5', (450, 0, 500, 40))]], SEAMS, 1000)
        self.assertEqual((r['parts'], r['cls']), (1, 'connected'))

    def test_pin_without_wire_is_pin_unrouted(self):
        sh = [('M9', (0, 0, 40, 5000), None)]
        pins = [[('M9', (0, 0, 40, 40))], [('M8', (30000, 30000, 30320, 30080))]]
        r = G.analyse_net(sh, pins, SEAMS, 1000, [{'inst': 'a'}, {'bterm': 'b'}])
        self.assertEqual(r['cls'], 'pin_unrouted/interior')
        self.assertEqual(r['edges'][0]['pins_b'] if r['edges'][0]['b_wires'] == 0 else r['edges'][0]['pins_a'], [{'bterm': 'b'}])

    def test_via_missing_on_adjacent_layers(self):
        sh = [('M5', (0, 100, 500, 140), None), ('M6', (400, 0, 440, 500), None)]
        r = G.analyse_net(sh, [[('M5', (0, 100, 50, 140))], [('M6', (400, 400, 440, 500))]], SEAMS, 1000)
        self.assertEqual(r['edges'][0]['kind'], 'via_missing')

    def test_same_layer_gap_at_tile_seam(self):
        sh = [('M5', (0, 100, 999000, 140), None), ('M5', (1001000, 100, 2000000, 140), None)]
        r = G.analyse_net(sh, [[('M5', (0, 100, 50, 140))], [('M5', (1999950, 100, 2000000, 140))]], SEAMS, 1000)
        self.assertEqual(r['cls'], 'layer_gap/seam')
        self.assertEqual(r['edges'][0]['seam']['kind'], 'tile')


if __name__ == '__main__':
    unittest.main()
