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


class Runs(unittest.TestCase):
    def run_main(self, d, lines, posted, argv=("--post",)):
        kw = dict(ledger=os.path.join(d, "l.jsonl"), notices=os.path.join(d, "n.jsonl"), piddir=d, host="epyc13", lane_of=lambda pid: "KV-PV" if pid == 4242 else "")
        return E.main(list(argv), journal=lambda since: lines, poster=lambda lane, ns: posted.append((lane, [n["pid"] for n in ns])), state=os.path.join(d, "s.json"), **kw)

    def test_the_same_kill_is_recorded_once_across_runs(self):
        with tempfile.TemporaryDirectory() as d:
            p = []
            self.run_main(d, L, p)
            self.run_main(d, L, p)                  # the next run re-reads the overlap window
            self.assertEqual(len(open(os.path.join(d, "l.jsonl")).read().splitlines()), 2)
            self.assertEqual(sum(len(v) for _l, v in p), 2)

    def test_one_post_per_lane_not_per_victim(self):
        with tempfile.TemporaryDirectory() as d:
            lines = L + [x.replace("4242", "4243") for x in L[:1]]
            p = []
            self.run_main(d, lines, p)
            self.assertEqual(sorted(l for l, _v in p), ["COORD", "KV-PV"])      # pid 4242 maps to KV-PV; 4243 and 77 have no lane -> ONE post to COORD
            self.assertEqual(len(p), 2)

    def test_no_post_without_the_flag(self):
        with tempfile.TemporaryDirectory() as d:
            p = []
            self.run_main(d, L, p, argv=())
            self.assertEqual(p, [])

    def test_state_file_is_written_and_read_back(self):
        with tempfile.TemporaryDirectory() as d:
            self.run_main(d, L, [])
            since, seen = E.load_state(os.path.join(d, "s.json"))
            self.assertTrue(since and len(seen) == 2)


class Post(unittest.TestCase):
    def test_every_argument_is_quoted_for_the_remote_shell(self):
        got = []
        n = {"t": "2026-12-22T11:19:03+0000", "host": "epyc13", "lane": "KV-PV", "unit": "u1; touch /tmp/x", "comm": "a'b$(id)", "pid": 1, "rss_gib": 1.0}
        self.assertTrue(E.post("KV-PV", [n], run=lambda cmd: got.append(cmd) or True))
        remote = got[0][-1]
        import shlex
        parts = shlex.split(remote)
        self.assertEqual(parts[0], "~/coord/bin/post.sh")
        self.assertEqual(len(parts), 3)                      # lane + ONE text argument, nothing split out of the text
        self.assertIn("a'b$(id)", parts[2])
        self.assertIn("u1; touch /tmp/x", parts[2])

    def test_a_failing_ssh_is_false_never_raises(self):
        def boom(cmd):
            raise OSError("no ssh")
        self.assertFalse(E.post("KV-PV", [{"t": "t", "host": "h", "lane": "KV-PV", "unit": "", "comm": "c", "pid": 1, "rss_gib": 1}], run=boom))


if __name__ == "__main__":
    unittest.main()
