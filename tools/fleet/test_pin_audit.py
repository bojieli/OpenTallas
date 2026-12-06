import unittest
import pin_audit as P

PS = """ 101 500 python3 /home/ubuntu/.local/bin/ot-run --hosts epyc10 --mem 64 --threads 16 --dir /x/a -- bash r.sh
 102 90 python3 -I /home/ubuntu/.local/bin/ot-run --mem 48 --threads 8 --hosts loved-redfish --no-spill --dir /x/b -- bash q
 103 10 python3 /home/ubuntu/.local/bin/ot-run --mem 8 --dir /x/c -- bash free.sh
 104 11 python3 /home/ubuntu/.local/bin/ot-run --hosts epyc8,epyc9 --dir "/x/d e" --mem 4 -- true
"""


class Pin(unittest.TestCase):
    def test_parse(self):
        r = P.parse_ps(PS)
        self.assertEqual([x["pid"] for x in r], ["101", "102", "104"])      # unpinned client skipped
        self.assertEqual(r[1]["hosts"], "epyc7")                            # host-name alias
        self.assertEqual(r[1]["kind"], "strict")
        self.assertEqual(r[2]["dir"], "/x/d e")

    def test_movable(self):
        r = P.parse_ps(PS)
        self.assertTrue(P.movable(r[0], ["epyc10", "epyc9"]))
        self.assertFalse(P.movable(r[0], ["epyc10"]))
        self.assertFalse(P.movable(r[1], ["epyc7", "epyc8"]))               # strict pin never counted movable


if __name__ == "__main__":
    unittest.main()
