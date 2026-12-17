import hashlib, json, os, sys, tempfile, time, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_mdrc_retire as M

NOW = time.time()


def mk_recorded(path, shas, built=None):
    with open(path, "w") as f:
        f.write("# built %d\n" % int(NOW if built is None else built))
        for s in shas:
            f.write("%s\n" % s)


def mk_exported(path, shas, built=None):
    with open(path, "w") as f:
        f.write("# built %d (auto_export drain)\n" % int(NOW if built is None else built))
        for s in shas:
            f.write("%s\n" % s)


def mk_out_drc_job(root, name, odb_sha=None, write_record=True):
    d = os.path.join(root, "out", "drc", name)
    os.makedirs(d, exist_ok=True)
    if write_record:
        rec = {"schema": "opentallas.merged_drc_record.v1", "odb_sha256": odb_sha, "verdict": "UNVERIFIABLE"}
        json.dump(rec, open(os.path.join(d, "record.json"), "w"))
    return d


def mk_rec_job(root, name, content=b"routed-database-bytes" * (1 << 17)):   # >= 1 MiB: odb_file()'s real-database floor
    d = os.path.join(root, "rec", name)
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, "6_final.odb")
    with open(p, "wb") as f:
        f.write(content)
    return d, hashlib.sha256(content).hexdigest()


FAKE_DELETE = "import sys, shutil\nif '--dry' in sys.argv: sys.exit(0)\nshutil.rmtree(sys.argv[-1])\n"
FAKE_SKIP = "import sys\nprint('SKIP ' + sys.argv[-1] + ': running process')\n"


class ClassifyOutDrc(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()

    def test_recorded_is_a_candidate(self):
        sha = "a" * 64
        d = mk_out_drc_job(self.t, "j1", odb_sha=sha)
        dec, why = M.classify_out_drc(d, {sha})
        self.assertEqual(dec, "delete-candidate")

    def test_not_yet_recorded_is_kept(self):
        sha = "b" * 64
        d = mk_out_drc_job(self.t, "j2", odb_sha=sha)
        dec, why = M.classify_out_drc(d, {"c" * 64})
        self.assertEqual(dec, "keep")
        self.assertIn("not (yet)", why)

    def test_missing_record_json_is_kept(self):
        d = mk_out_drc_job(self.t, "j3", write_record=False)
        dec, why = M.classify_out_drc(d, {"a" * 64})
        self.assertEqual(dec, "keep")
        self.assertIn("record.json", why)

    def test_malformed_sha_is_kept(self):
        d = mk_out_drc_job(self.t, "j4", odb_sha="not-a-sha")
        dec, why = M.classify_out_drc(d, {"a" * 64})
        self.assertEqual(dec, "keep")

    def test_stale_or_missing_recorded_list_fails_closed(self):
        sha = "d" * 64
        d = mk_out_drc_job(self.t, "j5", odb_sha=sha)
        # recorded=None models both "file missing" and "file older than MERGED_DRC_MAX_AGE_H" (load_recorded already
        # collapses both to None); classify_out_drc must KEEP even though sha would otherwise match.
        dec, why = M.classify_out_drc(d, None)
        self.assertEqual(dec, "keep")
        self.assertIn("fail closed", why)


class LoadRecorded(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()
        self.p = os.path.join(self.t, "merged_drc_recorded.txt")

    def test_fresh_list_loads(self):
        mk_recorded(self.p, ["a" * 64, "b" * 64])
        got = M.load_recorded(self.p, now=NOW)
        self.assertEqual(got, {"a" * 64, "b" * 64})

    def test_stale_list_is_none(self):
        mk_recorded(self.p, ["a" * 64], built=NOW - 49 * 3600)
        self.assertIsNone(M.load_recorded(self.p, now=NOW))

    def test_missing_file_is_none(self):
        self.assertIsNone(M.load_recorded(os.path.join(self.t, "nope.txt"), now=NOW))

    def test_custom_max_age_h(self):
        mk_recorded(self.p, ["a" * 64], built=NOW - 2 * 3600)
        self.assertIsNone(M.load_recorded(self.p, now=NOW, max_age_h=1))
        self.assertIsNotNone(M.load_recorded(self.p, now=NOW, max_age_h=3))


class ClassifyRec(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()
        self.cache = {}

    def test_exported_odb_is_a_candidate(self):
        d, sha = mk_rec_job(self.t, "j1")
        dec, why = M.classify_rec(d, {sha}, self.cache)
        self.assertEqual(dec, "delete-candidate")

    def test_unexported_odb_is_kept(self):
        d, sha = mk_rec_job(self.t, "j2")
        dec, why = M.classify_rec(d, {"z" * 64}, self.cache)
        self.assertEqual(dec, "keep")

    def test_hash_is_cached_by_path_size_mtime(self):
        d, sha = mk_rec_job(self.t, "j3")
        M.classify_rec(d, {sha}, self.cache)
        self.assertEqual(len(self.cache), 1)
        key = next(iter(self.cache))
        # a second call with the SAME cache must not need to re-read the file: corrupt it and confirm the cached sha still wins.
        self.cache[key] = "deadbeef" * 8
        dec, why = M.classify_rec(d, {"deadbeef" * 8}, self.cache)
        self.assertEqual(dec, "delete-candidate")

    def test_missing_odb_is_kept(self):
        d = os.path.join(self.t, "rec", "empty")
        os.makedirs(d)
        dec, why = M.classify_rec(d, {"a" * 64}, self.cache)
        self.assertEqual(dec, "keep")
        self.assertIn("no routed", why)

    def test_stale_exported_list_fails_closed(self):
        d, sha = mk_rec_job(self.t, "j4")
        dec, why = M.classify_rec(d, None, self.cache)
        self.assertEqual(dec, "keep")
        self.assertIn("fail closed", why)

    def test_small_file_is_not_mistaken_for_the_database(self):
        d = os.path.join(self.t, "rec", "j5")
        os.makedirs(d)
        open(os.path.join(d, "tiny.odb"), "wb").write(b"x")   # < 1 MiB: not a routed database
        dec, why = M.classify_rec(d, {hashlib.sha256(b"x").hexdigest()}, self.cache)
        self.assertEqual(dec, "keep")
        self.assertIn("no routed", why)


class EndToEnd(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()
        self.lane = os.path.join(self.t, "MERGED-DRC")
        self.recorded = os.path.join(self.t, "merged_drc_recorded.txt")
        self.exported = os.path.join(self.t, "exported_records.txt")
        self.fake_delete = os.path.join(self.t, "fake-delete.py")
        open(self.fake_delete, "w").write(FAKE_DELETE)
        self.log = os.path.join(self.t, "log.jsonl")

    def main(self, apply=False):
        argv = ["--lane-root", self.lane, "--ot-delete", self.fake_delete,
                "--merged-drc-recorded", self.recorded, "--exported", self.exported, "--log", self.log]
        if apply:
            argv.append("--apply")
        return M.main(argv)

    def test_dry_run_deletes_nothing(self):
        sha = "a" * 64
        d = mk_out_drc_job(self.lane, "j1", odb_sha=sha)
        mk_recorded(self.recorded, [sha])
        mk_exported(self.exported, [])
        r = self.main(apply=False)
        self.assertEqual(r, 0)
        self.assertTrue(os.path.isdir(d))

    def test_apply_removes_recorded_out_drc_job_keeps_unrecorded_one(self):
        sha_rec = "b" * 64
        sha_unrec = "c" * 64
        recorded_dir = mk_out_drc_job(self.lane, "recorded", odb_sha=sha_rec)
        unrecorded_dir = mk_out_drc_job(self.lane, "unrecorded", odb_sha=sha_unrec)
        mk_recorded(self.recorded, [sha_rec])
        mk_exported(self.exported, [])
        self.main(apply=True)
        self.assertFalse(os.path.exists(recorded_dir))
        self.assertTrue(os.path.isdir(unrecorded_dir))

    def test_apply_removes_exported_rec_job_keeps_unexported_one(self):
        exported_dir, exported_sha = mk_rec_job(self.lane, "archived")
        unexported_dir, _ = mk_rec_job(self.lane, "not-archived", content=b"different-bytes" * (1 << 17))
        mk_recorded(self.recorded, [])
        mk_exported(self.exported, [exported_sha])
        self.main(apply=True)
        self.assertFalse(os.path.exists(exported_dir))
        self.assertTrue(os.path.isdir(unexported_dir))

    def test_stale_recorded_list_keeps_everything_even_if_apply(self):
        sha = "d" * 64
        d = mk_out_drc_job(self.lane, "j1", odb_sha=sha)
        mk_recorded(self.recorded, [sha], built=NOW - 49 * 3600)   # older than the 48 h default
        mk_exported(self.exported, [])
        self.main(apply=True)
        self.assertTrue(os.path.isdir(d))

    def test_missing_lane_root_is_a_silent_noop(self):
        # a host with no MERGED-DRC lane (or no out/drc, or no rec) must not error: the wrapper script globs for lanes that exist.
        mk_recorded(self.recorded, ["a" * 64])
        mk_exported(self.exported, [])
        r = self.main(apply=True)
        self.assertEqual(r, 0)

    def test_kept_summary_aggregates_by_cause_not_by_job(self):
        """A keep reason must not embed the job's sha: run() uses it as the `kept` histogram key, so a per-job string turns the hourly
        summary into one single-count key per job (hundreds on a real lane) and destroys the only number an operator reads off it."""
        for i in range(5):
            mk_out_drc_job(self.lane, "j%d" % i, odb_sha="%064x" % i)
        for i in range(3):
            mk_rec_job(self.lane, "r%d" % i, content=(b"routed-database-bytes-%d" % i) * (1 << 17))
        mk_recorded(self.recorded, ["f" * 64])
        mk_exported(self.exported, ["e" * 64])
        self.main(apply=False)
        summ = json.loads(open(self.log).read().strip().splitlines()[-1])
        self.assertEqual(summ["deleted"], 0)
        self.assertEqual(summ["kept"], {"odb not (yet) decided in lanes/MERGED-DRC.tsv": 5,
                                        "odb not in exported_records.txt": 3})

    def test_blown_budget_is_checked_before_classification_runs(self):
        """Review finding 1: classify_rec() sha256-reads the job's whole routed .odb (GBs, only cached after the first read), so an
        exhausted --max-seconds budget has to stop it BEFORE it runs, not after.  With the budget already gone, neither classifier may
        be called at all -- otherwise the documented time bound buys nothing and a disk-pressure pass does unbounded read I/O."""
        out_dir = mk_out_drc_job(self.lane, "recorded", odb_sha="a" * 64)
        rec_dir, rec_sha = mk_rec_job(self.lane, "archived")
        mk_recorded(self.recorded, ["a" * 64])
        mk_exported(self.exported, [rec_sha])
        seen = []
        real_out, real_rec = M.classify_out_drc, M.classify_rec

        def spy(name, real):
            def f(d, *rest):
                seen.append((name, d))
                return real(d, *rest)
            return f

        M.classify_out_drc, M.classify_rec = spy("out", real_out), spy("rec", real_rec)
        try:
            M.main(["--lane-root", self.lane, "--ot-delete", self.fake_delete, "--merged-drc-recorded", self.recorded,
                    "--exported", self.exported, "--log", self.log, "--max-seconds", "-1", "--apply"])
        finally:
            M.classify_out_drc, M.classify_rec = real_out, real_rec
        self.assertEqual(seen, [], "classifier ran after the budget was spent: %r" % (seen,))
        # and nothing was deleted, even though both jobs are genuinely recorded/archived
        self.assertTrue(os.path.isdir(out_dir))
        self.assertTrue(os.path.isdir(rec_dir))
        summ = json.loads(open(self.log).read().strip().splitlines()[-1])
        self.assertEqual(summ["deleted"], 0)
        self.assertEqual(summ["kept"], {"time-budget": 2})

    def test_classifiers_do_run_while_the_budget_lasts(self):
        """control for the test above: the budget check must not have become unconditional."""
        mk_out_drc_job(self.lane, "recorded", odb_sha="a" * 64)
        mk_recorded(self.recorded, ["a" * 64])
        mk_exported(self.exported, [])
        seen = []
        real_out = M.classify_out_drc
        M.classify_out_drc = lambda d, rec: (seen.append(d), real_out(d, rec))[1]
        try:
            self.main(apply=False)
        finally:
            M.classify_out_drc = real_out
        self.assertEqual(len(seen), 1)

    def test_guard_skip_is_final_even_when_recorded(self):
        # a RUNNING process using the job dir refuses the delete: ot-delete's SKIP wins over a positive recorded-elsewhere match.
        sha = "e" * 64
        d = mk_out_drc_job(self.lane, "live", odb_sha=sha)
        mk_recorded(self.recorded, [sha])
        mk_exported(self.exported, [])
        fake_skip = os.path.join(self.t, "fake-skip.py")
        open(fake_skip, "w").write(FAKE_SKIP)
        argv = ["--lane-root", self.lane, "--ot-delete", fake_skip, "--merged-drc-recorded", self.recorded,
                "--exported", self.exported, "--log", self.log, "--apply"]
        M.main(argv)
        self.assertTrue(os.path.isdir(d))


if __name__ == "__main__":
    unittest.main()


RUN_SH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ot-mdrc-retire-run.sh")
# stub ot_mdrc_retire.py: records the lane root and the --max-seconds it was handed, then burns ~2 s of the shared budget
STUB_RETIRE = ("import sys, time\n"
               "a = sys.argv\n"
               "open(a[0] + '.calls', 'a').write('%s %s\\n' % (a[a.index('--lane-root') + 1], a[a.index('--max-seconds') + 1]))\n"
               "time.sleep(2)\n")


def test_run_sh_budget_is_per_invocation_not_per_root():
    """Review finding 2: ot-mdrc-retire-run.sh handed every matched MERGED-DRC lane its own full budget and ran them one after another,
    so a host with scratch/scratch2/scratch3 could run ~3x the budget (~75 min) and overrun the hourly timer -- after which this script's
    own flock makes the next scheduled pass skip silently rather than overlap.  The budget must bound the whole invocation: each lane
    gets only the time left, and the lanes that do not fit are deferred to the next pass."""
    import shutil, subprocess, tempfile
    t = tempfile.mkdtemp()
    tools = os.path.join(t, "tools")
    os.makedirs(tools)
    stub = os.path.join(tools, "ot_mdrc_retire.py")
    open(stub, "w").write(STUB_RETIRE)
    open(os.path.join(tools, "ot-delete"), "w").write("")
    for n in ("r1", "r2", "r3"):
        os.makedirs(os.path.join(t, n, "MERGED-DRC"))
    home = os.path.join(t, "home")
    os.makedirs(home)
    env = dict(os.environ, HOME=home, MDRC_TOOLS=tools, MDRC_BUDGET_S="3",
               MDRC_ROOT_GLOB=os.path.join(t, "r*", "MERGED-DRC"))
    r = subprocess.run(["bash", RUN_SH, "apply"], env=env, capture_output=True, text=True, timeout=180)
    assert r.returncode == 0, r.stderr
    calls = [l.split() for l in open(stub + ".calls").read().splitlines()]
    budgets = [int(c[1]) for c in calls]
    # 3 lanes that each take ~2 s against ONE 3 s budget: the third can never be reached, and no lane is handed the full budget twice
    assert len(calls) < 3, calls
    assert budgets[0] <= 3, budgets
    assert budgets == sorted(budgets, reverse=True) and len(set(budgets)) == len(budgets), budgets
    assert "budget spent" in r.stderr, r.stderr
    # Deliberately no wall-clock assertion: len(calls) and the shrinking per-lane budgets already prove the budget is per
    # invocation, and a tight elapsed bound flakes on a loaded build host, which is this fleet's normal state.
    shutil.rmtree(t, ignore_errors=True)


def test_runs_under_isolated_python_from_other_cwd():
    """RETIRE-FIX 12-06 precedent (ot_wave_retire.py): the units run python3 -I (no script dir on sys.path); every import must resolve."""
    import subprocess
    here = os.path.dirname(os.path.abspath(__file__))
    for mod in ("ot_mdrc_retire.py", "merged_drc_recorded.py"):
        r = subprocess.run([sys.executable, "-I", os.path.join(here, mod), "--help"], cwd=tempfile.gettempdir(),
                            capture_output=True, text=True)
        assert "ModuleNotFoundError" not in r.stderr, r.stderr
