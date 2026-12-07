"""KV via COORD 12-07: a swept bind directory is input-missing, held with its cause, never an infrastructure retry."""
import os, sys, tempfile, time, unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_wave as K

MSG = "ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/KV-HGHI-CLOSURE-1130/e6/gate4/bind"
BIND = "/srv/opentallas-scratch2/claude/KV-HGHI-CLOSURE-1130/e6/gate4/bind"


class AP:
    log = staticmethod(lambda *a: None)


class InputMissing(unittest.TestCase):
    def test_never_a_free_retry(self):
        self.assertEqual(K.input_missing_path(MSG), BIND)
        self.assertEqual(K.infra_retry_kind(dict(status="FAIL", reason=MSG)), "")
        rec = {"class": "INFRA"}
        self.assertFalse(K.free_not_run(rec, MSG))
        self.assertNotIn("status", rec)
        self.assertEqual(K.typed_class("FLOW", "kit_rtl", MSG), "missing_input")
        self.assertEqual(K.input_missing_path(MSG + "\not-run: RAN on epyc8: exit 0"), "")

    def test_a_looping_retry_row_is_held_once_with_its_cause(self):
        d = tempfile.mkdtemp()
        open(os.path.join(d, "kit_rtl.log"), "w").write(MSG + "\n")
        st = {"items": {"k": dict(die="x", item="i", event="e", status="RETRY-INFRA", stage="kit_rtl", dir=d, reason="INFRA-RETRY (not-run)")}}
        with mock.patch.object(K, "note_fail_key") as note, mock.patch.object(K, "path_exists_somewhere", return_value=False):
            self.assertEqual(K.input_missing_sweep(AP, {"dies": {"x": {"event": "e"}}}, st), ["k"])
            self.assertEqual(K.input_missing_sweep(AP, {"dies": {"x": {"event": "e"}}}, st), [])
        r = st["items"]["k"]
        self.assertEqual((r["status"], r["class"], r["input_missing"]), ("FAIL", "FLOW", BIND))
        self.assertIn(BIND, K.missing_paths(r["reason"]))
        self.assertEqual(note.call_count, 1)

    def test_the_relaunch_gate_holds_until_the_input_is_back(self):
        st = {"items": {"k": dict(die="x", item="i", block_sha="b", status="FAIL", input_missing=BIND, blocked="BLOCKED-INPUT-MISSING")}}
        with mock.patch.object(K, "path_exists_somewhere", return_value=False):
            blocked, why, _ = K.fail_key_gate({"dies": {}}, st, "x", "i", "b")
        self.assertTrue(blocked)
        self.assertIn(BIND, why)
        self.assertEqual(st["items"]["k"]["blocked"], "BLOCKED-INPUT-MISSING")
        with mock.patch.object(K, "path_exists_somewhere", return_value=True):
            self.assertEqual(K.input_missing_hold({"dies": {}}, st, "x", "i", "b"), "")
        self.assertNotIn("blocked", st["items"]["k"])
        self.assertEqual(st["items"]["k"]["status"], "RETRY-INFRA")

    def test_a_restored_input_requeues_once(self):
        d = tempfile.mkdtemp()
        open(os.path.join(d, "kit_rtl.log"), "w").write(MSG + "\n")
        st = {"items": {"k": dict(die="x", item="i", status="FAIL", stage="kit_rtl", dir=d, reason="r")}}
        with mock.patch.object(K, "path_exists_somewhere", return_value=True):
            self.assertEqual(K.input_missing_sweep(AP, {"dies": {}}, st), [])
            self.assertEqual(st["items"]["k"]["status"], "RETRY-INFRA")
            st["items"]["k"]["status"] = "FAIL"
            K.input_missing_sweep(AP, {"dies": {}}, st)
        self.assertEqual(st["items"]["k"]["status"], "FAIL")

    def test_the_classifier_does_not_call_it_infra(self):
        self.assertIsNone(K.infra_not_run_line(MSG))
        cls, why = K.classify("kit_rtl", MSG)[:2]
        self.assertEqual(cls, "FLOW")
        self.assertIn(BIND, why)

    def test_ordinary_not_run_still_retries(self):
        self.assertEqual(K.infra_retry_kind(dict(status="FAIL", reason="ot-run: NOT RUN: no host with --dir has 60 GB")), "not-run")


if __name__ == "__main__":
    unittest.main()
