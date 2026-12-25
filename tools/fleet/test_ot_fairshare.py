import os, sys, tempfile, time, unittest
from unittest import mock
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_fairshare as F


def J(key, thr=8, stage=3, type=None, die=False, late=False, idle=False, locked=False, running=True, age=100):
    return dict(key=key, threads=thr, stage=stage, type=type, die=die, late=late, idle=idle, locked=locked, running=running, age=age)


class Plan(unittest.TestCase):
    def test_cap_never_exceeded(self):
        jobs = [J("j%d" % i, type="t%d" % i) for i in range(50)]
        run = F.plan(jobs, 192, 0.25)
        self.assertEqual(sum(j["threads"] for j in jobs if j["key"] in run), 192)

    def test_later_stage_first(self):
        run = F.plan([J("gp", stage=2, type="a"), J("drt", stage=6, type="b"), J("grt", stage=5, type="c")], 16, 0)
        self.assertEqual(run, {"drt", "grt"})

    def test_one_build_per_type_before_duplicates(self):
        run = F.plan([J("a1", stage=6, type="a"), J("a2", stage=6, type="a"), J("b1", stage=2, type="b")], 16, 0)
        self.assertEqual(run, {"a1", "b1"})

    def test_late_and_exported_types_pause_first(self):
        jobs = [J("s2", stage=7, type="x", late=True), J("done", stage=6, type="d"), J("open", stage=1, type="o")]
        self.assertEqual(F.plan(jobs, 8, 0, done={"d"}), {"open"})

    def test_die_share_reserved(self):
        jobs = [J("k%d" % i, stage=6, type="t%d" % i) for i in range(10)] + [J("gate", stage=1, die=True)]
        self.assertIn("gate", F.plan(jobs, 32, 0.25))

    def test_die_share_released_when_unused(self):
        self.assertEqual(len(F.plan([J("k%d" % i, type="t%d" % i) for i in range(10)], 32, 0.25)), 4)

    def test_idle_and_lock_holders_never_paused(self):
        run = F.plan([J("big", thr=16, stage=6, type="a"), J("wait", idle=True), J("lock", locked=True, stage=0)], 8, 0)
        self.assertLessEqual({"wait", "lock"}, run)

    def test_oversize_job_runs_alone(self):
        self.assertEqual(F.plan([J("huge", thr=400, type="a")], 192, 0.25), {"huge"})

    def test_die_tiles_behind_open_types(self):
        jobs = [dict(J("tile", stage=6), tile=True), J("open", stage=1, type="a")]
        self.assertEqual(F.plan(jobs, 8, 0.25), {"open"})

    def test_open_type_before_unnamed_route(self):
        self.assertEqual(F.plan([J("anon", stage=6), J("open", stage=2, type="a")], 8, 0), {"open"})

    def test_long_paused_job_rotates_in(self):
        jobs = [J("a%d" % i, stage=6, type="t%d" % i) for i in range(10)]
        jobs += [dict(J("old", stage=0, type="a0", running=False), paused_for=99999)]
        self.assertNotIn("old", F.plan([dict(j) for j in jobs], 64, 0, rotate_share=0.15, max_pause_s=0))
        run = F.plan(jobs, 64, 0, rotate_share=0.15, max_pause_s=3600)
        self.assertIn("old", run)
        self.assertLessEqual(sum(j["threads"] for j in jobs if j["key"] in run), 64)

    def test_named_priority_runs_first_inside_the_cap(self):
        jobs = [J("a", stage=6, type="a"), J("b", stage=6, type="b"), dict(J("diag", stage=5, late=True, running=False), first=True)]
        self.assertEqual(F.plan(jobs, 16, 0), {"diag", "a"})

    def test_stage2_closure_has_a_small_reserved_slot(self):
        jobs = [J("a%d" % i, stage=6, type="t%d" % i) for i in range(10)]
        jobs += [dict(J("eco%d" % i, late=True, running=False, age=100 + i), eco=True) for i in range(3)]
        self.assertFalse({"eco0", "eco1", "eco2"} & F.plan([dict(j) for j in jobs], 64, 0))
        run = F.plan(jobs, 64, 0, eco_slots=2)
        self.assertEqual({k for k in run if k.startswith("eco")}, {"eco1", "eco2"})
        self.assertLessEqual(sum(j["threads"] for j in jobs if j["key"] in run), 64)

    def test_eco_command_is_the_running_job_not_the_holder(self):
        self.assertTrue(F.ECO_RE.search("python3 -I /rt/tools/die_plan/stage2_close.py run --kit k"))
        self.assertTrue(F.ECO_RE.search("openroad -no_init -exit /ro/hold_eco_internal_route.tcl"))
        self.assertFalse(F.ECO_RE.search("bash /rt/tools/die_plan/stage2_queue.sh /k"))

    def test_running_keeps_its_slot(self):
        run = F.plan([J("paused", type="a", running=False, age=999), J("running", type="b")], 8, 0)
        self.assertEqual(run, {"running"})


class Parse(unittest.TestCase):
    def test_stage_and_type(self):
        a = "openroad -threads 8 /s/detail_route.tcl -metrics /work/run/logs/asap7/dp_col_h9_r1__t1/base/5_2_route.json"
        self.assertEqual((F.stage_rank(a), F.type_of(a)), (6, "col_h9_r1__t1"))
        self.assertEqual(F.stage_rank("ot_action.py run --stage kit_rtl"), 0)
        self.assertEqual(F.type_of("bash run_kit.sh /w/items/x/attempt_1/gen/sle_ctl__cla4 place 48 8"), "sle_ctl__cla4")

    def test_kit_env_words_are_not_late_work(self):
        self.assertFalse(F.LATE_RE.search("env OT_STAGE=1 OT_LAYOUT_RENDER=0 bash run_kit.sh retained for diagnosis; export PATH=x"))
        for c in ("env OT_HEAVY_STAGE=2 python3 stage2_close.py", "docker run --name kv-1-lec x", "python3 /w/MERGED-DRC/merged_drc_record.py"):
            self.assertTrue(F.LATE_RE.search(c), c)
        self.assertNotEqual(F.stage_rank("bash -c export PATH=/x; run"), 7)

    def test_disabled_lec_is_not_late(self):
        self.assertFalse(F.late_of("bash -c OT_STAGE=1 OT_LEC_ASYNC=0 bash gen.sh"))
        self.assertFalse(F.late_of("env OT_LEC_ASYNC=0 python3 gen_kit.py --out k"))
        self.assertTrue(F.late_of("env OT_HEAVY_STAGE=2 python3 x.py"))
        self.assertTrue(F.late_of("docker run --name kv-1-lec img"))

    def test_pre_generation_leaf_is_typed(self):
        units = {"ot_s81sl_leaf__t69", "ot_s81sl_leaf__t3", "col_h9_r1__t1__pvab"}
        self.assertEqual(F.unit_in("bash /s/CODEX3-HICHAIN/t69-native/gen.sh", units), "ot_s81sl_leaf__t69")
        self.assertEqual(F.unit_in("bash /s/CODEX3-HICHAIN/t3-stretch-160/gen.sh", units), "ot_s81sl_leaf__t3")
        self.assertEqual(F.unit_in("gen_kit.py --type col_h9_r1__t1__pvab --out x", units), "col_h9_r1__t1__pvab")
        self.assertIsNone(F.unit_in("bash /s/other/t999/gen.sh", units))

    def test_die_prep_is_not_a_tile(self):
        self.assertTrue(F.DIEPREP_RE.search("drdfull_s81_route_prep"))
        self.assertFalse(F.TILE_RE.search("python3 tools/die_region_drt/region_drt.py full run.sh"))
        self.assertTrue(F.TILE_RE.search("-v /s/DIE-S1-OTHERS/qc_tiles/t/t39_10:/work"))

    def test_done_names(self):
        t = "# h\ndie\tunit\tkind\tstage1\nS81\ta\ttype\tno\nS81\tb\ttype\trouted\n"
        self.assertEqual(F.done_names(t), ["b"])


class Safety(unittest.TestCase):
    def setUp(self):
        d = tempfile.mkdtemp()
        self.p = [mock.patch.object(F, k, os.path.join(d, v)) for k, v in (("STATE", "state.json"), ("BEAT", "hb"), ("OFF", "off"))] + [mock.patch.object(F, "STATE_DIR", d)]
        for p in self.p:
            p.start()
        self.calls = []
        m = mock.patch.object(F, "set_job", lambda j, pause, reason="": self.calls.append((j["units"][0], pause)))
        m.start(); self.p.append(m)

    def tearDown(self):
        for p in self.p:
            p.stop()

    def paused(self):
        F.save_state(dict(paused={"u": dict(since=time.time() - 100, units=["u"], containers=["c"])}, hist={}))

    def test_deadman_thaws_on_stale_heartbeat_only(self):
        self.paused(); F.beat()
        self.assertEqual(F.deadman(), 0)
        self.assertEqual(self.calls, [])
        self.assertEqual(F.deadman(now=time.time() + 1000), 1)
        self.assertEqual(self.calls, [("u", False)])
        self.assertEqual(F.load_state()["paused"], {})

    def test_off_switch_thaws(self):
        self.paused(); F.beat(); open(F.OFF, "w").close()
        self.assertEqual(F.deadman(), 1)

    def test_paused_info_for_watchdogs(self):
        self.paused()
        now_paused, total, since = F.paused_info("c")
        self.assertTrue(now_paused and total >= 100)
        F.thaw_all("t")
        now_paused, total, since = F.paused_info("c")
        self.assertTrue(not now_paused and total >= 100 and since < 5)

    def test_stop_marker_exempts(self):
        open(os.path.join(F.STATE_DIR, "stopping.u"), "w").close()
        self.assertEqual(F.exempt_names(), {"u"})
        self.assertEqual(F.exempt_names(now=time.time() + 1000), set())


class Watchers(unittest.TestCase):
    """a paused job is not hung: noprog, idle_fill, ot-heavy-stop"""

    def load(self, rel, name):
        import importlib.util, importlib.machinery
        here = os.path.dirname(os.path.abspath(__file__))
        sys.path.insert(0, os.path.join(here, os.path.dirname(rel)))
        ld = importlib.machinery.SourceFileLoader(name, os.path.join(here, rel))
        m = importlib.util.module_from_spec(importlib.util.spec_from_loader(name, ld))
        ld.exec_module(m)
        return m

    def test_noprog_sees_paused_and_just_resumed(self):
        N = self.load("../autopilot/noprog_watchdog.py", "np_fs")
        st = dict(paused={"u": dict(units=["u"], containers=["c"])}, hist={"d": dict(last_resume=1000)})
        self.assertTrue(N.fairshare_paused(dict(unit="u.scope"), 2000, state=st))
        self.assertTrue(N.fairshare_paused(dict(container="d"), 2000, state=st))
        self.assertFalse(N.fairshare_paused(dict(container="d"), 9000, state=st))
        self.assertFalse(N.fairshare_paused(dict(unit="x"), 2000, state=st))

    def test_idle_fill_skips_hosts_with_paused_jobs(self):
        I = self.load("idle_fill.py", "if_fs")
        with tempfile.NamedTemporaryFile("w", delete=False) as f:
            f.write(F.status_line("epyc9", dict(run_jobs=1, run_threads=8, cap=192, idle_jobs=0, paused_jobs=3, paused_threads=24, paused_mem_gb=9, load=1, mem_avail_gb=9, t=0)) + "\n")
            f.write(F.status_line("epyc8", dict(run_jobs=1, run_threads=8, cap=192, idle_jobs=0, paused_jobs=0, paused_threads=0, paused_mem_gb=0, load=1, mem_avail_gb=9, t=0)) + "\n")
        self.assertEqual(I.paused_hosts(f.name), {"epyc9"})

    def test_stop_resumes_first(self):
        S = self.load("ot-heavy-stop", "ohs_fs")
        d = tempfile.mkdtemp()
        with mock.patch.dict(os.environ, OT_FAIRSHARE_STATE=d), mock.patch.object(S.subprocess, "run") as run, mock.patch.object(S, "frozen", lambda u: True):
            S.resume_for_stop(["c"], "u")
        self.assertEqual([c.args[0][:2] for c in run.call_args_list], [["docker", "unpause"], ["systemctl", "--user"]])
        self.assertEqual(sorted(os.listdir(d)), ["stopping.c", "stopping.u"])


class Measured(unittest.TestCase):
    def test_threads_are_what_the_step_uses(self):
        self.assertEqual(F.step_threads("openroad x/detail_place.tcl", 16), 1)
        self.assertEqual(F.step_threads("openroad x/global_place.tcl", 16), 2)
        self.assertEqual(F.step_threads("openroad x/detail_route.tcl", 16), 16)
        self.assertEqual(F.step_threads("openroad x/global_route.tcl", 16, cores=7.9), 8)
        self.assertEqual(F.step_threads("yosys -c synth.tcl", 8, cores=20), 8)

    def test_memory_guard(self):
        c = dict(resume_max=2, mem_resume_gb=64, hub_resume_gb=100, mem_pause_gb=32, mem_pause_max=1)
        items = [dict(J("p%d" % i, running=False), tier=0) for i in range(5)] + [dict(J("young", stage=1, age=1), tier=2), dict(J("old", stage=6), tier=0)]
        keep, paused = {j["key"] for j in items}, {"p%d" % i for i in range(5)}
        self.assertEqual(len(F.memory_guard(items, keep, paused, 500, c) & paused), 2)
        self.assertEqual(F.memory_guard(items, keep, paused, 50, c), {"young", "old"})
        self.assertEqual(F.memory_guard(items, keep, paused, 10, c), {"old"})
        self.assertEqual(F.memory_guard(items, keep, paused, 80, c, hub=True) & paused, set())


class Wedged(unittest.TestCase):
    def test_one_wedged_container_does_not_stall_the_tick(self):
        calls = []

        def run(*a, timeout=0):
            calls.append(a)
            return (99, "", "timeout") if "bad" in a else (0, '[{"Id": "ok"}]', "")
        F._STUCK.clear()
        with mock.patch.object(F, "beat", lambda: None):
            self.assertEqual(F.inspect_some(["ok", "bad"], run=run, now=100), [{"Id": "ok"}])
            n = len(calls)
            F.inspect_some(["bad"], run=run, now=200)
        self.assertEqual(len(calls), n)


class HubHold(unittest.TestCase):
    def test_hub_held_on_its_own_floor(self):
        c = dict(mem_hold_gb=64, mem_release_gb=128, hub_hold_gb=100, hub_release_gb=180)
        t = F.hold_lines("", {"localhost": dict(mem_avail_gb=74), "epyc7": dict(mem_avail_gb=74)}, c)
        self.assertIn("localhost FAIRSHARE-MEM", t)
        self.assertNotIn("epyc7", t)


class Fleet(unittest.TestCase):
    def test_hosts_come_from_ot_run(self):
        with tempfile.NamedTemporaryFile("w", delete=False) as f:
            f.write('x\nHOSTS = ["localhost", "epyc14"]   # comment ["old"]\n')
        self.assertEqual(F.fleet(f.name), ["localhost", "epyc14"])


class Hold(unittest.TestCase):
    def test_memory_hold_hysteresis_keeps_other_lines(self):
        c = dict(mem_hold_gb=48, mem_release_gb=96)
        t = F.hold_lines("epyc4 DRAIN x\n", {"epyc13": dict(mem_avail_gb=10), "epyc7": dict(mem_avail_gb=70)}, c)
        self.assertIn("epyc4 DRAIN x", t)
        self.assertIn("epyc13 FAIRSHARE-MEM", t)
        self.assertNotIn("epyc7", t)
        self.assertEqual(F.hold_lines(t, {"epyc13": dict(mem_avail_gb=70)}, c), t)
        self.assertEqual(F.hold_lines(t, {"epyc13": None}, c), t)
        self.assertEqual(F.hold_lines(t, {"epyc13": dict(mem_avail_gb=200)}, c), "epyc4 DRAIN x\n")


if __name__ == "__main__":
    unittest.main()


def test_status_shows_containers_paused_by_others():
    s = dict(run_jobs=1, run_threads=2, cap=8, idle_jobs=0, paused_jobs=0, paused_threads=0, paused_mem_gb=0, load=1.0, mem_avail_gb=9, t=0,
             other_paused_jobs=3, other_paused_mem_gb=40)
    assert "paused by others 3 jobs 40 GB" in F.status_line("h", s)
    assert "others" not in F.status_line("h", dict(s, other_paused_jobs=0))


def test_signoff_checks_are_never_paused():
    assert F.signoff_check(["so_1_pg_2"]) and not F.signoff_check(["dpkit-also_x-1"])
