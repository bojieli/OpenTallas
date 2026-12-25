"""S81-COL-REP: the kit runner mounts the COREGDS-PACK read-only so the in-container merged DRC finds pack core GDS."""
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as GP  # noqa: E402


def child_script():
    m = re.search(r"<<.KWCHILD.\n(.*?)\nKWCHILD\n", GP.RUN_KIT, re.S)
    return m.group(1)


def mounts(kit, env):
    r = subprocess.run([sys.executable, "-I", "-", str(kit)], input=child_script(), text=True, capture_output=True,
                       env=dict(os.environ, **env))
    assert r.returncode == 0, r.stderr
    return r.stdout.split()


class PackMount(unittest.TestCase):
    def test_pack_mounted_when_kit_has_views(self):
        with tempfile.TemporaryDirectory() as t:
            k, pack = Path(t, "kit"), Path(t, "pack")
            (k / "macros").mkdir(parents=True)
            pack.mkdir()
            (k / "macros" / "a.lef").write_text("MACRO a\n")
            self.assertEqual(mounts(k, {"OT_CORE_GDS_PACK": str(pack)}), [str(pack)])

    def test_no_views_no_mount(self):
        with tempfile.TemporaryDirectory() as t:
            k, pack = Path(t, "kit"), Path(t, "pack")
            k.mkdir()
            pack.mkdir()
            self.assertEqual(mounts(k, {"OT_CORE_GDS_PACK": str(pack)}), [])


if __name__ == "__main__":
    unittest.main()
