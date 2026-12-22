import json
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import plan_pins_from_views as M  # noqa: E402

PLAN = ('{"partition_types":{"t":{"outline_um":[100.0,50.0],"clock":{"edge_clocks":[{"port":"fclk_in_a","tap_um":[2.144,10.0]},'
        '{"port":"fclk_in_b","tap_um":[2.144,10.0]}],"landing_contract":{"pins":[{"name":"fclk_in_a","xy_um":[2.144,10.0]},'
        '{"name":"c_x","note":"n","xy_um":[50.0,2.656]}]}}},"u":{"outline_um":[10,10],"clock":{}}}}')
LEF = """MACRO t_part
  SIZE 100 BY 50 ;
  PIN fclk_in_a
    PORT
      LAYER M7 ;
        RECT 2.0 9.6 2.288 10.4 ;
    END
  END fclk_in_a
  PIN fclk_in_b
    PORT
      LAYER M7 ;
        RECT 2.0 12.176 2.288 12.976 ;
    END
  END fclk_in_b
  PIN c_x
    PORT
      LAYER M7 ;
        RECT 50.0 2.0 50.032 2.8 ;
    END
  END c_x
END t_part
"""


class PinsFromViews(unittest.TestCase):
    def run_it(self, lef, extra=()):
        d = tempfile.mkdtemp()
        os.makedirs(os.path.join(d, "v", "t"))
        with open(os.path.join(d, "v", "t", "t_part.lef"), "w") as f:
            f.write(lef)
        with open(os.path.join(d, "p.json"), "w") as f:
            f.write(PLAN)
        rc = M.main([os.path.join(d, "p.json"), os.path.join(d, "o.json"), "--views", os.path.join(d, "v"), *extra])
        return rc, d

    def test_coincident_tap_moves_to_the_counted_pin_and_only_it(self):
        rc, d = self.run_it(LEF)
        self.assertEqual(rc, 0)
        o = json.load(open(os.path.join(d, "o.json")))
        ec = {e["port"]: e["tap_um"] for e in o["partition_types"]["t"]["clock"]["edge_clocks"]}
        self.assertEqual(ec["fclk_in_a"], [2.144, 10.0])
        self.assertEqual(ec["fclk_in_b"], [2.144, 12.576])
        self.assertEqual(o["partition_types"]["t"]["clock"]["landing_contract"]["pins"][1]["xy_um"][0], 50.016)

    def test_rest_of_file_is_byte_identical_and_input_untouched(self):
        rc, d = self.run_it(LEF)
        self.assertEqual(open(os.path.join(d, "p.json")).read(), PLAN)
        a, b = PLAN, open(os.path.join(d, "o.json")).read()
        self.assertEqual(a[:a.index("fclk_in_b")], b[:a.index("fclk_in_b")])

    def test_size_mismatch_type_is_skipped(self):
        rc, d = self.run_it(LEF.replace("SIZE 100 BY 50", "SIZE 99 BY 50"))
        o = json.load(open(os.path.join(d, "o.json")))
        self.assertEqual(o["partition_types"]["t"]["clock"]["edge_clocks"][1]["tap_um"], [2.144, 10.0])

    def test_output_must_be_a_new_file(self):
        d = tempfile.mkdtemp()
        p = os.path.join(d, "p.json")
        with open(p, "w") as f:
            f.write(PLAN)
        self.assertEqual(M.main([p, p, "--views", d]), 2)


if __name__ == "__main__":
    unittest.main()
