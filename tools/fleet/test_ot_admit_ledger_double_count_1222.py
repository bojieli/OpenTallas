"""FLEET-FIX 12-22 (COORD): the 12-17 ledger held jobs back on hosts with hundreds of GB available.

Measured 12-22 (hosts' /var/tmp/ot-heavy, ot-heavy-reconcile --gate):
  epyc8 10:49Z  MemAvailable 518 GB; ledger 373-443 GB over 7-8 ordinary entries of 44-64 GB whose scopes held 0-2 GB (343 GB charged for ~6 GB in use);
                116 GB "unstarted" of which 100 GB (one unit with no scope yet) was ALSO a ledger entry; a 29 GB gate got "admissible 0 GB".
  epyc7 10:37Z  MemAvailable 648 GB; ledger 546 GB (two 190 GB die entries + three 44-64 GB ordinary entries at 0-2 GB); a 60 GB job saw 32 GB admissible.
Fix: (1) a unit counted in _young (no scope yet) is not also charged by its ledger entry (the larger charge stands); (2) the ordinary entries together are
bounded by LEDGER_ORDINARY_CAP_FRAC (0.25) x MemAvailable; die / plan / bypass entries stay charged in full."""
import contextlib
import io
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_ot_admit_ledger_1217 as T17  # noqa: E402

R, L, NOW = T17.R, T17.L, T17.NOW
ENV = {"CHARGE_STATED": "1", "SIMPLE_ADMIT": "1", "SIMPLE_PEAK": "1", "PEAK_MIN_N": "3", "PEAK_PCT": "0.9", "INV_HEADROOM_GB": "48",
       "SIMPLE_FRESH_S": "60", "CPU_CHARGE": "0", "OT_HEAVY_CONF": "/nonexistent", "DIE_BYPASS_MAX_GB": "16", "STAGE_PEAK": "0"}


def gate(avail, mem, ledger, units=(), young=(), env=None, now=None):
    """ledger: [(unit, gb, prio, age_s)]; young: [(unit, gb)] = res files written 10 s ago whose scope does not exist yet"""
    now = now or NOW + 1000
    d = tempfile.mkdtemp()
    open(f"{d}/ledger.tsv", "w").write("\n".join(L.entry_line(u, g, "c.sh:x", p, now - age) for u, g, p, age in ledger) + "\n")
    os.chmod(f"{d}/ledger.tsv", 0o644)
    for u, g in young:
        open(f"{d}/res.{u}", "w").write(f"{u} {g}\n")
        open(f"{d}/meta.{u}", "w").write("x c.sh:x\n")
        os.utime(f"{d}/res.{u}", (now - 10, now - 10))
    T = {"never.sh:x": dict(n=0, live=0, proved=0, peak_gb=0.0, req_gb=0)}
    with patch.dict(os.environ, dict(ENV, **(env or {}))), patch.object(R, "D", d), patch.object(R, "classify", return_value="never.sh:x"), \
            patch.object(R, "sizes", return_value=T), patch.object(R, "meminfo", return_value=(1000.0, float(avail))), \
            patch.object(R, "read_units", side_effect=AssertionError("books read")), patch.object(R, "running_units_light", return_value=list(units)), \
            patch.object(R.time, "time", return_value=now):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            R.gate_locked(mem, ["x"])
    return out.getvalue()


# epyc8 10:49Z: seven ordinary entries, scopes holding 0-2 GB, and one 100 GB unit admitted 46 s ago without a scope (also "unstarted")
EP8 = [("oth-a", 64, "ordinary", 392), ("oth-b", 44, "ordinary", 369), ("oth-c", 44, "ordinary", 252), ("oth-d", 44, "ordinary", 135),
       ("oth-e", 44, "ordinary", 84), ("oth-f", 44, "ordinary", 43), ("oth-g", 64, "ordinary", 33)]
EP8_YOUNG = [("oth-h", 100)]
EP8_LEDGER = EP8 + [("oth-h", 100, "ordinary", 46)]
EP8_UNITS = [(u, float(g), "c.sh:x", n) for (u, g, _p, _a), n in zip(EP8, (0.5, 1.4, 0.0, 1.0, 0.0, 0.0, 2.1))]


class DoubleCharge(unittest.TestCase):
    def test_a_unit_counted_as_unstarted_is_not_also_charged_by_its_ledger_entry(self):
        # no scope yet: _young charges the 100 GB request, the ledger entry charges it again
        out = gate(260, 60, [("oth-n1", 100, "ordinary", 10)], young=[("oth-n1", 100)])
        self.assertTrue(out.startswith("OK "), out)              # 260 - 100 (once) - 48 = 112 >= 60; twice it was 12
        self.assertEqual(R.FIG["ledger"], 0.0)                   # the figures tail shows the credited ledger

    def test_the_larger_of_the_two_charges_still_stands(self):
        # a second unit asking for more than the free memory is still refused: the credit never makes memory free that is not
        out = gate(180, 60, [("oth-n1", 100, "ordinary", 10)], young=[("oth-n1", 100)])
        self.assertTrue(out.startswith("NO "), out)              # 180 - 100 - 48 = 32 < 60

    def test_a_burst_of_unstarted_launches_is_still_charged_for_every_unit(self):
        # five 64 GB jobs admitted a moment ago read the same MemAvailable (EP7 10-21): 146 GB available, none has a scope
        ents = [(f"oth-b{i}", 64, "ordinary", 5) for i in range(5)]
        out = gate(146, 64, ents, young=[(u, 64) for u, *_ in ents])
        self.assertTrue(out.startswith("NO "), out)
        self.assertTrue(gate(146, 64, ents, young=[(u, 64) for u, *_ in ents], env={"LEDGER": "0"}).startswith("NO "))


CAP = {"LEDGER_ORDINARY_CAP_FRAC": "0.25"}


class OrdinaryCap(unittest.TestCase):
    """the cap is OFF by default (PR-REVIEW #649): these tests pin the knob, not the default"""

    def test_epyc8_1049z_three_gates_are_admitted(self):
        out = gate(518, 29, EP8_LEDGER, EP8_UNITS, EP8_YOUNG, env=CAP)
        self.assertTrue(out.startswith("OK "), out)              # 443 GB were charged for ~5 GB in use: admissible was 0 GB
        self.assertAlmostEqual(R.FIG["ledger"], 29.5)                # capped at 0.25 x 518 = 129.5, then 100 credited for the unit that _young counts

    def test_the_cap_is_a_knob(self):
        self.assertTrue(gate(518, 29, EP8_LEDGER, EP8_UNITS, EP8_YOUNG, env={"LEDGER_ORDINARY_CAP_FRAC": "0"}).startswith("NO "))   # dedup alone: 518 - 443 + 100 - 48 - 17 - 100 < 29

    def test_die_and_plan_entries_are_never_capped(self):
        # the 12-17 epyc7 case: two 150 GB die entries at 0 GB are charged in full: 400 - 300 - 48 = 52 < 60
        out = gate(400, 60, [("oth-d1", 150, "die", 100), ("oth-d2", 150, "die", 100)], [("oth-d1", 150.0, "c.sh:x", 0.0), ("oth-d2", 150.0, "c.sh:x", 0.0)], env=CAP)
        self.assertTrue(out.startswith("NO "), out)

    def test_a_single_large_unramped_ordinary_entry_is_still_charged(self):
        # PR-REVIEW-189 S1: an ECO of 96 GB at 5 GB, a second 96 GB ECO asks on 130 GB: 91 charged, capped to 32 -> 130 - 32 - 48 = 50 < 96
        out = gate(130, 96, [("oth-eco1", 96, "ordinary", 300)], [("oth-eco1", 96.0, "c.sh:x", 5.0)], env=CAP)
        self.assertTrue(out.startswith("NO "), out)


class CapUnit(unittest.TestCase):
    def test_ledger_charge_caps_only_the_ordinary_part(self):
        d = tempfile.mkdtemp()
        lines = [L.entry_line("o1", 100, "c", "ordinary", NOW), L.entry_line("o2", 100, "c", "ordinary", NOW), L.entry_line("p1", 50, "c", "plan", NOW)]
        open(f"{d}/ledger.tsv", "w").write("\n".join(lines) + "\n")
        os.chmod(f"{d}/ledger.tsv", 0o644)
        live = {"o1": 0.0, "o2": 0.0, "p1": 0.0}
        with patch.dict(os.environ, {"OT_HEAVY_CONF": "/nonexistent", **CAP}):
            tot, rows = R.ledger_charge(now=NOW + 100, d=d, live=live, avail=400.0)
            self.assertEqual((tot, len(rows)), (150.0, 3))        # ordinary 200 -> 100 (0.25 x 400) + plan 50
            self.assertEqual(R.ledger_charge(now=NOW + 100, d=d, live=live)[0], 250.0)   # no avail given: uncapped (callers that do not know it)
        with patch.dict(os.environ, {"OT_HEAVY_CONF": "/nonexistent"}):
            self.assertEqual(R.ledger_charge(now=NOW + 100, d=d, live=live, avail=400.0)[0], 250.0)   # the default is OFF


class BurstStaysBounded(unittest.TestCase):
    """PR-REVIEW #649 exploit: MemAvailable 518 GB, jobs declaring 100 GB and holding 1 GB each, one launch every 10 s, the gate decides each one.
    main admits 4 (400 GB); a fixed-fraction cap admitted all 60 tried.  The default (cap off) must keep main's bound."""

    def admitted(self, env=None, tries=60):
        ledger, units, n = [], [], 0
        for i in range(tries):
            now = NOW + 1000 + 10 * i
            led = [(u, g, p, int(now - t0)) for (u, g, p, t0) in ledger]
            out = gate(518, 100, led, units, env=env, now=now)
            if not out.startswith("OK "):
                break
            n += 1
            ledger.append((f"oth-b{i}", 100, "ordinary", now))
            units.append((f"oth-b{i}", 100.0, "c.sh:x", 1.0))
        return n

    def test_default_keeps_the_bound_of_main(self):
        n = self.admitted()
        self.assertLessEqual(n, 5, n)                           # 518 GB: 4 x 100 GB charged, then the gate says NO

    def test_the_default_cap_is_off(self):
        self.assertEqual(R.conf("LEDGER_ORDINARY_CAP_FRAC"), 0.0)


if __name__ == "__main__":
    unittest.main()
