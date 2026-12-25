"""Tests of the three-pass DRC tool (bin/passes_verdict.py completeness, bin/drc_passes*.sh file handling). No OpenROAD needed:
the reports are synthetic, drc_passes*.sh run against stub chk.sh / orpy.sh / passes_verdict.py in a temporary copy of the tree."""
import hashlib, json, os, shutil, stat, subprocess, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); BIN = os.path.join(HERE, "..", "bin"); VERDICT = os.path.join(BIN, "passes_verdict.py")
LOG = "\n".join(["[INFO DRT-0033] M2 shape region query size = 5.", "[INFO DRT-0033] M3 shape region query size = 7.",
                 "[INFO DRT-0176] GCELLGRID X %d DO 515 STEP 570 ;", "[INFO DRT-0177] GCELLGRID Y %d DO 272 STEP 570 ;", ""])
def entry(box, layer="M2", rule="Metal Spacing"):  # box in nm
    x1, y1, x2, y2 = (v / 1000.0 for v in box)
    return "violation type: %s\n\tsrcs: net:a net:b\n\tbbox = (%.3f, %.3f) - (%.3f, %.3f) on Layer %s\n" % (rule, x1, y1, x2, y2, layer)
def mkpass(d, origin, boxes, rc=0, md5=True, markers=None, legacy=False, own="auto"):
    os.makedirs(d); rpt = "".join(entry(b) for b in boxes)
    open(d + "/c.rpt", "w").write(rpt); open(d + "/check.log", "w").write(LOG.replace("%d", str(origin)))
    n = len(boxes) if markers is None else markers
    line = "rc=%d markers=%d sha=abc threads=8 peak=1GiB" % (rc, n)
    if legacy: own = None
    if own == "auto": own = n if markers is None else len(boxes)
    if own is not None: line += " own=%d" % own
    if md5 and not legacy: line += " rpt_md5=" + hashlib.md5(rpt.encode()).hexdigest()
    open(d + "/done.txt", "w").write(line + "\n")
def verdict(root, passes, flag=()):
    r = subprocess.run([sys.executable, VERDICT] + list(flag) + [root + "/v.tsv"] + [root + "/" + p for p in passes], capture_output=True, text=True)
    rows = [l.split("\t") for l in open(root + "/v.tsv")][1:] if os.path.exists(root + "/v.tsv") else []
    return r.returncode, r.stdout, {(x[1]) for x in rows if x[0] == "1"}, rows
ART = (1985, 1000, 2005, 1020)    # on a load-box line of pass 1 (x = 1990/2000), far from every line of passes 2 and 3
REAL = (500, 1000, 520, 1020)     # far from the lines of all three passes
class Complete(unittest.TestCase):
    def setUp(self): self.t = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.t)
    def three(self, p1, p2, p3, **kw):
        mkpass(self.t + "/p1", 0, p1, **kw); mkpass(self.t + "/p2", 1995, p2, **kw); mkpass(self.t + "/p3", 997, p3, **kw)
        return verdict(self.t, ["p1", "p2", "p3"])
    def test_artefact_only_on_complete_passes(self):
        rc, out, v, _ = self.three([ART, REAL], [REAL], [REAL]); self.assertEqual(rc, 1); self.assertEqual(v, {"ARTEFACT", "REAL"})
    def test_planted_error_on_the_line_is_real_when_all_passes_report_it(self):
        rc, out, v, rows = self.three([ART, REAL], [ART, REAL], [ART, REAL]); self.assertEqual(rc, 1); self.assertNotIn("ARTEFACT", v)
    def test_cut_pass_after_done_txt_is_refused(self):  # the dangerous direction: an entry lost from the clear pass would make a planted error an ARTEFACT
        mkpass(self.t + "/p1", 0, [ART, REAL]); mkpass(self.t + "/p2", 1995, [ART, REAL]); mkpass(self.t + "/p3", 997, [ART, REAL])
        r = open(self.t + "/p2/c.rpt").read(); open(self.t + "/p2/c.rpt", "w").write(r[:r.index("violation type:", 5)])   # drop the 2nd entry only
        rc, out, v, _ = verdict(self.t, ["p1", "p2", "p3"]); self.assertEqual(rc, 3); self.assertIn("markers=2", out); self.assertEqual(v, set())
    def test_cut_report_with_md5_only_changed_is_refused(self):
        mkpass(self.t + "/p1", 0, [ART, REAL]); mkpass(self.t + "/p2", 1995, [ART, REAL])
        d = open(self.t + "/p2/done.txt").read().replace("markers=2", "markers=1"); open(self.t + "/p2/done.txt", "w").write(d)  # count fixed up, md5 not
        r = open(self.t + "/p2/c.rpt").read(); open(self.t + "/p2/c.rpt", "w").write(r[:r.index("violation type:", 5)])
        rc, out, _, _ = verdict(self.t, ["p1", "p2"]); self.assertEqual(rc, 3); self.assertIn("md5", out)
    def test_last_entry_cut_is_refused(self):
        mkpass(self.t + "/p1", 0, [REAL]); mkpass(self.t + "/p2", 1995, [REAL, ART])
        r = open(self.t + "/p2/c.rpt").read().rstrip("\n"); rpt = r[:r.rindex("\n")] ; open(self.t + "/p2/c.rpt", "w").write(rpt)  # last entry loses its bbox line
        h = hashlib.md5(rpt.encode()).hexdigest(); open(self.t + "/p2/done.txt", "w").write("rc=0 markers=2 sha=abc rpt_md5=%s\n" % h)
        rc, out, _, _ = verdict(self.t, ["p1", "p2"]); self.assertEqual(rc, 3); self.assertIn("cut", out)
    def test_killed_pass_rc_137_is_refused(self):
        mkpass(self.t + "/p1", 0, [REAL]); mkpass(self.t + "/p2", 1995, [REAL], rc=137)
        rc, out, _, _ = verdict(self.t, ["p1", "p2"]); self.assertEqual(rc, 3); self.assertIn("rc=137", out)
    def test_missing_done_txt_is_refused(self):  # a run killed before it wrote done.txt (chk.sh removes the old one at its start)
        mkpass(self.t + "/p1", 0, [REAL]); mkpass(self.t + "/p2", 1995, [REAL]); os.remove(self.t + "/p2/done.txt")
        rc, out, _, _ = verdict(self.t, ["p1", "p2"]); self.assertEqual(rc, 3)
    def test_empty_report_with_entries_expected_is_refused(self):
        mkpass(self.t + "/p1", 0, [REAL, ART]); mkpass(self.t + "/p2", 1995, [REAL, ART]); open(self.t + "/p2/c.rpt", "w").write("")
        rc, out, _, _ = verdict(self.t, ["p1", "p2"]); self.assertEqual(rc, 3)
    def test_old_done_txt_without_md5_refused_unless_legacy(self):
        mkpass(self.t + "/p1", 0, [REAL], legacy=True); mkpass(self.t + "/p2", 1995, [REAL], legacy=True)
        rc, out, _, _ = verdict(self.t, ["p1", "p2"]); self.assertEqual(rc, 3); self.assertIn("rpt_md5", out)
        rc, out, v, _ = verdict(self.t, ["p1", "p2"], ["--legacy-done"]); self.assertEqual(rc, 1); self.assertEqual(v, {"REAL"})
    def test_legacy_still_checks_the_marker_count(self):
        mkpass(self.t + "/p1", 0, [REAL], legacy=True); mkpass(self.t + "/p2", 1995, [REAL, ART], legacy=True, markers=1)
        rc, out, _, _ = verdict(self.t, ["p1", "p2"], ["--legacy-done"]); self.assertEqual(rc, 3)
    def test_checker_own_count_must_equal_entries(self):  # independent of c.rpt: count the tool itself held in memory
        mkpass(self.t + "/p1", 0, [REAL, ART], own=2); mkpass(self.t + "/p2", 1995, [REAL, ART], own=3)
        rc, out, _, _ = verdict(self.t, ["p1", "p2"]); self.assertEqual(rc, 3); self.assertIn("own count is 3", out)
    def test_checker_own_count_equal_is_accepted_and_required(self):
        mkpass(self.t + "/p1", 0, [REAL, ART], own=2); mkpass(self.t + "/p2", 1995, [REAL, ART], own=2)
        self.assertEqual(verdict(self.t, ["p1", "p2"])[0], 1)
        shutil.rmtree(self.t + "/p2"); mkpass(self.t + "/p2", 1995, [REAL, ART], own=None)
        rc, out, _, _ = verdict(self.t, ["p1", "p2"]); self.assertEqual(rc, 3); self.assertIn("no own=", out)
    def test_own_count_catches_a_report_cut_before_md5_was_taken(self):  # c.rpt cut by a full disk, done.txt and md5 written from the cut file
        mkpass(self.t + "/p1", 0, [REAL, ART], own=2); mkpass(self.t + "/p2", 1995, [REAL, ART], own=2)
        mkpass(self.t + "/p2c", 1995, [REAL], own=2)   # file has 1 entry, done.txt/md5 consistent with it, the tool counted 2
        rc, out, _, _ = verdict(self.t, ["p1", "p2c"]); self.assertEqual(rc, 3)
    def test_own_count_minus_one_is_refused_also_for_an_empty_report(self):  # real runs: a clean database gives own=0 (category DRC with 0 markers), never -1
        for boxes in ([REAL], []):
            for p in ("p1", "p2"): shutil.rmtree(self.t + "/" + p, ignore_errors=True)
            mkpass(self.t + "/p1", 0, boxes, own=-1); mkpass(self.t + "/p2", 1995, boxes, own=-1)
            rc, out, _, _ = verdict(self.t, ["p1", "p2"]); self.assertEqual(rc, 3); self.assertIn("no marker category", out)
    def test_own_zero_with_empty_report_is_fine(self):
        mkpass(self.t + "/p1", 0, [], own=0); mkpass(self.t + "/p2", 1995, [], own=0); self.assertEqual(verdict(self.t, ["p1", "p2"])[0], 0)
    def test_report_truncated_at_an_entry_border_with_rc0_is_refused(self):  # reviewer's attack 1: writer stops, chk.sh counts what is there
        mkpass(self.t + "/p1", 0, [ART, REAL, REAL], own=3); mkpass(self.t + "/p2", 1995, [REAL], own=3)   # file has 1 entry; done.txt/md5 consistent with the file; the tool counted 3
        rc, out, v, _ = verdict(self.t, ["p1", "p2"]); self.assertEqual(rc, 3); self.assertEqual(v, set())
    def test_border_cut_without_independent_count_never_gives_artefact(self):
        mkpass(self.t + "/p1", 0, [ART, REAL], own=None); mkpass(self.t + "/p2", 1995, [REAL], own=None)
        rc, out, v, _ = verdict(self.t, ["p1", "p2"]); self.assertEqual(rc, 3); self.assertNotIn("ARTEFACT", v)
        rc, out, v, _ = verdict(self.t, ["p1", "p2"], ["--legacy-done"]); self.assertEqual(rc, 3); self.assertIn("not proven", out)
    def test_empty_clear_pass_cannot_dismiss_anything(self):  # reviewer's attack 2: p2 empty, rc=0, own=-1 (no category) or missing
        for own in (-1, None):
            for p in ("p1", "p2"): shutil.rmtree(self.t + "/" + p, ignore_errors=True)
            mkpass(self.t + "/p1", 0, [ART], own=1); mkpass(self.t + "/p2", 1995, [], own=own)
            rc, out, v, _ = verdict(self.t, ["p1", "p2"]); self.assertEqual(rc, 3, own); self.assertNotIn("ARTEFACT", v)
    def test_legacy_without_artefact_still_judges(self):
        mkpass(self.t + "/p1", 0, [REAL], legacy=True); mkpass(self.t + "/p2", 1995, [REAL], legacy=True)
        rc, out, v, _ = verdict(self.t, ["p1", "p2"], ["--legacy-done"]); self.assertEqual((rc, v), (1, {"REAL"}))
    def test_disk_full_trace_in_the_log_is_refused(self):
        mkpass(self.t + "/p1", 0, [REAL]); mkpass(self.t + "/p2", 1995, [REAL]); open(self.t + "/p2/check.log", "a").write("[ERROR] No space left on device\n")
        rc, out, _, _ = verdict(self.t, ["p1", "p2"]); self.assertEqual(rc, 3); self.assertIn("disk-full", out)
    def test_zero_marker_pass_is_fine(self):
        mkpass(self.t + "/p1", 0, []); mkpass(self.t + "/p2", 1995, [])
        rc, out, _, _ = verdict(self.t, ["p1", "p2"]); self.assertEqual(rc, 0)

STUB_CHK = r'''#!/bin/bash
# stub chk.sh ODB OUTDIR T M : like the real one (removes the old files first, writes done.txt with rpt_md5); STUB_RC=<rc> makes the run "die"
D=$2; mkdir -p $D; rm -f $D/c.rpt $D/done.txt $D/check.log
echo "chk $D" >> $(dirname $0)/calls.log
echo "verdict.json present when $D ran: $([ -e $(dirname $D)/verdict.json ] || [ -e $(dirname $(dirname $D))/verdict.json ] && echo yes || echo no)" >> $(dirname $0)/calls.log
printf '[INFO DRT-0176] GCELLGRID X 0 DO 515 STEP 570 ;\n[INFO DRT-0177] GCELLGRID Y 0 DO 272 STEP 570 ;\n' > $D/check.log
: > $D/c.rpt
rc=0; [ -n "${STUB_FAIL:-}" ] && case "$D" in *$STUB_FAIL*) rc=137;; esac
echo "rc=$rc markers=0 sha=$(sha256sum $1 | cut -c1-12) threads=$3 peak= image= own=0 rpt_md5=$(md5sum < $D/c.rpt | cut -c1-32)" > $D/done.txt
'''
STUB_ORPY = '#!/bin/bash\necho "orpy $3" >> $(dirname $0)/calls.log; mkdir -p $3; : > $3/g.odb\n'
STUB_VERDICT = r'''#!/usr/bin/env python3
import sys, json, os
FL = [a for a in sys.argv if a.startswith("--")]; sys.argv = [a for a in sys.argv if not a.startswith("--")]
out = sys.argv[1]; n = len(sys.argv) - 2; calls = open(os.path.dirname(os.path.abspath(__file__)) + "/calls.log", "a"); calls.write("verdict %d passes %s\n" % (n, " ".join(FL)))
open(out, "w").write("first_pass\tverdict\n")
und = 1 if (n == 2 and os.environ.get("STUB_UNDECIDED")) else 0
print(json.dumps({"pass1_real": 0, "pass1_undecided": und, "anomaly": 0, "markers": [0] * n}))
sys.exit(3 if os.environ.get("STUB_V3") else 1 if und else 0)
'''
class Drivers(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.t); self.b = self.t + "/bin"; os.makedirs(self.b)
        self.db = self.t + "/x.odb"; open(self.db, "w").write("db")
        for n, txt in (("chk.sh", STUB_CHK), ("orpy.sh", STUB_ORPY), ("passes_verdict.py", STUB_VERDICT)):
            open(self.b + "/" + n, "w").write(txt); os.chmod(self.b + "/" + n, 0o755)
        for n in ("drc_passes.sh", "drc_passes_seeded.sh"): shutil.copy(BIN + "/" + n, self.b + "/" + n)
        self.out = self.t + "/out"
    def run_(self, script, threads="2", **env):
        e = dict(os.environ); e.update(env); open(self.b + "/calls.log", "w").close()
        r = subprocess.run(["bash", self.b + "/" + script, self.db, self.out, threads, "4"], capture_output=True, text=True, env=e)
        return r.returncode, r.stdout, open(self.b + "/calls.log").read()
    def stale(self):
        os.makedirs(self.out, exist_ok=True)
        for n in ("verdict.json", "verdict.tsv", "verdict.partial.json"): open(self.out + "/" + n, "w").write("STALE")
    def test_missing_or_empty_database_is_refused_before_anything_runs(self):  # empty mount (rc=125 in a container) must never look like a run
        for s in ("drc_passes.sh", "drc_passes_seeded.sh"):
            self.stale()
            for bad in ("", self.t + "/nothere.odb"):
                r = subprocess.run(["bash", self.b + "/" + s, bad, self.out, "2", "4"], capture_output=True, text=True); self.assertEqual(r.returncode, 66)
                self.assertEqual([n for n in os.listdir(self.out) if n.startswith("verdict")], [])
            open(self.db, "w").close(); rc, out, calls = self.run_(s); self.assertEqual(rc, 66); self.assertEqual(calls, "")
            open(self.db, "w").write("db")
    def test_expect_sha_mismatch_is_refused_and_match_runs(self):
        import hashlib
        h = hashlib.sha256(b"db").hexdigest()
        for s in ("drc_passes.sh", "drc_passes_seeded.sh"):
            rc, _, calls = self.run_(s, EXPECT_SHA="0000"); self.assertEqual(rc, 67); self.assertEqual(calls, "")
            rc, _, _ = self.run_(s, EXPECT_SHA=h[:12]); self.assertEqual(rc, 0)
    def test_expect_sha_shorter_than_12_characters_is_refused_and_recorded_otherwise(self):  # a 1-character prefix would match one database in 16
        for s in ("drc_passes.sh", "drc_passes_seeded.sh"):
            import hashlib; h = hashlib.sha256(b"db").hexdigest()
            rc, _, calls = self.run_(s, EXPECT_SHA=h[:11]); self.assertEqual(rc, 67); self.assertEqual(calls, "")   # a TRUE prefix, only too short
            rc, _, _ = self.run_(s); self.assertEqual(rc, 0); self.assertEqual(open(self.out + "/expect_sha.txt").read().strip(), "EXPECT_SHA not given")
    def test_empty_outdir_and_a_directory_as_database_are_refused(self):  # empty OUTDIR would run rm -f /verdict.json; a directory passes -s
        for s in ("drc_passes.sh", "drc_passes_seeded.sh"):
            r = subprocess.run(["bash", self.b + "/" + s, self.db, "", "2", "4"], capture_output=True, text=True); self.assertEqual(r.returncode, 64)
            r = subprocess.run(["bash", self.b + "/" + s, self.t, self.out, "2", "4"], capture_output=True, text=True); self.assertEqual(r.returncode, 66)
    def test_stale_verdict_is_deleted_when_the_run_dies(self):
        self.stale(); rc, out, _ = self.run_("drc_passes.sh", STUB_FAIL="p1")
        self.assertEqual(rc, 3); self.assertEqual([n for n in os.listdir(self.out) if n.startswith("verdict")], [])
    def test_final_verdict_appears_only_after_the_last_pass(self):
        self.stale(); rc, out, calls = self.run_("drc_passes.sh", STUB_UNDECIDED="1")
        self.assertEqual(rc, 0); self.assertIn("drc_passes rc=0", out); self.assertIn("verdict 3 passes", calls)
        self.assertNotIn("yes", [l.split()[-1] for l in calls.splitlines() if l.startswith("verdict.json present")])  # absent while pass 2 and 3 ran
        self.assertTrue(os.path.exists(self.out + "/verdict.json")); self.assertFalse(os.path.exists(self.out + "/verdict.partial.json"))
        self.assertNotEqual(open(self.out + "/verdict.json").read(), "STALE")
    def test_no_final_verdict_when_pass_3_dies(self):
        rc, out, _ = self.run_("drc_passes.sh", STUB_UNDECIDED="1", STUB_FAIL="p3"); self.assertEqual(rc, 3)
        self.assertFalse(os.path.exists(self.out + "/verdict.json")); self.assertTrue(os.path.exists(self.out + "/verdict.partial.json"))
    def test_verdict_exit_3_after_pass_2_gives_no_final_verdict(self):  # incomplete pass or different metal: the driver must not publish it as a result
        self.stale(); rc, out, _ = self.run_("drc_passes.sh", STUB_V3="1"); self.assertEqual(rc, 3); self.assertFalse(os.path.exists(self.out + "/verdict.json"))
        rc, out, _ = self.run_("drc_passes_seeded.sh", STUB_V3="1"); self.assertEqual(rc, 3); self.assertFalse(os.path.exists(self.out + "/verdict.json"))
    def test_drivers_demand_the_checkers_own_count(self):
        for s in ("drc_passes.sh", "drc_passes_seeded.sh"):
            shutil.rmtree(self.out, ignore_errors=True); rc, out, calls = self.run_(s, STUB_UNDECIDED="1")
            self.assertEqual([l for l in calls.splitlines() if l.startswith("verdict ") and "--require-own" not in l], [], s)
    def test_pass2_dies_gives_exit_3_and_no_verdict(self):
        rc, out, _ = self.run_("drc_passes.sh", STUB_FAIL="p2"); self.assertEqual(rc, 3); self.assertFalse(os.path.exists(self.out + "/verdict.json"))
    def test_seeded_reruns_a_pass_without_matching_stamp(self):
        self.assertEqual(self.run_("drc_passes_seeded.sh")[0], 0)
        _, _, calls = self.run_("drc_passes_seeded.sh"); self.assertEqual(calls.count("orpy"), 0)       # stamped pass kept
        open(self.out + "/p2/stamp", "w").write("src=OTHER shift=0")
        _, _, calls = self.run_("drc_passes_seeded.sh"); self.assertEqual(calls.count("orpy"), 1)       # foreign stamp: rerun
        os.remove(self.out + "/p2/stamp")
        _, _, calls = self.run_("drc_passes_seeded.sh"); self.assertEqual(calls.count("orpy"), 1)       # no stamp: rerun
    def test_seeded_stamp_carries_threads_and_step(self):
        self.run_("drc_passes_seeded.sh")
        _, _, calls = self.run_("drc_passes_seeded.sh", threads="4"); self.assertEqual(calls.count("orpy"), 1)   # other thread count: p2 rerun
        self.assertIn("chk %s/p1" % self.out, calls)                                                                 # and p1 (done.txt threads=)
        s = open(self.out + "/p2/stamp").read(); self.assertIn("threads=4", s); self.assertIn("step=", s); self.assertIn("image=", s)
    def test_seeded_p1_of_another_database_is_rerun(self):
        self.run_("drc_passes_seeded.sh"); d = open(self.out + "/p1/done.txt").read().replace("sha=", "sha=0000"); open(self.out + "/p1/done.txt", "w").write(d)
        _, _, calls = self.run_("drc_passes_seeded.sh"); self.assertIn("chk %s/p1" % self.out, calls)
    def test_seeded_stale_verdict_deleted(self):
        self.stale(); self.run_("drc_passes_seeded.sh", STUB_FAIL="p1"); self.assertEqual([n for n in os.listdir(self.out) if n.startswith("verdict")], [])
FAKE_DOCKER = r'''#!/bin/bash
# fake docker: "docker run ... -v DIR:/w ..." writes a c.rpt of FAKE_ENTRIES entries into DIR and prints the checker's own count FAKE_OWN; "docker stats" prints nothing
if [ "$1" = image ]; then echo "sha256:abcdef0123456789"; exit 0; fi
[ "$1" = run ] || exit 0
for a in "$@"; do case "$a" in *:/w) W=${a%%:/w};; esac; done
[ -n "${FAKE_SLEEP:-}" ] && sleep $FAKE_SLEEP
[ -n "${FAKE_DIE:-}" ] && exit 137
for i in $(seq 1 ${FAKE_ENTRIES:-2}); do printf 'violation type: Metal Spacing\n\tsrcs: net:a net:b\n\tbbox = (1.000, 1.000) - (1.010, 1.020) on Layer M2\n' >> $W/c.rpt; done
[ -n "${FAKE_ENOSPC:-}" ] && echo "Error: No space left on device"
echo "DRC_OWN_COUNT ${FAKE_OWN:-2}"
'''
class ChkSh(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.t); os.makedirs(self.t + "/fb")
        open(self.t + "/fb/docker", "w").write(FAKE_DOCKER); os.chmod(self.t + "/fb/docker", 0o755)
        open(self.t + "/x.odb", "w").write("db"); self.d = self.t + "/out"
    def chk(self, **env):
        e = dict(os.environ, PATH=self.t + "/fb:" + os.environ["PATH"]); e.update(env)
        self.last = subprocess.run(["bash", BIN + "/chk.sh", self.t + "/x.odb", self.d, "2", "4"], capture_output=True, env=e, timeout=60)
        return open(self.d + "/done.txt").read() if os.path.exists(self.d + "/done.txt") else None
    def test_done_txt_carries_count_own_count_and_md5(self):
        dn = self.chk(); self.assertTrue(dn.startswith("rc=0 markers=2 ")); self.assertIn(" own=2 ", dn)
        self.assertIn("rpt_md5=" + hashlib.md5(open(self.d + "/c.rpt", "rb").read()).hexdigest(), dn)
    def test_old_files_are_removed_so_a_dead_run_leaves_nothing_to_judge(self):
        self.chk(); self.assertTrue(os.path.exists(self.d + "/c.rpt"))
        dn = self.chk(FAKE_DIE="1"); self.assertTrue(dn.startswith("rc=137 markers=")); self.assertFalse(os.path.exists(self.d + "/c.rpt")); self.assertIn("rpt_md5=\n", dn)
    def test_exit_status_is_the_checkers_and_done_txt_has_the_image(self):
        dn = self.chk(FAKE_DIE="1"); self.assertEqual(self.last.returncode, 137); self.assertIn("image=abcdef012345", dn)
        self.chk(); self.assertEqual(self.last.returncode, 0)
    def test_disk_full_trace_makes_the_run_fail(self):
        dn = self.chk(FAKE_ENOSPC="1"); self.assertTrue(dn.startswith("rc=28 ")); self.assertEqual(self.last.returncode, 28)
    def test_second_run_in_a_busy_folder_touches_nothing(self):
        e = dict(os.environ, PATH=self.t + "/fb:" + os.environ["PATH"], FAKE_SLEEP="3")
        a = subprocess.Popen(["bash", BIN + "/chk.sh", self.t + "/x.odb", self.d, "2", "4"], env=e, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        import time; time.sleep(1.5)
        b = subprocess.run(["bash", BIN + "/chk.sh", self.t + "/x.odb", self.d, "2", "4"], capture_output=True, env=e, timeout=30)
        self.assertEqual(b.returncode, 75); self.assertIn("in use", b.stderr.decode()); self.assertEqual(a.wait(timeout=30), 0)
        self.assertTrue(open(self.d + "/done.txt").read().startswith("rc=0 markers=2 "))
    def test_own_count_differs_from_report_when_the_report_lost_entries(self):
        dn = self.chk(FAKE_OWN="5"); self.assertIn("markers=2", dn); self.assertIn(" own=5 ", dn)
        r = subprocess.run([sys.executable, VERDICT, self.t + "/v.tsv", self.d, self.d], capture_output=True, text=True)
        self.assertEqual(r.returncode, 3); self.assertIn("own count is 5", r.stdout)
if __name__ == "__main__": unittest.main()
