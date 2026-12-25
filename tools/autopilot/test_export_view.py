"""CORE-VIEWS-1: export_view.py publishes an already-signed run's view with the autopilot's own view_payload."""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import export_view as EV  # noqa: E402
import die_sta_related as DSR  # noqa: E402

LIB = 'library (m) {\n time_unit : "1ps";\n cell (m) {\n  pin (ck) { clock : true; direction : input; }\n }\n}\n'


def c2o_lib(temp, volt, delay, n=10):
    """a Liberty with n clock-to-output arcs of the given delay (what write_timing_model writes), plus the nominal header"""
    arcs = "".join(f' pin (q{i}) {{ direction : output;\n  timing () {{\n   related_pin : "ck";\n   timing_type : rising_edge;\n'
                   f'   cell_rise (t) {{\n    values ("{delay}, {delay}");\n   }}\n  }}\n }}\n' for i in range(n))
    return (f'library (m) {{\n time_unit : "1ps";\n nom_temperature : {temp};\n nom_voltage : {volt};\n cell (m) {{\n'
            f' pin (ck) {{ clock : true; direction : input; }}\n{arcs} }}\n}}\n')


def mk_run(root, freeze_pins_sha=None, kit_libs=True, generated="2099-01-01T00:00:00-07:00", libs=None):
    kit, base = Path(root) / "arch" / "kit", Path(root) / "arch" / "base"
    (kit / "signoff").mkdir(parents=True)
    base.mkdir(parents=True)
    pins = {"pins": [{"name": "a", "x": 0.0, "y": 1.0, "layer": "M5"}, {"name": "ck", "x": 5.0, "y": 0.0, "layer": "M4"}]}
    (kit / "pins.json").write_text(json.dumps(pins))
    fz = dict(module="m", outline_um=[10.0, 8.0], pins_file="cores/m_pins.json")
    if freeze_pins_sha:
        fz["pins_sha256"] = freeze_pins_sha
    (kit / "freeze.json").write_text(json.dumps(fz))
    (kit / "core.json").write_text(json.dumps(dict(module="m", outline_um=[10.0, 8.0])))
    (base / "m.lef").write_text("MACRO m\nEND m\n")
    (base / "6_final.odb").write_text("odb")
    if kit_libs:
        (kit / "views").mkdir()
        for c in ("tt", "ff"):
            (kit / "views" / f"m_{c}.lib").write_text((libs or {}).get(c, LIB))
    else:
        for c in ("tc", "bc"):
            (base / f"m_{c}.lib").write_text((libs or {}).get({"tc": "tt", "bc": "ff"}[c], LIB))
    so = dict(verdict="SIGNED", generated=generated, corners=dict(tt=dict(std_wns_max=12.5), ff=dict(std_wns_min=3.0)))
    (kit / "signoff" / "signoff.json").write_text(json.dumps(so))
    return kit, pins


class TestExportView(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        os.environ["OT_EXPORT_VIEW_SHA_CACHE"] = os.path.join(self.tmp.name, "shacache.json")

    def tearDown(self):
        os.environ.pop("OT_EXPORT_VIEW_SHA_CACHE", None)
        self.tmp.cleanup()

    def test_view_with_pins_provenance_matches_plan_pins(self):
        kit, pins = mk_run(self.tmp.name)
        out = Path(self.tmp.name) / "views"
        res = EV.export(str(kit), str(kit / "signoff" / "signoff.json"), str(out), "qwen_compute")
        self.assertTrue(res["complete"], res["problems"])
        vd = out / "m"
        for f in ("m_tt.lib", "m_ff.lib", "m.lef", "m.core.json", "provenance.json", "gates.json", "pins.json"):
            self.assertTrue((vd / f).is_file(), f)
        prov = json.loads((vd / "provenance.json").read_text())
        self.assertEqual(prov["kit"]["pins_sha256"], EV.sha256(kit / "pins.json"))
        self.assertEqual(prov["kit"]["pins_canon_sha256"], DSR.canon_sha256(DSR.canon_pins(pins, [10.0, 8.0])))
        self.assertIn("signoff.py verdict SIGNED", prov["verdict"])
        self.assertTrue(prov["export"]["odb_not_newer_than_signoff"])
        # the die STA reads it as a pin-matched view: plan pins file = same content, different bytes (key order)
        plan = Path(self.tmp.name) / "plan"
        (plan / "cores").mkdir(parents=True)
        (plan / "cores" / "m_pins.json").write_text(json.dumps(dict(pins=[dict(layer="M5", y=1.0, x=0.0, name="a"),
                                                                       dict(name="ck", x=5.0, y=0.0, layer="M4")])))
        k = prov["kit"]                                  # the meta die_sta_related.core_view_model reads from it
        meta = dict(verdict=prov["verdict"], pins_sha256=k["pins_sha256"], pins_file=k.get("pins_file"),
                    pins_canon_sha256=k["pins_canon_sha256"], outline_um=k["outline_um"], view_dir=str(vd), module="m")
        self.assertEqual(DSR.pins_relation(meta, "cores/m_pins.json", plan, [10.0, 8.0]), ("canonical", None))
        # an exact MY image of the signed set is the same core (signed content verified via the copied pins.json)
        (plan / "cores" / "m_pins_my.json").write_text(json.dumps(dict(pins=[dict(name="a", x=10.0, y=1.0, layer="M5"),
                                                                          dict(name="ck", x=5.0, y=0.0, layer="M4")])))
        self.assertEqual(DSR.pins_relation(meta, "cores/m_pins_my.json", plan, [10.0, 8.0])[0], "mirror:MY")

    def test_freeze_pins_sha_kept_and_orfs_libs_used(self):
        kit, _ = mk_run(self.tmp.name, freeze_pins_sha="ab" * 32, kit_libs=False)
        out = Path(self.tmp.name) / "views"
        res = EV.export(str(kit), str(kit / "signoff" / "signoff.json"), str(out), "s81")
        self.assertTrue(res["complete"], res["problems"])
        prov = json.loads((out / "m" / "provenance.json").read_text())
        self.assertEqual(prov["kit"]["pins_sha256"], "ab" * 32)
        self.assertIn("m_tt.lib", prov["export"]["lib_basis"])
        self.assertEqual((out / "m" / "m_ff.lib").read_text(), LIB)

    def test_upper_case_ff_etm_is_used(self):
        kit, _ = mk_run(self.tmp.name, kit_libs=False)
        bc = next(Path(self.tmp.name).rglob("m_bc.lib"))
        bc.rename(bc.with_name("m_BC.lib"))     # S81 kits write the FF ETM as <mod>_BC.lib
        out = Path(self.tmp.name) / "views"
        res = EV.export(str(kit), str(kit / "signoff" / "signoff.json"), str(out), "s81")
        self.assertTrue(res["complete"], res["problems"])
        self.assertEqual((out / "m" / "m_ff.lib").read_text(), LIB)
        self.assertIn("m_BC.lib", json.loads((out / "m" / "provenance.json").read_text())["export"]["lib_basis"]["m_ff.lib"])

    def _export(self, libs, kit_libs):
        kit, _ = mk_run(self.tmp.name, kit_libs=kit_libs, libs=libs)
        out = Path(self.tmp.name) / "views"
        return EV.export(str(kit), str(kit / "signoff" / "signoff.json"), str(out), "s81"), out

    def _tt_like(self, kit_libs):
        # the bc scene of a two-scene write_timing_model: header 25 C / 0.70 V and clock-to-output 3 ps under TT (a real FF is ~ -90)
        res, out = self._export(dict(tt=c2o_lib(25.0, 0.7, 100), ff=c2o_lib(25.0, 0.7, 97)), kit_libs)
        self.assertFalse(res["complete"])
        self.assertTrue(any("FF library is not an FF library" in p for p in res["problems"]), res["problems"])
        prov = json.loads((out / "m" / "provenance.json").read_text())
        self.assertEqual(prov["export"]["lib_corner"]["status"], "REFUSED")
        self.assertTrue(prov["views_status"].startswith("incomplete"))
        self.assertFalse(json.loads((out / "m" / "gates.json").read_text())["view_complete"])

    def test_tt_like_ff_etm_from_the_two_scene_generator_is_not_published_complete_kit_views(self):
        self._tt_like(True)

    def test_tt_like_ff_etm_from_the_two_scene_generator_is_not_published_complete_orfs_etm(self):
        self._tt_like(False)

    def test_tt_like_ff_with_a_different_header_is_still_refused_by_the_gap(self):
        res, out = self._export(dict(tt=c2o_lib(25.0, 0.7, 100), ff=c2o_lib(0.0, 0.77, 96)), False)
        self.assertFalse(res["complete"])
        self.assertIn("clock-to-output median FF - TT", " ".join(res["problems"]))

    def test_real_ff_etm_is_published_and_the_guard_result_is_recorded(self):
        res, out = self._export(dict(tt=c2o_lib(25.0, 0.7, 100), ff=c2o_lib(0.0, 0.77, 10)), False)
        self.assertTrue(res["complete"], res["problems"])
        prov = json.loads((out / "m" / "provenance.json").read_text())
        self.assertEqual(prov["export"]["lib_corner"]["status"], "OK")
        self.assertEqual(json.loads((out / "m" / "gates.json").read_text())["lib_corner"]["status"], "OK")

    def test_placeholder_libs_without_arcs_are_unchecked_not_refused(self):
        kit, _ = mk_run(self.tmp.name)
        out = Path(self.tmp.name) / "views"
        res = EV.export(str(kit), str(kit / "signoff" / "signoff.json"), str(out), "s81")
        self.assertTrue(res["complete"], res["problems"])
        self.assertEqual(json.loads((out / "m" / "provenance.json").read_text())["export"]["lib_corner"]["status"], "UNCHECKED")

    def test_canonical_superset_coverage_and_legacy_fallback(self):
        cases = [({"superset_vec": {"all_shown": True}}, True),
                 ({"superset_vec": {"all_shown": False}, "all_shown": True}, False),
                 ({"superset_vec": {"all_shown": None}, "all_shown": True}, None),
                 ({"all_shown": True}, True),
                 ({"all_shown": False}, False),
                 ({}, None)]
        kit, _ = mk_run(self.tmp.name)
        lec = kit / "lec.json"
        for i, (fields, expected) in enumerate(cases):
            with self.subTest(fields=fields):
                lec.write_text(json.dumps(dict(verdict="EQUIVALENT", **fields)))
                out = Path(self.tmp.name) / f"coverage_{i}"
                res = EV.export(str(kit), str(kit / "signoff" / "signoff.json"),
                                str(out), "kv", lec=str(lec))
                gates = json.loads((out / "m" / "gates.json").read_text())
                self.assertIs(gates["routed_lec_all_shown"], expected)
                self.assertEqual(gates["routed_lec"], "EQUIVALENT")
                self.assertTrue(res["complete"], res["problems"])

    def test_an_empty_library_file_is_refused(self):
        """QC-REBUILD-3 12-24: 0-byte libs copied by a failed copy were exported with complete True"""
        for corner in ("tt", "ff"):
            with tempfile.TemporaryDirectory() as d:
                kit, _ = mk_run(d)
                (kit / "views" / f"m_{corner}.lib").write_text("")
                res = EV.export(str(kit), str(kit / "signoff" / "signoff.json"), str(Path(d) / "v"), "s81")
                self.assertFalse(res["complete"])
                self.assertTrue(any(f"m_{corner}.lib is empty (0 bytes)" in p for p in res["problems"]), res["problems"])

    def test_an_empty_lef_is_refused_and_a_complete_view_is_unchanged(self):
        with tempfile.TemporaryDirectory() as d:
            kit, _ = mk_run(d)
            (kit.parent / "base" / "m.lef").write_text("")
            res = EV.export(str(kit), str(kit / "signoff" / "signoff.json"), str(Path(d) / "v"), "s81")
            self.assertFalse(res["complete"])
            self.assertTrue(any("m.lef is empty" in p for p in res["problems"]), res["problems"])
        with tempfile.TemporaryDirectory() as d:
            kit, _ = mk_run(d)
            res = EV.export(str(kit), str(kit / "signoff" / "signoff.json"), str(Path(d) / "v"), "s81")
            self.assertFalse(any("empty" in p for p in res["problems"]))

    def test_stale_signoff_record_is_incomplete(self):
        kit, _ = mk_run(self.tmp.name, generated="2000-01-01T00:00:00-07:00")
        res = EV.export(str(kit), str(kit / "signoff" / "signoff.json"), str(Path(self.tmp.name) / "v"), "s81")
        self.assertFalse(res["complete"])
        self.assertTrue(any("newer than signoff" in p for p in res["problems"]))
        prov = json.loads((Path(self.tmp.name) / "v" / "m" / "provenance.json").read_text())
        self.assertTrue(prov["views_status"].startswith("incomplete"))

    def _zst_only(self, kit):
        base = kit.parent / "base"
        (base / "6_final.odb").rename(base / "6_final.odb.zst")

    def test_zst_only_unit_still_gets_the_stale_signoff_check(self):               # TOOLFIX 12-24: was silently skipped (odb_not_newer_than_signoff null)
        kit, _ = mk_run(self.tmp.name)
        self._zst_only(kit)
        res = EV.export(str(kit), str(kit / "signoff" / "signoff.json"), str(Path(self.tmp.name) / "v"), "s81")
        self.assertTrue(res["complete"], res["problems"])
        prov = json.loads((Path(self.tmp.name) / "v" / "m" / "provenance.json").read_text())
        self.assertIs(prov["export"]["odb_not_newer_than_signoff"], True)
        self.assertTrue(prov["export"]["odb"].endswith("6_final.odb.zst"))
        kit2, _ = mk_run(self.tmp.name + "/b", generated="2000-01-01T00:00:00-07:00")
        self._zst_only(kit2)
        res = EV.export(str(kit2), str(kit2 / "signoff" / "signoff.json"), str(Path(self.tmp.name) / "v2"), "s81")
        self.assertFalse(res["complete"])
        self.assertTrue(any("6_final.odb.zst is newer than signoff" in p for p in res["problems"]), res["problems"])

    def test_an_unchecked_freshness_is_a_visible_problem_not_a_silent_null(self):
        kit, _ = mk_run(self.tmp.name)
        (kit.parent / "base" / "6_final.odb").unlink()                            # neither name
        res = EV.export(str(kit), str(kit / "signoff" / "signoff.json"), str(Path(self.tmp.name) / "v"), "s81")
        self.assertFalse(res["complete"])
        self.assertTrue(any(p.startswith("NOT CHECKED: stale sign-off check") for p in res["problems"]), res["problems"])

    def _exp(self, kit, tag):
        return EV.export(str(kit), str(kit / "signoff" / "signoff.json"), str(Path(self.tmp.name) / tag), "s81")

    def test_the_mtime_bound_is_gen_plus_60_on_both_sides_for_plain_and_zst(self):
        gen = EV.parse_time("2099-01-01T00:00:00-07:00")
        for zst in (False, True):
            for off, stale in ((60, False), (61, True), (-3600, False)):
                kit, _ = mk_run(self.tmp.name + "/%s_%d" % (zst, off))
                if zst:
                    self._zst_only(kit)
                odb = kit.parent / "base" / ("6_final.odb.zst" if zst else "6_final.odb")
                os.utime(odb, (gen + off, gen + off))
                res = self._exp(kit, "v%s%d" % (zst, off))
                self.assertEqual(any("newer than signoff" in p for p in res["problems"]), stale, (zst, off, res["problems"]))

    def test_no_generated_time_is_not_checked_not_fresh(self):
        kit, _ = mk_run(self.tmp.name)
        doc = json.loads((kit / "signoff" / "signoff.json").read_text()); del doc["generated"]
        (kit / "signoff" / "signoff.json").write_text(json.dumps(doc))
        res = self._exp(kit, "v")
        self.assertTrue(any(p.startswith("NOT CHECKED") for p in res["problems"]), res["problems"])
        prov = json.loads((Path(self.tmp.name) / "v" / "m" / "provenance.json").read_text())
        self.assertIsNone(prov["export"]["odb_not_newer_than_signoff"])

    def _with_sha(self, kit, sha):
        f = kit / "signoff" / "signoff.json"
        doc = json.loads(f.read_text()); doc["inputs"] = {"odb_sha256": sha}; f.write_text(json.dumps(doc))

    def test_the_record_sha_decides_over_the_mtime_for_plain_and_zst(self):
        import hashlib, subprocess
        gen = EV.parse_time("2000-01-01T00:00:00-07:00")        # mtime (now) is far newer than generated: the mtime rule alone would say stale
        good = hashlib.sha256(b"odb").hexdigest()
        for zst in (False, True):
            for sha, stale in ((good, False), ("0" * 64, True)):
                kit, _ = mk_run(self.tmp.name + "/%s%s" % (zst, sha[:2]), generated="2000-01-01T00:00:00-07:00")
                if zst:
                    odb = kit.parent / "base" / "6_final.odb"
                    odb.with_name("6_final.odb.zst").write_bytes(subprocess.run(["zstd", "-q", "-c"], input=b"odb", capture_output=True).stdout); odb.unlink()
                self._with_sha(kit, sha)
                res = self._exp(kit, "v%s%s" % (zst, sha[:2]))
                self.assertEqual(any("content sha256" in p for p in res["problems"]), stale, (zst, sha[:2], res["problems"]))
                self.assertFalse(any("newer than signoff" in p for p in res["problems"]))
                prov = json.loads((Path(self.tmp.name) / ("v%s%s" % (zst, sha[:2])) / "m" / "provenance.json").read_text())
                self.assertEqual(prov["export"]["odb_not_newer_than_signoff"], not stale)

    def test_record_sha_matching_rules(self):
        import hashlib
        good = hashlib.sha256(b"odb").hexdigest()
        def stale(sha, key="inputs"):
            kit, _ = mk_run(self.tmp.name + "/" + str(abs(hash((sha, key)))), generated="2000-01-01T00:00:00-07:00")
            f = kit / "signoff" / "signoff.json"; doc = json.loads(f.read_text())
            if key == "inputs":
                doc["inputs"] = {"odb_sha256": sha}
            else:
                doc[key] = sha
            f.write_text(json.dumps(doc))
            res = self._exp(kit, "m" + str(abs(hash((sha, key)))))
            prov = json.loads((Path(self.tmp.name) / ("m" + str(abs(hash((sha, key))))) / "m" / "provenance.json").read_text())
            return res, prov["export"]
        res, ex = stale(good)
        self.assertFalse(any("content sha256" in p for p in res["problems"])); self.assertIn("sha256 of the database content", ex["odb_freshness_basis"])
        r_ = stale(good.upper())[0]["problems"]; self.assertFalse(any("content sha256" in p or "newer than signoff" in p for p in r_), r_)      # an upper-case record name matches
        r_ = stale(good, "odb_sha256")[0]["problems"]; self.assertFalse(any("content sha256" in p or "newer than signoff" in p for p in r_), r_)   # the top-level key decides (not the stale mtime)
        r_ = stale(good[:12])[0]["problems"]; self.assertFalse(any("content sha256" in p or "newer than signoff" in p for p in r_), r_)          # 12 digits: accepted
        res, ex = stale(good[:11])                                                                      # 11 digits: no sha basis, falls back to the (stale) mtime
        self.assertTrue(any("newer than signoff" in p for p in res["problems"])); self.assertIn("mtime", ex["odb_freshness_basis"])
        r_ = stale(good + "ab")[0]["problems"]; self.assertFalse(any("content sha256" in p or "newer than signoff" in p for p in r_), r_)        # a record longer than the hash: the hash is its prefix
        self.assertTrue(any("content sha256" in p for p in stale(good[:11] + ("0" if good[11] != "0" else "1"))[0]["problems"]))

    def test_the_database_sha_is_computed_once_per_file_and_recomputed_when_it_changes(self):
        import hashlib
        f = Path(self.tmp.name) / "6_final.odb"; f.write_bytes(b"odb")
        calls = []
        orig = EV.sha256
        EV.sha256 = lambda p: calls.append(str(p)) or orig(p)
        try:
            a = EV.db_sha256(f); b = EV.db_sha256(f)
            self.assertEqual((a, b, len(calls)), (hashlib.sha256(b"odb").hexdigest(),) * 2 + (1,))          # second call: cache hit
            f.write_bytes(b"odb2"); self.assertEqual(EV.db_sha256(f), hashlib.sha256(b"odb2").hexdigest())   # size changed: miss
            self.assertEqual(len(calls), 2)
            st = f.stat(); os.utime(f, ns=(st.st_atime_ns, st.st_mtime_ns + 5)); EV.db_sha256(f)             # mtime changed: miss
            self.assertEqual(len(calls), 3)
            g = Path(self.tmp.name) / "other.odb"; g.write_bytes(b"odb2"); os.utime(g, ns=(st.st_atime_ns, f.stat().st_mtime_ns))
            EV.db_sha256(g); self.assertEqual(len(calls), 4)                                                    # another path/inode: miss
            Path(os.environ["OT_EXPORT_VIEW_SHA_CACHE"]).write_text("not json"); EV.db_sha256(f)                # a corrupt cache is ignored
            self.assertEqual(len(calls), 5)
        finally:
            EV.sha256 = orig

    def test_a_second_export_of_the_same_unit_does_not_hash_the_plain_database_again(self):
        import hashlib
        kit, _ = mk_run(self.tmp.name, generated="2000-01-01T00:00:00-07:00")
        self._with_sha(kit, hashlib.sha256(b"odb").hexdigest())
        calls = []; orig = EV.sha256
        EV.sha256 = lambda p: calls.append(str(p)) or orig(p)
        try:
            self._exp(kit, "e1"); self._exp(kit, "e2")
        finally:
            EV.sha256 = orig
        self.assertEqual([c for c in calls if c.endswith("6_final.odb")], [str(kit.parent / "base" / "6_final.odb")])

    def test_a_broken_zst_with_a_record_sha_raises(self):
        kit, _ = mk_run(self.tmp.name)
        base = kit.parent / "base"; (base / "6_final.odb").unlink(); (base / "6_final.odb.zst").write_bytes(b"junk")
        with self.assertRaises(OSError):
            EV.zst_sha256(base / "6_final.odb.zst")


class TestClosedView(unittest.TestCase):
    """KITPACK-CLOSE-1115 (COORD r221 F1): an exported view is closed; deleting the build dir changes nothing."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.tmp.cleanup()

    def _landing_kit(self, root):
        kit, _ = mk_run(root)
        (kit / "face_guard.json").write_text(json.dumps(dict(top="m", verdict="PASS", land_mux_bits=2,
                                                             netlist=str(kit / "netlist.v"))))
        (kit / "face_guard.py").write_text("# frozen face tool\n")
        (kit / "land_slots.json").write_text(json.dumps(dict(schema="land_slots/3", buses=dict(d=dict(D=4, form="hold_mux")))))
        (kit / "netlist.v").write_text("module m(); endmodule\n")
        return kit

    def test_view_carries_signoff_and_landing_evidence_after_kit_is_deleted(self):
        import shutil
        kit = self._landing_kit(self.tmp.name)
        out = Path(self.tmp.name) / "views"
        res = EV.export(str(kit), str(kit / "signoff" / "signoff.json"), str(out), "qwen_compute")
        self.assertTrue(res["complete"], res["problems"])
        vd = out / "m"
        shutil.rmtree(Path(self.tmp.name) / "arch")              # the lane's build dir is gone
        self.assertEqual(EV.sha256(vd / "signoff.json"), json.loads((vd / "provenance.json").read_text())["export"]["signoff_sha256"])
        ev = vd / "landing_evidence"
        man = json.loads((ev / "manifest.json").read_text())
        self.assertEqual((man["master"], man["D"], man["width"]), ("m", 4, 2))
        for name, sha in man["sha256"].items():                   # every receipt file is inside the view and hashes right
            self.assertEqual(EV.sha256(ev / name), sha, name)
        for name in ("provenance.json", "signoff.json", "face_guard.json", "face_guard_source.py", "land_slots.json", "netlist.v"):
            self.assertTrue((ev / name).is_file(), name)

    def test_non_landing_kit_still_gets_signoff_copy(self):
        kit, _ = mk_run(self.tmp.name)
        out = Path(self.tmp.name) / "views"
        res = EV.export(str(kit), str(kit / "signoff" / "signoff.json"), str(out), "s81")
        self.assertTrue((out / "m" / "signoff.json").is_file())
        self.assertFalse((out / "m" / "landing_evidence").exists())
        self.assertTrue(res["complete"])

    def test_landing_kit_missing_receipt_file_is_not_a_complete_view(self):
        kit = self._landing_kit(self.tmp.name)
        (kit / "netlist.v").unlink()
        out = Path(self.tmp.name) / "views"
        res = EV.export(str(kit), str(kit / "signoff" / "signoff.json"), str(out), "qwen_compute")
        self.assertFalse(res["complete"])
        self.assertTrue(any(p.startswith("VIEW_NOT_CLOSED") for p in res["problems"]), res["problems"])

    def _emit_unclosed(self):
        import hard_landing as HL
        v = Path(self.tmp.name) / "view"
        v.mkdir(exist_ok=True)
        (v / "m.lef").write_text("x")
        (v / "m_tt.lib").write_text("x")
        t = dict(hard_cores=[dict(inst="u_cland_a", module="m", lef=str(v / "m.lef"), lib=str(v / "m_tt.lib"),
                                  param_wrap=dict(base="ot_dp_clk_landing", params=dict(W=2)))])
        land = dict(buses=dict(a=dict(D=4, form="hold_mux")))
        return HL, t, land

    def test_emit_strict_refuses_a_view_without_landing_evidence(self):
        HL, t, land = self._emit_unclosed()
        os.environ["OT_VIEW_CLOSED_MODE"] = "strict"
        try:
            with self.assertRaisesRegex(ValueError, "VIEW_NOT_CLOSED"):
                HL.emit(t, land, Path(self.tmp.name) / "kit", self.tmp.name)
        finally:
            del os.environ["OT_VIEW_CLOSED_MODE"]

    def test_emit_default_is_warn_and_does_not_block(self):
        HL, t, land = self._emit_unclosed()
        self.assertEqual(HL.VIEW_CLOSED_MODE, "warn")
        seen = []
        orig = HL.capture
        HL.capture = lambda *a, **k: seen.append(a) or (_ for _ in ()).throw(RuntimeError("legacy capture reached"))
        try:
            with self.assertRaisesRegex(RuntimeError, "legacy capture reached"):   # the old path ran, no VIEW_NOT_CLOSED refusal
                HL.emit(t, land, Path(self.tmp.name) / "kit", self.tmp.name)
        finally:
            HL.capture = orig
        self.assertEqual(len(seen), 1)

if __name__ == "__main__":
    unittest.main()
