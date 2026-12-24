"""grid_residue.py (M11-SVC-HI v2, vendored byte-identical, sha256 0f53e788...): exit 1 on residues the base type never had."""
import json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def run(base, grown):
    d = tempfile.mkdtemp(); b, g = os.path.join(d, "b.json"), os.path.join(d, "g.json")
    json.dump({"partition_types": {"T": base}}, open(b, "w")); json.dump({"partition_types": {"T": grown}}, open(g, "w"))
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "grid_residue.py"), b, g, "T"], capture_output=True, text=True)
    return r.returncode, r.stdout


BASE = {"outline_um": [100.0, 100.0], "clock": {"tap_um": [0.054 * 10, 0.27 * 4]}}


class GridResidue(unittest.TestCase):
    def test_lattice_translation_passes(self):
        rc, out = run(BASE, {"outline_um": [100.0, 200.0], "clock": {"tap_um": [0.054 * 10 + 8.64, 0.27 * 4 + 8.64]}})
        self.assertEqual(rc, 0, out); self.assertIn("classes with new residues: 0", out)

    def test_off_lattice_point_fails(self):
        rc, out = run(BASE, {"outline_um": [100.0, 200.0], "clock": {"tap_um": [0.054 * 10 + 0.02, 0.27 * 4]}})
        self.assertEqual(rc, 1); self.assertIn("NEW residue", out)

    def test_window_along_face_scalars_use_either_pitch(self):
        base = {"outline_um": [100.0, 100.0], "clock": {"x_window_um": [0.054 * 3, 0.27 * 5]}}
        ok = {"outline_um": [100.0, 100.0], "clock": {"x_window_um": [0.27 * 7, 0.054 * 9]}}
        self.assertEqual(run(base, ok)[0], 0)
        self.assertEqual(run(base, {"outline_um": [100.0, 100.0], "clock": {"x_window_um": [0.1, 0.27]}})[0], 1)


if __name__ == "__main__":
    unittest.main()
