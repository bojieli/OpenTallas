"""PV-ELASTIC-KITS 2026-12-06: the elastic PV kits are NEW names (be1 / tbfe1); the closed kits stay as they are."""
import json, re, unittest
from pathlib import Path
import ref_tile as RT

ROOT = RT.ROOT
SPECS = Path(__file__).resolve().parent / "specs_kvpvel_1206"
PAIRS = {"qkd_pv16_vport_be1": "qkd_pv16_vport_b1", "qkd_pv_ctl_tbfe1": "qkd_pv_ctl_tbf1"}


class ElasticKits(unittest.TestCase):
    def spec(self, n):
        return json.loads((SPECS / f"{n}.json").read_text())

    def test_new_names_and_define(self):
        for new, old in PAIRS.items():
            s, o = self.spec(new), json.loads((ROOT / "physical/ref_tile" / old / "spec.json").read_text())
            self.assertEqual(s["name"], new)
            self.assertNotEqual(new, old)
            self.assertEqual(s["defines"], ["OT_KV_PV_ELASTIC"])
            self.assertNotIn("defines", o)                     # the closed kit is the define-off netlist
            self.assertEqual(s["top"], o["top"])
            self.assertEqual(s["outline"], o["outline"])
            self.assertEqual(s["recipe"], o["recipe"])
            self.assertEqual(s["sources"], o["sources"])

    def test_ctl_params(self):
        s, o = self.spec("qkd_pv_ctl_tbfe1"), json.loads((ROOT / "physical/ref_tile/qkd_pv_ctl_tbf1/spec.json").read_text())
        self.assertEqual({k: v for k, v in s["params"].items() if k not in ("EL_DRAIN", "EL_JGO")}, o["params"])
        self.assertEqual((s["params"]["EL_DRAIN"], s["params"]["EL_JGO"]), (255, 255))
        self.assertEqual(s["pins"], o["pins"])

    def test_vport_pins(self):
        s, o = self.spec("qkd_pv16_vport_be1"), json.loads((ROOT / "physical/ref_tile/qkd_pv16_vport_b1/spec.json").read_text())
        self.assertEqual(s["params"], o["params"])
        self.assertEqual(sum("out_vtag" in v for v in s["pins"].values()), 1)
        for f in o["pins"]:
            self.assertEqual([p for p in s["pins"][f] if p != "out_vtag"], o["pins"][f])

    def test_kit_env_matches_generator(self):
        for new in PAIRS:
            env = (ROOT / "physical/ref_tile" / new / "kit.env").read_text()
            self.assertIn("-DOT_KV_PV_ELASTIC", env)
            self.assertIn(f"/src/physical/ref_tile/{new}/pdn.tcl", env)
            r = RT.gen(str(SPECS / f"{new}.json"), write=False)
            self.assertEqual(r["kit"], f"physical/ref_tile/{new}")
        self.assertIn("--param EL_DRAIN=255 --param EL_JGO=255", (ROOT / "physical/ref_tile/qkd_pv_ctl_tbfe1/kit.env").read_text())
        self.assertRegex((ROOT / "physical/ref_tile/qkd_pv16_vport_be1/kit.env").read_text(), r"out_vtag\)\(\\\[\|\$\)=top")

    def test_closed_kits_have_no_define(self):
        for old in PAIRS.values():
            self.assertNotIn("OT_KV_PV_ELASTIC", (ROOT / "physical/ref_tile" / old / "kit.env").read_text())


if __name__ == "__main__":
    unittest.main()
