"""SHARED-CODE 11-29 (OWNER 11-28 no pinned rt): an apply never re-pins a die to its candidate's seal rt; the die keeps rt/current"""
import json
import unittest
from unittest import mock

import apply_reviewed_tree_marker as A
from test_apply_reviewed_tree_marker import TC, apply, cand, mk

SEAL = "b71c5218e0b5f4acad7d41c239464bb36c1eaf0d"


class FollowCurrent(unittest.TestCase):
    def _die(self, c):
        return json.loads((c / "autopilot/kit_wave.json").read_text())["dies"]["kv"]

    def test_seal_rt_is_recorded_not_pinned(self):
        c = mk({"tools_sha": "current"})
        with mock.patch.object(A, "check_tools_pin", lambda mc, *a: None):
            res = apply(c, dict(cand(), config={"event": "E1", "tools_sha": SEAL}), "/x/old", "E0", pilot_item="t1", TC=TC)
        d = self._die(c)
        self.assertEqual((d["tools_sha"], d["tools_sha_sealed"]), ("current", SEAL))
        self.assertIn("APPLY-KEPT tools_sha", json.dumps(res))

    def test_a_pinned_die_moves_to_current_too(self):
        c = mk({"tools_sha": "7a4ba2b79cff"})
        with mock.patch.object(A, "check_tools_pin", lambda mc, *a: None):
            apply(c, dict(cand(), config={"event": "E1", "tools_sha": SEAL}), "/x/old", "E0", pilot_item="t1", TC=TC)
        self.assertEqual(self._die(c)["tools_sha"], "current")

    def test_explicit_pin_is_kept(self):
        c = mk({"tools_sha": "current"})
        with mock.patch.object(A, "check_tools_pin", lambda mc, *a: None):
            apply(c, dict(cand(), config={"event": "E1", "tools_sha": SEAL, "tools_sha_pin": True}), "/x/old", "E0", pilot_item="t1", TC=TC)
        self.assertEqual(self._die(c)["tools_sha"], SEAL)

    def test_no_tools_sha_in_candidate_leaves_the_die_alone(self):
        c = mk({"tools_sha": "current"})
        apply(c, dict(cand(), config={"event": "E1"}), "/x/old", "E0", pilot_item="t1", TC=TC)
        d = self._die(c)
        self.assertEqual(d["tools_sha"], "current")
        self.assertNotIn("tools_sha_sealed", d)


if __name__ == "__main__":
    unittest.main()
