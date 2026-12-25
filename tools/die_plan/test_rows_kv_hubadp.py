import json, os, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_hubadp as A  # noqa: E402
import rows_kv_hubrepack as R  # noqa: E402


LEF = """MACRO adp
  SIZE 51.84 BY 207.36 ;
  PIN VDD
    PORT
      LAYER M5 ;
      RECT 1.0 2.0 2.0 100.0 ;
    END
  END VDD
  PIN VSS
    PORT
      LAYER M5 ;
      RECT 3.0 2.0 4.0 100.0 ;
    END
  END VSS
  OBS
    LAYER M6 ;
%s
  END
END adp
"""
# an M6 rail on every strap-lattice lane centre of an adapter at origin y 100 and offset 0 (lane centres: 4.32 + 1.968 + k * 4.32 - 100)
PHASE = (4.32 + 1.968 - 100.0) % 4.32
RAILS = "\n".join("    RECT 0 %.3f 51.84 %.3f ;" % (PHASE + k * 4.32 - 0.144, PHASE + k * 4.32 + 0.144) for k in range(48))


def make(root, n=4):
    (root / "adp.lef").write_text(LEF % RAILS)
    (root / "p.json").write_text(json.dumps([dict(name="p[%d]" % i, x=0.04, y=(i + .5) * 2.0) for i in range(5)]))
    cores = [dict(inst="host__qkd_hr_phy_adp_%d" % i, outline_um=[51.84, 207.36], origin_um=[100.0 + i * 120.0, 100.0], pins_file="p.json", lef="adp.lef") for i in range(n)]
    return dict(outline_um=[1000.0, 1000.0], clock={}, hard_cores=cores)


class Row(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.root = Path(self.d.name)
        R._PINCACHE.clear()

    def tearDown(self):
        R.PLAN_DIR[:] = []
        R.EXTRA_ROOTS[:] = []
        self.d.cleanup()

    def run_row(self, plan):
        (self.root / "plan.json").write_text(json.dumps(plan))
        cwd = os.getcwd()
        try:
            os.chdir(self.root)
            return A.main([str(self.root / "plan.json"), str(self.root / "out.json"), str(self.root / "rep.json")])
        finally:
            os.chdir(cwd)

    def test_offsets_per_index_and_nothing_else(self):
        plan = dict(partition_types={"kv3_hub_Wi": make(self.root), "kv3_hub_Eo": make(self.root)})
        self.assertEqual(self.run_row(plan), 0)
        out = json.loads((self.root / "out.json").read_text())["partition_types"]
        offs = [h["track_offset_um"] for h in out["kv3_hub_Wi"]["hard_cores"]]
        self.assertEqual(offs, [[0, 2.112], [0, 2.112], [0, 2.112], [0, -2.112]])
        self.assertEqual(out["kv3_hub_Eo"], plan["partition_types"]["kv3_hub_Eo"])
        for a, b in zip(plan["partition_types"]["kv3_hub_Wi"]["hard_cores"], out["kv3_hub_Wi"]["hard_cores"]):
            self.assertEqual({k: v for k, v in a.items() if k != "track_offset_um"}, {k: v for k, v in b.items() if k != "track_offset_um"})

    def test_strap_phase_proxy_separates_offset_zero_from_the_working_offsets(self):
        import pg_reach_audit as PA
        view = PA.parse_lef((self.root / "adp.lef").read_text()) if (self.root / "adp.lef").exists() else None
        make(self.root)
        view = PA.parse_lef((self.root / "adp.lef").read_text())
        good = max(PA.phase_lanes(view, 2.112, 100.0), PA.phase_lanes(view, -2.112, 100.0))
        zero = PA.phase_lanes(view, 0.0, 100.0)
        self.assertGreater(good, zero)

    def test_offset_zero_fails_the_reach_proxy_and_the_band(self):
        t = make(self.root)
        for h in t["hard_cores"]:
            h["origin_um"][1] = 100.0
        f = A.check(t, "kv3_hub_Wi", self.root, [])
        self.assertTrue(any("outside the working band" in x for x in f) and any("free strap lane" in x for x in f), f)
        A.apply(t, A.params_of("kv3_hub_Wi"))
        self.assertEqual([x for x in A.check(t, "kv3_hub_Wi", self.root, []) if "strap" in x or "band" in x], [])

    def test_band(self):
        self.assertTrue(A.in_band(2.112) and A.in_band(-2.112) and A.in_band(0.768) and A.in_band(3.648))
        self.assertFalse(A.in_band(0.0) and A.in_band(4.32) or A.in_band(0.5) or A.in_band(3.8))

    def test_a_reserved_site_on_a_shifted_adapter_fails(self):
        t = make(self.root)
        t["clock"] = dict(reserved_sites_um=[dict(kind="die_clock_tree", rect_um=[110.0, 150.0, 112.0, 151.0])])
        t["hard_cores"][0]["origin_um"][1] = 100.0
        with self.assertRaises(SystemExit) as e:
            self.run_row(dict(partition_types={"kv3_hub_Wi": t}))
        self.assertIn("self-check failed", str(e.exception))


if __name__ == "__main__":
    unittest.main()
