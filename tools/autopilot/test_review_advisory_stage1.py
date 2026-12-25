"""COORD 12-07: review holds are advisory in the stage-1 profile; they block only on a ROUTE-FATAL citation."""
import json, os, sys, tempfile, unittest
from pathlib import Path
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "netpipe"))
import private_place_review as PPV
import netpipe_kit as NP

SPEC = dict(private={"lane": "x"}, kind="type", die=sorted(PPV.ACTIVE_DIES)[0], item="i")
GOAL = sorted(PPV.ROUTING_GOALS)[0]
CLEAN = {k: "" for k in ("OT_STAGE", "OT_STAGE1_STRICT", "OT_PRIVATE_VISUAL_STRICT")}


@mock.patch.dict(os.environ, CLEAN)
class Private(unittest.TestCase):
    def test_pending_review_does_not_hold_stage1(self):
        self.assertFalse(PPV.gated(SPEC, GOAL, Path(tempfile.mkdtemp()), {}))

    def test_stage2_and_strict_keep_the_hold(self):
        for env in ({"OT_STAGE": "2"}, {"OT_STAGE1_STRICT": "1"}, {"OT_PRIVATE_VISUAL_STRICT": "1"}):
            self.assertTrue(PPV.gated(dict(SPEC, gen_env=env), GOAL), env)

    def test_only_a_route_fatal_citation_holds(self):
        out = Path(tempfile.mkdtemp())
        res = {"visual_request": {"request_id": "r"}}
        for text, held in (("dense clock", False), ("ROUTE-FATAL(inaccessible-pin): pin a under macro", True)):
            (out / PPV.REVIEW).write_text(json.dumps({"verdict": "BAD", "summary": text}))
            self.assertEqual(PPV.gated(SPEC, GOAL, out, res), held, text)


@mock.patch.dict(os.environ, CLEAN)
class Netpipe(unittest.TestCase):
    def test_netpipe_hold_is_advisory_in_stage1(self):
        d = tempfile.mkdtemp()
        with mock.patch.object(NP, "base_dir", lambda k: d), mock.patch.object(NP, "geom_lines", lambda s: []):
            self.assertTrue(NP.review_advisory(d, "abc", ""))
            Path(d, "stage").write_text("2\n")
            self.assertFalse(NP.review_advisory(d, "abc", ""))
        line = "GEOM VERDICT [r] d/i attempt_1: BAD netpipe_odb=abc ROUTE-FATAL(unroutable-overlap): x"
        with mock.patch.object(NP, "base_dir", lambda k: tempfile.mkdtemp()), mock.patch.object(NP, "geom_lines", lambda s: [line]):
            self.assertFalse(NP.review_advisory(d, "abc", "BAD"))


if __name__ == "__main__":
    unittest.main()
