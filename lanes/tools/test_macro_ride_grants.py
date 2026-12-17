"""Regression for the IQ M8 grant during a CP0/1 macro move. Run with python3 test_macro_ride_grants.py."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOL = Path(__file__).with_name("macro_ride.py")
UNIT = "dsdv_slice_iq_C__t1"


def iq_grant():
    # Exact IQ wband1 grant in compact form. The generator hashes the sorted JSON without "sha".
    n = 15336
    die = [[max(0, i - 4), min(n - 1, i + 3)] for i in range(0, n + 1, 54)]
    typ = [[a[1] + 1, b[0] - 1] for a, b in zip(die, die[1:])]
    g = dict(schema="ot.m8_grant.v1", type=UNIT, plan="s81", layer="M8", pitch_um=.08,
             offset_um=.04, outline_um=[1442.88, 1226.88], instances=["s_3S_C"],
             n_tracks=n, pg_tracks=2272, die_reserve_tracks=0, die_route_tracks=0,
             type_tracks=13064, free_frac=.8519, cut_avail=0.0, ndr="4w",
             route_kinds={}, guide_sha=None, die_runs=die, type_runs=typ)
    g["sha"] = hashlib.sha256(json.dumps(g, sort_keys=True).encode()).hexdigest()[:16]
    return g


class GrantTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.kit = k = Path(tmp.name) / UNIT
        k.mkdir()
        self.old = k.parent / "old.tcl"
        (k / "config.mk").write_text("export DIE_AREA = 0 0 1442.88 1226.88\n"
                                     "export CORE_AREA = 4.32 4.32 1438.56 1222.56\n")
        cores = [{"inst": f"cp{i}", "outline_um": [181.44, 190.08], "obs_max": "M5"} for i in range(2)]
        plan = {"partition_types": {UNIT: {"contents": cores}}}
        (k / "kit_plan.json").write_text(json.dumps(plan))
        for path, delta in [(self.old, 0), (k / "macro_place.tcl", 216)]:
            path.write_text("".join(
                f"place_macro -macro_name {{cp{i}}} -location {{{x} {y+delta:.4f}}} -orientation MX -exact\n"
                for i, (x, y) in enumerate([(146.892, 276.48), (371.532, 293.76)])))
        self.g = k / "m8_grant.json"
        self.g.write_text(json.dumps(iq_grant(), indent=1) + "\n")
        self.seat = k / "landing_contract.json"
        self.seat.write_text(json.dumps({"xy": [279.32, 416.82], "window_um": [320, 327],
                                         "nested": {"die_runs": [[320, 327]], "type_runs": [[328, 373]]}}))

    def invoke(self, flag):
        return subprocess.run([sys.executable, "-I", str(TOOL), str(self.kit), str(self.old),
                               "--allow-proportional", flag], capture_output=True, text=True)

    def test_real_grant_and_coordinate(self):
        original = self.g.read_bytes()
        self.assertEqual(iq_grant()["sha"], "1c212f71548e105e")
        for flag in ["--write", "--check"]:
            r = self.invoke(flag)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertEqual(self.g.read_bytes(), original)
            self.assertEqual(json.loads(self.seat.read_text()), {
                "xy": [279.32, 632.82], "window_um": [320, 327],
                "nested": {"die_runs": [[320, 327]], "type_runs": [[328, 373]]}})

    def reset_fixture(self):
        # IQ clearWest CP0. The wire relay physically moves, its captured coordinates must remain.
        r = {"name": "u_rrl_419", "xy": [279.32, 416.82], "d": "rst_rl_415",
             "q": "rst_rl_419", "depth": 6, "tap": None, "kind": "wire"}
        tree = {"relays": [r]}
        src = {"schema": "opentallas.bound_reset_kit.v1", "tree": tree, "physical_nodes": [r],
               "tree_sha256": hashlib.sha256(json.dumps(tree, sort_keys=True, separators=(",", ":")).encode()).hexdigest()}
        f = self.kit / "bound_native_reset.json"
        f.write_text(json.dumps({"source_authority": src, "tree": tree, "physical_nodes": [r]}))
        (self.kit / "rtl").mkdir()
        (self.kit / "rtl" / "bound_reset.json").write_text(json.dumps(src))
        return f, src

    def test_reset_tree_preserved(self):
        f, src = self.reset_fixture()
        for flag in ["--write", "--check"]:
            r = self.invoke(flag)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            doc = json.loads(f.read_text())
            self.assertEqual(doc["source_authority"], src)
            self.assertEqual(doc["tree"], src["tree"])
            self.assertEqual(doc["physical_nodes"][0]["xy"], [279.32, 632.82])

    def test_reset_corruption(self):
        f, _ = self.reset_fixture()
        self.assertEqual(self.invoke("--write").returncode, 0)
        original = f.read_text()
        for key in ("tree", "source_authority.tree", "both-rehashed"):
            doc = json.loads(original)
            for name, obj in [("tree", doc), ("source_authority.tree", doc["source_authority"])]:
                if name == key or key == "both-rehashed":
                    obj["tree"]["relays"][0]["xy"][1] += 216
            if key == "both-rehashed":
                doc["source_authority"]["tree_sha256"] = hashlib.sha256(
                    json.dumps(doc["tree"], sort_keys=True, separators=(",", ":")).encode()).hexdigest()
            f.write_text(json.dumps(doc))
            for flag in ["--write", "--check"]:
                r = self.invoke(flag)
                self.assertNotEqual(r.returncode, 0)
                self.assertIn("VERIFY: FAIL", r.stderr)
                self.assertIn("reset", r.stderr)

    def test_stale_grant_sha_without_backup(self):
        g = iq_grant()
        g["die_runs"][6] = [320, 543]  # v9 incorrectly added 216 to the second track index
        self.g.write_text(json.dumps(g))
        for flag in ["--check", "--write"]:
            r = self.invoke(flag)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("grant sha mismatch", r.stderr)

    def test_invalid_track_partition_without_digest(self):
        for pair in [[320, 543], [320, 327.5], [322, 327]]:
            g = iq_grant()
            del g["sha"]
            g["die_runs"][6] = pair
            self.g.write_text(json.dumps(g))
            r = self.invoke("--check")
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("VERIFY: FAIL", r.stderr)


if __name__ == "__main__":
    unittest.main()

