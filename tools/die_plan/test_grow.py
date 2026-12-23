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

    def test_extend_keeps_the_decimals_of_six_decimal_windows(self):
        """A base window of 618.787368 shifted by 172.8 must stay 6-decimal exact (791.587368), not 791.5874: the validator
        compares origin + window in the die frame against the peer type's port table, which keeps the 6 decimals."""
        d = tempfile.mkdtemp(); base, out = os.path.join(d, "b.json"), os.path.join(d, "o.json")
        p = plan(False); t = p["partition_types"]["T"]
        t["buses"] = [{"name": "u", "face": "N", "window_um": [618.787368, 675.980351]}]
        t["ft_slots"] = [{"in_face": "S", "in_window_um": [14.123457, 20.5], "out_face": "N", "out_window_um": [30.000001, 31.25]}]
        json.dump(p, open(base, "w"))
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "grow.py"), base, "T", "2.0", "1.0", out, "--mode=extend", "--anchor-x=high", "--anchor-y=low"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        o = json.load(open(out))["partition_types"]["T"]; dx = o["outline_um"][0] - W
        self.assertEqual(o["buses"][0]["window_um"], [round(618.787368 + dx, 6), round(675.980351 + dx, 6)])
        self.assertEqual(o["ft_slots"][0]["in_window_um"], [round(14.123457 + dx, 6), round(20.5 + dx, 6)])
        self.assertEqual(o["ft_slots"][0]["out_window_um"], [round(30.000001 + dx, 6), round(31.25 + dx, 6)])

    def test_translated_sites_and_face_windows_keep_their_decimals(self):
        """sx / sy (extend, clock sites), face_win (anchored) and the 4-decimal floor of rshift: each old round(..,4) /
        a lower floor changes one of these values.  wx is unreachable in extend mode (its callers sit behind a `continue`)."""
        def grow(d, plan_, fx, fy, *opts):
            base, out = os.path.join(d, "b.json"), os.path.join(d, "o.json")
            json.dump(plan_, open(base, "w"))
            r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "grow.py"), base, "T", str(fx), str(fy), out, *opts], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            return json.load(open(out))["partition_types"]["T"]
        d = tempfile.mkdtemp(); p = plan(False)
        p["partition_types"]["T"]["clock"]["tap_um"] = [8.123457, 17.234567]                # 6-decimal x and y
        t = grow(d, p, 2.0, 2.0, "--mode=extend", "--anchor-x=high", "--anchor-y=high")
        self.assertEqual(t["clock"]["tap_um"], [round(8.123457 + 172.8, 6), round(17.234567 + 172.8, 6)])    # sx, sy
        p = plan(False); p["partition_types"]["T"]["outline_um"] = [172.8123, 172.8123]    # shift 172.7877 carries 4 decimals
        p["partition_types"]["T"]["clock"]["tap_um"] = [8.5, 17.5]
        t = grow(d, p, 2.0, 2.0, "--mode=extend", "--anchor-x=high", "--anchor-y=high")
        self.assertEqual(t["clock"]["tap_um"], [181.2877, 190.2877])                          # a floor of 3 decimals gives 181.288
        p = plan(False); p["partition_types"]["T"]["buses"] = [{"name": "u", "face": "N", "window_um": [618.787368, 675.980351]}]
        t = grow(d, p, 2.0, 1.0, "--mode=anchored", "--anchor-x=high", "--anchor-y=low")
        self.assertEqual(t["buses"][0]["window_um"], [round(618.787368 + 172.8, 6), round(675.980351 + 172.8, 6)])   # face_win

    def test_mixed_orientations_are_refused(self):
        d = tempfile.mkdtemp(); base, out = os.path.join(d, "b.json"), os.path.join(d, "o.json")
        p = plan(False); p["partitions"].append({"name": "q", "type": "T", "orient": "MY"}); json.dump(p, open(base, "w"))
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "grow.py"), base, "T", "1.0", "2.0", out, "--mode=extend"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 4)


if __name__ == "__main__":
    unittest.main()
