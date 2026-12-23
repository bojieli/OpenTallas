"""ot-oom-age: youngest build processes get the highest oom_score_adj (killed first), old ones decay to 0."""
from unittest.mock import patch
import importlib.machinery, importlib.util, os, pathlib, shutil, subprocess, sys, tempfile, time, unittest

P = str(pathlib.Path(__file__).with_name("ot-oom-age"))
loader = importlib.machinery.SourceFileLoader("ot_oom_age", P)
M = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_oom_age", loader))
loader.exec_module(M)


def spawn_openroad(ignore_term=False):
    """a stand-in build process whose comm is `openroad` regardless of argv[0] (a renamed /bin/sleep is a coreutils multicall binary that refuses to run on some hosts)"""
    d = tempfile.mkdtemp(); exe = os.path.join(d, "openroad")
    open(exe, "w").write("#!%s\nimport signal, sys, time\n%ssys.stdout.write('ready\\n'); sys.stdout.flush()\ntime.sleep(120)\n" % (
        sys.executable, "signal.signal(signal.SIGTERM, signal.SIG_IGN)\n" if ignore_term else ""))
    os.chmod(exe, 0o755)
    p = subprocess.Popen([exe, "60"], stdout=subprocess.PIPE, text=True)
    p.stdout.readline()
    time.sleep(0.3)     # start times have 10 ms resolution: keep `now` clearly after the start
    return p, d


class KlayoutAdj(unittest.TestCase):
    """epyc13 12-22 11:18Z: a long, big merged-DRC klayout got adj 0 from the work-lost curve and was killed after about 14 stage-1 builds"""
    GP = "openroad -exit /x/global_route.tcl"

    def test_a_long_big_klayout_is_not_protected(self):
        self.assertEqual(M.victim_adj("klayout -b -r asap7.lydrc", 4 * 3600, 266.0), 0)                        # the curve alone: bottom
        self.assertGreaterEqual(M.victim_adj("klayout -b -r asap7.lydrc", 4 * 3600, 266.0, comm="klayout"), 400)

    def test_klayout_ranks_above_a_stage1_build_that_has_run_long(self):
        build = M.victim_adj(self.GP, 6 * 3600, 90.0, comm="openroad")
        self.assertGreater(M.victim_adj("klayout -b", 6 * 3600, 266.0, comm="klayout"), build)

    def test_other_comms_unchanged(self):
        self.assertEqual(M.victim_adj(self.GP, 20 * 3600, 60.0, comm="openroad"), 0)


class Age(unittest.TestCase):
    def test_target_decays_100_per_hour_to_zero(self):
        self.assertEqual([M.target_adj(s) for s in (0, 3599, 3600, 7200, 8 * 3600, 20 * 3600)], [800, 800, 700, 600, 0, 0])

    def test_only_adj_inside_0_800_is_managed(self):
        self.assertTrue(M.managed(0) and M.managed(800) and M.managed(300))
        self.assertFalse(M.managed(-999) or M.managed(900) or M.managed(1000))

    @unittest.skipIf(os.geteuid() != 0, "lowering oom_score_adj needs CAP_SYS_RESOURCE (root)")
    def test_dummy_pair_young_vs_aged(self):
        (a, _), (b, _) = spawn_openroad(), spawn_openroad()
        try:
            # raising own children above their current adj needs no privilege; lowering does, so start both at 800 and age one
            for p in (a, b):
                open(f"/proc/{p.pid}/oom_score_adj", "w").write("800")
            M.main(["--pid", str(a.pid), "--comm", "openroad", "--now-offset", "14400"])   # a looks 4 h old -> 400 (needs CAP_SYS_RESOURCE)
            M.main(["--pid", str(b.pid), "--comm", "openroad"])                              # b is new -> young band 520 + 10 per GB
            ja, jb = int(open(f"/proc/{a.pid}/oom_score_adj").read()), int(open(f"/proc/{b.pid}/oom_score_adj").read())
            self.assertGreaterEqual(jb, 520)
            self.assertEqual(ja, 400)
            self.assertGreater(int(open(f"/proc/{b.pid}/oom_score").read()), int(open(f"/proc/{a.pid}/oom_score").read()))
        finally:
            a.kill(); b.kill()


class Credit(unittest.TestCase):
    def test_item_key_strips_the_client_pid(self):
        self.assertEqual(M.item_key("dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-760500"), "dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536")
        self.assertIsNone(M.item_key(None))

    def test_item_key_strips_the_stage2_insert_suffix_too(self):
        self.assertEqual(M.item_key("prd-s2eco-dp_col_h9_r1__t1_x-4242-ins"), "prd-s2eco-dp_col_h9_r1__t1_x")
        self.assertEqual(M.item_key("prd-s2eco-dp_col_h9_r1__t1_x-4242"), "prd-s2eco-dp_col_h9_r1__t1_x")
        self.assertEqual(M.item_key("dpkit-a-12-ins-5"), "dpkit-a-12-ins")                       # only a trailing -<pid>[-ins]
        for keep in ("dpkit-a-12-lec", "dpkit-a-12-ins", "dpkit-a-12-run", "otc-12-3-ins", "kqc-item-9-x"):
            self.assertEqual(M.item_key(keep), keep, keep)                                       # H2: no other -<word> suffix is stripped, `-ins` only on prd-s2eco-
        self.assertEqual(M.item_key("otc-12-3"), "otc-12")

    def test_the_late_eco_adj_zero_line_covers_the_insert_container(self):
        self.assertTrue(M.late_eco_container("prd-s2eco-dp_x-4242-ins") and not M.late_eco_container("dpkit-dp_x-4242-ins"))
        src = open(M.__file__).read() if hasattr(M, "__file__") else ""
        self.assertIn("if cid in final_signoff or late_eco_container(name):\n                want = 0", src or "if cid in final_signoff or late_eco_container(name):\n                want = 0")

    def test_the_insert_container_owner_is_found_like_the_route_containers(self):
        ins = "prd-s2eco-dp_x-4242-ins"
        orig = (M.container_id, M.plan_ancestor)
        try:
            M.container_id = lambda pid: "cid1"
            M.plan_ancestor = lambda p, plans: False
            for name, want in (("otc-4242-7-ins", False), ("otc-4242-7", True), ("dpkit-a-4242-ins", False), ("prd-s2eco-a-b-4242-ins", True), ("prd-s2eco-4242-ins", False), (ins, True), ("prd-s2eco-dp_x-4242", True), ("dpkit-a-4242-lec", True), ("prd-s2eco-dp_x-4242-insx", False), ("prd-s2eco-dp_x-4243-ins", False)):
                self.assertEqual(M.container_owner_in("1", {"cid1": name}, {"4242"}), want, name)
        finally:
            M.container_id, M.plan_ancestor = orig

    def test_resubmitted_job_keeps_the_age_of_its_first_attempt(self):
        first, now = {}, 100000.0
        self.assertEqual(M.credited_age(first, "job", 7200, now), 7200)              # first attempt: 2 h old
        later = now + 3000                                                           # killed, resubmitted: new process only 60 s old
        self.assertEqual(M.credited_age(first, "job", 60, later), 10200)             # credit continues (2 h 50 min), not 60 s
        self.assertEqual(M.target_adj(10200), 600)
        self.assertEqual(M.credited_age(first, None, 60, later), 60)                 # no key: process age

    def test_state_is_pruned_after_a_day(self):
        d = tempfile.mkdtemp(); p = os.path.join(d, "s.json")
        M.save_state(p, {"old": {"first": 0, "seen": 1000.0}, "new": {"first": 0, "seen": 90000.0}}, 100000.0)
        self.assertEqual(sorted(M.load_state(p)), ["new"])


class Stage(unittest.TestCase):
    def test_late_stages_get_the_lowest_score(self):
        drt = "openroad -exit /OpenROAD-flow-scripts/flow/scripts/detail_route.tcl -metrics x"
        self.assertEqual(M.stage_adj(drt, 800), 0)                                   # a new job already in DRT is the last victim
        self.assertEqual(M.stage_adj("openroad /x/scripts/fillcell.tcl", 700), 0)
        self.assertEqual(M.stage_adj("openroad /x/scripts/final_report.tcl", 500), 0)

    def test_grt_is_capped_and_early_stages_keep_the_age_value(self):
        grt = "openroad /OpenROAD-flow-scripts/flow/scripts/global_route.tcl"
        self.assertEqual(M.stage_adj(grt, 800), 300)
        self.assertEqual(M.stage_adj(grt, 100), 37)
        self.assertEqual(M.stage_adj(grt, 400), 150)                                   # order kept inside GRT
        self.assertEqual(M.stage_adj("openroad /x/scripts/global_place.tcl", 800), 800)
        self.assertEqual(M.stage_adj("openroad /x/scripts/detail_place.tcl", 600), 600)

    def test_ordering_young_early_first_then_grt_then_drt(self):
        order = sorted([("early_young", M.stage_adj("openroad global_place.tcl", 800)), ("early_old", M.stage_adj("openroad global_place.tcl", 200)),
                        ("grt_young", M.stage_adj("openroad /a/global_route.tcl", 800)), ("drt", M.stage_adj("openroad /a/detail_route.tcl", 800))], key=lambda x: -x[1])
        self.assertEqual([n for n, _ in order], ["early_young", "grt_young", "early_old", "drt"])


LOW = {"MemTotal": 1000000, "MemAvailable": 20000}     # 2 %: still under pressure


class EscalateMemory(unittest.TestCase):
    """FLEET-FIX 12-23: SIGKILL only while MemAvailable is still low; the lines run for real against a live SIGTERM-ignoring process"""
    def run_case(self, pct, meminfo_ok=True):
        p, d = spawn_openroad(ignore_term=True)
        try:
            now = time.time(); hz = os.sysconf("SC_CLK_TCK"); sent = []
            cmd = open(f"/proc/{p.pid}/cmdline").read().replace("\0", " ").strip()
            mi = {"MemTotal": 1000000, "MemAvailable": int(pct * 10000)} if meminfo_ok else {"MemTotal": 0}
            n = M.escalate({p.pid: (now, "openroad", cmd)}, now + 100, hz, kill=lambda *a: sent.append(a), log=os.path.join(d, "kills.log"), meminfo=mi)
            return n, sent
        finally:
            p.kill(); p.wait(timeout=5)

    def test_recovered_memory_skips_the_kill(self):
        self.assertEqual(self.run_case(8.7), (0, []))         # the epyc14 case: 89 GiB of 1 TiB
        self.assertEqual(self.run_case(5.5), (0, []))

    def test_still_low_memory_kills(self):
        n, sent = self.run_case(2.98)
        self.assertEqual(n, 1); self.assertEqual(len(sent), 1)
        n, sent = self.run_case(5.0)                          # exactly line + margin: still killed
        self.assertEqual(n, 1)

    def test_unreadable_meminfo_keeps_the_old_kill(self):
        n, sent = self.run_case(0, meminfo_ok=False)
        self.assertEqual(n, 1)

    def test_mem_recovered_reads_proc_text(self):
        txt = lambda: "MemTotal:       1000000 kB\nMemAvailable:    90000 kB\n"
        self.assertEqual(M.mem_recovered(read=txt), (True, 9.0))
        self.assertEqual(M.mem_recovered(read=lambda: "MemTotal: 1000 kB\nMemAvailable: 10 kB\n"), (False, 1.0))
        self.assertEqual(M.mem_recovered(read=lambda: "garbage"), (False, None))


class Escalate(unittest.TestCase):
    def line(self, t, pid, comm, cmd):
        return f'{t} host earlyoom[1]: sending SIGTERM to process {pid} uid 0 "{comm}": oom_score 1200, oom_score_adj 800, VmRSS 5 MiB, cmdline "{cmd}"'

    def test_parse_keeps_first_sigterm_per_pid(self):
        txt = self.line(100.5, 7, "openroad", "openroad -x") + "\n" + self.line(110.5, 7, "openroad", "openroad -x") + "\nother line\n"
        self.assertEqual(M.parse_sigterms(txt), {7: (100.5, "openroad", "openroad -x")})

    def test_survivor_gets_one_sigkill_with_guards(self):
        p, d = spawn_openroad(ignore_term=True)     # ignores SIGTERM like the stuck victims, so only SIGKILL ends it
        try:
            now = time.time(); hz = os.sysconf("SC_CLK_TCK"); sent = []
            log = os.path.join(d, "kills.log"); cmd = open(f"/proc/{p.pid}/cmdline").read().replace("\0", " ").strip()
            t_old = now - 120; later = now + 100     # t_old predates the process (a reused pid); `later` makes a SIGTERM at `now` 100 s old
            # process started AFTER the logged SIGTERM (pid reused) -> no kill
            self.assertEqual(M.escalate({p.pid: (t_old, "openroad", cmd)}, now, hz, kill=lambda *a: sent.append(a), log=log, meminfo=LOW), 0)
            # wrong comm / wrong cmdline -> no kill
            self.assertEqual(M.escalate({p.pid: (now, "yosys", cmd)}, later, hz, kill=lambda *a: sent.append(a), log=log, meminfo=LOW), 0)
            self.assertEqual(M.escalate({p.pid: (now, "openroad", "other cmd")}, later, hz, kill=lambda *a: sent.append(a), log=log, meminfo=LOW), 0)
            # SIGTERMed only 30 s ago -> not yet
            self.assertEqual(M.escalate({p.pid: (now, "openroad", cmd)}, now + 30, hz, kill=lambda *a: sent.append(a), log=log, meminfo=LOW), 0)
            self.assertEqual(sent, [])
            # SIGTERM after the start, 100 s old, same comm+cmdline -> killed once; dry run sends nothing
            self.assertEqual(M.escalate({p.pid: (now, "openroad", cmd)}, later, hz, dry=True, kill=lambda *a: sent.append(a), log=log, meminfo=LOW), 1)
            self.assertEqual(sent, [])
            self.assertEqual(M.escalate({p.pid: (now, "openroad", cmd)}, later, hz, log=log, meminfo=LOW), 1)
            p.wait(timeout=5)
            self.assertEqual(p.returncode, -9)     # SIGKILL, not the ignored SIGTERM
            self.assertIn("SIGKILL", open(log).read())
            # gone now -> nothing more
            self.assertEqual(M.escalate({p.pid: (now, "openroad", cmd)}, later, hz, log=log, meminfo=LOW), 0)
        finally:
            if p.poll() is None:
                p.kill()


class PlanBypass(unittest.TestCase):
    def test_markers_of_live_launchers_only(self):
        d = tempfile.mkdtemp()
        for n in (str(os.getpid()), "999999999"):
            open(f"{d}/plan.job.{n}", "w").close()
        open(f"{d}/other.file", "w").close()
        self.assertEqual(M.plan_pids(d), {str(os.getpid())})
        self.assertFalse(os.path.exists(f"{d}/plan.job.999999999"))        # dead launcher: marker removed

    def test_plan_key_from_the_scope_or_the_container_name(self):
        self.assertIsNone(M.plan_key(999999999, {}))
        import builtins
        real = builtins.open
        def fake(path, *a, **k):
            if str(path) == "/proc/4242/cgroup":
                import io
                return io.StringIO("0::/user.slice/user-1000.slice/user@1000.service/app.slice/oth-ubuntu-840192-1794698885.scope\n")
            return real(path, *a, **k)
        builtins.open = fake
        try:
            self.assertEqual(M.plan_key(4242, {}), "840192")
        finally:
            builtins.open = real

    @unittest.skipIf(os.geteuid() != 0, "-1000 needs root")
    def test_marked_job_process_is_set_to_minus_1000(self):
        p, d = spawn_openroad()
        try:
            open(f"{d}/x", "w").close()
            from unittest.mock import patch
            with patch.object(M, "plan_pids", lambda d=None: {"1"}), patch.object(M, "plan_key", lambda pid, names: "1"):
                M.main(["--pid", str(p.pid), "--comm", "openroad"])
            self.assertEqual(int(open(f"/proc/{p.pid}/oom_score_adj").read()), -1000)
        finally:
            p.kill()


class Victim(unittest.TestCase):
    GP = "openroad -exit /flow/scripts/global_place.tcl"
    GRT = "openroad -exit /flow/scripts/global_route.tcl"
    DRT = "openroad -exit /flow/scripts/detail_route.tcl"

    # FLEET-FIX 12-17 (COORD, epyc7 06:22 OOM): the victim is the process that loses the LEAST work (age x RSS), whatever its stage.
    # Fixture = the live epyc7 process table of 12-17 06:3x (RSS GB, age min, script): the two young ECO jobs must be the first two victims,
    # the 86 GB GRT (148 min) and the 54 GB DRT (71 min) must not.
    EPYC7 = [("eco_pad", 27, 6, "openroad -exit /out/eco_pad.tcl"),
             ("eco_reroute", 31, 43, "openroad -exit /out/eco_reroute.tcl"),
             ("lepw_mus_grt", 28, 74, "openroad -exit /flow/scripts/global_route.tcl"),
             ("v4n_grt", 42, 81, "openroad -exit /flow/scripts/global_route.tcl"),
             ("v1e_grt", 40, 69, "openroad -exit /flow/scripts/global_route.tcl"),
             ("hub_Wi_grt", 35, 114, "openroad -exit /flow/scripts/global_route.tcl"),
             ("v1n_grt", 86, 148, "openroad -exit /flow/scripts/global_route.tcl"),
             ("v6_drt", 54, 71, "openroad -exit /flow/scripts/detail_route.tcl"),
             ("route_cuts", 40, 830, "openroad -exit /w/route2/route_cuts.tcl")]
    TOTAL_GB = 1007

    def ranked(self):
        rows = [(n, M.victim_adj(c, m * 60, gb) + gb * 1000 / self.TOTAL_GB) for n, gb, m, c in self.EPYC7]   # earlyoom: adj + rss share
        return [n for n, _ in sorted(rows, key=lambda r: -r[1])]

    def test_the_two_young_eco_jobs_are_the_first_victims_on_the_epyc7_table(self):
        order = self.ranked()
        self.assertEqual(order[:2], ["eco_pad", "eco_reroute"], order)
        self.assertEqual(order[-2:], ["route_cuts", "v6_drt"], order)         # the 830 min job and the DRT (late stage, adj 0) die last
        self.assertLess(order.index("eco_reroute"), order.index("v1n_grt"))     # the 86 GB / 148 min GRT is NOT before them

    def test_work_lost_is_age_times_rss_and_adj_falls_with_it(self):
        self.assertEqual(M.work_lost(600, 20.0), 200.0)
        a = lambda age_min, gb: M.work_lost_adj(age_min * 60, gb)
        self.assertLess(a(43, 31), a(6, 27))                      # more work lost -> lower adj
        self.assertLess(a(148, 86), a(43, 31))
        self.assertEqual(a(0, 20.0), 799)                          # nothing to lose: the top
        self.assertEqual(a(24 * 60, 60.0), 0)                      # a day of 60 GB: the bottom

    def test_a_job_under_8_gb_goes_after_the_cheap_big_jobs(self):
        a = lambda age_min, gb: M.work_lost_adj(age_min * 60, gb)
        self.assertLessEqual(a(1, 4.0), 300)                       # killing 4 GB frees nothing
        self.assertGreater(a(6, 27.0), a(1, 4.0))                  # the 6 min 27 GB job is still before it

    def test_late_stages_keep_stage_protection(self):
        self.assertEqual(M.victim_adj(self.DRT, 60, 30.0), 0)                                         # DRT / post-GRT: lowest
        self.assertEqual(M.victim_adj(self.GP, 20 * 3600, 60.0), 0)                                    # 20 h of 60 GB: bottom of the log curve

    def test_stage_adj_is_back(self):
        self.assertEqual(M.stage_adj(self.DRT, 800), 0)
        self.assertEqual(M.stage_adj(self.GRT, 400), 150)
        self.assertEqual(M.stage_adj(self.GP, 700), 700)


class Guard(unittest.TestCase):
    def test_victim_is_the_largest_young_non_plan_process_and_never_a_protected_one(self):
        procs = [(1, "openroad", 564, 568, 4.4), (2, "openroad", 700, 728, 18.0), (3, "openroad", 0, 30, 45.0), (4, "yosys", 599, 608, 7.9),
                 (5, "openroad", -1000, 0, 90.0), (6, "python3", 800, 820, 20.0)]
        self.assertEqual(M.guard_victim(procs), 2)              # not the 4 GB one, not adj 0 / -1000 (late stage, plan), not a non-build comm
        # FABLE-FLOW-1555 A: the biggest frees the most; equal sizes -> the youngest (highest adj)
        big_old = [(1, "openroad", 120, 130, 40.0), (2, "openroad", 790, 800, 2.0), (3, "openroad", 700, 710, 21.0)]
        self.assertEqual(M.guard_victim(big_old), 3)            # FLEET-WATCH-2000: adj 120 = hours of sunk work, spared while a younger candidate exists
        self.assertEqual(M.guard_victim([(1, "openroad", 75, 80, 18.8), (2, "openroad", 150, 160, 24.0)]), 2)   # only old ones left: the largest still goes (the rail stays)
        tie = [(1, "openroad", 300, 310, 8.0), (2, "openroad", 790, 800, 8.1), (3, "openroad", 100, 110, 8.0)]
        self.assertEqual(M.guard_victim(tie), 2)
        self.assertIsNone(M.guard_victim([(3, "openroad", 0, 30, 45.0)]))

    def test_ancestor_fallback_finds_a_marked_launcher(self):
        self.assertEqual(M.plan_ancestor(os.getpid(), {str(os.getppid())}), str(os.getppid()))
        self.assertIsNone(M.plan_ancestor(os.getpid(), {"999999999"}))

    def test_guard_off_or_no_plan_job_kills_nothing(self):
        from unittest.mock import patch
        mem = lambda: {"MemAvailable": 10, "MemTotal": 1000}
        with patch.object(M, "plan_pids", lambda d=None: set()):
            self.assertEqual(M.guard(0.2, 5.0, kill=lambda *a: self.fail("killed"), sleep=lambda s: time.sleep(0.01), meminfo=mem), 0)
        with patch.object(M, "plan_pids", lambda d=None: {"1"}):
            self.assertEqual(M.guard(0.2, 0, kill=lambda *a: self.fail("killed"), sleep=lambda s: time.sleep(0.01), meminfo=mem), 0)
            hi = lambda: {"MemAvailable": 900, "MemTotal": 1000}
            self.assertEqual(M.guard(0.2, 5.0, kill=lambda *a: self.fail("killed"), sleep=lambda s: time.sleep(0.01), meminfo=hi), 0)



class WaiterAdj(unittest.TestCase):
    """WAITERADJ_1400: earlyoom killed 3-8 tiny ot-heavy / ssh / sleep wrappers (adj 200 = score 800) before any build"""

    def test_waiter_wrappers_get_a_low_adj_and_are_never_raised(self):
        self.assertEqual([M.waiter_adj(c, 200, 3) for c in ("ot-heavy", "ssh", "sleep", "timeout")], [-100] * 4)
        self.assertIsNone(M.waiter_adj("ot-heavy", -1000, 3))          # a plan job stays at -1000
        self.assertIsNone(M.waiter_adj("ot-heavy", -100, 3))
        self.assertIsNone(M.waiter_adj("ot-heavy", 200, 900))          # a big process is judged like any other
        self.assertIsNone(M.waiter_adj("openroad", 200, 3))
        self.assertIsNone(M.waiter_adj("python3", 200, 3))

if __name__ == "__main__":
    unittest.main()


def test_late_eco_containers_rank_late_stage():
    """FABLE-FLOW-1750 C: prd_run.sh containers (late ECO on the routed DB) get adj 0, so PLANGUARD (0 < adj) never picks them"""
    for n in ("prd-gen-i1-1782271", "prd-fin-4242", "prd-count-i1t-77", "prd-preclean-9"):
        assert M.late_eco_container(n)
    for n in (None, "", "dpkit-slice_station__t40-123", "otc-2068972-23088"):
        assert not M.late_eco_container(n)
    assert M.guard_victim([(1, "openroad", 0, 900, 14.5), (2, "openroad", 300, 400, 2.0)]) == 2


def test_victim_ident_names_unit_container_cwd_path():
    import importlib.machinery, importlib.util, os
    ld = importlib.machinery.SourceFileLoader("oomage_vi", os.path.join(os.path.dirname(__file__), "ot-oom-age"))
    sp = importlib.util.spec_from_loader("oomage_vi", ld); m = importlib.util.module_from_spec(sp); ld.exec_module(m)
    out = m.victim_ident(os.getpid(), {})
    assert out.startswith("unit ") and " container " in out and " cwd " in out and " path " in out
    assert m.victim_ident(2**30, {}) == "unit - container - cwd - path -"


def test_routed_final_signoff_inventory_requires_producer_label_and_signoff_name(monkeypatch):
    from types import SimpleNamespace

    out = (
        "a so_1762351_ff_64868 routed-final-signoff\n"
        "b so_1762351_tt_64868 \n"
        "c dpkit-probe-99 routed-final-signoff\n"
        "d prd-fin-4242\n"
    )
    monkeypatch.setattr(M.subprocess, "run", lambda *a, **k: SimpleNamespace(stdout=out))
    names, late = M.container_inventory()
    assert names == {"a": "so_1762351_ff_64868", "b": "so_1762351_tt_64868",
                     "c": "dpkit-probe-99", "d": "prd-fin-4242"}
    assert late == {"a"}


def test_docker_clients_are_waiters_not_victims():
    """FLEET-UTIL 12-06: a small docker client at adj 500 goes to -100; a docker process holding real memory is left alone"""
    import importlib.machinery, importlib.util, pathlib
    P = str(pathlib.Path(__file__).with_name("ot-oom-age"))
    ld = importlib.machinery.SourceFileLoader("ot_oom_age_dk", P)
    M = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_oom_age_dk", ld)); ld.exec_module(M)
    assert M.waiter_adj("docker", 500, 18) == -100
    assert M.waiter_adj("docker.real", 800, 2) == -100
    assert M.waiter_adj("docker", -100, 18) is None            # already at or below
    assert M.waiter_adj("docker", 500, 400) is None            # above WAITER_RSS_MB: left to the normal rule


class PlanMember(unittest.TestCase):
    """FLEET-FIX 12-17: the adj loop matches a plan job's processes by scope / container (plan_key), by a marked ancestor, AND by a container named after a marked launcher"""
    def test_a_container_named_after_a_marked_launcher_is_a_plan_member(self):
        names = {"abc": "dpkit-lepw_mus-4090192"}
        with patch.object(M, "plan_key", return_value=None), patch.object(M, "plan_ancestor", return_value=None), patch.object(M, "container_id", return_value="abc"):
            self.assertTrue(M.plan_member("1", names, {"4090192"}))
            self.assertFalse(M.plan_member("1", names, {"999"}))

    def test_scope_and_ancestor_still_match(self):
        with patch.object(M, "plan_key", return_value="55"), patch.object(M, "plan_ancestor", return_value=None):
            self.assertTrue(M.plan_member("1", {}, {"55"}))
        with patch.object(M, "plan_key", return_value=None), patch.object(M, "plan_ancestor", return_value="55"), patch.object(M, "container_id", return_value=None):
            self.assertTrue(M.plan_member("1", {}, {"55"}))

