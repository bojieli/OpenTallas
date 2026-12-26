import inspect
import json, os, subprocess, tempfile, threading, unittest
from pathlib import Path
from test_kit_wave import KW


def sh(cmd):
    r = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


class KitClaim(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.W = str(Path(self.t.name) / "W")
        self.a = Path(self.t.name) / "specA"; self.b = Path(self.t.name) / "specB"
        self.a.mkdir(); self.b.mkdir()
    def tearDown(self):
        self.t.cleanup()
    def claim(self, spec, pid=None):
        c = KW.kit_claim_json(spec, "hub", pid or os.getpid())
        return c, KW.kit_claim_parse(*sh(KW.kit_claim_cmd(self.W, c)))

    def test_first_claim_writes_the_owner(self):
        c, p = self.claim(self.a)
        self.assertEqual(p[0], "claimed")
        self.assertEqual(Path(self.W, ".kit_claim", "owner").read_text(), c)

    def test_two_concurrent_claims_one_winner(self):
        res = []
        def go(spec):
            res.append(self.claim(spec)[1][0])
        th = [threading.Thread(target=go, args=(self.a if i % 2 else self.b,)) for i in range(12)]
        [x.start() for x in th]; [x.join() for x in th]
        self.assertEqual(res.count("claimed"), 1, res)
        self.assertEqual(res.count("held"), 11)

    def test_held_reports_owner_and_decides(self):
        self.claim(self.a)
        _c, p = self.claim(self.b)
        self.assertEqual(p[0], "held")
        v, info = KW.kit_claim_decide(p[1], p[2], self.b)
        self.assertEqual(v, "check"); self.assertEqual(info["spec_dir"], str(self.a))
        self.assertEqual(KW.kit_claim_decide(p[1], p[2], self.a), ("own", None))     # same-spec restart keeps it

    def test_error_and_garbage_fail_closed(self):
        self.assertEqual(KW.kit_claim_parse(255, "")[0], "error")
        self.assertEqual(KW.kit_claim_parse(0, "nothing")[0], "error")
        self.assertEqual(KW.kit_claim_parse(255, "KW_CLAIMED")[0], "error")       # a dropped ssh is never read as a claim or as free
        self.assertEqual(KW.kit_claim_parse(1, "KW_HELD\nKW_AGE=1\n")[0], "error")
        self.assertEqual(KW.kit_claim_decide("{nope", 5, self.b)[0], "refuse")
        self.assertEqual(KW.kit_claim_decide("", 5, self.b)[0], "refuse")             # being written
        self.assertEqual(KW.kit_claim_decide("", 999, self.b)[0], "stale_empty")

    def test_liveness_pid_alive_during_the_gen_phase_then_dead(self):
        p = subprocess.Popen(["bash", "-c", "exec -a kit_wave_x sleep 60"])
        try:
            o = {"spec_dir": str(self.a), "host": "hub", "pid": p.pid}
            self.assertIn("KW_LIVE", sh(KW.kit_live_cmd(o))[1])        # no unit, no lock yet: alive by pid
        finally:
            p.kill(); p.wait()
        self.assertIn("KW_DEAD", sh(KW.kit_live_cmd(o))[1])

    def test_an_owner_host_that_cannot_be_asked_or_answers_garbage_is_not_free(self):
        self.assertTrue(KW.kit_owner_dead(0, "KW_DEAD\n"))
        for rc, txt in ((255, ""), (255, "KW_DEAD"), (0, "KW_LIVE\n"), (0, "garbage"), (0, ""), (1, "KW_DEAD"), (0, "KW_DEAD KW_LIVE")):
            self.assertFalse(KW.kit_owner_dead(rc, txt), (rc, txt))
        self.assertIn("kit_owner_dead(lrc, ltxt)", Path(KW.__file__).read_text())

    def test_stale_takeover_has_one_winner_and_a_changed_owner_loses(self):
        c0, _ = self.claim(self.a)
        res = []
        def go(i):
            mine = KW.kit_claim_json(self.b, "hub", 100 + i)
            res.append("KW_CLAIMED" in sh(KW.kit_takeover_cmd(self.W, c0, mine))[1])
        th = [threading.Thread(target=go, args=(i,)) for i in range(8)]
        [x.start() for x in th]; [x.join() for x in th]
        self.assertEqual(res.count(True), 1, res)
        self.assertEqual(json.loads(Path(self.W, ".kit_claim", "owner").read_text())["spec_dir"], str(self.b))
        self.assertFalse(list(Path(self.W).glob(".kit_claim.stale.*")))

    def test_clean_guard_refuses_a_foreign_claim_and_lets_ours_and_unclaimed_through(self):
        gen = Path(self.W, "gen"); gen.mkdir(parents=True)
        rm = f"rm -rf {self.W}/gen"
        self.claim(self.a)
        rc, txt = sh(KW.kit_guard_rm_cmd(self.W, self.b, rm))
        self.assertEqual(rc, 3); self.assertIn("KW_KIT_PATH_IN_USE", txt); self.assertTrue(gen.exists())
        self.assertEqual(sh(KW.kit_guard_rm_cmd(self.W, self.a, rm))[0], 0); self.assertFalse(gen.exists())
        gen.mkdir(); import shutil; shutil.rmtree(Path(self.W, ".kit_claim"))
        self.assertEqual(sh(KW.kit_guard_rm_cmd(self.W, self.b, rm))[0], 0); self.assertFalse(gen.exists())

    def test_wipe_sites_are_guarded(self):
        src = Path(KW.__file__).read_text()
        for s in ('claim_kit_path("mkdir")', 'claim_kit_path("kit_rtl_prepare_gen")'):
            self.assertIn(s, src)
        self.assertNotIn('f"rm -rf {q(W)}/gen"])', src)       # no unguarded clean_ site
        # KIT-COPY 12-25: a kit copy is only cleaned up by drop_copy, and that asks the claim first.  The two other wipes make room for a new kit, behind claim_kit_path
        self.assertEqual(src.count("rm -rf {q(W)}/gen "), 2)
        self.assertEqual(src.count("rm -rf {q(W)}/gen"), 2)
        self.assertEqual(src.count("kit_guard_rm_cmd("), 2)                 # its definition and drop_copy
        self.assertIn("kit_guard_rm_cmd(W, spec_dir, f\"{OT_DELETE}", inspect.getsource(KW.drop_copy))
        self.assertGreaterEqual(src.count("drop_copy(run, W"), 3)           # the definition and the two clean-up stages


    def test_the_closures_use_no_undefined_name(self):
        """12-23 incident (QC-REBUILD-2): claim_kit_path used `on_hub`, a local of another function: NameError in every run-item.  Every global symbol of
        claim_kit_path must be a module global or a builtin"""
        import builtins, symtable
        src = Path(KW.__file__).read_text()
        top = symtable.symtable(src, KW.__file__, "exec")
        def find(tab, name):
            for c in tab.get_children():
                if c.get_name() == name:
                    return c
                r = find(c, name)
                if r:
                    return r
        tab = find(top, "claim_kit_path")
        self.assertIsNotNone(tab)
        missing = [s.get_name() for s in tab.get_symbols() if s.is_global() and s.is_referenced()
                   and not hasattr(builtins, s.get_name()) and not hasattr(KW, s.get_name())]
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
