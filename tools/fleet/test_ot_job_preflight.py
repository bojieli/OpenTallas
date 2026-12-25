"""TOOL-LIFECYCLE: input preflight of sealed job specs (ot_job_preflight) with mutation controls, and its wiring in ot-run."""
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ot_job_preflight as OJP  # noqa: E402

SHA = "ab" * 32
SHA2 = "cd" * 32


def fake_probe(world):
    """world: {host: set of keys that exist, or None = host does not answer}"""
    def probe(host, keys):
        have = world.get(host)
        return None if have is None else {k: k in have for k in keys}
    return probe


SPEC = {"inputs": [{"sha": SHA, "path": "/srv/x/snap", "host": "epyc7", "need": ["provenance_bind.json"]},
                   {"path": "/srv/x/run_kit.sh"}],
        "work": {"seed": [{"sha": SHA2, "host": "epyc8"}]}}


class Items(unittest.TestCase):
    def test_items_and_keys(self):
        it = OJP.spec_items(SPEC)
        self.assertEqual([i["kind"] for i in it], ["input", "input", "seed"])
        ks = OJP.keys_of(it)
        self.assertIn("S:" + SHA, ks)
        self.assertIn("P:/srv/x/snap/provenance_bind.json", ks)
        # a need that escapes the input is dropped, never probed
        bad = OJP.spec_items({"inputs": [{"path": "/srv/x/a", "need": ["../etc/passwd", "/etc/passwd", "ok.json"]}]})
        self.assertEqual(bad[0]["need"], ["ok.json"])

    def test_probe_script_is_valid_shell_and_answers(self):
        keys = OJP.keys_of(OJP.spec_items(SPEC))
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "snap").mkdir()
            (Path(d) / "snap" / "provenance_bind.json").write_text("{}")
            store = Path(d) / "store" / "objects" / SHA[:2]
            store.mkdir(parents=True)
            (store / SHA).write_text("x")
            ks = ["P:" + str(Path(d) / "snap" / "provenance_bind.json"), "P:" + str(Path(d) / "snap" / "nope"), "S:" + SHA, "S:" + SHA2]
            p = subprocess.run(["bash", "-s"], input=OJP.probe_script(ks, stores=(str(Path(d) / "store"),)), capture_output=True, text=True)
            got = {ln[2:]: ln[0] == "1" for ln in p.stdout.splitlines()}
            self.assertEqual([got[k] for k in ks], [True, False, True, False])
        self.assertTrue(keys)


class Preflight(unittest.TestCase):
    def world(self, **kw):
        base = {"epyc7": {"P:/srv/x/snap", "P:/srv/x/snap/provenance_bind.json", "P:/srv/x/run_kit.sh", "S:" + SHA},
                "epyc8": {"S:" + SHA2}, "epyc9": set()}
        base.update(kw)
        return base

    def test_inputs_present_on_the_candidate_or_its_fetch_host(self):
        w = self.world()
        kept, miss = OJP.preflight(SPEC, ["epyc7", "epyc9"], fake_probe(w))
        # epyc9 lacks the path-only run_kit.sh: it has no fetch host, so the job could not start there
        self.assertEqual(kept, ["epyc7"])
        self.assertIn("epyc9", miss)
        self.assertTrue([m for m in miss["epyc9"] if "run_kit.sh" in m], miss)

    def test_every_candidate_missing_refuses_with_the_item(self):
        w = self.world(epyc7=set())
        kept, miss = OJP.preflight(SPEC, ["epyc7", "epyc9"], fake_probe(w))
        self.assertEqual(kept, [])
        why = OJP.refusal(miss)
        self.assertTrue(why.startswith("NOT-RUN SETUP"), why)
        self.assertIn("run_kit.sh", why)

    def test_fetch_host_that_answers_without_the_object_is_missing(self):
        w = self.world(epyc8=set())
        kept, miss = OJP.preflight(SPEC, ["epyc7"], fake_probe(w))
        self.assertEqual(kept, [])
        self.assertIn("fetch host epyc8 has neither", " ".join(miss["epyc7"]))

    def test_fetch_host_that_does_not_answer_is_unproven_not_missing(self):
        w = self.world(epyc8=None)
        kept, miss = OJP.preflight(SPEC, ["epyc7"], fake_probe(w))
        self.assertEqual((kept, miss), (["epyc7"], {}))

    def test_candidate_that_does_not_answer_is_kept(self):
        kept, miss = OJP.preflight(SPEC, ["epyc7", "epyc10"], fake_probe(self.world(epyc10=None)))
        self.assertEqual((kept, miss), (["epyc7", "epyc10"], {}))

    def test_need_file_missing_beside_an_existing_input(self):
        """HEAD-BANDS: the snapshot path exists but lacks provenance_bind.json"""
        w = self.world(epyc7={"P:/srv/x/snap", "P:/srv/x/run_kit.sh", "S:" + SHA})
        spec = {"inputs": [{"path": "/srv/x/snap", "need": ["provenance_bind.json"]}]}
        kept, miss = OJP.preflight(spec, ["epyc7"], fake_probe(w))
        self.assertEqual(kept, [])
        self.assertIn("lacks provenance_bind.json", " ".join(miss["epyc7"]))

    def test_store_object_satisfies_without_the_path(self):
        spec = {"inputs": [{"sha": SHA, "path": "/srv/gone/snap"}]}
        kept, _ = OJP.preflight(spec, ["epyc7"], fake_probe({"epyc7": {"S:" + SHA}}))
        self.assertEqual(kept, ["epyc7"])

    def test_empty_spec_and_unreadable_spec_keep_every_host(self):
        self.assertEqual(OJP.preflight({}, ["a", "b"], fake_probe({}))[0], ["a", "b"])
        self.assertEqual(OJP.preflight_file("/nonexistent.json", ["a"])[0], ["a"])

    def test_probe_error_keeps_hosts(self):
        def boom(h, k):
            raise RuntimeError("x")
        self.assertEqual(OJP.preflight(SPEC, ["epyc7"], boom), (["epyc7"], {}))


class Wiring(unittest.TestCase):
    def test_ot_run_calls_it_before_placement_and_has_the_opt_out(self):
        src = (HERE / "ot-run").read_text()
        self.assertIn("import ot_job_preflight as OJP", src)
        self.assertIn("OT_RUN_NO_JOB_PREFLIGHT", src)
        self.assertLess(src.index("import ot_job_preflight as OJP"), src.index("raw = place(hosts, d, disk, mem, quiet=not first)"))
        self.assertTrue(re.search(r"if _jm and not _jk:\n\s+_why = OJP.refusal\(_jm\)", src))

    def test_ot_run_compiles(self):
        compile((HERE / "ot-run").read_text(), "ot-run", "exec")


if __name__ == "__main__":
    unittest.main()
