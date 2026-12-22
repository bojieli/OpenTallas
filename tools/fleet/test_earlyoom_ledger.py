import json, os, pathlib, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import earlyoom_ledger as E

L = [
    '2026-12-22T11:19:03+0000 h earlyoom[91]: sending SIGTERM to process 4242 uid 1000 "klayout": oom_score 900, VmRSS 272384 MiB, cmdline klayout -b',
    '2026-12-22T11:19:13+0000 h earlyoom[91]: sending SIGTERM to process 4242 uid 1000 "klayout": oom_score 900, VmRSS 272384 MiB, cmdline klayout -b',
    '2026-12-22T11:19:20+0000 h earlyoom[91]: sending SIGKILL to process 77 uid 1000 "openroad": oom_score 800, VmRSS 51200 MiB, cmdline openroad',
    '2026-12-22T11:19:21+0000 h earlyoom[91]: mem avail: 1000 of 2000 MiB ( 3.00 %), swap free: 0 MiB ( 0.00 %)',
]


class T(unittest.TestCase):
    def test_one_kill_per_pid_even_when_sigterm_is_resent(self):
        k = E.parse_kills(L)
        self.assertEqual([(x[2], x[3], x[4]) for x in k], [(4242, "klayout", 272384), (77, "openroad", 51200)])

    def test_a_victim_outside_any_job_scope_is_still_in_the_ledger_and_noticed(self):
        with tempfile.TemporaryDirectory() as d:
            led, nt = os.path.join(d, "l.jsonl"), os.path.join(d, "n.jsonl")
            n = E.record_kills(E.parse_kills(L), ledger=led, notices=nt, piddir=d, lane_of=lambda pid: "SIGN-QC" if pid == 4242 else "", host="epyc13")
            rows = [json.loads(x) for x in open(led)]
            self.assertEqual(len(rows), 2)
            self.assertTrue(all(r["cls"] == "oom" and r["who"] == "earlyoom" for r in rows))
            self.assertEqual([x["lane"] for x in n], ["SIGN-QC", "unknown"])
            self.assertEqual(len(open(nt).read().splitlines()), 2)

    def test_the_lane_comes_from_a_meta_that_names_the_job_dir(self):
        with tempfile.TemporaryDirectory() as d:
            pathlib.Path(d, "pids.oth-u1").write_text("5\n77\n")
            pathlib.Path(d, "meta.oth-u1").write_text("1 /srv/opentallas-scratch2/claude/KV-PC/run1 x\n")
            self.assertEqual(E.owner_of(77, d), ("oth-u1", "KV-PC"))
            self.assertEqual(E.owner_of(78, d), ("", ""))


if __name__ == "__main__":
    unittest.main()
