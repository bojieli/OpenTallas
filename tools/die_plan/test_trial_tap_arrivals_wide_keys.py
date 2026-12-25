"""trial_tap_arrivals wide-fanout labels: EXACT key sets, digit order, divisor, width thresholds.
Expectations are derived from the written rule (kid k of an n-kid node gets the k-th string, in lexicographic order, of
width w over the alphabet 0-9a-z, w = smallest w >= 1 with 36**w >= n; every proper prefix of a wide code is a node key
carrying the parent's output) with itertools.product and int(code, 36) -- not from the implementation."""
import itertools
import json
import tempfile
import unittest
from pathlib import Path
import trial_tap_arrivals as T

ALPHA = "0123456789abcdefghijklmnopqrstuvwxyz"


def width(n):
    w = 1
    while 36 ** w < n:
        w += 1
    return w


def codes(n):
    return ["".join(c) for c in itertools.islice(itertools.product(ALPHA, repeat=width(n)), n)]


def export(n, physical=False, node_cells=False):
    nodes = {"0": dict(parent=None, kids=list(range(1, n + 1)), x=0, y=0, region_root="A")}
    buf, po, sites = {"0": "b0"}, {}, {"b0": [0, 0]}
    for k in range(1, n + 1):
        nodes[str(k)] = dict(parent=0, kids=[], x=10 * k, y=0)
        buf[str(k)], po[f"b{k}"], sites[f"b{k}"] = f"b{k}", "b0", [10 * k, 0]
    taps = [dict(port=f"t{k}__clk", part="P", node=k, xy=[10 * k, 1]) for k in range(1, n + 1)]
    tree = dict(meta={"clock_cell": "inv2"}, nodes=nodes, taps=taps, node_buf=buf, parent_of=po, sites=sites)
    arr = ["N b0 10 8"] + [f"N b{k} {20 + k} {15 + k}" for k in range(1, n + 1)]
    arr += [f"T t{k}__clk {30 + k} {25 + k} 10" for k in range(1, n + 1)]
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        (p / "tree.json").write_text(json.dumps(tree))
        (p / "arr.txt").write_text("\n".join(arr) + "\n")
        r, missing = T.export(p / "tree.json", p / "arr.txt", "TT", physical_paths=physical, node_cells=node_cells)
    assert missing == 0
    return r


def expected_keys(n):
    cs = codes(n)
    keys = {"h", "A"} | {"h" + c for c in cs}  # "A" = the region_root key
    keys |= {"h" + c[:m] for c in cs for m in range(1, len(c))}
    return keys


class WideKeys(unittest.TestCase):
    COUNTS = (1, 35, 36, 37, 72, 822, 1296, 1297)

    def test_width_thresholds(self):
        for n, w in ((36, 1), (37, 2), (1296, 2), (1297, 3)):
            r = export(n)
            by = {t["port"]: t["tree_path"] for t in r["taps"]}
            self.assertEqual({len(v) - 1 for v in by.values()}, {w}, n)

    def test_exact_label_per_kid_and_digit_order(self):
        for n in self.COUNTS:
            r = export(n)
            by = {t["port"]: t["tree_path"] for t in r["taps"]}
            cs = codes(n)
            for k in range(1, n + 1):
                self.assertEqual(by[f"t{k}__clk"], "h" + cs[k - 1], (n, k))
            lab = [by[f"t{k}__clk"] for k in range(1, n + 1)]
            self.assertEqual(lab, sorted(lab), n)                               # lexicographic == numeric
            self.assertEqual([int(x[1:], 36) for x in lab], list(range(n)), n)  # reversible, divisor 36, order

    def test_spot_labels_from_the_rule(self):
        r = export(1297)
        by = {t["port"]: t["tree_path"] for t in r["taps"]}
        # kid index k = port number - 1; 3 digits for 1297 kids
        self.assertEqual(by["t1__clk"], "h000")
        self.assertEqual(by["t10__clk"], "h009")
        self.assertEqual(by["t11__clk"], "h00a")
        self.assertEqual(by["t36__clk"], "h00z")
        self.assertEqual(by["t37__clk"], "h010")   # index 36 -> 1*36 + 0
        self.assertEqual(by["t1297__clk"], "h100")  # index 1296 = 36*36
        r = export(37)
        by = {t["port"]: t["tree_path"] for t in r["taps"]}
        self.assertEqual((by["t36__clk"], by["t37__clk"]), ("h0z", "h10"))

    def test_36_or_fewer_kids_unchanged_single_char(self):
        r = export(36)
        by = {t["port"]: t["tree_path"] for t in r["taps"]}
        self.assertEqual([by[f"t{k}__clk"] for k in range(1, 37)], ["h" + c for c in ALPHA])
        self.assertEqual(set(r["node_late_ps"]), expected_keys(36))

    def test_exact_node_key_set_both_branches(self):
        for n in self.COUNTS:
            for physical in (False, True):
                r = export(n, physical=physical)
                self.assertEqual(set(r["node_late_ps"]), expected_keys(n), (n, physical))
                for m in ("node_early_ps", "node_stages", "node_xy_um", "cppr_node_range_ps"):
                    self.assertEqual(set(r["meta"][m] if m in r.get("meta", {}) else r[m]), expected_keys(n), (n, m))

    def test_prefix_keys_carry_parent_output(self):
        for n in (37, 822, 1297):
            r = export(n)
            cs = codes(n)
            for c in cs:
                for m in range(1, len(c)):
                    self.assertEqual(r["node_late_ps"]["h" + c[:m]], 10.0, (n, c, m))
                    self.assertEqual(r["node_xy_um"]["h" + c[:m]], [0, 0], (n, c, m))
            for k, c in enumerate(cs, 1):
                self.assertEqual(r["node_late_ps"]["h" + c], 20.0 + k)

    def test_node_cell_matches_exactly(self):
        for n in (37, 822):
            r = export(n, node_cells=True)
            self.assertEqual(set(r["node_cell"]), expected_keys(n))
            self.assertEqual((r["node_cell"]["h"], r["node_cell"]["A"]), ("b0", "b0"))
            for c in codes(n):
                for m in range(1, len(c)):
                    self.assertEqual(r["node_cell"]["h" + c[:m]], "b0")


if __name__ == "__main__":
    unittest.main()
