import tempfile, unittest
from pathlib import Path

import kit_resume as KR


class RouteBindHeal(unittest.TestCase):
    def run_case(self, with_bind):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        k, src = Path(d.name) / "kit", Path(d.name) / "rt" / "current" / "tools" / "die_plan"
        k.mkdir()
        src.mkdir(parents=True)
        (src / "route_bind_need.py").write_text("X = 1\n")
        (k / "signoff.py").write_text("print()\n")
        if with_bind:
            (k / "route_bind.py").write_text("import json\nimport route_bind_need as RBN  # noqa\n")
        got = KR.toolcheck(str(k), rt_root=str(Path(d.name) / "rt"))
        return k, got

    def test_the_imported_module_is_healed_beside_route_bind(self):
        k, got = self.run_case(True)
        self.assertTrue((k / "route_bind_need.py").is_file())
        self.assertEqual([n for n, _s in got["healed"]], ["route_bind_need.py"])

    def test_a_kit_without_route_bind_gets_nothing(self):
        k, got = self.run_case(False)
        self.assertFalse((k / "route_bind_need.py").exists())


if __name__ == "__main__":
    unittest.main()
