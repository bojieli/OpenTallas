"""COORD 12-22 (RESERVE): the ledger ramp charge is declared - held, but (1) never more than 1.2 x the measured peak of a class with LEDGER_CLASS_CAP_N runs,
(2) it ends when the unit's use has been flat for LEDGER_FLAT_S.  Three die_s81_a5d jobs asking 128 GB and holding 1 GB blocked epyc7 (-238 GB)."""
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_ot_admit_ledger_double_count_1222 as T  # noqa: E402
import ot_admit_ledger as L  # noqa: E402

R, NOW = T.R, T.NOW


def charge(entries, live, now, table, env, d=None):
    d = d or tempfile.mkdtemp()
    open(f"{d}/ledger.tsv", "w").write("\n".join(L.entry_line(u, g, "a5d.sh:x", "ordinary", now - age, 1800) for u, g, age in entries) + "\n")
    os.chmod(f"{d}/ledger.tsv", 0o644)
    with patch.dict(os.environ, dict(T.ENV, LEDGER_ALL="1", **env)), patch.object(R, "D", d), patch.object(R, "sizes", return_value=table), \
            patch.object(R.time, "time", return_value=now):
        return R.ledger_charge(now=now, d=d, live=live)


TAB = {"a5d.sh:x": dict(n=12, live=0, proved=0, peak_gb=30.0, req_gb=0)}
ENT = [("oth-a", 128, 100), ("oth-b", 128, 100), ("oth-c", 128, 100)]
LIVE = {"oth-a": 1.0, "oth-b": 1.0, "oth-c": 1.0}


class Ramp(unittest.TestCase):
    def test_default_charges_the_whole_ask(self):
        tot, _ = charge(ENT, LIVE, NOW + 1000, TAB, {})
        self.assertEqual(round(tot), 3 * 127)

    def test_class_with_a_measured_peak_is_charged_at_most_that(self):
        tot, rows = charge(ENT, LIVE, NOW + 1000, TAB, {"LEDGER_CLASS_CAP_N": "10"})
        self.assertEqual(round(tot), 3 * (36 - 1))                   # ceil(1.2 x 30) = 36, minus 1 GB held

    def test_class_cap_needs_enough_measured_runs(self):
        tab = {"a5d.sh:x": dict(n=3, live=0, proved=0, peak_gb=30.0, req_gb=0)}
        tot, _ = charge(ENT, LIVE, NOW + 1000, tab, {"LEDGER_CLASS_CAP_N": "10"})
        self.assertEqual(round(tot), 3 * 127)
        tot, _ = charge(ENT, LIVE, NOW + 1000, {}, {"LEDGER_CLASS_CAP_N": "10"})        # a class without a table row: the ask
        self.assertEqual(round(tot), 3 * 127)

    def test_cap_never_raises_a_small_ask(self):
        tot, _ = charge([("oth-a", 20, 100)], {"oth-a": 1.0}, NOW + 1000, TAB, {"LEDGER_CLASS_CAP_N": "10"})
        self.assertEqual(round(tot), 19)

    def test_flat_use_for_ten_minutes_gives_the_charge_back(self):
        d = tempfile.mkdtemp()
        env = {"LEDGER_FLAT_S": "600", "LEDGER_FLAT_GB": "2"}
        t0 = NOW + 1000
        for k in range(0, 21):                                        # one sample a minute, 20 minutes, use stays at 1-2 GB
            tot, _ = charge([(u, g, a + 60 * k) for u, g, a in ENT], {u: 1.0 + (k % 2) * 0.5 for u in LIVE}, t0 + 60 * k, TAB, env, d)
            if k < 10:
                self.assertGreater(tot, 300, k)                       # still ramping: charged
        self.assertEqual(tot, 0.0)                                    # flat for >= 600 s: charge returned

    def test_growing_use_keeps_the_charge(self):
        d = tempfile.mkdtemp()
        env = {"LEDGER_FLAT_S": "600", "LEDGER_FLAT_GB": "2"}
        t0 = NOW + 1000
        for k in range(0, 21):
            tot, _ = charge([("oth-a", 128, 100 + 60 * k)], {"oth-a": 1.0 + 3 * k}, t0 + 60 * k, TAB, env, d)
        self.assertGreater(tot, 0.0)

    def test_flat_knob_off_by_default(self):
        d = tempfile.mkdtemp()
        for k in range(0, 21):
            tot, _ = charge([("oth-a", 128, 100 + 60 * k)], {"oth-a": 1.0}, NOW + 1000 + 60 * k, TAB, {}, d)
        self.assertGreater(tot, 100)
        self.assertFalse(os.path.exists(f"{d}/ledger.flat.json"))


if __name__ == "__main__":
    unittest.main()
