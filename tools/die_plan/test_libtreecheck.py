"""Block libraries of the KV die carry their own clock trees, and libtreecheck.py sees it when they do not.

Until 2026-12-03 the corner scripts wrote models while forwarded clocks (fclk) were still ideal; every hold / setup arc on such a clock then lacks
the block's tree (94-183 ps TT).  The fixture is the original wrong file of the smallest landing memory: it must stay red."""
import csv, hashlib, os, pathlib, re, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
KV = os.path.join(ROOT, "physical", "die_plan", "qwen_kvsys")
TOOL = os.path.join(HERE, "libtreecheck.py")
TABLE = os.path.join(KV, "BLOCK-LIBS-1225.tsv")
OLD = os.path.join(HERE, "testdata", "kv_cland_w32_ns_58467_tt.ideal_fclk.lib")


def run(*files):
    r = subprocess.run([sys.executable, "-I", TOOL, *files], capture_output=True, text=True)
    return r.returncode, {(os.path.basename(x[1]), x[2]): x[0] for x in (l.split("\t") for l in r.stdout.splitlines())}


def rows():
    with open(TABLE) as f:
        return list(csv.DictReader(f, delimiter="\t"))


class LibTree(unittest.TestCase):
    def test_old_library_is_red(self):
        rc, v = run(OLD)
        self.assertEqual(rc, 1)
        self.assertEqual(v[(os.path.basename(OLD), "fclk")], "SUSPECT")

    def test_new_library_loses_its_verdict_when_the_tree_leaves_the_arcs(self):
        """same new file, hold and setup values of fclk arcs set to zero: OK must turn into SUSPECT"""
        new = os.path.join(KV, next(r for r in rows() if r["module"].startswith("kv_cland_w32_"))["tt_path"])
        self.assertEqual(run(new)[0], 0)
        out, rel, tt, val = [], "", "", False
        for l in pathlib.Path(new).read_text().splitlines(True):
            s = l.strip()
            if s.startswith("related_pin"):
                rel = s.split('"')[1]
            elif s.startswith("timing_type"):
                tt = s
            elif rel == "fclk" and ("hold_" in tt or "setup_" in tt) and (s.startswith("values") or val):
                val = not s.endswith(";")
                l = re.sub(r"-?\d+\.\d+", "0.0", l)
            out.append(l)
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x_tt.lib")
            pathlib.Path(p).write_text("".join(out))
            rc, v = run(p)
        self.assertEqual((rc, v[("x_tt.lib", "fclk")]), (1, "SUSPECT"))

    def test_every_listed_library_is_the_proven_file(self):
        r = rows()
        self.assertEqual(len(r), 50)
        self.assertEqual(sum(x["module"].startswith("kv_cland_") for x in r), 48)
        for x in r:
            for c in ("tt", "ff"):
                p = os.path.join(KV, x[c + "_path"])
                self.assertEqual(hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest(), x[c + "_sha256"], p)

    def test_every_landing_library_in_the_tree_is_listed_and_green(self):
        """also a landing library somebody adds later at another path"""
        found = sorted(os.path.join(d, f) for d, _, fs in os.walk(KV) for f in fs if re.fullmatch(r"kv_cland_\w+_(tt|ff)\.lib", f))
        self.assertGreaterEqual(len(found), 96)
        known = {x[c + "_sha256"] for x in rows() for c in ("tt", "ff")}
        for p in found:
            self.assertIn(hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest(), known, p)
        rc, v = run(*found)
        self.assertEqual(rc, 0, [k for k, x in v.items() if x == "SUSPECT"])
        ok = {k[0] for k, x in v.items() if k[1] == "fclk" and x == "OK"}
        self.assertEqual(ok, {os.path.basename(p) for p in found})


if __name__ == "__main__":
    unittest.main()
