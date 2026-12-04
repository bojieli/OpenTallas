import json, sys, types, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaf_court_restage as C


class Restage(unittest.TestCase):
    def test_refused_class(self):
        self.assertEqual(C.refused_class("REFUSED hop 464 um > 405 on hi u_lf.u_vp.g_ln[10].u_l with 3 stages {'a': [1, 2]}"), "hi")
        self.assertEqual(C.refused_class("REFUSED hop 423 um > 405 on ho u_lf.u_vp.g_ln[10].u_l with 3 stages"), "ho")
        self.assertIsNone(C.refused_class("REFUSED no slot for ['u_lf.u_vp.g_ln[12].u_l'] (tier 1; outline growth)"))
        self.assertIsNone(C.refused_class("moved"))

    def test_loop_adds_the_refused_class_until_it_moves(self):
        seq = ["REFUSED hop 464 um > 405 on hi u_lf.x with 3 stages", "REFUSED hop 430 um > 405 on ho u_lf.x with 3 stages", "moved"]
        calls, adds = [], []

        def fake(cmd, **kw):
            if "court" in cmd:
                res = seq[len(calls)]
                calls.append(res)
                rep = cmd[cmd.index("court") + 3]
                json.dump([{"result": res}], open(rep, "w"))
            else:
                adds.append([cmd[i + 1] for i, a in enumerate(cmd) if a == "--add"])
            return types.SimpleNamespace(returncode=0, stdout="", stderr="")
        real = C.subprocess.run
        C.subprocess.run = fake
        try:
            import tempfile
            d = tempfile.mkdtemp()
            rc = C.run("in.json", d + "/out.json", d + "/rep.json", "t35")
        finally:
            C.subprocess.run = real
        self.assertEqual(rc, 0)
        rep = json.load(open(d + "/rep.json"))
        self.assertEqual(rep["cycles_added"], {"hi": 1, "ho": 1})
        self.assertEqual(adds[-1], ["hi:1", "ho:1"])

    def test_no_hop_refusal_stops(self):
        def fake(cmd, **kw):
            if "court" in cmd:
                json.dump([{"result": "REFUSED no slot for x"}], open(cmd[cmd.index("court") + 3], "w"))
            return types.SimpleNamespace(returncode=2, stdout="", stderr="")
        real = C.subprocess.run
        C.subprocess.run = fake
        try:
            import tempfile
            d = tempfile.mkdtemp()
            self.assertEqual(C.run("in.json", d + "/o.json", d + "/r.json", "t72"), 2)
        finally:
            C.subprocess.run = real
