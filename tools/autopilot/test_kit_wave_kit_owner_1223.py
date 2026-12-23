import fcntl, json, os, tempfile, unittest
from unittest import mock
from pathlib import Path
from test_kit_wave import KW


class KitOwnerClaim(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.a = Path(self.t.name) / "a"; self.b = Path(self.t.name) / "b"
        self.a.mkdir(); self.b.mkdir()
        self.claim = json.dumps({"spec_dir": str(self.a)})
    def tearDown(self):
        self.t.cleanup()
    def active(self, rc):
        return mock.patch.object(KW.subprocess, "run", return_value=mock.Mock(returncode=rc))
    def test_free_and_own(self):
        self.assertIsNone(KW.kit_claim_verdict("", self.b))
        self.assertIsNone(KW.kit_claim_verdict(self.claim, self.a))
    def test_active_unit_refuses(self):
        (self.a / "place_service.json").write_text(json.dumps({"unit": "kwp-x"}))
        with self.active(0):
            self.assertIn("in use", KW.kit_claim_verdict(self.claim, self.b))
    def test_dead_owner_released(self):
        (self.a / "place_service.json").write_text(json.dumps({"unit": "kwp-x"}))
        with self.active(3):
            self.assertIsNone(KW.kit_claim_verdict(self.claim, self.b))
    def test_locked_controller_refuses(self):
        with open(self.a / ".private_run.lock", "a") as lk:
            fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self.assertIn("controller running", KW.kit_claim_verdict(self.claim, self.b))
    def test_garbage_claim_fails_closed(self):
        self.assertIn("unreadable", KW.kit_claim_verdict("{nope", self.b))

    def test_wipe_sites_are_guarded(self):
        src = Path(KW.__file__).read_text()
        self.assertIn('claim_kit_path("mkdir")', src)
        self.assertIn('claim_kit_path("kit_rtl_prepare_gen")', src)


if __name__ == "__main__":
    unittest.main()
