"""GROWTH_CAP_FRAC (FLEET-UTIL 12-06): the expected growth charged against MemAvailable is capped at a fraction of it."""
import contextlib, importlib.machinery, importlib.util, io, os, pathlib, unittest
from unittest.mock import patch

P = str(pathlib.Path(__file__).with_name("ot-heavy-reconcile"))
loader = importlib.machinery.SourceFileLoader("ot_heavy_reconcile_gc", P)
R = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_heavy_reconcile_gc", loader))
loader.exec_module(R)
ENV = {"CHARGE_STATED": "0", "SIMPLE_ADMIT": "1", "SIMPLE_PEAK": "1", "STAGE_PEAK": "1", "INV_HEADROOM_GB": "48", "GROWTH_CAP_FRAC": "0.35", "STATIC_JOB_GB": "0"}


def gate(mem, avail, growth, env=ENV):
    with patch.dict(os.environ, env), patch.object(R, "classify", return_value="route.sh"), patch.object(R, "sizes", return_value={}), \
            patch.object(R, "meminfo", return_value=(1000.0, float(avail))), patch.object(R, "running_units_light", return_value=[]), \
            patch.object(R, "stage_growth", return_value=(growth, 38)), patch.object(R, "load_stage_table", return_value={}), \
            patch.object(R, "first_stage_peak", return_value=0), patch.object(R, "peak_history", return_value={}), patch.object(R, "die_slice_gb", return_value=0.0):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            R.gate_locked(mem, ["x"])
        return out.getvalue()


class Cap(unittest.TestCase):
    def test_epyc9_case(self):
        # avail 175, stage growth 163 (38 builds): uncapped 175 - 48 - 163 < 0 refuses even 16 GB; capped growth 61 leaves 66 GB
        self.assertTrue(gate(40, 175, 163).startswith("OK"), gate(40, 175, 163))
        self.assertTrue(gate(40, 175, 163, dict(ENV, GROWTH_CAP_FRAC="10")).startswith("NO"))     # cap off (10 x avail): old behaviour
        self.assertTrue(gate(80, 175, 163).startswith("NO"))                                       # a job larger than what is left still waits

    def test_cap_function(self):
        with patch.dict(os.environ, {"GROWTH_CAP_FRAC": "0.35"}):
            self.assertAlmostEqual(R.growth_cap(200), 70.0)


if __name__ == "__main__":
    unittest.main()
