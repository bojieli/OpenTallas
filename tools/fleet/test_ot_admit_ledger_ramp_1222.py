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


HIST = {"a5d.sh:x": [38.0, 39.0, 40.0, 40.0, 39.5, 38.5, 40.0, 39.0, 40.0, 38.0, 40.0, 39.0]}      # 12 finished runs, tight, largest 40


def charge(entries, live, now, table, env, d=None, hist=None):
    d = d or tempfile.mkdtemp()
    open(f"{d}/ledger.tsv", "w").write("\n".join(L.entry_line(u, g, "a5d.sh:x", "ordinary", now - age, 1800) for u, g, age in entries) + "\n")
    os.chmod(f"{d}/ledger.tsv", 0o644)
    with patch.dict(os.environ, dict(T.ENV, LEDGER_ALL="1", **env)), patch.object(R, "D", d), patch.object(R, "sizes", return_value=table), patch.object(R, "peak_history", return_value=HIST if hist is None else hist), \
            patch.object(R.time, "time", return_value=now):
        return R.ledger_charge(now=now, d=d, live=live)


TAB = {"a5d.sh:x": dict(n=12, live=0, proved=0, peak_gb=40.0, req_gb=0)}
ENT = [("oth-a", 128, 100), ("oth-b", 128, 100), ("oth-c", 128, 100)]
LIVE = {"oth-a": 1.0, "oth-b": 1.0, "oth-c": 1.0}


class Ramp(unittest.TestCase):
    def test_default_charges_the_whole_ask(self):
        tot, _ = charge(ENT, LIVE, NOW + 1000, TAB, {})
        self.assertEqual(round(tot), 3 * 127)

    def test_class_with_a_measured_peak_is_charged_at_most_that(self):
        tot, rows = charge(ENT, LIVE, NOW + 1000, TAB, {"LEDGER_CLASS_CAP_N": "10"})
        self.assertEqual(round(tot), 3 * (48 - 1))                   # max(ceil(1.2 x 40), 40 + 8) = 48, minus 1 GB held

    def test_class_cap_needs_enough_measured_runs(self):
        tab = {"a5d.sh:x": dict(n=3, live=0, proved=0, peak_gb=40.0, req_gb=0)}
        tot, _ = charge(ENT, LIVE, NOW + 1000, tab, {"LEDGER_CLASS_CAP_N": "10"}, hist={"a5d.sh:x": [40.0] * 3})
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
        self.assertEqual(round(tot), 3 * 39)                          # flat for >= 600 s: only what the class peak (40) says will NOT still grow is returned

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


class Review738(unittest.TestCase):
    """PR-REVIEW #738 open points"""

    def test_router_shape_is_never_released_below_its_remaining_growth(self):
        d = tempfile.mkdtemp()
        env = {"LEDGER_FLAT_S": "600", "LEDGER_FLAT_GB": "2"}
        t0 = NOW + 1000
        for k in range(0, 23):                                        # 1 GB for 660 s, then 26 GB
            use = 1.0 if k < 11 else 26.0
            tot, _ = charge([("oth-a", 128, 100 + 60 * k)], {"oth-a": use}, t0 + 60 * k, TAB, env, d)
            if k == 10:
                self.assertGreaterEqual(tot, 25.0)                    # released at 600 s but the 25 GB it is about to take are still charged (40 - 1 = 39)
        self.assertGreaterEqual(tot, 14.0)

    def test_unknown_class_is_never_released(self):
        d = tempfile.mkdtemp()
        env = {"LEDGER_FLAT_S": "600", "LEDGER_FLAT_GB": "2"}
        for k in range(0, 21):
            tot, _ = charge([("oth-a", 128, 100 + 60 * k)], {"oth-a": 1.0}, NOW + 1000 + 60 * k, {}, env, d, hist={})
        self.assertEqual(round(tot), 127)

    def test_sparse_samples_are_not_flat(self):
        t = L.FlatTracker(tempfile.mkdtemp() + "/f.json", 600, 2)
        self.assertFalse(t("u", 1.0, 1000.0))
        self.assertFalse(t("u", 1.0, 1700.0))                        # 700 s later: two points, a 25 GB spike between them unseen
        for k in range(1, 12):                                        # a dense run of samples every 60 s still reaches flat
            r = t("u", 1.0, 1700.0 + 60 * k)
        self.assertTrue(r)

    def test_gap_inside_the_window_breaks_flat(self):
        t = L.FlatTracker(tempfile.mkdtemp() + "/f.json", 600, 2)
        for ts in list(range(0, 301, 30)) + list(range(500, 661, 30)):  # plenty of samples (>= 10 in the window) but a 200 s hole
            r = t("u", 1.0, float(ts))
        self.assertFalse(r)

    def test_class_cap_rules(self):
        H = [38.0, 39.0, 40.0] * 4
        self.assertEqual(L.class_cap("a.sh:x", 128, 40.0, H, 10), 48)                       # max(1.2 x 40, 40 + 8)
        self.assertEqual(L.class_cap("a.sh:x", 35, 10.0, [10.0] * 12, 10), 18)              # small peak: + 8 floor beats 1.2 x
        self.assertIsNone(L.class_cap("a.sh", 128, 40.0, H, 10))                             # bare script class
        self.assertIsNone(L.class_cap("a.sh:x", 128, 40.0, H[:5], 10))                       # too few runs
        self.assertIsNone(L.class_cap("a.sh:x", 128, 100.0, [5.0] * 11 + [100.0], 10))      # loose class: largest > 1.5 x median
        self.assertIsNone(L.class_cap("a.sh:x", 161, 40.0, H, 10))                           # ask above 4 x the peak keeps the full charge

    def test_replay_of_epyc7_admission_log_1222(self):
        """218 ordinary admissions of epyc7 on 12-22 (ledger.tsv joined with peaks.tsv; history = every earlier finished run of the class): the rule never charges
        less than the run's own later peak, and it is honest about how little it relieves"""
        import collections
        hist = collections.defaultdict(list)
        n = capped = under = 0
        old = new = 0.0
        for ln in open(HERE / "fixtures" / "ledger_replay_epyc7_1222.tsv"):
            k, _ts, c, dec, pk = ln.rstrip("\n").split("\t")
            dec, pk = float(dec), float(pk)
            if k == "H":
                hist[c].append(pk)
                continue
            h = hist[c]
            cap = L.class_cap(c, dec, max(h), h, 10) if h else None
            n += 1
            old += dec
            new += min(dec, cap) if cap else dec
            if cap and cap < dec:
                capped += 1
                under += pk > cap
            hist[c].append(pk)
        self.assertEqual(n, 218)
        self.assertEqual(under, 0)                                    # no admitted run peaked above its cap
        self.assertEqual((capped, round(old - new)), (1, 17))        # MEASURED: 1 of 218 admissions is capped, 17 GB of 9342 GB declared relieved


if __name__ == "__main__":
    unittest.main()
