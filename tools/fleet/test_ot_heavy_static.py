"""STATIC_JOB (FLEET-UTIL 12-06): a <= 24 GB generation job whose class is not place/route/build takes the small lane, not the stage-growth charge."""
import contextlib, importlib.machinery, importlib.util, io, os, pathlib, unittest
from unittest.mock import patch

P = str(pathlib.Path(__file__).with_name("ot-heavy-reconcile"))
loader = importlib.machinery.SourceFileLoader("ot_heavy_reconcile_st", P)
R = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_heavy_reconcile_st", loader))
loader.exec_module(R)


class Static(unittest.TestCase):
    def test_classes(self):
        self.assertTrue(R.static_like(12, "gen1.sh"))
        self.assertTrue(R.static_like(24, "analyze_paths.py"))
        self.assertFalse(R.static_like(25, "gen1.sh"))            # over the static size
        self.assertFalse(R.static_like(12, "run_kit.sh:place"))
        self.assertFalse(R.static_like(12, "route.sh"))
        self.assertFalse(R.static_like(12, "reroute.sh"))
        self.assertFalse(R.static_like(12, "?"))                  # unknown class keeps the full rule

    def test_gate_admits_static_with_growth_charged_to_routes(self):
        env = {"SIMPLE_ADMIT": "1", "SIMPLE_PEAK": "1", "STATIC_JOB_GB": "24", "STAGE_PEAK": "1", "INV_HEADROOM_GB": "48", "SMALL_FLOOR_GB": "36"}
        def gate(mem, cls, avail, growth):
            with patch.dict(os.environ, env), patch.object(R, "classify", return_value=cls), patch.object(R, "sizes", return_value={}), \
                    patch.object(R, "meminfo", return_value=(1000.0, float(avail))), patch.object(R, "running_units_light", return_value=[]), \
                    patch.object(R, "stage_growth", return_value=(growth, 5)), patch.object(R, "load_stage_table", return_value={}), \
                    patch.object(R, "first_stage_peak", return_value=0), patch.object(R, "peak_history", return_value={}), patch.object(R, "die_slice_gb", return_value=0.0):
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    R.gate_locked(mem, ["x"])
                return out.getvalue()
        # 150 GB available, 150 GB of stage growth charged to running routes: a route job waits, the 12 GB gen job is admitted
        self.assertTrue(gate(12, "gen1.sh", 150, 150).startswith("OK"), gate(12, "gen1.sh", 150, 150))
        self.assertTrue(gate(40, "route.sh", 150, 150).startswith("NO"))
        self.assertTrue(gate(12, "route.sh", 150, 150).startswith("NO"))     # same size, build class: full rule


if __name__ == "__main__":
    unittest.main()
