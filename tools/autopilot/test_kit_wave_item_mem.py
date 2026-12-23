"""KW-FIX-33 11-08: place_mem_gb_by_item (fnmatch, first match wins) sets one item's PLACE memory in the spec and the
autopilot enqueue --mem; absent = the die's place_mem_gb.  QC hc tap-pair kits need >= 96 GB for their kit LEC."""
import json,tempfile,unittest
from pathlib import Path
import pytest

from test_kit_wave import KW,cfg
from test_kit_wave_enqueue_retry import AP

@pytest.fixture(autouse=True)
def exact_placement_already_viewed(monkeypatch):
    # These fixtures exercise downstream enqueue behavior with a reviewed placed kit.
    monkeypatch.setattr(KW, "exact_kit_visual_verdict", lambda *args, **kwargs: "GOOD")



class ItemMem(unittest.TestCase):
    def spec(self,c,item):return KW.spec_for(c,"qwen_kvsys",item,"intel2")
    def test_absent_is_die_value(self):
        self.assertEqual(self.spec(cfg(),"kv3_pc")["place_mem_gb"],KW.DEFAULTS["place_mem_gb"])
        self.assertEqual(self.spec(cfg(place_mem_gb=64),"kv3_pc")["place_mem_gb"],64)
        self.assertEqual(KW.place_mem_gb(cfg(place_mem_gb=64),"qwen_kvsys","kv3_pc"),64)
    def test_die_pattern_first_match_wins(self):
        c=cfg(place_mem_gb=48,place_mem_gb_by_item={"sle_hc*":112,"sle_*":80,"slw_hc*":112})
        self.assertEqual(self.spec(c,"sle_hc3")["place_mem_gb"],112)
        self.assertEqual(self.spec(c,"sle_t1")["place_mem_gb"],80)
        self.assertEqual(self.spec(c,"slw_hc0")["place_mem_gb"],112)
        self.assertEqual(self.spec(c,"kv3_pc")["place_mem_gb"],48)
    def test_global_pattern_and_die_precedence(self):
        c=cfg();c["place_mem_gb_by_item"]={"kv3_*":96}
        self.assertEqual(self.spec(c,"kv3_pc")["place_mem_gb"],96)
        c["dies"]["qwen_kvsys"]["place_mem_gb_by_item"]={}
        self.assertEqual(self.spec(c,"kv3_pc")["place_mem_gb"],KW.DEFAULTS["place_mem_gb"])
    def test_input_hash_unchanged(self):
        a=self.spec(cfg(),"sle_hc3");b=self.spec(cfg(place_mem_gb_by_item={"sle_hc*":112}),"sle_hc3")
        self.assertNotEqual(a["place_mem_gb"],b["place_mem_gb"])
        self.assertEqual(KW.input_hash(a),KW.input_hash(b))
    def enq_mem(self,c,item):
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/"spec.json").write_text(json.dumps(dict(src_sha="abc")))
            r=dict(die="qwen_kvsys",item=item,attempt=1,dir=d,event="event28w_c",geom_dir="/g",kit="intel1:/k/"+item,
                   cells=100,status="PASS",stage="geom")
            ap=AP(d,[(0,"","")]);KW.enqueue_pass(ap,c,{"items":{item:r},"pass_n":0},r,{})
            argv=ap.calls[0];return argv[argv.index("--mem")+1]
    def test_enqueue_mem(self):
        c=cfg(place_mem_gb=48,place_mem_gb_by_item={"sle_hc*":112})
        self.assertEqual(self.enq_mem(c,"sle_hc3"),"112")
        self.assertEqual(self.enq_mem(c,"kv3_pc"),"48")
        self.assertEqual(self.enq_mem(cfg(),"sle_hc3"),str(KW.DEFAULTS["place_mem_gb"]))


if __name__=="__main__":
    unittest.main()


class RouteMemCap(unittest.TestCase):
    """TOOLFIX 12-23: the route ladder cap (chain: sp route_mem_cap_gb or 2 x mem = 96 GB at 48) must be settable from kit_wave.json (die > global); a global route peaks near 100 GB"""
    def spec(self, c, item="kv3_pc"):
        return KW.spec_for(c, "qwen_kvsys", item, "intel2")

    def test_absent_means_no_key_and_the_chain_default_stays(self):
        self.assertNotIn("route_mem_cap_gb", self.spec(cfg()))

    def test_die_value_beats_global_and_reaches_the_spec(self):
        c = cfg(route_mem_cap_gb=160)
        self.assertEqual(self.spec(c)["route_mem_cap_gb"], 160)
        c = cfg()
        c["route_mem_cap_gb"] = 120
        self.assertEqual(self.spec(c)["route_mem_cap_gb"], 120)
        c["dies"]["qwen_kvsys"]["route_mem_cap_gb"] = 200
        self.assertEqual(self.spec(c)["route_mem_cap_gb"], 200)

    def test_the_cap_is_not_an_input_so_the_input_hash_is_unchanged(self):
        self.assertEqual(KW.input_hash(self.spec(cfg())), KW.input_hash(self.spec(cfg(route_mem_cap_gb=160))))

    def test_the_chain_reads_the_spec_key(self):
        self.assertIn('int(sp.get("route_mem_cap_gb") or 2 * mem)', (Path(KW.__file__)).read_text())
