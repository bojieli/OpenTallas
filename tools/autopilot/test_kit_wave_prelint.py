#!/usr/bin/env python3
"""KW-FIX-4 11-03 (OWNER gen-time lint, ADVISORY per OWNER 07:0x): plan-static + same-block verdict checks report a
type as a LINT-ADVISORY row (stage prelint); they never block a launch except a missing planned core view: cells > 150k, memory over SYNTH_MEMORY_MAX_BITS not a macro,
planned core without a signed view, leaked strap ports."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402


def probe(plan, **kw):
    with tempfile.TemporaryDirectory() as d:
        pp = Path(d) / "plan.json"
        pp.write_text(json.dumps(plan))
        out = subprocess.run([sys.executable, "-c", KW.PROBE_PLAN, json.dumps(dict(dict(cells_max=400000), plan=str(pp), **kw))],
                             capture_output=True, text=True, cwd=d)
        return json.loads(out.stdout.split("AP_JSON ", 1)[1])


PLAN = {"partition_types": {
    "big": {"cells": 460000, "contents": [{"inst": "u", "module": "m"}]},
    "sum": {"contents": [{"inst": "a", "module": "a", "cells": 250000}, {"inst": "b", "module": "b", "cells": 210000}]},
    "cored": {"cells": 900000, "hard_cores": [{"inst": "c", "module": "c", "lef": "c.lef", "lib": "c.lib"}]},
    "small": {"cells": 399000},
    "leak": {"buses": [{"name": "strap_id", "dir": "in", "width": 4}, {"name": "d_i", "dir": "in", "width": 8}]},
    "ok_strap": {"buses": [{"name": "strap_id", "dir": "in", "width": 4}], "id_straps": [{"name": "strap_id", "width": 4}]},
    "dup": {"id_straps": [{"name": "strap_a", "width": 1}, {"name": "strap_a", "width": 1}]},
    "pv": {"hard_cores": [{"inst": "p0", "module": "kv3_pv_pair"}]}}}


class Probe(unittest.TestCase):
    def test_plan_static_lint(self):
        res = probe(PLAN)
        lint = res["lint"]
        self.assertEqual(sorted(lint), ["big", "dup", "leak", "sum"])
        self.assertTrue(lint["big"][0].startswith("cells: SPLIT-NEEDED est 460000"))
        self.assertTrue(lint["sum"][0].startswith("cells: SPLIT-NEEDED est 460000"))     # sum of contents[].cells
        self.assertIn("strap_id", lint["leak"][0])
        self.assertIn("duplicate", lint["dup"][0])
        self.assertEqual(res["probe_v"], KW.PROBE_V)
        self.assertNotIn("big", probe(PLAN, cells_max=500000)["lint"])     # the probe limit is a parameter; the wave passes the one SPLIT_CELLS

    def test_entry_block_and_opt_out(self):
        res = probe(PLAN)
        d = {"event": "e", "_plan_flags": res["flags"], "_plan_deps": res["deps"], "_plan_lint": res["lint"]}
        names = {t: f"b_{t}" for t in PLAN["partition_types"]}
        d["_lint"] = KW.prelint(d, "die", names, {"items": {}})
        # OWNER 07:0x advisory: lint hits never block; only a missing planned core view does (WAIT-DEP)
        self.assertTrue(KW.plan_entry_block(d, "big").startswith("SPLIT-NEEDED"))   # over 400k: never launched
        self.assertIsNone(KW.plan_entry_block(d, "leak"))
        self.assertIn("big", d["_lint"])
        self.assertTrue(KW.plan_entry_block(dict(d, prelint_block=True), "big").startswith("SPLIT-NEEDED"))
        self.assertTrue(KW.plan_entry_block(dict(d, prelint_block=True), "leak").startswith("LINT strap"))
        self.assertIsNone(KW.plan_entry_block(d, "small"))
        self.assertIsNone(KW.plan_entry_block(d, "cored"))
        self.assertIsNone(KW.plan_entry_block(d, "ok_strap"))
        # planned core: launches on PROVISIONAL child views (KW-PROV-1 default ON) and shows as a LINT 'view' row
        self.assertIsNone(KW.plan_entry_block(d, "pv"))
        self.assertTrue(d["_lint"]["pv"][0].startswith("view: planned hard core"))
        self.assertIn("PROVISIONAL", d["_lint"]["pv"][0])
        # die opt-out prov_view false: the old WAIT-DEP launch hold
        d0 = dict(d, prov_view=False)
        d0["_lint"] = KW.prelint(d0, "die", names, {"items": {}})
        self.assertTrue(KW.plan_entry_block(d0, "pv").startswith("WAIT-DEP"))
        self.assertIn("WAIT-DEP", d0["_lint"]["pv"][0])
        self.assertTrue(KW.plan_entry_block(dict(d, prelint=False), "big").startswith("SPLIT-NEEDED"))   # not an advisory lint: the one plan-time limit

    def test_one_cell_limit(self):
        sys.path.insert(0, str(Path(KW.__file__).resolve().parents[1] / "die_plan"))
        import cell_cap, type_bound
        self.assertEqual(KW.SPLIT_CELLS, cell_cap.SPLIT_CELLS)
        self.assertEqual(type_bound.CELL_CAP, cell_cap.SPLIT_CELLS)
        self.assertEqual(type_bound.classify(cell_cap.SPLIT_CELLS + 1, {}, {})[0], "NEEDS-SPLIT")
        self.assertFalse(hasattr(KW, "CELL_CAP"))


class History(unittest.TestCase):
    def setUp(self):
        self.d = {"event": "e", "retry": ["svc@2"]}
        self.names = {"svc": "blk1", "other": "blk9"}
        key = KW.item_key("s81", "e", "svc", "blk1")
        self.st = {"items": {key: {"die": "s81", "item": "svc", "attempt": 2, "status": "FAIL", "class": "FLOW",
                                   "reason": "kit recipe at gen: memory bits over SYNTH_MEMORY_MAX_BITS (GEN_LINT)"}}}

    def test_passing_memory_check_is_not_a_memory_verdict(self):
        rx = dict((k, r) for k, r, _ in KW.PRELINT_HISTORY)["memory"]
        self.assertIsNone(rx.search("GEN_LINT FAIL issues 1 memory_bits=PASS seat_miss=FAIL"))
        self.assertIsNone(rx.search("memory_bits=NA seat_miss=FAIL"))
        self.assertTrue(rx.search("GEN_LINT FAIL issues 1 memory_bits=FAIL seat_miss=PASS"))
        self.assertTrue(rx.search("memory u.m 4096 x 72 = 294912 bits > SYNTH_MEMORY_MAX_BITS 65536"))

    def test_memory_verdict_same_block_is_lint(self):
        lint = KW.prelint(self.d, "s81", self.names, self.st)
        self.assertEqual(list(lint), ["svc"])
        self.assertTrue(lint["svc"][0].startswith("memory:"))
        self.d["_lint"] = lint
        self.assertIsNone(KW.plan_entry_block(self.d, "svc"))                      # advisory
        self.assertTrue(KW.plan_entry_block(dict(self.d, prelint_block=True), "svc").startswith("LINT memory"))

    def test_named_fix_or_new_block_clears(self):
        self.assertEqual(KW.prelint(dict(self.d, retry_fix={"svc@2": "abc123 memory macros"}), "s81", self.names,
                                    self.st), {})
        self.assertEqual(KW.prelint(self.d, "s81", {"svc": "blk2"}, self.st), {})

    def test_stages_rows(self):
        cfg = {"dies": {"s81": dict(self.d, plan="/p/plan.json", _plan_sha="f" * 64, _lint_blocks=self.names)}}
        KW.record_lint(self.st, cfg, "s81", KW.prelint(self.d, "s81", self.names, self.st))
        with tempfile.TemporaryDirectory() as ap:
            KW.write_stages(self.st, ap, cfg)
            rows = [r.split("\t") for r in (Path(ap) / KW.STAGES_FILE).read_text().splitlines()]
        col = {c: i for i, c in enumerate(rows[0])}
        lint = [r for r in rows[1:] if r[col["status"]] == "LINT-ADVISORY"]
        self.assertEqual(len(lint), 1)
        r = lint[0]
        self.assertEqual((r[col["item"]], r[col["stage"]], r[col["class"]], r[col["block_sha"]]),
                         ("svc", "prelint", "LINT", "blk1"))
        KW.record_lint(self.st, cfg, "s81", {})          # a clean verdict next tick drops the die's LINT rows
        self.assertEqual(self.st["lint"], {})


if __name__ == "__main__":
    unittest.main()


class FlatPart(unittest.TestCase):
    """WAVE-FLOW-R2 11-17 (COORD r576): a type with hard cores is judged on its flat part = total - the cells of its bound hard cores"""

    def run_probe(self, types, table):
        with tempfile.TemporaryDirectory() as d:
            plan = {"partition_types": types, "partitions": [{"name": f"p_{t}", "type": t} for t in types]}
            (Path(d) / "plan.json").write_text(json.dumps(plan))
            (Path(d) / "cells_evidence.json").write_text(json.dumps({"cells_per_type": table}))
            a = dict(plan=str(Path(d) / "plan.json"), cells_max=400000, cells_dir=str(Path(KW.__file__).resolve().parents[1] / "die_plan"))
            out = subprocess.run([sys.executable, "-c", KW.PROBE_PLAN, json.dumps(a)], capture_output=True, text=True, cwd=d)
            return json.loads(out.stdout.split("AP_JSON ", 1)[1])

    def test_flat_part(self):
        core = lambda lef, cells=None: {"inst": "c", "module": "m", "lef": lef, "lib": "c.lib", **({"cells": cells} if cells else {})}
        types = {"planned_big": {"hard_cores": [core(None)]},                       # planned core: inlined, stays in the flat part
                 "bound_small": {"hard_cores": [core("c.lef", 700000)]},            # 850k total - 700k in the bound core = 150k flat
                 "bound_big": {"hard_cores": [core("c.lef", 100000)]},              # 850k - 100k = 750k flat
                 "bound_unknown": {"hard_cores": [core("c.lef")]}}                  # no count for the bound core: unjudged, not a split
        res = self.run_probe(types, {t: {"flat_k": 850} for t in types})
        self.assertEqual(res["flags"].get("planned_big"), "planned")                 # the planned-core WAIT-DEP flag keeps precedence
        self.assertIn("planned_big", res["lint"])
        self.assertNotIn("bound_small", res["lint"])
        self.assertEqual(res["flags"].get("bound_big"), "split")
        self.assertIn("750000", res["lint"]["bound_big"][0])
        self.assertNotIn("split", res["flags"].get("bound_unknown", ""))
        self.assertIn("unjudged", res["lint"]["bound_unknown"][0])
