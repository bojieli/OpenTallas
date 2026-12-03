#!/usr/bin/env python3
"""KV-HGV3: the row only adds one seat to kv3_hg_v3; netlist inputs, lanes and latency stay as they were."""
import copy
import unittest

import rows_kv_hgv3 as R

BASE = {"partition_types": {R.TYPE: {"relay_sites": {"a.b": [780.0, 1250.0]}, "contents": [1]}, "other": {}},
        "lanes": [{"id": "L1", "fixed_cycles": 0}], "latency": {"lanes": {"L1": {"cycles": 3}}}}


def strip(plan):
    plan = copy.deepcopy(plan)
    plan["partition_types"][R.TYPE]["relay_sites"].pop(R.FLOP, None)
    return plan


class Test(unittest.TestCase):
    def test_only_the_seat(self):
        out, rep = R.apply(BASE)
        self.assertEqual(out["partition_types"][R.TYPE]["relay_sites"][R.FLOP], R.SITE)
        self.assertEqual(strip(out), BASE)
        self.assertEqual(rep["cycles_added"], 0)

    def test_mutant_is_seen(self):
        out, _ = R.apply(BASE)
        out["latency"]["lanes"]["L1"]["cycles"] += 1
        self.assertNotEqual(strip(out), BASE)

    def test_refusals(self):
        out, _ = R.apply(BASE)
        with self.assertRaises(ValueError):
            R.apply(out)
        taken = copy.deepcopy(BASE)
        taken["partition_types"][R.TYPE]["relay_sites"]["x"] = list(R.SITE)
        with self.assertRaises(ValueError):
            R.apply(taken)


if __name__ == "__main__":
    unittest.main()
