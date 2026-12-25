import unittest

from landing_solved_row import derive_ring, derive_start


def cell(tree, node):
    return node.get("cell", "ot_dp_rrelay")


def node(q, parent, depth, x, **kwargs):
    return dict(q=q, d=parent, depth=depth, xy=[x, 0], **kwargs)


class SolvedTreeTests(unittest.TestCase):
    def test_start_requires_phase_and_excludes_ports(self):
        old = dict(relays=[node("a", "rst", 1, 0)])
        new = dict(relays=[node("ported", "rst", 1, 0), node("wrong", "else", 1, 0),
                           node("lockup", "rst", 1, 1, cell="ot_dp_rrelay_nl"),
                           node("valid", "rst", 1, 200)])
        self.assertEqual(derive_start(old, new, [0, 0], "a", {"ported"}, cell, 405), (200, "valid"))
        with self.assertRaises(ValueError):
            derive_start(old, new, [0, 0], "a", {"ported"}, cell, 100)

    def test_ring_follows_driver_across_renumber(self):
        before = dict(relays=[node("a", "rst", 1, 0), node("b", "a", 2, 20)])
        after = dict(relays=[node("b", "rst", 1, 0), node("a", "b", 2, 20),
                             node("tap", "a", 3, 30)])
        old = dict(base="a", stages=[dict(original="b"), dict(original="cland_reset_bus")])
        br = dict(base="a", stages=[dict(original="b", xy_um=[5, 0]),
                                    dict(original="cland_reset_bus", xy_um=[10, 0])])
        chain, span = derive_ring(br, old, before, after, "tap", cell, 405)
        self.assertEqual((chain, span, br["base"], br["stages"][0]["original"]), (["b", "a"], 5, "b", "a"))
        with self.assertRaises(ValueError):
            derive_ring(br, old, before, after, "tap", cell, 4)
