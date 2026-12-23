"""grow.py v5: extend growth translates a type's coordinates; a sink_bins_file gets a shifted copy (KV pv_v1n: taps moved, bins stayed)."""
import hashlib, json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 172.8, 172.8


def plan(bins=True):
    clock = {"tap_um": [8.64, 17.28], "sink_sites_um": [[8.64, 17.28, 1.0]], "taps": [{"name": "clk", "xy": [8.64, 17.28]}]}
    if bins: clock["sink_bins_file"] = "bins.json"
    return {"partitions": [{"name": "p", "type": "T", "orient": "R0"}],
            "partition_types": {"T": {"outline_um": [W, H], "clock": clock, "hard_cores": [], "buses": [], "ft_slots": [], "contents": []}}}


def run(d, *opts, bins=True):
    base, out = os.path.join(d, "base.json"), os.path.join(d, "out.json")
    json.dump(plan(bins), open(base, "w"))
    json.dump({"bin_um": 8.64, "bins": [[8.64, 17.28, 3], [86.4, 86.4, 1]]}, open(os.path.join(d, "bins.json"), "w"))
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "grow.py"), base, "T", "1.0", "2.0", out, *opts], capture_output=True, text=True)
    return r, (json.load(open(out)) if os.path.exists(out) else None)


class Grow(unittest.TestCase):
    def test_extend_high_translates_coordinates_and_shifts_the_bins_copy(self):
        d = tempfile.mkdtemp(); r, o = run(d, "--mode=extend", "--anchor-x=low", "--anchor-y=high")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        t = o["partition_types"]["T"]; self.assertEqual(t["outline_um"], [172.8, 345.6])
        self.assertEqual(t["clock"]["tap_um"], [8.64, 17.28 + 172.8]); self.assertEqual(t["clock"]["sink_sites_um"][0][:2], [8.64, 17.28 + 172.8])
        name = t["clock"]["sink_bins_file"]; self.assertNotEqual(name, "bins.json"); self.assertIn(".moved_", name)
        data = open(os.path.join(d, name), "rb").read()
        self.assertIn(hashlib.sha256(data).hexdigest()[:12], name)                       # the file name carries its own sha
        b = json.loads(data); self.assertEqual(b["bin_um"], 8.64)
        for got, want in zip(b["bins"], [[8.64, 17.28 + 172.8, 3], [86.4, 86.4 + 172.8, 1]]):
            self.assertAlmostEqual(got[0], want[0], 5); self.assertAlmostEqual(got[1], want[1], 5); self.assertEqual(got[2], want[2])
        self.assertEqual(json.load(open(os.path.join(d, "bins.json")))["bins"][0], [8.64, 17.28, 3])   # the original stays untouched

    def test_extend_low_needs_no_copy(self):
        d = tempfile.mkdtemp(); r, o = run(d, "--mode=extend", "--anchor-x=low", "--anchor-y=low")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(o["partition_types"]["T"]["clock"]["sink_bins_file"], "bins.json"); self.assertEqual(o["partition_types"]["T"]["clock"]["tap_um"], [8.64, 17.28])

    def test_stretch_mode_with_a_bins_file_fails(self):
        d = tempfile.mkdtemp(); r, _ = run(d, "--mode=stretch")
        self.assertEqual(r.returncode, 3); self.assertIn("sink_bins_file", r.stdout)

    def test_unreadable_bins_file_fails_in_extend(self):
        d = tempfile.mkdtemp(); base, out = os.path.join(d, "b.json"), os.path.join(d, "o.json")
        json.dump(plan(True), open(base, "w"))                                              # no bins.json written
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "grow.py"), base, "T", "1.0", "2.0", out, "--mode=extend", "--anchor-y=high"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 3); self.assertIn("readable-file", r.stdout)

    def test_type_without_bins_file_is_unaffected(self):
        d = tempfile.mkdtemp(); r, o = run(d, "--mode=extend", "--anchor-y=high", bins=False)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr); self.assertNotIn("sink_bins_file", o["partition_types"]["T"]["clock"])
        self.assertEqual(os.listdir(d).count("bins.json"), 1)

    def test_mixed_orientations_are_refused(self):
        d = tempfile.mkdtemp(); base, out = os.path.join(d, "b.json"), os.path.join(d, "o.json")
        p = plan(False); p["partitions"].append({"name": "q", "type": "T", "orient": "MY"}); json.dump(p, open(base, "w"))
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "grow.py"), base, "T", "1.0", "2.0", out, "--mode=extend"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 4)


if __name__ == "__main__":
    unittest.main()
