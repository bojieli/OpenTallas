"""trial_tap_arrivals.export must label a node with more than 36 kids (spine_fishbone node 1 has 822): the old
`p + CH[k]` raised IndexError for kid 36 and so stopped the CA chain of every wide tree."""
import json
import tempfile
import unittest
from pathlib import Path
import trial_tap_arrivals as T


def _tk(nkids):
    return sorted({1, min(36, nkids), min(37, nkids), nkids})


def _tree(nkids):
    nodes = {"0": dict(parent=None, kids=list(range(1, nkids + 1)), x=0, y=0, region_root="A")}
    buf = {"0": "b0"}
    po = {}
    sites = {"b0": [0, 0]}
    for k in range(1, nkids + 1):
        nodes[str(k)] = dict(parent=0, kids=[], x=10 * k, y=0)
        buf[str(k)] = f"b{k}"
        po[f"b{k}"] = "b0"
        sites[f"b{k}"] = [10 * k, 0]
    taps = [dict(port=f"t{k}__clk", part="P", node=k, xy=[10 * k, 1]) for k in _tk(nkids)]
    return dict(meta={"clock_cell": "inv2"}, nodes=nodes, taps=taps, node_buf=buf, parent_of=po, sites=sites)


def _arr(nkids):
    ln = ["N b0 10 8"] + [f"N b{k} {20 + k} {15 + k}" for k in range(1, nkids + 1)]
    ln += [f"T t{k}__clk {30 + k} {25 + k} 10" for k in _tk(nkids)]
    return "\n".join(ln) + "\n"


class WideFanout(unittest.TestCase):
    def _export(self, nkids, physical):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td)
            (p / "tree.json").write_text(json.dumps(_tree(nkids)))
            (p / "arr.txt").write_text(_arr(nkids))
            return T.export(p / "tree.json", p / "arr.txt", "TT", physical_paths=physical)

    def test_more_than_36_kids_export_with_distinct_paths(self):
        for physical in (False, True):
            r, missing = self._export(40, physical)
            self.assertEqual(missing, 0)
            paths = [t["tree_path"] for t in r["taps"]]
            self.assertEqual(len(set(paths)), len(_tk(40)), paths)

    def test_36_kids_keep_single_char_labels(self):
        r, _ = self._export(36, False)
        by = {t["port"]: t["tree_path"] for t in r["taps"]}
        self.assertEqual(by["t1__clk"], "h0")
        self.assertEqual(by["t36__clk"], "hz")

    def test_wide_node_uses_fixed_width_labels(self):
        r, _ = self._export(40, False)
        by = {t["port"]: t["tree_path"] for t in r["taps"]}
        self.assertEqual(by["t1__clk"], "h00")
        self.assertEqual(by["t37__clk"], "h10")
        self.assertEqual(by["t40__clk"], "h13")

    def test_wide_counts_distinct_and_prefix_keys_registered(self):
        for n in (822, 1296, 1297):
            r, missing = self._export(n, False)
            self.assertEqual(missing, 0)
            paths = [t["tree_path"] for t in r["taps"]]
            self.assertEqual(len(set(paths)), len(paths))
            late = r["node_late_ps"]
            for a in paths:
                for b in paths:
                    if a != b:
                        lcp = ""
                        for x, y in zip(a, b):
                            if x != y:
                                break
                            lcp += x
                        self.assertIn(lcp, late, (n, a, b, lcp))

    def test_node_cell_and_late_keys_stay_in_step(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td)
            (p / "tree.json").write_text(json.dumps(_tree(822)))
            (p / "arr.txt").write_text(_arr(822))
            r, _ = T.export(p / "tree.json", p / "arr.txt", "TT", node_cells=True)
            self.assertEqual(set(r["node_cell"]), set(r["node_late_ps"]))


if __name__ == "__main__":
    unittest.main()
