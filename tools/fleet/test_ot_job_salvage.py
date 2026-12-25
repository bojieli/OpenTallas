"""R34-1209: ot-job keeps small undeclared work files 24 h instead of losing them at exit, and logs what it deletes."""
import importlib.machinery, importlib.util, os, tempfile, time, unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    path = os.path.join(HERE, "ot-job")
    loader = importlib.machinery.SourceFileLoader("ot_job_salv", path)
    spec = importlib.util.spec_from_loader("ot_job_salv", loader)
    m = importlib.util.module_from_spec(spec)
    loader.exec_module(m)
    return m


class SalvageUndeclared(unittest.TestCase):
    def test_keeps_undeclared_small_not_declared(self):
        m = load()
        with tempfile.TemporaryDirectory() as root:
            J = os.path.join(root, "job1")
            os.makedirs(os.path.join(J, "work", "run"))
            os.makedirs(os.path.join(J, "work", "x"))
            open(os.path.join(J, "work", "constraint.sdc"), "w").write("create_clock")
            open(os.path.join(J, "work", "run", "big.odb"), "w").write("declared")
            open(os.path.join(J, "work", "x", "huge.bin"), "wb").write(b"0" * (m.UNDECLARED_MAX_FILE + 1))
            spec = {"publish": [{"name": "r", "path": "run"}], "return": {"paths": []}}
            dest, n = m.salvage_undeclared(J, spec)
            self.assertEqual(n, 1)
            self.assertTrue(os.path.isfile(os.path.join(dest, "constraint.sdc")))
            self.assertFalse(os.path.exists(os.path.join(dest, "run")))
            nf, tot, top = m.deletion_summary(J)
            self.assertEqual(nf, 3)
            self.assertEqual(top[0][1], os.path.join("x", "huge.bin"))

    def test_prune_after_24h(self):
        m = load()
        with tempfile.TemporaryDirectory() as root:
            old = os.path.join(root, m.UNDECLARED_DIR, "old")
            new = os.path.join(root, m.UNDECLARED_DIR, "new")
            os.makedirs(old)
            os.makedirs(new)
            t = time.time() - m.UNDECLARED_KEEP_S - 60
            os.utime(old, (t, t))
            m.prune_undeclared(root)
            self.assertFalse(os.path.exists(old))
            self.assertTrue(os.path.exists(new))


if __name__ == "__main__":
    unittest.main()
