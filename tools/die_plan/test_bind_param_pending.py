"""KVC1 12-09: a die param_regen hook that fails (stale pair image) must not drop the plan-type leaf_params, must be named
(self.param_pending) and OT_BIND_PARAM_STRICT=1 makes it a blocking error.  Stub binder, no Yosys."""
import os
import sys
import tempfile
import types
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bind  # noqa: E402

HOOK = "def regen(ctx):\n    raise ValueError('pair image pair_image_txdp.json is stale for this bind: record K [1] vs bind K [2]')\n"


def stub(tmp, plan_params):
    cell = types.SimpleNamespace(path="u_x.u_ep", params={}, ytype="T", module="m_ep", kind="leaf")
    s = types.SimpleNamespace()
    (Path(tmp) / "hook.py").write_text(HOOK)
    s.ab = {"param_regen": {"file": "hook.py"}}
    s.base = str(tmp)
    s.errors = bind.AdvisoryErrors()
    s.F = types.SimpleNamespace(cells=[cell])
    s.cell_index = lambda: {"u_x.u_ep": 0}
    s.param_defaults = {("T", "m_ep"): {"EX_ADD0": "0"}}
    s.plan_leaf_params = lambda: (plan_params, [dict(type="T", module="m_ep", params={"EX_ADD0": 8})] if plan_params else [])
    return s, cell


class T(unittest.TestCase):
    def test_stale_hook_keeps_plan_params_and_names_pending(self):
        os.environ.pop("OT_BIND_PARAM_STRICT", None)
        with tempfile.TemporaryDirectory() as d:
            s, cell = stub(d, {"u_x.u_ep": {"EX_ADD0": 8}})
            bind.Binder.regen_params(s)
            self.assertEqual(cell.params["EX_ADD0"], "8")                      # the plan value reached the leaf
            self.assertEqual(s.param_pending["status"], "PENDING: pair image stale")
            self.assertIn("stale for this bind", s.param_pending["reason"])
            self.assertEqual(s.param_pending["plan_leaf_params"], ["EX_ADD0"])
            self.assertIn("hook_failed", s.param_regen["record"])
            self.assertEqual(len(s.errors), 0)                                  # advisory class: not a blocking error
            self.assertEqual(len(s.errors.advisories), 1)

    def test_stale_hook_without_plan_params_is_still_named(self):
        os.environ.pop("OT_BIND_PARAM_STRICT", None)
        with tempfile.TemporaryDirectory() as d:
            s, cell = stub(d, {})
            bind.Binder.regen_params(s)
            self.assertEqual(s.param_pending["status"], "PENDING: pair image stale")
            self.assertEqual(s.param_regen["record"]["status"], "PENDING: pair image stale")

    def test_strict_env_blocks(self):
        with tempfile.TemporaryDirectory() as d:
            s, cell = stub(d, {"u_x.u_ep": {"EX_ADD0": 8}})
            os.environ["OT_BIND_PARAM_STRICT"] = "1"
            try:
                bind.Binder.regen_params(s)
            finally:
                os.environ.pop("OT_BIND_PARAM_STRICT", None)
            self.assertTrue(any(str(e).startswith("PARAM_HOOK_PENDING") for e in s.errors))
            self.assertTrue(any("cause: PARAM_REGEN" in str(e) for e in s.errors))        # one line names the cause


HOOK_NODELAY = "def regen(ctx):\n    raise ValueError('coll_regen.py dvs_W5.u_core.u_sub.u_r4: bt_q return shift differs from the region shift by 0 (st_b BT_LAT 1, r0 BT_LAT 3, needs -2): st_b inputs need a delay and have none')\n"


class NoDelay(unittest.TestCase):
    """DIE-QC2 12-24: a derive with inputs that need a delay and have none stops the bind with the one cause line, without OT_BIND_PARAM_STRICT"""

    def run_bind(self, hook, env=None):
        os.environ.pop("OT_BIND_PARAM_STRICT", None)
        with tempfile.TemporaryDirectory() as d:
            s, cell = stub(d, {"u_x.u_ep": {"EX_ADD0": 8}})
            (Path(d) / "hook.py").write_text(hook)
            bind.Binder.regen_params(s)
            return s, bind.Binder._param_hook_down(s)

    def test_no_delay_cause_blocks_without_strict_env_and_skips_the_consequence_checks(self):
        s, down = self.run_bind(HOOK_NODELAY)
        errs = [str(e) for e in s.errors]
        self.assertTrue(any(e.startswith("PARAM_HOOK_PENDING") and "need a delay and have none" in e for e in errs), errs)
        self.assertTrue(down)

    def test_stale_pair_image_stays_advisory_and_does_not_skip_the_checks(self):
        s, down = self.run_bind(HOOK)
        self.assertEqual(len(s.errors), 0)
        self.assertFalse(down)


if __name__ == "__main__":
    unittest.main()


class HookTree(unittest.TestCase):
    """QC-START 12-24: the hook (and the siblings it imports) must come from the bind tree, never silently from asbuilt.base."""

    def _trees(self, d, same):
        rel = Path("physical/die_plan/qwen_compute/bind")
        for t, txt in (("base", "a"), ("tree", "a" if same else "b")):
            (Path(d) / t / rel).mkdir(parents=True)
            (Path(d) / t / rel / "coll_regen.py").write_text(HOOK)
            (Path(d) / t / rel / "qc_fabric_transport.py").write_text("# " + txt + "\n")
        return Path(d) / "base" / rel / "coll_regen.py"

    def test_same_content_other_tree_is_logged_not_refused(self):
        with tempfile.TemporaryDirectory() as d:
            f = self._trees(d, True)
            s, _ = stub(d, {})
            os.environ["OT_REPO_ROOT"] = str(Path(d) / "tree")
            try:
                rec = bind.Binder._hook_tree_receipt(s, f)
            finally:
                os.environ.pop("OT_REPO_ROOT", None)
            self.assertEqual(rec["qc_fabric_transport.py"]["sha256"], rec["qc_fabric_transport.py"]["bind_tree_sha256"])

    def test_different_sibling_refused_unless_override(self):
        with tempfile.TemporaryDirectory() as d:
            f = self._trees(d, False)
            s, _ = stub(d, {})
            os.environ["OT_REPO_ROOT"] = str(Path(d) / "tree")
            try:
                with self.assertRaises(bind.BindError) as c:
                    bind.Binder._hook_tree_receipt(s, f)
                self.assertIn("qc_fabric_transport.py", str(c.exception))
                os.environ["OT_BIND_HOOK_TREE_OK"] = "1"
                bind.Binder._hook_tree_receipt(s, f)
            finally:
                os.environ.pop("OT_REPO_ROOT", None)
                os.environ.pop("OT_BIND_HOOK_TREE_OK", None)


HOOK_OK = "def regen(ctx):\n    return dict(params={}, record={'ok': 1})\n"


class StrictAndReceipt(unittest.TestCase):
    def _run(self, hook, strict):
        with tempfile.TemporaryDirectory() as d:
            s, _ = stub(d, {})
            (Path(d) / "hook.py").write_text(hook)
            s.hook_receipt = None
            if strict:
                os.environ["OT_BIND_PARAM_STRICT"] = "1"
            try:
                bind.Binder.regen_params(s)
                return s, bind.Binder._param_hook_down(s)
            finally:
                os.environ.pop("OT_BIND_PARAM_STRICT", None)

    def test_hook_down_only_when_strict_and_failed(self):
        self.assertTrue(self._run(HOOK, True)[1])                 # strict + failed hook: follow-up checks skipped
        self.assertFalse(self._run(HOOK, False)[1])               # strict off: unchanged behaviour (checks run)
        self.assertFalse(self._run(HOOK_OK, True)[1])             # strict on, hook succeeded: checks run
        self.assertFalse(self._run(HOOK_OK, False)[1])

    def test_receipt_is_stored_in_param_regen(self):
        with tempfile.TemporaryDirectory() as d:
            s, _ = stub(d, {})
            (Path(d) / "hook.py").write_text(HOOK_OK)
            s.hook_receipt = None
            s._hook_tree_receipt = None
            orig = bind.Binder._hook_tree_receipt
            bind.Binder._hook_tree_receipt = staticmethod(lambda self, f: {"hook.py": {"sha256": "abc"}})
            try:
                bind.Binder.regen_params(s)
            finally:
                bind.Binder._hook_tree_receipt = orig
            self.assertEqual(s.param_regen["hook_receipt"], {"hook.py": {"sha256": "abc"}})


class SkipSites(unittest.TestCase):
    """the two follow-up checks RUN when the hook is fine or strict is off, and are skipped (named) only for strict + failed hook"""

    def _wrap(self, strict, down):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "t.sv"
            f.write_text("module m;\n    sta u_r0 (\n);\nendmodule\n")          # no #() list: the planned instance is not bound
            s = types.SimpleNamespace(errors=[], param_pending=({"hook": "h"} if down else None))
            hc = [{"inst": "u_r0", "physical_inst": "u_bound.u_u_r0", "param_wrap": {"base": "sta", "params": {"BT_LAT": 3}}}]
            if strict:
                os.environ["OT_BIND_PARAM_STRICT"] = "1"
            try:
                bind.Binder._param_wrap_check(s, "T", f, {"hard_cores": hc})
            finally:
                os.environ.pop("OT_BIND_PARAM_STRICT", None)
            return [e for e in s.errors if "HARD_CORE_PARAM_WRAP" in e]

    def test_param_wrap_check_runs_unless_strict_and_down(self):
        self.assertEqual(len(self._wrap(True, False)), 1)         # strict, hook fine: the check runs and finds the row
        self.assertEqual(len(self._wrap(False, True)), 1)         # strict off, hook failed: unchanged behaviour, the check runs
        self.assertEqual(len(self._wrap(False, False)), 1)
        self.assertEqual(self._wrap(True, True), [])              # strict + failed hook: skipped

    def _all(self, strict, down):
        calls = []
        mod = types.SimpleNamespace(gate=lambda B, out, fl: calls.append(1) or ["HARD_CORE_PARAM_ALL x"])
        s = types.SimpleNamespace(errors=[], param_pending=({"hook": "h"} if down else None))
        if strict:
            os.environ["OT_BIND_PARAM_STRICT"] = "1"
        try:
            bind.Binder._param_all_check(s, mod, "out", [])
        finally:
            os.environ.pop("OT_BIND_PARAM_STRICT", None)
        return len(calls), list(s.errors)

    def test_param_all_gate_runs_unless_strict_and_down(self):
        self.assertEqual(self._all(True, False), (1, ["HARD_CORE_PARAM_ALL x"]))
        self.assertEqual(self._all(False, True), (1, ["HARD_CORE_PARAM_ALL x"]))
        self.assertEqual(self._all(True, True), (0, []))
