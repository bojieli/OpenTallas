"""FLEET-FIX 12-19 (COORD R86): ot-heavy admission charges the ramp of running jobs.  PEAK_RAMP_CHARGE=1 (default 0 = old behaviour byte-identical):
charge(u) = max(0, max(declared, class p90 of completed peaks) - RSS now) for EVERY running unit, die / plan included, until the RSS reaches it
(no timer); admit a gated job iff MemAvailable - sum(charge) - INV_HEADROOM_GB >= ceil_peak(candidate).  T1-T6 of the FLEET-FIX spec
(spec_ot_heavy_admission/TESTS.md) plus OFF-identical checks.  The 17:25 replay uses the logged figures of J1-J4; the 36 running units are
SYNTHETIC (the spec gives only their count and declared sum 2,227 GB, not per-unit rows)."""
import contextlib, importlib.machinery, importlib.util, io, os, pathlib, subprocess, sys, tempfile, threading, time, unittest
from unittest.mock import patch

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
loader = importlib.machinery.SourceFileLoader("ot_heavy_reconcile_ramp", str(HERE / "ot-heavy-reconcile"))
R = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_heavy_reconcile_ramp", loader))
loader.exec_module(R)
AL = R._AL

# stage2_close completed peaks: n=11, p50 91, p90 111, max 127 (the epyc8 table: p50 91 / p90 111 / max 127)
S2 = [50.0, 60.0, 70.0, 91.0, 91.0, 91.0, 95.0, 100.0, 105.0, 111.0, 127.0]
HIST = {"stage2_close": S2}
BASE = {"SIMPLE_ADMIT": "1", "SIMPLE_PEAK": "1", "STAGE_PEAK": "0", "CHARGE_STATED": "1", "INV_HEADROOM_GB": "48", "PEAK_GROWTH_FRAC": "0",
        "SIMPLE_FRESH_S": "60", "LEDGER": "1", "LEDGER_RAMP_S": "600", "CPU_CHARGE": "0", "PEAK_MIN_N": "3", "PEAK_PCT": "0.9"}


def stage2_units(n, rss, dec=62.0):
    return [("s2_%d" % i, dec, "stage2_close", float(rss)) for i in range(n)]


class Gate:
    """run R.gate_locked on a fake host: /proc/meminfo, running table, history, state dir"""
    def __init__(self, avail, units, total=1001.0, hist=HIST, conf=None, d=None):
        self.d = d or tempfile.mkdtemp()
        self.kw = dict(avail=avail, units=units, total=total, hist=hist, conf=dict(BASE, **(conf or {})))

    def run(self, mem, cls="stage2_close", argv=("x",), stage=None):
        k = self.kw
        with contextlib.ExitStack() as st:
            st.enter_context(patch.dict(os.environ, k["conf"]))
            st.enter_context(patch.object(R, "D", self.d))
            st.enter_context(patch.object(R, "classify", return_value=cls))
            st.enter_context(patch.object(R, "sizes", return_value={}))
            st.enter_context(patch.object(R, "meminfo", return_value=(k["total"], float(k["avail"]))))
            st.enter_context(patch.object(R, "peak_history", return_value=k["hist"]))
            st.enter_context(patch.object(R, "running_units_light", return_value=k["units"]))
            st.enter_context(patch.object(R, "read_units", side_effect=AssertionError("slow read_units")))
            if stage:
                st.enter_context(patch.object(R, "stage_growth", return_value=stage))
                st.enter_context(patch.object(R, "load_stage_table", return_value={}))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                R.gate_locked(mem, list(argv))
            return out.getvalue()


def ok(line):
    return line.startswith("OK ")


def figures(line):
    """gate line + the machine-readable tail exactly as the --gate branch of main() composes it"""
    r = R.FIG["ramp"]
    return line.strip() + " " + AL.admit_figures(R.FIG["avail"], R.FIG["grow"], R.FIG["ledger"], R.FIG["class"], (r[3], r[1], r[2]) if r else None)


class T1Replay(unittest.TestCase):
    # logged figures of epyc8 17:25 (admit.log): job, declared, avail, ledger, grow (stage growth x 0.5, capped)
    ROWS = [("J1", 96, 419, 83, 71), ("J2", 62, 432, 154, 71), ("J3", 51, 431, 215, 71), ("J4", 94, 439, 218, 71)]

    def units(self):    # 36 running units, declared ~2,227 GB: 28 stage2 x 62 + 8 others x 61.5; RSS 8 GB each (anon ~300 GB at 17:25)
        return stage2_units(28, 8.0) + [("o%d" % i, 61.5, "other", 8.0) for i in range(8)]

    def test_units_fixture_matches_the_spec_totals(self):
        u = self.units()
        self.assertEqual(len(u), 36)
        self.assertAlmostEqual(sum(x[1] for x in u), 28 * 62 + 8 * 61.5)       # 2,228 vs the spec's 2,227 GB declared

    def test_charge_uses_class_p90_above_declared(self):
        # 28 stage2: ceil_peak = p90 111 (not declared 62): 28 x (111 - 8) = 2,884; the 8 'other' (no history): 8 x (61.5 - 8) = 428
        tot, _ = AL.ramp_charge(self.units(), lambda c: AL.class_p90(HIST.get(c)))
        self.assertAlmostEqual(tot, 28 * 103.0 + 8 * 53.5)
        self.assertAlmostEqual(AL.ceil_peak(62, 111.0), 111.0)
        self.assertAlmostEqual(AL.ceil_peak(96, 111.0), 111.0)
        self.assertAlmostEqual(AL.ceil_peak(120, 111.0), 120.0)
        self.assertEqual(AL.class_p90(S2), 111.0)

    def test_two_stage2_at_8gb_are_charged_p90_not_declared(self):
        tot, _ = AL.ramp_charge(stage2_units(2, 8.0), lambda c: AL.class_p90(HIST.get(c)))
        self.assertAlmostEqual(tot, 206.0)       # declared alone would be 108

    def test_on_refuses_all_four_off_admits_all_four(self):
        for job, mem, avail, led, grow in self.ROWS:
            on = Gate(avail, self.units(), conf={"PEAK_RAMP_CHARGE": "1"}).run(mem)
            self.assertTrue(on.startswith("NO "), (job, on))
            self.assertIn("PEAK_RAMP_CHARGE", on)
            g = Gate(avail, self.units(), conf={"PEAK_RAMP_CHARGE": "0", "STAGE_PEAK": "1"})
            with patch.object(R, "ledger_charge", return_value=(float(led), [])):
                off = g.run(mem, stage=(float(grow), 20))       # stage growth after STAGE_PEAK_FRAC 0.5 = 71
            self.assertTrue(ok(off), (job, off))
            self.assertIn(f"- {grow:.0f} expected growth", off)

    def test_old_rule_margins_reproduce_the_log(self):
        # free = avail - ledger - 48 - grow : 217 / 159 / 97 / 102
        for (job, mem, avail, led, grow), free in zip(self.ROWS, (217, 159, 97, 102)):
            self.assertEqual(avail - led - 48 - grow, free)


class T2Ramp(unittest.TestCase):
    def test_33_stage2_at_10gb_refuses_the_candidate(self):
        units = stage2_units(33, 10.0)
        tot, _ = AL.ramp_charge(units, lambda c: AL.class_p90(HIST.get(c)))
        self.assertAlmostEqual(tot, 33 * 101.0)           # 3,333 GB
        out = Gate(800, units, conf={"PEAK_RAMP_CHARGE": "1"}).run(62)
        self.assertTrue(out.startswith("NO "), out)

    def test_charge_does_not_depend_on_PEAK_GROWTH_FRAC(self):
        units = stage2_units(33, 10.0)
        for frac in ("0", "0.05", "1"):
            out = Gate(800, units, conf={"PEAK_RAMP_CHARGE": "1", "PEAK_GROWTH_FRAC": frac}).run(62)
            self.assertTrue(out.startswith("NO "), (frac, out))
            self.assertIn("3333 charged growth", out)

    def test_no_charge_for_a_unit_that_ramped_beyond_its_ceiling(self):
        tot, _ = AL.ramp_charge([("u", 62.0, "stage2_close", 200.0)], lambda c: 111.0)
        self.assertEqual(tot, 0.0)


class T3Settled(unittest.TestCase):
    def test_units_at_ceil_peak_charge_nothing_and_candidate_is_admitted(self):
        units = stage2_units(33, 111.0)
        tot, _ = AL.ramp_charge(units, lambda c: AL.class_p90(HIST.get(c)))
        self.assertEqual(tot, 0.0)
        self.assertTrue(ok(Gate(800, units, conf={"PEAK_RAMP_CHARGE": "1"}).run(62)))

    def test_boundary_headroom_is_part_of_the_condition(self):
        # candidate stage2: ceil_peak 111.  avail 111 + 48 fits exactly; one GB less is refused (HEADROOM 0 would admit it)
        # A settled live job prevents the idle-only history cap.
        g = lambda a: Gate(a, stage2_units(1, 111.0), conf={"PEAK_RAMP_CHARGE": "1"}).run(62)
        self.assertTrue(ok(g(111 + 48)), g(111 + 48))
        self.assertTrue(g(111 + 47).startswith("NO "), g(111 + 47))
        self.assertTrue(g(111).startswith("NO "))


class T4Die(unittest.TestCase):
    DIE = [("die_unit", 320.0, "bind.py:elab", 33.0)]

    def test_die_candidate_is_admitted_regardless_and_logged_with_figures(self):
        g = Gate(10, self.DIE, conf={"PEAK_RAMP_CHARGE": "1", "PLAN_BYPASS": "1", "OT_HEAVY_PRIO": "plan"})
        out = g.run(320, cls="bind.py:elab", argv=["bind_x.sh"])
        self.assertIn("PLAN_BYPASS", out)
        self.assertTrue(ok(out))
        self.assertIn("charged_growth=287", figures(out))       # the die unit already running is charged too (R3)

    def test_next_ordinary_candidate_sees_287_charged_and_is_refused(self):
        g = Gate(400, self.DIE, conf={"PEAK_RAMP_CHARGE": "1"})
        out = g.run(62)
        self.assertTrue(out.startswith("NO "), out)
        self.assertIn("287 charged growth", out)
        self.assertEqual(R.FIG["ramp"][3], 287.0)

    def test_charge_is_not_released_by_the_600s_timer(self):
        d = tempfile.mkdtemp()
        led = pathlib.Path(d) / "ledger.tsv"
        led.write_text(AL.entry_line("die_unit", 320, "bind.py:elab", "die", time.time() - 1800, 600) + "\n")
        os.chmod(led, 0o644)
        out = Gate(400, self.DIE, conf={"PEAK_RAMP_CHARGE": "1"}, d=d).run(62)
        self.assertTrue(out.startswith("NO "), out)       # the ledger entry expired 20 min ago; the unit still holds 33 of 320 GB
        self.assertEqual(R.FIG["ramp"][3], 287.0)

    def test_charge_ends_when_the_unit_has_ramped(self):
        out = Gate(400, [("die_unit", 320.0, "bind.py:elab", 320.0)], conf={"PEAK_RAMP_CHARGE": "1"}).run(62)
        self.assertTrue(ok(out), out)

    def test_unstarted_admission_is_charged_in_full(self):
        tot, rows = AL.ramp_charge([], lambda c: None, young=[("new", 96.0, "x")])
        self.assertEqual(tot, 96.0)


class RampRegressions(unittest.TestCase):
    def test_all_fast_paths_charge_the_die_and_full_headroom(self):
        for lane, settings in (
                ("small", {"SMALL_JOB_GB": "8", "STATIC_JOB_GB": "0"}),
                ("probe", {"SMALL_JOB_GB": "4", "SMALL_PROBE_GB": "8",
                           "OT_HEAVY_THREADS": "2", "STATIC_JOB_GB": "0"}),
                ("static", {"STATIC_JOB_GB": "8", "SMALL_JOB_GB": "0"})):
            with self.subTest(lane=lane):
                cfg = dict(settings, PEAK_RAMP_CHARGE="1")
                # 287 outstanding + 48 headroom + 8 requested.
                for avail, expected in ((342, False), (343, True)):
                    out = Gate(avail, T4Die.DIE, conf=cfg).run(8, cls="measure")
                    self.assertEqual(ok(out), expected, out)
                    self.assertIn("287 charged growth", out)

    def test_only_terminal_completion_releases_a_young_reservation(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "completions").mkdir()
            for i in range(20):
                u = f"unit{i}"
                (root / f"res.{u}").write_text(f"{u} 8\n")
                (root / "completions" / u).write_text(f"{u}\t1\t2\t{i}\n")
            gate = Gate(110, [], hist={}, conf={"PEAK_RAMP_CHARGE": "1"}, d=d)
            self.assertTrue(ok(gate.run(62)))
            self.assertEqual(R.FIG["ramp"][3], 0)
            for status in ("running", "unknown", "256"):
                (root / "completions/unit0").write_text(f"unit0\t1\t\t{status}\n")
                self.assertFalse(ok(gate.run(62)))
                self.assertEqual(R.FIG["ramp"][3], 8)

    def test_bypass_does_not_inherit_prior_gate_figures(self):
        Gate(400, T4Die.DIE, conf={"PEAK_RAMP_CHARGE": "1"}).run(62)
        cfg = {"PLAN_BYPASS": "1", "OT_HEAVY_PRIO": "plan"}
        for enabled in ("1", "0"):
            g = Gate(10, [], conf=dict(cfg, PEAK_RAMP_CHARGE=enabled))
            out = g.run(320, cls="bind.py:elab", argv=["bind_x.sh"])
            self.assertIn("PLAN_BYPASS", out)
            self.assertEqual(R.FIG["ramp"][3] if enabled == "1" else R.FIG["ramp"],
                             0 if enabled == "1" else None)


class T5Lock(unittest.TestCase):
    def test_two_admissions_within_1s_admit_exactly_one(self):
        d = tempfile.mkdtemp()
        lock = os.path.join(d, "admit.lock")
        state = {"avail": 200.0, "admitted": 0}

        def fake_gate_locked(mem, argv):        # read MemAvailable, decide with the real rule, append the 'ledger' row: all inside the lock
            avail = state["avail"]
            time.sleep(0.3)
            okd, _free = AL.ramp_decision(avail, 0.0, 48.0, mem)
            if okd:
                state["avail"] = avail - mem
                state["admitted"] += 1
            return okd

        res = []
        with patch.object(R, "LOCK", lock), patch.object(R, "holds_admit_lock", return_value=False), patch.object(R, "gate_locked", side_effect=fake_gate_locked):
            ts = [threading.Thread(target=lambda: res.append(R.gate(96, ["x"]))) for _ in range(2)]
            for t in ts:
                t.start()
            for t in ts:
                t.join()
        self.assertEqual(sorted(res), [False, True])
        self.assertEqual(state["admitted"], 1)


class T6Log(unittest.TestCase):
    HEAD = (HERE / "ot-heavy").read_text()

    def test_every_on_line_carries_the_three_figures_and_replays(self):
        for avail, units in ((800, stage2_units(33, 10.0)), (800, stage2_units(33, 111.0)), (400, [("d", 320.0, "bind.py:elab", 33.0)]), (159, []), (158, [])):
            out = Gate(avail, units, conf={"PEAK_RAMP_CHARGE": "1"}).run(62)
            line = figures(out)
            tail = dict(kv.split("=") for kv in line[line.rindex("[") + 1:-1].split())
            for k in ("charged_growth", "ceil_peak", "free"):
                self.assertIn(k, tail, line)
            replay = float(tail["free"]) >= float(tail["ceil_peak"])
            self.assertEqual(replay, ok(line), line)
            self.assertEqual(round(avail - float(tail["charged_growth"]) - 48), int(tail["free"]), line)

    def test_ot_heavy_writes_the_figures_into_admit_log_and_keeps_the_old_parse(self):
        a = self.HEAD.index("    # FLEET-FIX 12-17: the real figures come from")
        b = self.HEAD.index('echo "$(date -Is) $UNIT mem ${MEM}G avail')
        block = self.HEAD[a:self.HEAD.index("\n", b)]
        d = tempfile.mkdtemp()

        def run(gate):
            env = dict(os.environ, D=d, UNIT="u1", MEM="62", GATE=gate, WHY="w")
            subprocess.run(["bash", "-c", block + "\n:", "--", "cmd"], env=env, check=True)
            return pathlib.Path(d, "admit.log").read_text().splitlines()[-1]
        on = run("OK 111 stage2_close | x [avail=800 grow=3333 charged_growth=3333 ceil_peak=111 free=-2581 ledger=0 class=ordinary]")
        self.assertIn("avail 800G grow 3333G charged_growth=3333G ceil_peak=111G free=-2581G:", on)
        off = run("OK 111 stage2_close | x [avail=800 grow=3333 ledger=0 class=ordinary]")
        self.assertRegex(off, r"u1 mem 62G avail 800G grow 3333G: cmd$")      # OFF: line unchanged

    def test_ledger_and_class_tail_parse_is_unchanged_by_the_new_fields(self):
        line = AL.admit_figures(10, 20, 30, "die", (1, 2, 3))
        self.assertEqual(line.rsplit("ledger=", 1)[1], "30 class=die]")
        self.assertEqual(line.rsplit("class=", 1)[1], "die]")


class OffUnchanged(unittest.TestCase):
    def test_default_is_off(self):
        self.assertEqual(R.DEFAULTS["PEAK_RAMP_CHARGE"], 0.0)

    def test_off_gate_line_has_no_ramp_term_and_old_figures_tail(self):
        out = Gate(500, stage2_units(5, 10.0), conf={"PEAK_RAMP_CHARGE": "0"}).run(62)
        self.assertIn("SIMPLE_PEAK:", out)
        self.assertNotIn("PEAK_RAMP_CHARGE", out)
        self.assertIsNone(R.FIG["ramp"])
        self.assertNotIn("charged_growth", figures(out))
        self.assertEqual(AL.admit_figures(1, 2, 3, "x"), "[avail=1 grow=2 ledger=3 class=x]")

    def test_off_ignores_running_unit_ramp(self):
        # 33 stage2 at 10 GB and PEAK_GROWTH_FRAC=0: the old rule admits (the 12-19 defect); it must stay so while OFF
        self.assertTrue(ok(Gate(800, stage2_units(33, 10.0), conf={"PEAK_RAMP_CHARGE": "0"}).run(62)))


if __name__ == "__main__":
    unittest.main()
