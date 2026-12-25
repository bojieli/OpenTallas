"""COREGDS-R2: every path that launches merged_gds_drc.py copies ALL its tool modules (incl. the same-pin witness pair), and a missing
witness is a loud ERROR, never "skipped"."""
import ast
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import merged_gds_drc as M  # noqa: E402

ROOT = HERE.parent
LAUNCH = [ROOT / "die_plan" / "gen_phys.py", ROOT / "die_plan" / "signoff.py", ROOT / "die_plan" / "eco2" / "eco2.py",
          ROOT / "autopilot" / "merged_drc_queue.py"]


def tuples_with(path, marker="merged_gds_drc_pya.py"):
    tree = ast.parse(path.read_text())
    out = []
    for n in ast.walk(tree):
        if isinstance(n, (ast.Tuple, ast.List)):
            vals = [e.value for e in n.elts if isinstance(e, ast.Constant) and isinstance(e.value, str)]
            if marker in vals:
                out.append(set(vals))
    return out


class LaunchFiles(unittest.TestCase):
    def test_every_copy_list_has_all_tool_files(self):
        need = set(M.MGD_TOOL_FILES)
        for p in LAUNCH:
            lists = tuples_with(p)
            self.assertTrue(lists, "%s: no copy list naming merged_gds_drc_pya.py" % p.name)
            for got in lists:
                self.assertTrue(need <= got | {"merged_drc_record.py", "mdrc_extract.py"}, "%s lacks %s" % (p.name, sorted(need - got)))

    def test_tool_files_exist(self):
        for f in M.MGD_TOOL_FILES:
            self.assertTrue((HERE / f).is_file(), f)


class WitnessOrder(unittest.TestCase):
    def test_witness_runs_after_markers_are_written(self):
        import inspect
        run_src, ver_src = inspect.getsource(M.run), inspect.getsource(M._verdict)
        self.assertNotIn("_net_witness(", run_src)            # new_markers.jsonl does not exist yet there
        self.assertLess(ver_src.index("window_compare("), ver_src.index("_net_witness("))
        self.assertLess(ver_src.index("_net_witness("), ver_src.index("apply_witness("))


class CoreOdbs(unittest.TestCase):
    def test_signed_odb_passed_directly_is_used(self):
        d = Path(tempfile.mkdtemp())
        (d / "c.odb").write_text("x")
        self.assertEqual(M.core_odbs([("m", str(d / "c.odb"))]), {"m": str(d / "c.odb")})
        self.assertEqual(M.core_odbs([("m", str(d / "missing.odb"))]), {})


class LoudWitness(unittest.TestCase):
    def _out(self, short=True):
        d = Path(tempfile.mkdtemp())
        (d / "new_markers.jsonl").write_text(('{"category":"SHORT.M4","zone":"x","bbox_dbu":[0,0,1,1],"window":"w"}\n' if short else ""))
        return d

    def test_missing_modules_raise_when_short_markers(self):
        out = self._out()
        saved = sys.modules.get("merged_net_witness")
        sys.modules["merged_net_witness"] = None          # import raises ImportError
        try:
            with self.assertRaises(RuntimeError):
                M.apply_witness({"per_category": {}}, out, "sha")
            self.assertEqual(M.apply_witness({"per_category": {}}, self._out(False), "sha"), {"per_category": {}})
        finally:
            if saved is None:
                del sys.modules["merged_net_witness"]
            else:
                sys.modules["merged_net_witness"] = saved

    def test_recorded_failure_raises(self):
        out = self._out()
        (out / "net_witness_error.json").write_text(json.dumps({"error": "FileNotFoundError"}))
        with self.assertRaises(RuntimeError):
            M.apply_witness({"per_category": {}}, out, "sha")


if __name__ == "__main__":
    unittest.main()
