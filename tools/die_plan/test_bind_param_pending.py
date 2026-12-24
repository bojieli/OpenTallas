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
