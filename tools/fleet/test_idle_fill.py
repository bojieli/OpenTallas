import os, tempfile, unittest
import idle_fill as I

ST = ("ot-run status: epyc2 unreachable | localhost admits 711 GB (avail 840, r) load 30/112 run 2 threads 52/112 root 86% scratch 506 GB DRAINING (506 of 100000 GB, new job dirs refused) | "
      "epyc7 admits 120 GB (avail 278, x) load 40/96 run 42 threads 430/96 | epyc8 admits 0 GB (avail 134, x) load 459/96 waiters 4:280 GB oldest 0.0 h run 55 | "
      "epyc9 admits 200 GB (avail 216, x) load 20/96 waiters 2:90 GB run 4 | epyc13 admits 225 GB (avail 360, x) load 10/96 run 4 | next job")


def row(i, stage=1, prio=10, mem=48, thr=8, **k):
    d = dict(id=i, stage=stage, prio=prio, kind="arm", die="s81", dir="", mem_gb=mem, threads=thr, portable="0", key="", requires="", supersede_if="", cmd="true")
    d.update(k)
    return d


class IdleFill(unittest.TestCase):
    def test_parse_and_free(self):
        h = I.parse_status(ST)
        self.assertTrue(h["localhost"]["refusing"])
        self.assertEqual(h["epyc8"]["waiters"], 4)
        self.assertEqual(I.free_hosts(h), ["epyc13", "epyc7"])      # epyc9 has waiters, epyc8 no admission, localhost drains, epyc2 gone

    def test_order_stage_first_and_fit(self):
        rows = [row("c", stage=3, prio=1), row("b", stage=2, prio=1), row("a", stage=1, prio=50, mem=500), row("d", stage=1, prio=60)]
        self.assertEqual(I.pick(rows, {}, {}, dict(admits=100, idle=40))["id"], "d")   # a (stage 1) does not fit; d is next stage-1
        self.assertEqual(I.pick(rows[:2], {}, {}, dict(admits=100, idle=40))["id"], "b")

    def test_never_superseded_or_twice(self):
        rows = [row("a", key="s81|t1|b1"), row("b", supersede_if="/nonexistent-but-patched"), row("c"), row("e", requires="/no/such")]
        wave = {"s81|t1|b1": {"status": "CANCELLED"}}
        ex = lambda p: p == "/nonexistent-but-patched"
        self.assertEqual(I.skip_reason(rows[0], {}, wave), "wave row CANCELLED")
        self.assertEqual(I.skip_reason(rows[1], {}, wave, ex), "superseded (marker)")
        self.assertEqual(I.skip_reason(rows[3], {}, wave), "requires missing")
        self.assertEqual(I.pick(rows, {}, wave, dict(admits=100, idle=40), ex)["id"], "c")
        self.assertIsNone(I.pick(rows, {"c": {}}, wave, dict(admits=100, idle=40), ex))

    def test_wave_rows_explain_idle(self):
        t = tempfile.mkdtemp(); I.D = t
        import json
        p = os.path.join(t, "w.json"); json.dump({"items": {"a": {"status": "ENQUEUED"}, "b": {"status": "RUNNING"}}}, open(p, "w"))
        os.environ["KIT_WAVE_STATE"] = p
        self.assertIn("wave has 1 ENQUEUED rows", I.run_once(status=ST)[0])

    def test_argv(self):
        r = row("x", portable="1", dir="/d")
        self.assertEqual(I.argv_for(r, "epyc7")[:3], ["ot-run", "--hosts", "epyc7"])
        self.assertNotIn("--hosts", I.argv_for(row("y"), "epyc7"))

    def test_run_once_dry_and_real(self):
        t = tempfile.mkdtemp(); I.D = t
        os.environ["KIT_WAVE_STATE"] = os.path.join(t, "none.json")
        self.assertIn("backlog empty AND no wave rows", I.run_once(status=ST)[0])
        a = type("A", (), {c: "" for c in I.COLS})()
        a.id, a.stage, a.prio, a.kind, a.mem_gb, a.threads, a.portable, a.cmd = "i1", "1", "1", "arm", "48", "8", "0", "true"
        I.add(a)
        self.assertIn("DRY LAUNCH i1", "\n".join(I.run_once(dry=True, status=ST)))
        calls = []
        class P:
            pid = 7
        out = I.run_once(status=ST, launcher=lambda argv, **k: (calls.append(argv), P())[1])
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0][0], "ot-run")
        self.assertEqual(len(I.run_once(status=ST, launcher=lambda *a, **k: None)) and len(calls), 1)   # launches once only


if __name__ == "__main__":
    unittest.main()
