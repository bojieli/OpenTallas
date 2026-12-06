#!/usr/bin/env python3
"""KW-FIX-45 11-12: KIT_NOT_SELF_CONTAINED classification (owner ruling: a job relying on files outside its folder is a kit failure)."""
import os, sys, unittest, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_wave as kw

class T(unittest.TestCase):
    def test_outside_path(self):
        t = "FileNotFoundError: [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/kw45/src_qc_s27/physical/x/sidecar_pv.json'"
        self.assertEqual(kw.kit_not_self_contained(t), "/srv/opentallas-scratch2/claude/kw45/src_qc_s27/physical/x/sidecar_pv.json")
        cls, why = kw.classify("kit_topology", t)
        self.assertEqual(cls, "FLOW"); self.assertIn("KIT_NOT_SELF_CONTAINED", why)

    def test_own_folder_is_not_flagged(self):
        t = "FileNotFoundError: [Errno 2] No such file or directory: '/srv/o/claude/w/items/slw_x/attempt_3/gen/slw_x/config.mk'"
        self.assertEqual(kw.kit_not_self_contained(t), "")
        cls, why = kw.classify("place", t)
        self.assertNotIn("KIT_NOT_SELF_CONTAINED", why)

    def test_lister(self):
        with tempfile.TemporaryDirectory() as d:
            K = os.path.join(d, "kit"); os.makedirs(K)
            open(os.path.join(K, "config.mk"), "w").write(f"export A = {K}/x.v\nexport B = /srv/opentallas-scratch2/claude/other/y.lef\n")
            r = subprocess.run([sys.executable, "-I", "-c", kw.SELFCONT_PY, K, d], capture_output=True, text=True)
            rows = [l for l in r.stdout.splitlines() if l.startswith("SELFCONT\t")]
            self.assertEqual(len(rows), 1); self.assertTrue(rows[0].endswith("/srv/opentallas-scratch2/claude/other/y.lef"))

    def test_paths_in_comments_are_not_scanned(self):
        with tempfile.TemporaryDirectory() as d:
            K = os.path.join(d, "kit"); os.makedirs(K)
            open(os.path.join(K, "x.tcl"), "w").write(
                "# Landed from X (/srv/opentallas-scratch2/claude/drt0255-proof/tools/pg_pair_cap.tcl, byte-identical)\n"
                "   # indented /srv/a/b/c.tcl\n"
                "set a 1 ;# trailing /srv/a/b/d.tcl\n"
                "source /srv/opentallas-scratch2/claude/other/real.tcl\n")
            r = subprocess.run([sys.executable, "-I", "-c", kw.SELFCONT_PY, K, d], capture_output=True, text=True)
            rows = [l for l in r.stdout.splitlines() if l.startswith("SELFCONT\t")]
            self.assertEqual(len(rows), 1, r.stdout); self.assertTrue(rows[0].endswith("/other/real.tcl"))

    def test_runtime_search_root_is_skipped_but_concrete_tool_is_scanned(self):
        from pathlib import Path
        with tempfile.TemporaryDirectory() as d:
            kit = Path(d) / "kit"
            kit.mkdir()
            runtime = "/srv/opentallas-scratch2/claude/rt"
            helper = f"{runtime}/current/tools/die_plan/odb_short_scan.py"
            (kit / "signoff.py").write_text(f'RT_ROOT = "{runtime}"\nHELPER = "{helper}"\n')
            result = subprocess.run(
                [sys.executable, "-I", "-Werror::DeprecationWarning", "-c", kw.SELFCONT_PY, str(kit), d],
                check=True, capture_output=True, text=True,
            )
            self.assertEqual(result.stdout.splitlines(), [
                f"SELFCONT\tsignoff.py\tOUTSIDE\t{helper}", "SELFCONT_COUNT 1 BAD 0",
            ])

    def test_classification_reports_the_scan_error(self):
        log = (
            "SELFCONT\tkit_resume.py\tIMPOSSIBLE BIGDIR\t/srv/scratch/claude/rt\n"
            "SELFCONT_COUNT 1 BAD 1\n"
            "<string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument"
        )
        cls, why = kw.classify("selfcontained", log)
        self.assertEqual(cls, "FLOW")
        self.assertIn("IMPOSSIBLE BIGDIR", why)
        self.assertNotIn("DeprecationWarning", why)

    def test_copy_in(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            K = os.path.join(d, "kit"); os.makedirs(K)
            ext = os.path.join(d, "outside.lef"); open(ext, "w").write("LEF\n")
            # paths must start with /srv or /home for the scanner: use a fake root under /srv only if it exists; else test the rewrite on a symlinked name
            fake = "/srv/opentallas-scratch2/claude/__ksc_test_" + os.path.basename(d) + ".lef"
            try:
                open(fake, "w").write("LEF\n")
            except OSError:
                self.skipTest("no writable /srv")
            try:
                open(os.path.join(K, "config.mk"), "w").write("export L = %s\nexport M = /srv/nowhere/missing.v\n" % fake)
                r = subprocess.run([sys.executable, "-I", "-c", kw.SELFCONT_PY, K, d, "copy"], capture_output=True, text=True)
                self.assertIn("\tCOPIED\t", r.stdout); self.assertIn("\tMISSING\t", r.stdout); self.assertIn("BAD 1", r.stdout)
                cfg = open(os.path.join(K, "config.mk")).read()
                self.assertNotIn(fake, cfg); self.assertIn(K + "/_ext/", cfg)
            finally:
                os.remove(fake)

if __name__ == "__main__":
    unittest.main()
