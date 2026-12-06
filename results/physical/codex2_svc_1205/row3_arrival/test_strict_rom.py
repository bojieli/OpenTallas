from pathlib import Path
import unittest
from strict_rom import Unknown, header_values, reg_value

class HeaderTest(unittest.TestCase):
    def test_active_and_inverted_slots(self):
        header = Path(__file__).parent/"headers/dsdv_svc_rs_roles.svh"
        normal = header_values(header, {"OT_SVC_ALLQ"})[2]
        mutant = header_values(header, {"OT_SVC_ALLQ","RTLGAP_MUT_ALLQ_SLOT"})[2]
        self.assertEqual((normal[10], normal[12]), (28,52))
        self.assertEqual((mutant[10], mutant[12]), (52,28))
        self.assertEqual([i for i in range(16) if normal[i] != mutant[i]], [10,12])
        with self.assertRaises(ValueError):
            header_values(header, set())

    def test_unknown_and_short_literals(self):
        for bits in (["0"]*9, ["0"]*11, ["0"]*9+["x"], ["z"]+["0"]*9):
            with self.subTest(bits=bits), self.assertRaises(Unknown):
                reg_value({"ports":{}, "netnames":{"pvs":{"bits":bits}}, "cells":{}}, 9, "pvs", 0, 10)
