"""REVIEW-R15: each EARLYOOM-WATCH row counts only the kills since the previous row."""
import os, subprocess, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
KILL = "x EARLYOOM kill pid 12 openroad VmRSS 3.5 GiB y\n"


class Watch(unittest.TestCase):
    def test_each_kill_is_counted_once(self):
        d = tempfile.mkdtemp()
        log, out = os.path.join(d, "exit.log"), os.path.join(d, "out.tsv")
        fake = os.path.join(d, "ssh")
        with open(fake, "w") as f:
            f.write('#!/bin/bash\nshift\nbash -c "${1//\\/var\\/tmp\\/ot-heavy\\/exit.log/%s}"\n' % log)
        os.chmod(fake, 0o755)
        env = dict(os.environ, EARLYOOM_STATE=os.path.join(d, "s"), EARLYOOM_OUT=out, EARLYOOM_HOSTS="h", EARLYOOM_SSH=fake)

        def run(add=""):
            with open(log, "a") as f:
                f.write(add)
            subprocess.run(["bash", os.path.join(HERE, "earlyoom_watch.sh")], env=env, check=True)
        run(KILL)          # first run starts at the end
        run(KILL + "ok\n")
        run()
        rows = [ln.split("\t") for ln in open(out).read().splitlines()[1:]]
        self.assertEqual([r[2] for r in rows], ["1", "0"])
        self.assertIn("openroad:1", rows[0][3])


if __name__ == "__main__":
    unittest.main()
