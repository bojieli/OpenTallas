import os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generated_tables as G
import ot_wave_retire as W


class T(unittest.TestCase):
    def test_names(self):
        for n in ("posts/KIT-WAVE.md", "posts/SMELL-WATCH.md", "handoff/GATE-HOLES/flagged8/POST-ROUTE-EDIT-AUDIT.tsv", "handoff/S81-COL-REP/census-12-05.tsv",
                  "handoff/WING-HOLD/counted_port_hold.tsv", "posts/AUTO-EXPORT.md", "posts/PLATEAU-ACT.md"):
            self.assertTrue(G.is_generated(n), n)
        for n in ("posts/KV-PC-HUB.md", "posts/OPS-HYGIENE.md", "handoff/AUTOLOOP/specs/x/result.json", "handoff/DSDV/RUN.md"):
            self.assertFalse(G.is_generated(n), n)

    def test_wave_retire_refs_ignore_generated(self):
        hc = tempfile.mkdtemp(); item = "kw43-wave-1109n/runs/s81/kit-wave/s81/p/items/a"
        for sub, name in (("lanes/posts", "KIT-WAVE.md"), ("lanes/handoff/GATE-HOLES", "audit.tsv"), ("lanes/posts", "LEAF-X.md")):
            os.makedirs(os.path.join(hc, sub), exist_ok=True)
            open(os.path.join(hc, sub, name), "w").write("work in " + item + "\n")
        refs = W.emit_refs(hc)
        self.assertEqual(refs, [item])          # only the real lane post counts
        os.remove(os.path.join(hc, "lanes/posts/LEAF-X.md"))
        self.assertEqual(W.emit_refs(hc), [])


if __name__ == "__main__":
    unittest.main()
