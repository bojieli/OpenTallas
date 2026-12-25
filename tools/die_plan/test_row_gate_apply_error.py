import os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import row_gate as G


class T(unittest.TestCase):
    def run_row(self, body):
        with tempfile.TemporaryDirectory() as d:
            row = os.path.join(d, "row.py")
            open(row, "w").write(body)
            r = G.apply_row({"kind": "script", "path": row, "args": "{in} {out} {report}"}, os.path.join(d, "in.json"),
                            os.path.join(d, "out.json"), os.path.join(d, "rep.json"), d, dict(os.environ), os.path.join(d, "apply.log"))
            return r

    def test_crash_names_exception_class_and_frame(self):
        r = self.run_row("def f(m):\n    for q in m.get(\"children\") or []:\n        pass\nf({\"children\": 1})\n")
        self.assertEqual(r["conflicts"][0], "no plan written")
        self.assertIn("TypeError: \x27int\x27 object is not iterable", r["conflicts"][1])
        self.assertIn("line 2", r["conflicts"][1])

    def test_success_unchanged(self):
        r = self.run_row("import sys\nopen(sys.argv[2], \"w\").write(\"{}\")\n")
        self.assertEqual((r["rc"], r["conflicts"]), (0, []))


if __name__ == "__main__":
    unittest.main()
