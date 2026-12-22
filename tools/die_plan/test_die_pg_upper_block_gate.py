import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import die_pg_upper_block_gate as G

PLAN = {"die": {"outline_um": [100.0, 100.0]},
        "partition_types": {"A": {"outline_um": [20.0, 30.0]}, "B": {"outline_um": [20.0, 30.0]}},
        "partitions": [{"name": "a0", "type": "A", "orient": "R0", "origin_um": [10.0, 10.0]},
                       {"name": "b0", "type": "B", "orient": "R90", "origin_um": [50.0, 50.0]}]}


def mk(td, a_layer="M12"):
    for t, ly in (("A", a_layer), ("B", "M9")):
        os.makedirs(f"{td}/w/{t}")
        open(f"{td}/w/{t}/wires.tsv", "w").write("#DBU 1000\nS\t%s\t0\t0\t10\t10\tn\tSIGNAL\n" % ly)
    json.dump(PLAN, open(td + "/plan.json", "w"))
    return td + "/plan.json", td + "/w"


class T(unittest.TestCase):
    def test_generated_straps_over_m12_block_fail(self):
        with tempfile.TemporaryDirectory() as td:
            p, w = mk(td)
            self.assertEqual(G.main(["--plan", p, "--wires", w]), 1)

    def test_block_without_upper_metal_is_ignored(self):
        with tempfile.TemporaryDirectory() as td:
            p, w = mk(td, a_layer="M9")
            self.assertEqual(G.main(["--plan", p, "--wires", w]), 0)

    def test_cut_stripes_pass(self):
        with tempfile.TemporaryDirectory() as td:
            p, w = mk(td)
            # footprint x 10..30, y 10..40 um: M12 rows every 4.32 um, cut out of x 5..35; M13 at x=10.8 um cut y 5..45
            m12 = [(c, 0, 4000) for c in range(2160, 100000, 4320)] + [(c, 36000, 100000) for c in range(2160, 100000, 4320)]
            json.dump({"w12": 1080, "w13": 1800, "M12": m12, "M13": [[10800, 0, 4000], [10800, 46000, 100000]]}, open(td + "/s.json", "w"))
            self.assertEqual(G.main(["--plan", p, "--wires", w, "--strap-json", td + "/s.json"]), 0)

    def test_one_piece_left_over_the_footprint_fails(self):
        with tempfile.TemporaryDirectory() as td:
            p, w = mk(td)
            json.dump({"w12": 1080, "w13": 1800, "M12": [[20000, 0, 100000]], "M13": [[90000, 0, 100000]]}, open(td + "/s.json", "w"))
            self.assertEqual(G.main(["--plan", p, "--wires", w, "--strap-json", td + "/s.json"]), 1)

    def test_r90_footprint_swaps(self):
        fp = G.footprints(PLAN, {"B"})[0]
        self.assertEqual(fp[2:], (50000, 50000, 80000, 70000))


    def sj(self, td, **kw):
        d = {"w12": 1080, "w13": 1800, "M12": [[90000, 0, 100000]], "M13": [[90000, 0, 100000]]}
        d.update(kw)
        json.dump(d, open(td + "/s.json", "w"))
        return td + "/s.json"

    def test_strap_json_empty_unknown_or_width_mismatch_fails(self):
        with tempfile.TemporaryDirectory() as td:
            p, w = mk(td)
            self.assertEqual(G.main(["--plan", p, "--wires", w, "--strap-json", self.sj(td)]), 0)
            self.assertEqual(G.main(["--plan", p, "--wires", w, "--strap-json", self.sj(td, M12=[])]), 1)
            self.assertEqual(G.main(["--plan", p, "--wires", w, "--strap-json", self.sj(td, M14=[[1, 2, 3]])]), 1)
            self.assertEqual(G.main(["--plan", p, "--wires", w, "--strap-json", self.sj(td), "--w12", "720"]), 1)
            d = json.load(open(td + "/s.json")); del d["w13"]; json.dump(d, open(td + "/s.json", "w"))
            self.assertEqual(G.main(["--plan", p, "--wires", w, "--strap-json", td + "/s.json"]), 1)

    def test_type_without_dump_fails(self):
        with tempfile.TemporaryDirectory() as td:
            p, w = mk(td)
            os.remove(w + "/B/wires.tsv")
            self.assertEqual(G.main(["--plan", p, "--wires", w, "--strap-json", self.sj(td)]), 1)

    def test_spacing_halo(self):
        # footprint of a0: x 10..30 um, y 10..40 um.  M12 strap 1 nm below it (centre y = 10000 - 540 - 1) fails, 361 nm clear passes
        with tempfile.TemporaryDirectory() as td:
            p, w = mk(td)
            for gap, want in ((1, 1), (361, 0)):
                c = 10000 - 540 - gap
                f = self.sj(td, M12=[[c, 0, 100000]], M13=[[90000, 0, 100000]])
                self.assertEqual(G.main(["--plan", p, "--wires", w, "--strap-json", f]), want, gap)


if __name__ == "__main__":
    unittest.main()
