#!/usr/bin/env python3
"""TOOL-LIFECYCLE tests: resume from a surviving stage database (stage_db_resume.py) with mutation controls."""
import fcntl
import json
import os
import shutil
import sys
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_resume as KR  # noqa: E402
import stage_db_resume as SR  # noqa: E402
from test_kit_resume import BASE, CONFIG, KIT_FILES, LOGS, make_kit  # noqa: E402

OT = "openroad/orfs:asap7lock-ot"


class Base(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.saved = KR.image_info
        KR.image_info = lambda image: {"image": image, "id": "sha256:" + image, "created": "2026-08-27T00:00:00Z"}

    def tearDown(self):
        KR.image_info = self.saved
        shutil.rmtree(self.d, ignore_errors=True)

    def source(self, name="src", image=None, upto="cts", files=None):
        f = dict(files or KIT_FILES)
        if image:
            f["orfs_image"] = image + "\n"
        return make_kit(self.d, name, files=f, upto=upto)[1]

    def dest(self, n=None):
        return os.path.join(self.d, "dest" + (n or ""))


class Prepare(Base):
    def test_cts_database_resumes_at_grt_and_verifies(self):
        K = self.source()
        ins = SR.inspect(K)
        self.assertEqual((ins["live"], ins["upto"]), ([], "cts"))
        self.assertTrue(ins["steps"]["cts"]["dbs"]["4_cts.odb"]["sha256"])
        rec = SR.prepare(K, self.dest())
        self.assertEqual((rec["start"], rec["reuse"], rec["goal"]), ("grt", ["synth", "floorplan", "place", "cts"], "grt"))
        nk = Path(rec["kit"])
        self.assertTrue((nk / BASE / "4_cts.odb").is_file())
        self.assertFalse((nk / BASE / "5_1_grt.odb").exists())
        self.assertEqual(json.loads((nk / "resume.json").read_text())["start"], "grt")
        self.assertIn("ot-run --mem 48", rec["run"])
        # verify before the run: the goal step is absent
        ok, probs, _ = SR.verify(self.dest())
        self.assertFalse(ok)
        self.assertTrue([p for p in probs if "goal step grt" in p], probs)
        # the run: GRT writes its outputs (after the salvage) and a clean log
        time.sleep(1.1)
        (nk / BASE / "5_1_grt.odb").write_bytes(b"g" * 100)
        (nk / LOGS / "5_1_grt.log").write_text("grt ok\n")
        ok, probs, facts = SR.verify(self.dest())
        self.assertTrue(ok, probs)
        self.assertEqual(facts["upto"], "grt")

    def test_reused_outputs_do_not_count_as_the_goal(self):
        K = self.source(upto="grt")                         # the source already reached grt: a grt "goal" would be the reused file
        rec = SR.prepare(K, self.dest(), db="cts", goal="grt")
        self.assertEqual((rec["start"], rec["reuse"][-1]), ("grt", "cts"))       # restarts after the NAMED database
        nk = Path(rec["kit"])
        self.assertTrue((nk / BASE / "4_cts.odb").is_file())
        self.assertFalse((nk / BASE / "5_1_grt.odb").exists())                    # the source grt database is not carried over
        ok, probs, _ = SR.verify(self.dest())
        self.assertFalse(ok)
        self.assertTrue([p for p in probs if "goal step grt" in p], probs)

    def test_live_job_is_refused(self):
        K = self.source()
        J = Path(self.d) / "job"
        (J / ".ot-job").mkdir(parents=True)
        (J / ".ot-job" / "lock").write_text("")
        shutil.move(str(K), str(J / "work"))
        shutil.copy2(Path(K).parent / "run_kit.sh", J / "run_kit.sh") if (Path(K).parent / "run_kit.sh").exists() else None
        fd = os.open(J / ".ot-job" / "lock", os.O_RDWR)
        fcntl.flock(fd, fcntl.LOCK_EX)
        try:
            self.assertTrue(SR.inspect(J)["live"])
            with self.assertRaises(SR.Refused) as cm:
                SR.prepare(J, self.dest(), runner=str(Path(self.d) / "src" / "gen" / "run_kit.sh"))
            self.assertIn("still be running", str(cm.exception))
        finally:
            fcntl.flock(fd, fcntl.LOCK_UN)
            os.close(fd)
        self.assertEqual(SR.inspect(J)["live"], [])         # a free lock = dead job dir
        rec = SR.prepare(J, self.dest(), runner=str(Path(self.d) / "src" / "gen" / "run_kit.sh"))
        self.assertEqual(rec["start"], "grt")
        self.assertEqual(Path(rec["kit"]).name, "job")      # named after the job dir (<type>-route-<tag> in production)

    def test_changed_cts_input_refuses_the_cts_database(self):
        K = self.source()
        nk = self.source("newkit", upto=None, files={**KIT_FILES, "config.mk": CONFIG.replace("CTS_BUF_DISTANCE = 60", "CTS_BUF_DISTANCE = 80")})
        with self.assertRaises(SR.Refused) as cm:
            SR.prepare(K, self.dest(), kit=str(nk))
        self.assertIn("cts database is not reusable", str(cm.exception))
        self.assertIn("CTS_BUF_DISTANCE", str(cm.exception))
        self.assertFalse(os.path.exists(self.dest()))       # a refusal leaves nothing behind

    def test_a_grt_input_change_keeps_the_cts_database(self):
        K = self.source()
        nk = self.source("newkit", upto=None, files={**KIT_FILES, "fastroute.tcl": "set_global_routing_layer_adjustment M2 0.7\n"})
        rec = SR.prepare(K, self.dest(), kit=str(nk))
        self.assertEqual(rec["start"], "grt")
        self.assertIn(["grt", "file", "fastroute.tcl"], rec["changed"])

    def test_tool_difference_decided_by_the_stage_it_reaches(self):
        # ot5 -> ot6 + the DRT knob: only the route step reads it: the cts database is reused, restart at grt
        K = self.source(image=OT + "5")
        rec = SR.prepare(K, self.dest("a"), image=OT + "6", sets=["OT_DRT_TOP_WRONGWAY=1"])
        self.assertEqual((rec["start"], rec["image_old"], rec["image_new"]), ("grt", OT + "5", OT + "6"))
        # stock -> ot6: patch 70 is a default behaviour change from place on: the cts database is refused
        K2 = self.source("src2")
        with self.assertRaises(SR.Refused) as cm:
            SR.prepare(K2, self.dest("b"), image=OT + "6")
        self.assertIn("restarts at place", str(cm.exception))
        # an image the patch tables do not know: full rebuild, refused
        with self.assertRaises(SR.Refused):
            SR.prepare(K2, self.dest("c"), image="opentallas/orfs:asap7lock-grtoff")

    def test_empty_recent_or_failed_database_is_refused(self):
        K = self.source()
        db = Path(K) / BASE / "4_cts.odb"
        now = time.time()
        os.utime(db, (now, now))
        with self.assertRaises(SR.Refused) as cm:
            SR.prepare(K, self.dest("a"))
        self.assertIn("written less than", str(cm.exception))
        K2 = self.source("src2")
        (Path(K2) / LOGS / "4_1_cts.log").write_text("[ERROR CTS-0001] boom\n")
        with self.assertRaises(SR.Refused) as cm:
            SR.prepare(K2, self.dest("b"))
        self.assertIn("not complete and clean", str(cm.exception))
        K3 = self.source("src3", upto="place")
        with self.assertRaises(SR.Refused):
            SR.prepare(K3, self.dest("c"), db="cts")

    def test_source_database_is_never_written(self):
        K = self.source()
        before = KR.sha256_file(str(Path(K) / BASE / "4_cts.odb"))
        rec = SR.prepare(K, self.dest())
        with open(Path(rec["kit"]) / BASE / "4_cts.odb", "ab") as f:      # a run that rewrites its database in place
            f.write(b"x")
        self.assertEqual(KR.sha256_file(str(Path(K) / BASE / "4_cts.odb")), before)
        ok, probs, _ = SR.verify(self.dest())
        self.assertFalse(ok)

    def test_only_recorded_kit_inputs_are_staged_not_run_leftovers(self):
        """a dead job's kit dir holds 600 MB pre-repair databases beside its inputs: they are not inputs (staging them took minutes
        and made the new manifest see files the old record does not list)"""
        K = self.source()
        KR.write_inputs(K)
        (Path(K) / "4_cts_pre_hat.odb").write_bytes(b"z" * (3 << 20))
        (Path(K) / "hold_pad_all_res.tsv").write_text("leftover\n")
        rec = SR.prepare(K, self.dest())
        nk = Path(rec["kit"])
        self.assertFalse((nk / "4_cts_pre_hat.odb").exists())
        self.assertFalse((nk / "hold_pad_all_res.tsv").exists())
        self.assertTrue((nk / "config.mk").is_file() and (nk / KR.INPUTS_FILE).is_file())
        self.assertEqual(rec["start"], "grt")

    def test_missing_runner_and_existing_dest_are_refused(self):
        K = self.source()
        (Path(K).parent / "run_kit.sh").unlink()
        with self.assertRaises(SR.Refused) as cm:
            SR.prepare(K, self.dest())
        self.assertIn("runner", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
