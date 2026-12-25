import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import block_raw_rm as B

S = "/srv/opentallas-scratch2/claude/L"


class Relative(unittest.TestCase):
    def test_blocked(self):
        for cmd, cwd in (("rm -r out", S), ("rm -rf ./out ../x", S), ("cd " + S + " && rm -r out", "/home/u"),
                         ("ssh intel2 \'cd " + S + "; rm -rf out\'", "/home/u"), ("cd " + S + "\nsudo -n rm --recursive out", ""),
                         ("cd sub && rm -r out", S), ("find . -name x -delete", S), ("cd " + S + " && find -type f -delete", "")):
            self.assertTrue(B.blocked(cmd, cwd), (cmd, cwd))

    def test_passes(self):
        for cmd, cwd in (("rm -r out", "/home/u"), ("rm -f out.log", S), ("cd /tmp/x && rm -r out", S), ("rm -r /tmp/x", S),
                         ("cd \"$T\" && rm -r out", S), ("(cd " + S + " && ls); rm -r out", "/home/u"), ("git rm -r out", S),
                         ("echo rm -r out", S), ("ot-delete out", S), ("find . -name x", S)):
            self.assertFalse(B.blocked(cmd, cwd), (cmd, cwd))


if __name__ == "__main__":
    unittest.main()
