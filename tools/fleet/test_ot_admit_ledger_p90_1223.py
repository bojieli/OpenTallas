"""FLEET-FIX 12-23 (COORD): ledger charge = min(request, class p90 of this host's completed peaks, >= 3 runs, else the request) - RSS now, for ORDINARY
entries; free() / ot-run --status computes the gate's own terms.

Fixture = hub 19:2x: seven ordinary jobs admitted 6-8 min ago (sign-off 77, merged DRC 48, route_bind 72, drc_truth 40 ...) with 8-27 GB resident were
charged 351 GB by their requests, MemAvailable 513, headroom 128: the gate said 11 GB, `ot-run --status` said 349.  The 12-16 danger that must stay held:
sixteen workers admitted within 17 s, each holding ~0 GB in MemAvailable when the next gate reads it."""
import contextlib
import importlib.machinery
import importlib.util
import io
import json
import os
import pathlib
import sys
import tempfile
import unittest
from unittest.mock import patch

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ot_admit_ledger as L  # noqa: E402


def load():
    ld = importlib.machinery.SourceFileLoader("ot_heavy_reconcile_p90", str(HERE / "ot-heavy-reconcile"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_heavy_reconcile_p90", ld))
    argv, sys.argv = sys.argv, ["x"]
    try:
        ld.exec_module(m)
    finally:
        sys.argv = argv
    return m


R = load()
NOW = 2_000_000.0


def ents(*rows):
    return L.parse("\n".join(L.entry_line(u, d, c, p, t) for u, d, c, p, t in rows))


class UnrampedP90(unittest.TestCase):
    P90 = {"signoff.py:run": 45.0, "route_bind.py:check": 41.0, "drc_truth.py": None, "merged_gds_drc.py:run": 17.0}

    def charge(self, rows, live, p90=True, now=NOW + 400):
        return L.unramped_gb(ents(*rows), now, live, None, ordinary_min_gb=32, p90_of=(lambda c: self.P90.get(c)) if p90 else None)

    def test_charge_is_min_of_request_and_class_p90_minus_rss(self):
        tot, rows = self.charge([("u1", 77, "signoff.py:run", "ordinary", NOW)], {"u1": 11.0})
        self.assertEqual((tot, rows), (34.0, [("u1", 45.0, 11.0, 34.0)]))                  # 45 - 11, not 77 - 11 = 66
        self.assertEqual(self.charge([("u1", 77, "signoff.py:run", "ordinary", NOW)], {"u1": 11.0}, p90=False)[0], 66.0)

    def test_the_four_classes_are_separate(self):
        rows = [("a", 77, "signoff.py:run", "ordinary", NOW), ("b", 72, "route_bind.py:check", "ordinary", NOW),
                ("c", 40, "drc_truth.py", "ordinary", NOW), ("d", 48, "merged_gds_drc.py:run", "ordinary", NOW)]
        tot, got = self.charge(rows, {u: 0.0 for u in "abcd"})
        self.assertEqual({r[0]: r[3] for r in got}, {"a": 45.0, "b": 41.0, "c": 40.0, "d": 17.0})   # drc_truth has < 3 runs: its request

    def test_p90_above_the_request_never_raises_the_charge(self):
        tot, _ = self.charge([("u", 40, "signoff.py:run", "ordinary", NOW)], {"u": 0.0})
        self.assertEqual(tot, 40.0)

    def test_a_job_past_its_p90_holds_nothing(self):
        self.assertEqual(self.charge([("u", 77, "signoff.py:run", "ordinary", NOW)], {"u": 50.0})[0], 0.0)

    def test_the_rss_term_is_kept(self):                          # mutation: charge without RSS -> this goes red
        tot, _ = self.charge([("u", 48, "merged_gds_drc.py:run", "ordinary", NOW)], {"u": 12.0})
        self.assertEqual(tot, 5.0)                                # 17 - 12
        self.assertEqual(self.charge([("u", 48, "merged_gds_drc.py:run", "ordinary", NOW)], {"u": 0.0})[0], 17.0)

    def test_the_window_is_kept(self):                            # mutation: charge without the window -> this goes red
        e = [("u", 77, "signoff.py:run", "ordinary", NOW)]
        self.assertGreater(self.charge(e, {"u": 1.0}, now=NOW + 599)[0], 0)
        self.assertEqual(self.charge(e, {"u": 1.0}, now=NOW + 600)[0], 0.0)

    def test_a_unit_without_a_scope_is_charged_the_capped_size_for_the_grace_period(self):
        self.assertEqual(self.charge([("u", 77, "signoff.py:run", "ordinary", NOW)], {}, now=NOW + 60)[0], 45.0)
        self.assertEqual(self.charge([("u", 77, "signoff.py:run", "ordinary", NOW)], {}, now=NOW + 300)[0], 0.0)

    def test_die_and_plan_entries_keep_the_full_request(self):
        for prio in ("die", "plan", "bypass"):
            self.assertEqual(self.charge([("u", 77, "signoff.py:run", prio, NOW)], {"u": 11.0})[0], 66.0, prio)


class LedgerChargeInTheGate(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def write(self, lines):
        p = f"{self.d}/ledger.tsv"
        open(p, "w").write("\n".join(lines) + "\n")
        os.chmod(p, 0o644)

    def run_ledger(self, h, live, env=None):
        with patch.dict(os.environ, dict({"OT_HEAVY_CONF": "/nonexistent"}, **(env or {}))), patch.object(R, "D", self.d), \
                patch.object(R, "peak_history", return_value=h), patch.object(R.time, "time", return_value=NOW + 400):
            return R.ledger_charge(live=live, avail=500.0)

    def test_three_runs_cap_the_request_and_fewer_do_not(self):
        self.write([L.entry_line("m", 48, "merged_gds_drc.py:run", "ordinary", NOW), L.entry_line("s", 77, "signoff.py:run", "ordinary", NOW)])
        h = R.PeakHist()
        h["merged_gds_drc.py:run"] = [14.13, 14.54, 15.5, 16.77]
        h["signoff.py:run"] = [23.5]                                  # one completed run: not history
        tot, rows = self.run_ledger(h, {"m": 8.0, "s": 11.0})
        self.assertEqual(sorted((r[0], round(r[1], 2), round(r[3], 2)) for r in rows), [("m", 16.77, 8.77), ("s", 77.0, 66.0)])

    def test_ledger_p90_off_restores_the_request(self):
        self.write([L.entry_line("m", 48, "merged_gds_drc.py:run", "ordinary", NOW)])
        h = R.PeakHist()
        h["merged_gds_drc.py:run"] = [14.0, 15.0, 16.0]
        self.assertEqual(self.run_ledger(h, {"m": 8.0}, {"LEDGER_P90": "0"})[0], 40.0)
        self.assertEqual(self.run_ledger(h, {"m": 8.0})[0], 8.0)


class Replay1222(unittest.TestCase):
    """218 ordinary admissions of epyc7 on 12-22 with the later measured peak of each (fixture and method from draft #738, ToolFix ramp30): what the rule
    relieves and how often a capped admission later peaks above its charge.  Measured, not hoped: the numbers are pinned."""
    def replay(self, rule):
        import collections
        hist = collections.defaultdict(list)
        n = capped = under = 0
        old = new = over = 0.0
        for ln in open(HERE / "fixtures" / "ledger_replay_epyc7_1222.tsv"):
            k, _ts, c, dec, pk = ln.rstrip("\n").split("\t")
            dec, pk = float(dec), float(pk)
            if k == "H":
                hist[c].append(pk)
                continue
            p = rule(sorted(hist[c]))
            n += 1
            old += dec
            ch = dec if p is None else min(dec, p)
            new += ch
            if p is not None and p < dec:
                capped += 1
                if pk > ch:
                    under += 1
                    over = max(over, pk - ch)
            hist[c].append(pk)
        return n, capped, under, round(old - new), round(over, 1)

    def test_p90_of_three_runs(self):
        self.assertEqual(self.replay(lambda h: L.class_p90(h, 0.9, 3)), (218, 104, 19, 2099, 13.7))

    def test_p90_times_1_2_is_the_safer_knob(self):
        self.assertEqual(self.replay(lambda h: None if L.class_p90(h, 0.9, 3) is None else 1.2 * L.class_p90(h, 0.9, 3)), (218, 86, 6, 1557, 10.6))

    def test_mult_knob_reaches_the_charge(self):
        d = tempfile.mkdtemp()
        open(f"{d}/ledger.tsv", "w").write(L.entry_line("m", 48, "c.sh:x", "ordinary", NOW) + "\n")
        os.chmod(f"{d}/ledger.tsv", 0o644)
        h = R.PeakHist()
        h["c.sh:x"] = [10.0, 10.0, 10.0]
        for mult, want in (("1.0", 10.0), ("1.2", 12.0)):
            with patch.dict(os.environ, {"OT_HEAVY_CONF": "/nonexistent", "LEDGER_P90_MULT": mult}), patch.object(R, "D", d), \
                    patch.object(R, "peak_history", return_value=h), patch.object(R.time, "time", return_value=NOW + 400):
                self.assertEqual(R.ledger_charge(live={"m": 0.0}, avail=500.0)[0], want)


def gate_env(extra=None):
    return dict({"CHARGE_STATED": "1", "SIMPLE_ADMIT": "1", "SIMPLE_PEAK": "1", "PEAK_MIN_N": "3", "PEAK_PCT": "0.9", "INV_HEADROOM_GB": "16",
                 "OT_HEAVY_CONF": "/nonexistent", "CPU_CHARGE": "0", "PEAK_RAMP_CHARGE": "0", "STAGE_PEAK": "0", "PEAK_GROWTH_FRAC": "0",
                 "SIMPLE_FRESH_S": "0"}, **(extra or {}))


class Burst1216(unittest.TestCase):
    """sixteen identical 64 GB workers within 17 s on a host with 400 GB: each fresh one holds ~1 GB in MemAvailable, so only the ledger holds the rest back"""

    def run_burst(self, h, env=None, n=16, avail=400.0, cls="merged_gds_drc.py:run"):
        d = tempfile.mkdtemp()
        units, ok = [], 0
        for i in range(n):
            t = NOW + i
            with patch.dict(os.environ, gate_env(env)), patch.object(R, "D", d), patch.object(R, "classify", return_value=cls), \
                    patch.object(R, "sizes", return_value={}), patch.object(R, "meminfo", return_value=(1000.0, avail)), \
                    patch.object(R, "read_units", side_effect=AssertionError("books read")), patch.object(R, "peak_history", return_value=h), \
                    patch.object(R, "running_units_light", return_value=list(units)), patch.object(R.time, "time", return_value=t):
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    R.gate_locked(64, ["bash", "x.sh"])
                if out.getvalue().startswith("OK "):
                    ok += 1
                    u = f"oth-ubuntu-{i}-{i}"
                    self.assertEqual(R.ledger_add(u, "64", cls, "ordinary", now=t, d=d), 0)
                    units.append((u, 64.0, cls, 1.0))                     # a scope exists, it holds 1 GB
        return ok

    def test_sixteen_workers_in_17_s_are_not_all_admitted(self):
        h = R.PeakHist()
        h["merged_gds_drc.py:run"] = [38.0, 40.0, 41.0, 42.0]            # p90 41: charged 41 - 1 = 40 each
        capped = self.run_burst(h)
        full = self.run_burst(R.PeakHist())                                  # no history: the request, 63 each
        self.assertEqual((full, capped), (6, 8))                             # 400 - 16 - 63k >= 64 / 400 - 16 - 40k >= 64
        self.assertLess(capped, 16)
        self.assertEqual(self.run_burst(h, {"LEDGER": "0"}), 16)            # without the ledger the 12-16 burst goes through: the test sees the danger

    def test_the_ledger_window_is_what_releases_them(self):                  # mutation: no window -> never released / released at once
        h = R.PeakHist()
        self.assertEqual(self.run_burst(R.PeakHist(), {"LEDGER_RAMP_S": "1"}), 16)   # a 1 s window lets the burst through again
        self.assertLess(self.run_burst(h, {"LEDGER_RAMP_S": "600"}), 16)


class StatusEqualsGate(unittest.TestCase):
    def test_free_shows_the_gate_figure(self):
        d = tempfile.mkdtemp()
        rows = [("oth-a", 77, "signoff.py:run"), ("oth-b", 48, "merged_gds_drc.py:run"), ("oth-c", 64, "route_bind.py:check")]
        open(f"{d}/ledger.tsv", "w").write("\n".join(L.entry_line(u, m, c, "ordinary", NOW) for u, m, c in rows) + "\n")
        os.chmod(f"{d}/ledger.tsv", 0o644)
        units = [("oth-a", 77.0, "signoff.py:run", 11.0), ("oth-b", 48.0, "merged_gds_drc.py:run", 8.0), ("oth-c", 64.0, "route_bind.py:check", 25.0)]
        h = R.PeakHist()
        h["merged_gds_drc.py:run"] = [14.0, 15.0, 16.0, 17.0]
        h["route_bind.py:check"] = [30.0, 35.0, 40.0, 41.0]

        def patches():
            return (patch.dict(os.environ, gate_env()), patch.object(R, "D", d), patch.object(R, "sizes", return_value={}),
                    patch.object(R, "meminfo", return_value=(1000.0, 500.0)), patch.object(R, "read_units", side_effect=AssertionError("books read")),
                    patch.object(R, "peak_history", return_value=h), patch.object(R, "running_units_light", return_value=list(units)),
                    patch.object(R.time, "time", return_value=NOW + 400), patch.object(R, "waiters", return_value=([], [])),
                    patch.object(R, "measured_gap_gb", return_value=0.0), patch.object(R, "plan_gap_gb", return_value=0.0),
                    patch.object(R, "peak_gap_gb", return_value=0.0), patch.object(R, "classify", return_value="never.sh:x"))
        with contextlib.ExitStack() as st:
            for p in patches():
                st.enter_context(p)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                R.free("/")
            j = json.loads(out.getvalue())
            charged = (77 - 11) + (17 - 8) + (41 - 25)                            # sign-off 1 run: request; merged DRC and route_bind: p90
            self.assertEqual(j["admit_gb"], 500 - charged - 16)
            self.assertEqual(j["inv_terms"]["reserve"], charged)
            adm = j["admit_gb"]

            def verdict(mem):
                o = io.StringIO()
                with contextlib.redirect_stdout(o):
                    R.gate_locked(mem, ["bash", "x.sh"])
                return o.getvalue()
            self.assertTrue(verdict(adm).startswith("OK "), verdict(adm))         # the status figure is admitted by the gate ...
            self.assertTrue(verdict(adm + 1).startswith("NO "), verdict(adm + 1))   # ... and one GB more is refused



class StatusTermsPinned(unittest.TestCase):
    """PR-REVIEW-4 (#1011): four mutants that stayed green -- die slice dropped from free(), stage-growth cap removed, helper called with another class"""
    def setup(self, st, env, units=(), ledger=(), res=()):
        d = tempfile.mkdtemp()
        if ledger:
            open(f"{d}/ledger.tsv", "w").write("\n".join(L.entry_line(u, m, c, "ordinary", NOW) for u, m, c in ledger) + "\n")
            os.chmod(f"{d}/ledger.tsv", 0o644)
        for u, m in res:
            open(f"{d}/res.{u}", "w").write(f"{u} {m}\n")
            os.utime(f"{d}/res.{u}", (NOW + 399, NOW + 399))
        for p in (patch.dict(os.environ, gate_env(env)), patch.object(R, "D", d), patch.object(R, "sizes", return_value={}),
                  patch.object(R, "meminfo", return_value=(1000.0, 500.0)), patch.object(R, "peak_history", return_value=R.PeakHist()),
                  patch.object(R, "running_units_light", return_value=list(units)), patch.object(R.time, "time", return_value=NOW + 400),
                  patch.object(R, "waiters", return_value=([], [])), patch.object(R, "measured_gap_gb", return_value=0.0),
                  patch.object(R, "plan_gap_gb", return_value=0.0), patch.object(R, "peak_gap_gb", return_value=0.0),
                  patch.object(R, "classify", return_value="never.sh:x")):
            st.enter_context(p)

    def admit(self, st):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            R.free("/")
        return json.loads(out.getvalue())["admit_gb"]

    def verdict(self, mem):
        o = io.StringIO()
        with contextlib.redirect_stdout(o):
            R.gate_locked(mem, ["bash", "x.sh"])
        return o.getvalue()

    def test_the_die_slice_is_in_the_status_figure(self):
        with contextlib.ExitStack() as st:
            self.setup(st, {"DIE_SLICE_GB": "8"})
            self.assertEqual(self.admit(st), 500 - 16 - 8)
            self.assertTrue(self.verdict(476).startswith("OK "))
            self.assertTrue(self.verdict(477).startswith("NO "))

    def test_the_stage_growth_charge_is_capped_like_the_gate(self):
        with contextlib.ExitStack() as st:
            self.setup(st, {"STAGE_PEAK": "1", "STAGE_LOOKAHEAD": "0", "STAGE_PEAK_FRAC": "1.0"})
            st.enter_context(patch.object(R, "stage_growth", return_value=(900.0, 9)))     # far above the cap
            st.enter_context(patch.object(R, "load_stage_table", return_value={}))
            cap = R.growth_cap(500.0)
            self.assertLess(cap, 900.0)
            self.assertEqual(self.admit(st), int(500 - 16 - cap))
            adm = self.admit(st)
            self.assertTrue(self.verdict(adm).startswith("OK "), self.verdict(adm))
            self.assertTrue(self.verdict(adm + 1).startswith("NO "))

    def test_status_and_gate_share_the_class_rules_with_a_unit_in_both_books(self):
        # oth-new: ledger row 64 (admitted 10 s ago) and a res file of 32, no scope yet.  ordinary: 436 + min(64, 32) - 16 - 32 = 420.  a plan job reads the
        # raw MemAvailable and gets no credit: 500 - 16 - 32 = 452.  Status is the ordinary figure; the gate must pass its own class, not a constant.
        with contextlib.ExitStack() as st:
            d = tempfile.mkdtemp()
            open(f"{d}/ledger.tsv", "w").write(L.entry_line("oth-new", 64, "never.sh:x", "ordinary", NOW + 390) + "\n")
            os.chmod(f"{d}/ledger.tsv", 0o644)
            open(f"{d}/res.oth-new", "w").write("oth-new 32\n")
            os.utime(f"{d}/res.oth-new", (NOW + 399, NOW + 399))
            self.setup(st, {"SIMPLE_FRESH_S": "300", "PLAN_PRIO": "0"})
            st.enter_context(patch.object(R, "D", d))
            self.assertEqual(self.admit(st), 420)
            self.assertTrue(self.verdict(420).startswith("OK "), self.verdict(420))
            self.assertTrue(self.verdict(421).startswith("NO "), self.verdict(421))
            st.enter_context(patch.dict(os.environ, {"OT_HEAVY_PRIO": "plan"}))
            self.assertTrue(self.verdict(452).startswith("OK "), self.verdict(452))
            self.assertTrue(self.verdict(453).startswith("NO "), self.verdict(453))
            self.assertEqual(R.FIG["class"], "plan")

    def test_the_unstarted_credit_is_for_the_ordinary_class_only(self):
        # a unit admitted a moment ago has a ledger row and a res file: charged once (the larger), never twice, and only ordinary jobs read the ledger
        with contextlib.ExitStack() as st:
            self.setup(st, {"SIMPLE_FRESH_S": "300"}, ledger=[("oth-new", 64, "never.sh:x")], res=[("oth-new", 64)])
            tt = R.simple_peak_terms(500.0 - 64.0, 64.0, [("oth-new", 64.0, 0.0, 64.0)], "ordinary")
            self.assertEqual((tt["young"], tt["dup"]), (64, 64.0))
            tp = R.simple_peak_terms(500.0, 64.0, [("oth-new", 64.0, 0.0, 64.0)], "plan")
            self.assertEqual(tp["dup"], 0.0)                                      # a plan / die job never gets the ledger credit
            self.assertEqual(tt["free"], 500 - 64 + 64 - 16 - 64)


if __name__ == "__main__":
    unittest.main()
