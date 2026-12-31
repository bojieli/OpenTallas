import copy,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import bind_leaf_reset as LR
import kit_topology as KT

def rule():
    return dict(type="pc",module="soft_leaf",ports=["hbm_rst_n","host_rst_n"],anchors={"hsl0":"pcc0"})

class LeafReset(unittest.TestCase):
    def test_default_and_other_type_are_unchanged(self):
        self.assertEqual(LR.selected(None,"pc",[]),[])
        self.assertEqual(LR.selected([rule()],"different",[]),[])
    def test_explicit_anchor_and_ports(self):
        rs=LR.selected([rule()],"pc",[dict(inst="pcc0")])
        self.assertEqual(LR.resolve(rs,"soft_leaf","hsl0","hbm_rst_n"),"pcc0")
        self.assertIsNone(LR.resolve(rs,"soft_leaf","hsl0","data"))
        with self.assertRaises(ValueError):LR.resolve(rs,"soft_leaf","hsl1","hbm_rst_n")
    def test_missing_and_duplicate_anchors_refused(self):
        with self.assertRaises(ValueError):LR.selected([rule()],"pc",[])
        with self.assertRaises(ValueError):LR.selected([rule(),rule()],"pc",[dict(inst="pcc0")])
        bad=rule();bad["ports"]=["hbm_rst_n","hbm_rst_n"]
        with self.assertRaises(ValueError):LR.selected([bad],"pc",[dict(inst="pcc0")])
    def test_native_seal_only_changes_selected_type(self):
        typ=dict(hard_cores=[dict(inst="pcc0")],buses=[])
        raw=dict(partition_types={"pc":typ,"other":copy.deepcopy(typ)},lanes=[],ports=[])
        before=KT.native_contract(dict(raw,asbuilt={}))
        expected=KT.digest(dict(native_out_stations=[],clock={},clock_table_sha256=None,buses=[],count_straps=None,id_straps=None))
        self.assertEqual(before["types"]["pc"],expected)
        after=KT.native_contract(dict(raw,asbuilt=dict(reset_gate_bindings=[rule()])))
        self.assertNotEqual(before["types"]["pc"],after["types"]["pc"])
        self.assertEqual(before["types"]["other"],after["types"]["other"])

class SubstitutedLeaf(unittest.TestCase):
    V=[dict(inst="u0",master="soft_leaf",variant="soft_leaf_v2")]
    def test_variant_keeps_master_rule(self):
        rs=LR.selected([rule()],"pc",[dict(inst="pcc0")])
        # control: by module name alone the substitute is not gated (the mismatch this covers)
        self.assertIsNone(LR.resolve(rs,"soft_leaf_v2","hsl0","hbm_rst_n"))
        got=LR.inherit(rs,self.V)
        self.assertEqual(LR.resolve(got,"soft_leaf_v2","hsl0","hbm_rst_n"),"pcc0")
        self.assertEqual(LR.resolve(got,"soft_leaf","hsl0","hbm_rst_n"),"pcc0")
        with self.assertRaises(ValueError):LR.resolve(got,"soft_leaf_v2","hsl1","hbm_rst_n")
    def test_own_variant_rule_wins_and_unrelated_is_unchanged(self):
        own=dict(rule(),module="soft_leaf_v2",anchors={"hsl0":"pcc1"})
        rs=LR.selected([rule(),own],"pc",[dict(inst="pcc0"),dict(inst="pcc1")])
        self.assertEqual(LR.inherit(rs,self.V),rs)
        self.assertEqual(LR.inherit(rs,[dict(master="other",variant="other_v")]),rs)
    def test_two_masters_with_different_rules_refused(self):
        b=dict(rule(),module="soft_leaf_b",anchors={"hsl0":"pcc1"})
        rs=LR.selected([rule(),b],"pc",[dict(inst="pcc0"),dict(inst="pcc1")])
        with self.assertRaises(ValueError):LR.inherit(rs,self.V+[dict(master="soft_leaf_b",variant="soft_leaf_v2")])

if __name__=="__main__":unittest.main()
