import json, os, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_baysets as B  # noqa: E402

NAMES = ["kv3_hub_Wi", "kv3_hub_C", "kv3_pv_v12e", "kv3_hgi_v5", "kv3_hgi_v1__cl141fc26e", "kv3_hgi_v8", "kv3_hgi", "kv3_hgi_v2__cle0015330",
         "kv3_pc_v3", "kv3_hroot", "kv3_io_cor", "kv3_hg_v1p2", "kv3_hub_Xx"]


class Row(unittest.TestCase):
    def run_row(self, *extra, plan=None):
        d = Path(tempfile.mkdtemp())
        plan = plan or dict(partition_types={n: dict(clock=dict(tap_mode="density"), outline_um=[1, 1]) for n in NAMES}, die=dict(a=1))
        (d / "in.json").write_text(json.dumps(plan))
        rc = B.main([str(d / "in.json"), str(d / "out.json"), str(d / "rep.json"), *extra])
        return plan, json.loads((d / "out.json").read_text()), json.loads((d / "rep.json").read_text()), rc

    def test_only_rebuilt_types_get_the_key_and_nothing_else_changes(self):
        plan, out, rep, rc = self.run_row()
        self.assertEqual(rc, 0)
        got = sorted(t for t, v in out["partition_types"].items() if "die_bays_macro_halo_um" in v["clock"])
        self.assertEqual(got, ["kv3_hgi_v1__cl141fc26e", "kv3_hgi_v5", "kv3_hgi_v8", "kv3_hub_C", "kv3_hub_Wi", "kv3_pv_v12e"])
        for t in NAMES:
            a, b = plan["partition_types"][t], out["partition_types"][t]
            b = json.loads(json.dumps(b)); b["clock"].pop("die_bays_macro_halo_um", None)
            self.assertEqual(a, b)
        self.assertEqual(out["die"], plan["die"])
        self.assertTrue(all(out["partition_types"][t]["clock"]["die_bays_macro_halo_um"] == 4.0 for t in got))

    def test_idempotent_override_and_loud_errors(self):
        _p, out, _r, _c = self.run_row()
        _p2, out2, rep2, _c2 = self.run_row(plan=out)
        self.assertEqual(out2, out)
        self.assertEqual(rep2["changed"], [])
        _p3, out3, _r3, _c3 = self.run_row("--halo-um", "3.0", "--types", "^kv3_hub_C$")
        self.assertEqual(out3["partition_types"]["kv3_hub_C"]["clock"]["die_bays_macro_halo_um"], 3.0)
        with self.assertRaises(SystemExit):
            self.run_row("--types", "^nomatch$")
        with self.assertRaises(SystemExit):
            self.run_row("--halo-um", "0")


if __name__ == "__main__":
    unittest.main()
