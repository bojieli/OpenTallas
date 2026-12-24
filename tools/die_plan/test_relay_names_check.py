import os, sys, types, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import relay_names_check as M


def fake(relays, raises=None):
    """stands for schema / reset_tree: for_type returns a tree with the given relays"""
    sch = types.ModuleType("schema"); sch.Plan = lambda raw: raw
    rt = types.ModuleType("reset_tree")
    def for_type(P, tn):
        if raises: raise raises
        return {"relays": relays}
    rt.for_type = for_type
    return {"schema": sch, "reset_tree": rt}


RAW = {"partition_types": {"T": {}}}
R = lambda name, q, kind="tap": dict(name=name, q=q, kind=kind)


class NamesTest(unittest.TestCase):
    def run_check(self, relays, tn="T", raises=None):
        saved = {k: sys.modules.get(k) for k in ("schema", "reset_tree")}
        sys.modules.update(fake(relays, raises))
        try: return M.check_relay_names(RAW, tn)
        finally:
            for k, v in saved.items():
                if v is None: sys.modules.pop(k, None)
                else: sys.modules[k] = v

    def test_unique_names_and_nets_pass(self):
        self.assertEqual(self.run_check([R("u_rrl_1", "a"), R("u_rrl_2", "b")]), [])

    def test_duplicate_instance_name_is_reported_with_its_kinds(self):
        p = self.run_check([R("u_rrl_841", "a"), R("u_rrl_841", "b", "stand_in")])
        self.assertEqual(len(p), 1); self.assertIn("u_rrl_841", p[0]); self.assertIn("stand_in", p[0])

    def test_duplicate_q_net_is_reported(self):
        p = self.run_check([R("u_rrl_1", "n"), R("u_rrl_2", "n")]); self.assertEqual(len(p), 1); self.assertIn("q net n", p[0])

    def test_unknown_type_says_so(self):
        p = self.run_check([R("u_rrl_1", "a")], tn="rs_t4_att"); self.assertIn("no such partition type", p[0])

    def test_empty_tree_is_a_problem(self):
        self.assertIn("no relays", self.run_check([])[0])

    def test_unbuildable_tree_is_a_problem(self):
        self.assertIn("cannot be built", self.run_check([], raises=ValueError("stand-in name")) [0])


if __name__ == "__main__":
    unittest.main()
