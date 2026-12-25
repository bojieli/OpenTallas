"""B7 LAUNCH-PREFLIGHT (COORD 12-11): one preflight before every ot-run of the close/sign-off pipeline."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ot_run_preflight as P  # noqa: E402


class TestInputs(unittest.TestCase):
    def test_missing_and_present(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "present.txt"
            f.write_text("x")
            probs = P.check_inputs([str(f), str(Path(t) / "gone.txt"), t])
            self.assertEqual(len(probs), 1)
            self.assertIn("gone.txt", probs[0])


class TestConfigKeys(unittest.TestCase):
    def test_json_config(self):
        with tempfile.TemporaryDirectory() as t:
            c = Path(t) / "cfg.json"
            c.write_text(json.dumps({"A": "1", "B": ""}))
            probs = P.check_config_keys(str(c), ["A", "B", "C"])
            self.assertEqual(len(probs), 2)
            self.assertTrue(any("B" in p for p in probs))
            self.assertTrue(any("C" in p for p in probs))

    def test_makefile_config_last_override_wins(self):
        with tempfile.TemporaryDirectory() as t:
            c = Path(t) / "config.mk"
            c.write_text("export MAX_ROUTING_LAYER = M9\noverride export MAX_ROUTING_LAYER := M11\nexport EMPTY =\n")
            cfg = P.load_config(str(c))
            self.assertEqual(cfg["MAX_ROUTING_LAYER"], "M11")
            probs = P.check_config_keys(str(c), ["MAX_ROUTING_LAYER", "EMPTY", "MISSING"])
            self.assertEqual(len(probs), 2)

    def test_key_without_config_is_a_problem(self):
        self.assertEqual(P.check_config_keys(None, ["A"]), ["config key requested (A) but --config not given"])

    def test_no_keys_requested_is_clean(self):
        self.assertEqual(P.check_config_keys(None, []), [])
        self.assertEqual(P.check_config_keys("/nowhere", []), [])


class TestWorkdir(unittest.TestCase):
    def test_creates_and_writes(self):
        with tempfile.TemporaryDirectory() as t:
            d = str(Path(t) / "new" / "nested")
            self.assertEqual(P.check_workdir(d), [])
            self.assertTrue(Path(d).is_dir())
            self.assertFalse(list(Path(d).glob(".ot_run_preflight_probe_*")))  # probe file cleaned up

    def test_blocked_by_a_file_in_the_way(self):
        with tempfile.TemporaryDirectory() as t:
            blocker = Path(t) / "blocker"
            blocker.write_text("x")
            probs = P.check_workdir(str(blocker / "sub"))
            self.assertEqual(len(probs), 1)

    def test_none_is_clean(self):
        self.assertEqual(P.check_workdir(None), [])


class TestTools(unittest.TestCase):
    def test_present_and_missing(self):
        probs = P.check_tools(["python3", "ot-run-tool-that-does-not-exist-xyz"])
        self.assertEqual(len(probs), 1)
        self.assertIn("ot-run-tool-that-does-not-exist-xyz", probs[0])


class TestDrtLegacy(unittest.TestCase):
    def test_no_kit_is_clean(self):
        self.assertEqual(P.check_drt_legacy(None), [])

    def test_no_config_mk_is_clean(self):
        with tempfile.TemporaryDirectory() as t:
            self.assertEqual(P.check_drt_legacy(t), [])  # legacy_gate.grt_layer_check: no config.mk -> None -> []

    def test_mismatch_after_resume_is_caught(self):
        with tempfile.TemporaryDirectory() as t:
            kit = Path(t)
            (kit / "config.mk").write_text("export MAX_ROUTING_LAYER = M11\n")  # edited after floorplan
            log_dir = kit / "run" / "logs" / "asap7" / "d" / "base"
            log_dir.mkdir(parents=True)
            (log_dir / "5_1_grt.log").write_text("[INFO GRT-0021] Max routing layer: M9.\n")  # floorplanned at M9
            probs = P.check_drt_legacy(str(kit))
            self.assertEqual(len(probs), 1)
            self.assertIn("M9", probs[0])
            self.assertIn("M11", probs[0])

    def test_match_is_clean(self):
        with tempfile.TemporaryDirectory() as t:
            kit = Path(t)
            (kit / "config.mk").write_text("export MAX_ROUTING_LAYER = M9\n")
            log_dir = kit / "run" / "logs" / "asap7" / "d" / "base"
            log_dir.mkdir(parents=True)
            (log_dir / "5_1_grt.log").write_text("[INFO GRT-0021] Max routing layer: M9.\n")
            self.assertEqual(P.check_drt_legacy(str(kit)), [])


class TestPreflightAndMain(unittest.TestCase):
    def test_full_list_not_first_problem(self):
        class A:
            input = ["/nowhere/a", "/nowhere/b"]
            config = None
            require_key = ["X"]
            workdir = None
            tool = ["ot-run-tool-that-does-not-exist-xyz"]
            kit = None
        probs = P.preflight(A())
        self.assertEqual(len(probs), 4)  # 2 inputs + 1 key + 1 tool, every one reported

    def test_main_exit_codes(self):
        self.assertEqual(P.main(["--tool", "python3"]), 0)
        self.assertEqual(P.main(["--tool", "ot-run-tool-that-does-not-exist-xyz"]), 1)


if __name__ == "__main__":
    unittest.main()
