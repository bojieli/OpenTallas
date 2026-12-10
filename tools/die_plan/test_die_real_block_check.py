#!/usr/bin/env python3
"""stdlib-only unit tests of die_real_block_check's pure geometry and verdict"""
import array
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import die_real_block_check as D  # noqa: E402


class PhysicalStrapContacts(unittest.TestCase):
    def setUp(self):
        self.row = {
            "inst": "host_w", "pin": "strap_ca_efall", "net": "VSS",
            "shapes": [["VIA", "VIA56", 9190344, 1628768]],
        }
        self.conn = {"host_w": {"strap_ca_efall": "VSS"}}
        self.key = ("VSS", ("VIA56", 9190344, 1628768))
        self.contact = ("host_w", "strap_ca_efall")

    def bind(self, rows, conn):
        return D.physical_strap_vias({"schema": "opentallas.strap_tie.v1", "ties": rows}, conn)

    def test_exact_same_supply_via_only(self):
        index = self.bind([self.row], self.conn)
        self.assertEqual(index, {self.key: self.contact})
        self.assertNotIn(("VDD", self.key[1]), index)
        self.assertNotIn(("VSS", ("VIA67", 9190344, 1628768)), index)
        self.assertNotIn(("VSS", ("VIA56", 9190345, 1628768)), index)

    def test_wrong_native_supply_or_colliding_host_has_no_claim(self):
        wrong = {"host_w": {"strap_ca_efall": "VDD"}}
        self.assertFalse(self.bind([self.row], wrong))
        second = self.row | {"inst": "host_e"}
        both = self.conn | {"host_e": self.conn["host_w"]}
        self.assertFalse(self.bind([self.row, second], both))

    def test_unique_lower_bterm_and_no_inconsistent_aliases(self):
        native = {"strap_ca_efall": "lower_net"}
        self.assertEqual(D.strap_contact_net(self.contact, "VSS", native, self.conn), "lower_net")
        self.assertIsNone(D.strap_contact_net(self.contact, "VSS", {}, self.conn))
        ambiguous = native | {"strap_ca_efall[0]": "second_net"}
        self.assertIsNone(D.strap_contact_net(self.contact, "VSS", ambiguous, self.conn))
        conflicting = native | {"unrelated_port": "lower_net"}
        conn = {"host_w": self.conn["host_w"] | {"unrelated_port": "output_signal"}}
        self.assertIsNone(D.strap_contact_net(self.contact, "VSS", conflicting, conn))


class Geometry(unittest.TestCase):
    def test_overlap_is_positive_area(self):
        self.assertTrue(D.overlaps((0, 0, 10, 10), (9, 9, 20, 20)))
        self.assertFalse(D.overlaps((0, 0, 10, 10), (10, 0, 20, 10)))

    def test_flip_and_roundtrip(self):
        r = (1, 2, 4, 6)
        self.assertEqual(D.flip("MY", 100, 50, r), (96, 2, 99, 6))
        self.assertEqual(D.flip("MX", 100, 50, r), (1, 44, 4, 48))
        self.assertEqual(D.flip("R180", 100, 50, r), (96, 44, 99, 48))
        for o in D.ORIENTS:
            box = (1000, 2000, 1100, 2050)
            die = D.to_die(box, o, 100, 50, r)
            self.assertEqual(D.to_master(box, o, 100, 50, die), r)
        with self.assertRaises(ValueError):
            D.flip("R90", 10, 10, r)

    def test_covered_fraction_of_union(self):
        r = (0, 0, 100, 10)
        self.assertEqual(D.covered_fraction(r, [(0, 0, 60, 10), (50, -5, 100, 15)]), 1.0)
        self.assertEqual(D.covered_fraction(r, [(0, 0, 50, 10)]), 0.5)
        self.assertEqual(D.covered_fraction(r, [(0, 0, 100, 5), (0, 0, 100, 5)]), 0.5)

    def test_index_query(self):
        ix = D.Index(10)
        a = ix.add((0, 0, 10, 10))
        b = ix.add((100, 100, 5000, 110))
        self.assertEqual(ix.query((5, 5, 6, 6)), {a})
        self.assertEqual(ix.query((10, 0, 20, 10)), set())
        self.assertEqual(ix.query((0, 0, 100000, 100000)), {a, b})

    def test_components_via_link_and_touch(self):
        # M1 two touching wires; a via (link 0) from M1 to M2; an isolated M2 wire
        layers = array.array("b", [1, 1, 1, 2, 2])
        rects = array.array("i", [0, 0, 100, 18, 100, 0, 200, 18, 150, 0, 160, 18, 150, 0, 160, 18, 150, 500, 160, 518])
        links = array.array("i", [-1, -1, 0, 0, -1])
        c = D.components(layers, rects, links)
        self.assertEqual(len({c[0], c[1], c[2], c[3]}), 1)
        self.assertNotEqual(c[4], c[0])


class Checks(unittest.TestCase):
    def test_pins(self):
        die = {"a": [(1, 0, 0, 2, 2)], "b": [(1, 0, 0, 2, 2)], "c": [(1, 0, 0, 2, 2)], "d": [(1, 0, 0, 2, 2)]}
        blk = {"a": [(1, 0, 0, 2, 2)], "b": [(1, 1, 1, 3, 3)], "c": [(2, 0, 0, 2, 2)], "x": []}
        self.assertEqual(D.compare_pins(die, blk), {"exact": 1, "overlap": 1, "moved": 1, "missing_in_block": 1, "extra_in_block_not_gated": 1})

    def test_landing(self):
        v = (10, 10, 20, 20)
        self.assertEqual(D.classify_landing(v, "VDD", []), "no_block_metal")
        self.assertEqual(D.classify_landing(v, "VDD", [((0, 0, 30, 30), "VSS")]), "other_net")
        self.assertEqual(D.classify_landing(v, "VDD", [((0, 0, 30, 30), "VDD")]), "same_net")
        self.assertEqual(D.classify_landing(v, "VDD", [((0, 0, 15, 30), "VDD")]), "partly_on_same_net")

    def test_rail(self):
        p = (0, -9, 100, 9)
        full = (-10, -9, 200, 9)
        self.assertEqual(D.rail_status(p, "VSS", [(full, "VSS", True)]), "ok")
        self.assertEqual(D.rail_status(p, "VSS", [(full, "VDD", True)]), "other_net")
        self.assertEqual(D.rail_status(p, "VSS", [(full, "VSS", False)]), "floating_rail")
        self.assertEqual(D.rail_status(p, "VSS", [((0, -9, 50, 9), "VSS", True)]), "partial_rail")
        self.assertEqual(D.rail_status(p, "VSS", []), "no_rail")

    def test_rule(self):
        self.assertTrue(D.signal_violation({"M3"}, "strict"))
        self.assertFalse(D.signal_violation({"M2", "M3"}, "m1only"))
        self.assertTrue(D.signal_violation({"M1", "M3"}, "m1only"))
        self.assertFalse(D.signal_violation((), "strict"))
        with self.assertRaises(ValueError):
            D.signal_violation((), "lenient")

    def test_reserve(self):
        with tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False) as f:
            f.write("instance\tcell\nFILLER_1\tDECAPx1\n\n")
        self.assertEqual(D.read_reserve(f.name), {"FILLER_1"})
        os.unlink(f.name)
        self.assertTrue(D.is_fill("FILLERxp5_ASAP7_75t_R"))
        self.assertTrue(D.is_fill("DECAPx10_ASAP7_75t_L"))
        self.assertFalse(D.is_fill("TAPCELL_ASAP7_75t_R"))


class Verdict(unittest.TestCase):
    def part(self, name, fail):
        return {"schema": D.SCHEMA, "rule": "strict", "die": {"sha256": "x", "block_masters": ["a", "b"]}, "masters": {name: {"fail": fail}},
                "die_level": {"std_cells_outside_every_block": 0, "die_has_no_supply_vias": 0, "masters_not_checked": 1}}

    def test_fail_closed(self):
        self.assertEqual(D.verdict({}, {})[0], "FAIL")
        self.assertEqual(D.verdict({"a": {"fail": {}}}, {"masters_not_checked": 1})[0], "FAIL")
        for g in D.GATES:
            self.assertEqual(D.verdict({"a": {"fail": {g: 1}}}, {})[0], "FAIL", g)
        self.assertEqual(D.verdict({"a": {"fail": {}}}, {"masters_not_checked": 0})[0], "PASS")

    def test_merge_rejects_different_physical_strap_ledgers(self):
        common = {"schema": D.SCHEMA, "rule": "column", "die": {"sha256": "one"},
                  "masters": {}}
        with self.assertRaisesRegex(ValueError, "different physical strap ledgers"):
            D.merge([common, common | {"physical_tie_ledger_sha256": "applied"}])

    def test_merge(self):
        self.assertEqual(D.merge([self.part("a", {}), self.part("b", {})])["verdict"], "PASS")
        self.assertEqual(D.merge([self.part("a", {})])["masters_not_checked"], ["b"])
        self.assertEqual(D.merge([self.part("a", {})])["verdict"], "FAIL")
        self.assertEqual(D.merge([self.part("a", {}), self.part("b", {"via_other_net": 3})])["verdict"], "FAIL")
        with self.assertRaises(ValueError):
            D.merge([self.part("a", {}), self.part("a", {})])
        with self.assertRaises(ValueError):
            D.merge([self.part("a", {}), dict(self.part("b", {}), rule="m1only")])


if __name__ == "__main__":
    unittest.main()


def test_levels_above_the_block_tech_are_named_not_a_key_error():
    names = D.LayerNames({1: "M1", 9: "M9"})
    assert names[9] == "M9" and names[13] == "M13"


def test_m1m2_rule_passes_m3_over_a_cell_body_only():
    f = D.signal_violation
    assert f(["M3"], "strict") and not f(["M3"], "m1m2") and f(["M2"], "m1m2") and f(["M1"], "m1m2")


def test_column_rule_needs_a_clear_via_column_on_every_pin():
    m = D
    pin = [(1000, 100, 1018, 200)]
    got = m.column_for(pin, [])
    assert got and got[0] <= 1018 and got[2] >= 1000
    assert m.column_for(pin, [(900, 0, 1100, 400)]) is None                      # block metal above the pin
    assert m.column_for(pin, [(1200, 0, 1300, 400)]) is not None                 # metal beside the column
    assert m.column_for(pin, [], taken=[(800, 0, 1200, 400)]) is None            # the other pin holds it
    assert m.signal_violation(["M3"], "strict") and not m.signal_violation(["M3"], "column")
    assert "cell_column_blocked" in m.GATES


def test_a_one_bit_block_pin_x0_is_the_die_pin_x():
    from die_real_block_check import alias_scalar_pins, compare_pins
    shape = ("M4", 0, 0, 24, 100)
    die = {"x": [shape], "v": [shape], "w": [shape], "z[0]": [shape]}
    block = {"x[0]": [shape], "v": [shape], "v[0]": [shape], "w[0]": [shape], "w[1]": [shape], "z[0]": [shape]}
    assert alias_scalar_pins(set(die), block) == 1
    assert block["x"] == [shape] and "x[0]" not in block and "v[0]" in block and "w[0]" in block
    c = compare_pins(die, block)
    assert c.get("missing_in_block", 0) == 1          # only the real 2-bit bus w, not the renamed scalar x


def test_a_greedy_first_column_does_not_fail_a_cell_that_has_two():
    from die_real_block_check import column_for, columns_exist
    a = ([(100, 100, 400, 100)], [])                      # A can sit anywhere along its shape
    y = ([(100, 100, 118, 100)], [])                      # Y has one place, where A's first choice lands
    first = column_for(a[0], a[1])
    assert column_for(y[0], y[1], [first]) is None        # greedy order alone would call the cell blocked
    assert columns_exist([a, y])
    assert not columns_exist([y, y])


def test_each_expected_pin_shape_must_have_real_metal():
    a = (4, 0, 0, 60, 40)
    b = (7, 200, 0, 270, 40)
    shrunk = (4, 10, 10, 50, 30)
    wrong_layer = (6, *b[1:])
    die_pins = {"absent": [], "empty": [a], "partial": [a, b], "intact": [a, b]}
    block_pins = {"absent": [a], "empty": [], "partial": [a, wrong_layer], "intact": [shrunk, b]}
    assert D.compare_pins(die_pins, block_pins) == {
        "missing_geometry": 2,
        "partly_matched": 1,
        "overlap": 1,
        "extra_in_block_not_gated": 0,
    }
