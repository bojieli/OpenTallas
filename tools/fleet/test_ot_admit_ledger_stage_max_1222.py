"""FLEET-FIX 12-22 (COORD proposal 1, YES): a scoped ordinary unit is charged by its ledger remainder (declared - held) and by stage growth (stage peak - held);
per unit the larger stays, the smaller is credited back.  epyc10 16:38Z: MemAvailable 159, ledger 57, growth 36, admissible 19 GB of a 60 GB ask."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_ot_admit_ledger_double_count_1222 as T  # noqa: E402

R = T.R
ENVS = {"STAGE_PEAK": "1", "STAGE_LOOKAHEAD": "0", "STAGE_PEAK_FRAC": "1"}


def run(avail, mem, ledger, units, growth_by_unit, total_growth=None, young=(), env=None, by_unit_raises=False):
    tg = sum(growth_by_unit.values()) if total_growth is None else total_growth
    def bu(*_a, **_k):
        if by_unit_raises:
            raise ValueError("unreadable")
        return dict(growth_by_unit)
    with patch.object(R, "stage_growth", return_value=(tg, 5)), patch.object(R, "stage_growth_by_unit", side_effect=bu), \
            patch.object(R, "load_stage_table", return_value={"x": 1.0}), patch.object(R, "first_stage_peak", return_value=0.0):
        return T.gate(avail, mem, ledger, units, young, env=dict(ENVS, **(env or {})))


# one scoped 40 GB unit holding 2 GB: ledger remainder 38; stage peak 30 -> growth 28 (the same memory counted twice before)
LED = [("oth-a", 40, "ordinary", 120)]
UN = [("oth-a", 40.0, "c.sh:x", 2.0)]


class StageMax(unittest.TestCase):
    def test_young_scoped_unit_is_charged_once_by_the_larger(self):
        out = run(130, 40, LED, UN, {"oth-a": 28.0})
        self.assertTrue(out.startswith("OK "), out)     # 130 - max(38, 28) - 48 = 44 >= 40; summed it was 130 - 66 - 48 = 16
        self.assertAlmostEqual(R.FIG["ledger"], 38.0 - 28.0, delta=2.5)   # the 28 GB charged twice is credited back

    def test_the_sum_stays_with_the_knob_off(self):
        self.assertTrue(run(130, 40, LED, UN, {"oth-a": 28.0}, env={"LEDGER_STAGE_MAX": "0"}).startswith("NO "))

    def test_the_larger_charge_still_stands(self):
        # credit = min(ledger remainder, stage growth): with growth 60 > ledger 38 the whole ledger part is credited (the 60 stays charged as growth);
        # with growth 28 < 38 only 28 is credited and 10 of the ledger stays: the memory is never freed below the larger of the two
        run(130, 40, LED, UN, {"oth-a": 60.0}, env={"GROWTH_CAP_FRAC": "1"})        # cap not binding
        self.assertAlmostEqual(R.FIG["ledger"], 0.0, delta=2.5)
        run(130, 40, LED, UN, {"oth-a": 28.0})
        self.assertAlmostEqual(R.FIG["ledger"], 10.0, delta=2.5)

    def test_unit_without_scope_gets_no_credit_here(self):
        # not in running_units_light: charged by the ledger grace and (if young) by _young, never credited by the stage rule
        out = run(130, 40, LED, [], {"oth-a": 28.0})
        self.assertTrue(out.startswith("NO "), out)

    def test_growth_of_a_process_outside_any_unit_is_never_credited(self):
        # 28 GB of growth belongs to a docker container (no oth scope): the unit's own share is 0, nothing is credited
        self.assertTrue(run(130, 40, LED, UN, {}, total_growth=28.0).startswith("NO "))

    def test_finished_unit_is_not_charged_by_either(self):
        out = run(130, 40, [("oth-a", 40, "ordinary", 700)], [], {})     # entry expired (600 s) and no scope
        self.assertTrue(out.startswith("OK "), out)

    def test_two_units_started_together_are_each_credited_only_their_own_growth(self):
        led = [("oth-a", 40, "ordinary", 30), ("oth-b", 40, "ordinary", 30)]
        un = [("oth-a", 40.0, "c.sh:x", 1.0), ("oth-b", 40.0, "c.sh:x", 1.0)]
        # ledger 39 + 39; growth a=28, b=0 (no process yet): charge max(39,28)+max(39,0) = 78; 175 - 78 - 48 = 49 >= 40, summed 175-106-48 = 21
        out = run(175, 40, led, un, {"oth-a": 28.0})
        self.assertTrue(out.startswith("OK "), out)
        self.assertTrue(run(150, 40, led, un, {"oth-a": 28.0}).startswith("NO "))      # 150 - 78 - 48 = 24 < 40: b is still charged in full

    def test_an_unreadable_attribution_keeps_the_stricter_sum(self):
        self.assertTrue(run(130, 40, LED, UN, {"oth-a": 28.0}, by_unit_raises=True).startswith("NO "))

    def test_an_unreadable_ledger_is_the_stricter_value(self):
        # a corrupt ledger file has no rows: nothing to credit, and growth stays charged in full
        with patch.object(R, "ledger_charge", return_value=(0.0, [])):
            out = run(70, 40, LED, UN, {"oth-a": 28.0})
        self.assertTrue(out.startswith("NO "), out)       # 70 - 28 - 48 < 40

    def test_die_and_plan_entries_are_not_touched(self):
        out = run(130, 40, [("oth-a", 40, "die", 120)], UN, {"oth-a": 28.0})
        self.assertTrue(out.startswith("NO "), out)


class ByUnit(unittest.TestCase):
    def test_processes_are_split_by_their_scope_and_the_rest_is_dropped(self):
        tab = {"global_route": 40.0}
        with patch.object(R, "stage_peak", side_effect=lambda t, st, rss, look: 40.0), patch.object(R, "stage_of", return_value="x"):
            out = R.stage_growth_by_unit(tab, 0, 1.0, procs=[("openroad", "a", 10.0, "oth-u1"), ("openroad", "b", 4.0, "oth-u1"), ("openroad", "c", 5.0, ""), ("yosys", "d", 50.0, "oth-u2")])
        self.assertEqual(out, {"oth-u1": 30.0 + 36.0, "oth-u2": 0.0})


if __name__ == "__main__":
    unittest.main()


import random  # noqa: E402
import re  # noqa: E402


def adm(out):
    m = re.search(r"admissible (\d+) GB", out)
    return int(m.group(1)) if m else None


class CappedGrowth(unittest.TestCase):
    """PR-REVIEW #700: the growth is charged as min(stage growth, GROWTH_CAP_FRAC x MemAvailable); the credit must be bounded by what is CHARGED"""

    def test_review_example_declared_40_held_2_growth_60_small_cap(self):
        env = {"GROWTH_CAP_FRAC": "0.25"}
        out = run(118, 40, LED, UN, {"oth-a": 60.0}, env=env)
        self.assertTrue(out.startswith("NO "), out)       # charged max(38, capped 29.9) = 38: 118 - 38 - 48 = 32 < 40; the unclamped credit gave 29.9 and OK
        self.assertTrue(run(118, 40, LED, UN, {"oth-a": 60.0}, env=dict(env, LEDGER_STAGE_MAX="0")).startswith("NO "))   # old sum: also NO (never looser than that)

    def test_property_charge_is_between_the_larger_and_the_old_sum_for_one_to_three_units(self):
        rnd = random.Random(1222)
        for i in range(300):
            n = rnd.choice((1, 2, 3))
            led, un, g = [], [], {}
            for k in range(n):
                decl, held = rnd.choice((24, 32, 40, 48, 64)), rnd.uniform(0, 6)
                led.append((f"oth-{k}", decl, "ordinary", rnd.randint(5, 300)))
                un.append((f"oth-{k}", float(decl), "c.sh:x", held))
                if rnd.random() < 0.8:
                    g[f"oth-{k}"] = rnd.uniform(20, 90)
            env = {"GROWTH_CAP_FRAC": rnd.choice(("0.03", "0.05", "0.1", "0.25", "0.5", "1"))}
            avail = rnd.randint(110, 400)
            on = adm(run(avail, 8, led, un, g, env=env))
            off = adm(run(avail, 8, led, un, g, env=dict(env, LEDGER_STAGE_MAX="0")))
            l_only = adm(run(avail, 8, led, un, {}, total_growth=0.0, env=env))
            g_only = adm(run(avail, 8, [], un, g, env=env))
            if None in (on, off, l_only, g_only):
                continue
            self.assertLessEqual(off, on + 1, (i, on, off))                       # never stricter than the old sum is impossible, never looser than ... see next
            self.assertLessEqual(on, min(l_only, g_only) + 1, (i, avail, env, led, un, g, on, l_only, g_only))   # charge >= max(ledger, capped growth)


class NegativeLedger(unittest.TestCase):
    def test_with_the_ordinary_cap_on_the_ledger_figure_never_goes_negative(self):
        # LEDGER_ORDINARY_CAP_FRAC > 0 shrinks _led below the sum of the rows; the credit must stay inside what is left of it
        env = {"LEDGER_ORDINARY_CAP_FRAC": "0.1", "GROWTH_CAP_FRAC": "1"}
        run(300, 40, [("oth-a", 60, "ordinary", 100), ("oth-b", 60, "ordinary", 100)], [("oth-a", 60.0, "c.sh:x", 1.0), ("oth-b", 60.0, "c.sh:x", 1.0)],
            {"oth-a": 50.0, "oth-b": 50.0}, env=env)
        self.assertGreaterEqual(R.FIG["ledger"], 0.0)


class CapIsTheCredit(unittest.TestCase):
    def test_credit_equals_the_capped_growth_when_the_cap_binds(self):
        # decl 60, held 1 (remainder 59), growth 90, cap 0.1 x (300 - 59) = 24.1: credit exactly 24.1, ledger left 59 - 24.1 = 34.9 (cap + 5 would leave 29.9)
        run(300, 40, [("oth-a", 60, "ordinary", 100)], [("oth-a", 60.0, "c.sh:x", 1.0)], {"oth-a": 90.0}, env={"GROWTH_CAP_FRAC": "0.1"})
        self.assertAlmostEqual(R.FIG["ledger"], 34.9, delta=0.3)
