"""KV-PV 12-08: the bind of record a wave kit reads must equal the plan's own bind (KW_BIND_STALE)"""
import subprocess
import tempfile
import unittest
from pathlib import Path

import kit_wave as KW

FILES = ("bind_report.json", "bind_emit_par.json", "type_defines.json", "asbuilt_sources.json")


def mk(d, name, texts):
    p = Path(d) / name
    p.mkdir()
    for f, t in zip(FILES, texts):
        (p / f).write_text(t)
    return str(p)


class BindPlan(unittest.TestCase):
    def run_cmd(self, a, b):
        return subprocess.run(["bash", "-c", KW.bind_matches_plan_cmd(a, b)], capture_output=True, text=True)

    def test_same_bind_passes(self):
        with tempfile.TemporaryDirectory() as d:
            a = mk(d, "a", ["r", "e", "t", "s"]); b = mk(d, "b", ["r", "e", "t", "s"])
            r = self.run_cmd(a, b)
            self.assertEqual(r.returncode, 0)
            self.assertIn("KW_BIND_MATCHES_PLAN", r.stdout)

    def test_stale_bind_fails_naming_file(self):
        with tempfile.TemporaryDirectory() as d:
            a = mk(d, "a", ["r", "e", "t", "s"]); b = mk(d, "b", ["r", "E", "t", "s"])
            r = self.run_cmd(a, b)
            self.assertEqual(r.returncode, 4)
            self.assertIn("KW_BIND_STALE bind_emit_par.json", r.stdout)

    def test_missing_plan_bind_fails(self):
        with tempfile.TemporaryDirectory() as d:
            a = mk(d, "a", ["r", "e", "t", "s"])
            self.assertEqual(self.run_cmd(a, d + "/none").returncode, 4)


if __name__ == "__main__":
    unittest.main()
