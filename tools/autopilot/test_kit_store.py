"""kit_store (KIT-INPUT-STORE-1, COORD 11-10): self-contained kit inputs backed by a per-host dedupe store, and the kit_wave option that turns it on."""
import json
import os
import sys
import tempfile
import time
import unittest
from importlib.machinery import SourceFileLoader
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_store as KS   # noqa: E402


def put(p, data):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write(data)
    return p


class IndexLock(unittest.TestCase):
    """DBLOCK_1201: the ino cache never holds a write lock while a file is hashed, and a locked cache is a miss, not a failure"""
    def setUp(self):
        self.t = os.path.realpath(tempfile.mkdtemp(prefix="kil"))
        self.root = os.path.join(self.t, "kit-store")
        self.f = put(os.path.join(self.t, "src", "a.txt"), "payload")
        os.environ["OT_KIT_STORE_BUSY_S"] = "0.2"

    def tearDown(self):
        os.environ.pop("OT_KIT_STORE_BUSY_S", None)

    def test_no_transaction_stays_open_between_calls(self):
        import sqlite3
        s = KS.Store(self.root)
        sha = s.file_sha(self.f, os.stat(self.f))
        other = sqlite3.connect(os.path.join(self.root, "index", "ino.sqlite"), timeout=0.2, isolation_level=None)
        other.execute("begin immediate")                       # would raise 'database is locked' while the store held a transaction
        other.execute("rollback")
        s.commit()
        self.assertEqual(sha, KS.sha256_file(self.f))

    def test_a_foreign_long_writer_degrades_to_a_cache_miss(self):
        import sqlite3
        s0 = KS.Store(self.root)
        s0.commit()
        other = sqlite3.connect(os.path.join(self.root, "index", "ino.sqlite"), timeout=1, isolation_level=None)
        other.execute("begin immediate")                       # an old-code snapshot holding the write lock for an hour
        try:
            t0 = time.time()
            s = KS.Store(self.root)
            st = os.stat(self.f)
            self.assertEqual(s.file_sha(self.f, st), KS.sha256_file(self.f))
            self.assertEqual(s.file_sha(self.f, st), KS.sha256_file(self.f))
            self.assertLess(time.time() - t0, 5)
            s.commit()
        finally:
            other.execute("rollback")
            other.close()

    def test_two_stores_write_concurrently(self):
        a, b = KS.Store(self.root), KS.Store(self.root)
        st = os.stat(self.f)
        self.assertEqual(a.file_sha(self.f, st), b.file_sha(self.f, st))
        a.commit()
        b.commit()


class StreamSnap(unittest.TestCase):
    """BIND-STREAM-SNAP 11-24: a running bind's OUT snapshots per type (its final record + fixed inputs), sealed by sha"""
    def setUp(self):
        import hashlib
        self.h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
        self.t = os.path.realpath(tempfile.mkdtemp(prefix="kss"))
        self.root = os.path.join(self.t, "scratch/kit-store")
        self.o = os.path.join(self.t, "scratch/claude/lane1/out")
        old = time.time() - 100
        for n in ("asbuilt.json", "provenance_elab.json", "bind_clock_landings.json"):
            os.utime(put(os.path.join(self.o, n), n), (old, old))
        ctx = put(os.path.join(self.o, "native_topology.d/_context.json"), json.dumps({"run_id": "r1", "host": "other", "pid": 1}))
        put(os.path.join(self.o, "native_topology.d/_heartbeat"), "")         # the bind beats (another host)
        os.utime(ctx, (old + 10, old + 10))
        self.ctx = ctx
        self.f = put(os.path.join(self.o, "rtl/s81p_ta.sv"), "module s81p_ta; endmodule")
        put(os.path.join(self.o, "rtl/s81p_tb.sv"), "module s81p_tb;")      # another type, still being written
        put(os.path.join(self.o, "bind_tied.json"), "[]")                     # an end sidecar of this run
        self.rec("ta", final=True)

    def rec(self, tn, final=True, run="r1"):
        put(os.path.join(self.o, f"native_topology.d/{tn}.json"), json.dumps(dict(
            type=tn, final=final, run_id=run, context_sha256=self.h(self.ctx), files={self.f: self.h(self.f)})))

    def snap(self, tn="ta"):
        spec = {"inputs": [{"role": "bind_out", "path": self.o, "kind": "dir", "required": True, "stream_type": tn}]}
        return KS.snap(spec, os.path.join(self.root, "snaps"), self.root, log=lambda *a: None)

    def test_live_stream_takes_only_the_type_record_and_fixed_inputs(self):
        doc = self.snap()
        man = json.load(open(os.path.join(doc["dir"], "MANIFEST.json")))
        rel = sorted(os.path.relpath(p, self.o) for p in man["files"])
        self.assertEqual(rel, ["asbuilt.json", "bind_clock_landings.json", "native_topology.d/_context.json",
                               "native_topology.d/ta.json", "provenance_elab.json", "rtl/s81p_ta.sv"])
        put(os.path.join(self.o, "rtl/s81p_tb.sv"), "module s81p_tb; endmodule")   # the bind keeps writing other files
        self.rec("tb")
        self.assertEqual(self.snap()["id"], doc["id"])                               # same closure, same sealed snapshot

    def test_refuses_not_final_other_run_missing_and_changed(self):
        self.rec("ta", final=False)
        with self.assertRaisesRegex(KS.StoreError, "not final"):
            self.snap()
        self.rec("ta", run="r0")
        with self.assertRaisesRegex(KS.StoreError, "another bind run"):
            self.snap()
        with self.assertRaisesRegex(KS.StoreError, "no record"):
            self.snap("tc")
        self.rec("ta")
        put(self.f, "module s81p_ta; wire x; endmodule")
        with self.assertRaisesRegex(KS.StoreError, "recorded file changed"):
            self.snap()

    def test_stream_takes_bind_cells_and_the_type_stations(self):
        old = os.stat(os.path.join(self.o, "native_topology.d/ta.json")).st_mtime - 5
        for n in ("rtl/bind_cells.sv", "native_internal_stations/ta/istations.tcl", "native_internal_stations/ta/receipt.json"):
            os.utime(put(os.path.join(self.o, n), n), (old, old))
        put(os.path.join(self.o, "native_internal_stations/tb/receipt.json"), "other type")
        rel = sorted(os.path.relpath(p, self.o) for p in KS.stream_files(self.o, "ta").values())
        for n in ("rtl/bind_cells.sv", "native_internal_stations/ta/istations.tcl", "native_internal_stations/ta/receipt.json"):
            self.assertIn(n, rel)
        self.assertNotIn("native_internal_stations/tb/receipt.json", rel)
        new = time.time() + 50
        os.utime(os.path.join(self.o, "native_internal_stations/ta/receipt.json"), (new, new))
        with self.assertRaisesRegex(KS.StoreError, "changed after the type's record"):
            KS.stream_files(self.o, "ta")

    def test_stream_takes_the_native_glue_the_type_instantiates(self):
        m, other = "ot_bind_native_" + "a" * 24, "ot_bind_native_" + "b" * 24
        put(self.f, f"module s81p_ta; {m} g_0 (); endmodule")
        self.rec("ta")
        with self.assertRaisesRegex(KS.StoreError, "native glue .* missing"):
            KS.stream_files(self.o, "ta")
        put(os.path.join(self.o, f"rtl/native_glue/{other}.sv"), f"module {other}; endmodule")
        put(os.path.join(self.o, f"rtl/native_glue/{m}.sv"), f"module {m}(")      # being written
        with self.assertRaisesRegex(KS.StoreError, "not a whole module"):
            KS.stream_files(self.o, "ta")
        put(os.path.join(self.o, f"rtl/native_glue/{m}.sv"), f"module {m}; endmodule")   # rewritten later than the record: fine
        rel = sorted(os.path.relpath(p, self.o) for p in KS.stream_files(self.o, "ta").values())
        self.assertIn(f"rtl/native_glue/{m}.sv", rel)
        self.assertNotIn(f"rtl/native_glue/{other}.sv", rel)

    def test_a_bind_that_died_before_its_end_voids_its_records(self):
        """BIND-STREAM-FINAL: OOM-killed before finish(): no bind_report, records still final, heartbeat stops"""
        stale = time.time() - 900
        os.utime(os.path.join(self.o, "native_topology.d/_heartbeat"), (stale, stale))
        with self.assertRaisesRegex(KS.StoreError, "heartbeat 9.. s old"):
            KS.stream_files(self.o, "ta")
        os.unlink(os.path.join(self.o, "native_topology.d/_heartbeat"))
        with self.assertRaisesRegex(KS.StoreError, "heartbeat absent"):
            KS.stream_files(self.o, "ta")

    def test_ended_or_plain_out_is_taken_whole(self):
        put(os.path.join(self.o, "bind_report.json"), "{}")                    # the bind ended
        self.assertIsNone(KS.stream_files(self.o, "ta"))
        self.assertIsNone(KS.stream_files(self.o, ""))
        man = json.load(open(os.path.join(self.snap()["dir"], "MANIFEST.json")))
        self.assertIn(os.path.join(self.o, "rtl/s81p_tb.sv"), man["files"])

    def test_archived_final_report_uses_the_current_run_end_marker(self):
        stale = time.time() - 900
        os.utime(os.path.join(self.o, "native_topology.d/_heartbeat"), (stale, stale))
        report = put(os.path.join(self.o, "bind_report.json"), "{}")
        os.utime(report, (stale, stale))
        marker = os.path.join(self.o, "native_topology.d/_ended")
        for content in ('{"run_id": "r0"}', '{}', '[]', 'invalid'):
            with self.subTest(content=content):
                put(marker, content)
                with self.assertRaisesRegex(KS.StoreError, "heartbeat"):
                    KS.stream_files(self.o, "ta")
        put(marker, '{"run_id": "r1"}')
        self.assertIsNone(KS.stream_files(self.o, "ta"))
        man = json.load(open(os.path.join(self.snap()["dir"], "MANIFEST.json")))
        self.assertIn(os.path.join(self.o, "rtl/s81p_tb.sv"), man["files"])
        os.unlink(report)
        with self.assertRaisesRegex(KS.StoreError, "heartbeat"):
            KS.stream_files(self.o, "ta")

    def test_kit_wave_sets_stream_type_only_in_stream_mode(self):
        KW = SourceFileLoader("kw_stream_snap", str(HERE / "kit_wave.py")).load_module()
        sp = {"item": "ta", "kind": "type", "kit_rtl": {"mode": "bind", "bind_out": self.o}}
        bo = lambda s: next(i for i in KW.ks_inputs(s, "/srv/x/plan.json") if i["role"] == "bind_out")
        self.assertNotIn("stream_type", bo(sp))
        self.assertEqual(bo(dict(sp, bind_stream_launch=True))["stream_type"], "ta")
        self.assertEqual(KW.DEFAULTS["kit_rtl_mem_gb"], 8)
        self.assertIn("kit_rtl_mem_gb", KW.INPUT_SKIP)


class Store(unittest.TestCase):
    def setUp(self):
        self.t = os.path.realpath(tempfile.mkdtemp(prefix="kst"))
        self.root = os.path.join(self.t, "scratch/kit-store")
        self.lane = os.path.join(self.t, "scratch/claude/lane1")

    def snap(self, paths, **kw):
        spec = {"inputs": [{"role": "plan", "path": p, "kind": "file", "required": True} for p in paths]}
        ki = os.path.join(self.t, f"kit{kw.get('n', 1)}/kit_inputs")
        return KS.snapshot(spec, ki, store_root=self.root, log=lambda *a: None), ki

    def test_snapshot_makes_a_kit_local_copy_and_one_readonly_blob_per_content(self):
        a = put(os.path.join(self.lane, "a/plan.json"), '{"x": 1}')
        b = put(os.path.join(self.lane, "b/plan_copy.json"), '{"x": 1}')          # same content
        man, ki = self.snap([a, b])
        for p in (a, b):
            self.assertEqual(open(ki + p).read(), '{"x": 1}')                       # kit-local path = kit_inputs + original abs path
        blobs = [os.path.join(dp, f) for dp, _, fs in os.walk(os.path.join(self.root, "blobs")) for f in fs]
        self.assertEqual(len(blobs), 1)                                              # deduped
        self.assertEqual(os.stat(blobs[0]).st_mode & 0o222, 0)                      # read-only inode
        self.assertTrue(os.path.exists(os.path.join(ki, "MANIFEST.json")))
        self.assertEqual(man["map"][a], ki + a)

    def test_readonly_source_and_legacy_blob_alias_are_isolated(self):
        a = put(os.path.join(self.lane, "published/a.sv"), "module a; endmodule")
        os.chmod(a, 0o444)
        man, ki = self.snap([a])
        blob = KS.Store(self.root).blob(man["files"][a])
        self.assertEqual(os.stat(a).st_nlink, 1)
        self.assertNotEqual(os.stat(a).st_ino, os.stat(blob).st_ino)
        self.assertEqual(os.stat(blob).st_ino, os.stat(ki + a).st_ino)
        os.unlink(blob)
        os.link(a, blob)
        old_live = a + ".old-live"
        os.link(a, old_live)
        st = KS.Store(self.root)
        self.assertFalse(st.linkable(a))
        st.ingest(a)
        self.assertNotEqual(os.stat(a).st_ino, os.stat(blob).st_ino)
        self.assertEqual(os.stat(a).st_ino, os.stat(old_live).st_ino)
        self.assertEqual(Path(a).read_bytes(), Path(blob).read_bytes())

    def test_pruned_original_is_restored_from_the_store(self):
        a = put(os.path.join(self.lane, "a/plan.json"), '{"x": 2}')
        self.snap([a], n=1)
        os.unlink(a)                                                                 # cleanup prunes the lane worktree
        man, ki = self.snap([a], n=2)
        self.assertEqual(open(ki + a).read(), '{"x": 2}')
        self.assertTrue(man.get("restored"), man)

    def test_gc_dry_run_deletes_nothing_and_apply_follows_the_referenced_set_rule(self):
        st = KS.Store(self.root)
        sha_free = st.put_bytes(b"unreferenced")
        sha_man = st.put_bytes(b"named by a launch manifest")
        sha_link = st.put_bytes(b"hardlinked into a kit")
        st.commit()
        kit = os.path.join(self.t, "kit/f")
        os.makedirs(os.path.dirname(kit))
        os.link(os.path.join(self.root, "blobs", sha_link[:2], sha_link), kit)       # a live kit holds it (st_nlink > 1)
        with open(os.path.join(self.root, "manifests", "m1.json"), "w") as f:
            json.dump({"shas": [sha_man]}, f)
        dry = KS.gc(self.root, apply=False, log=lambda *a: None)
        self.assertEqual((dry["delete"], dry["kept_linked"], dry["kept_manifest"]), (1, 1, 1))
        for s in (sha_free, sha_man, sha_link):
            self.assertTrue(os.path.exists(os.path.join(self.root, "blobs", s[:2], s)))   # dry run touched nothing
        done = KS.gc(self.root, apply=True, log=lambda *a: None)
        self.assertEqual(done["delete"], 1)
        self.assertFalse(os.path.exists(os.path.join(self.root, "blobs", sha_free[:2], sha_free)))
        self.assertTrue(os.path.exists(os.path.join(self.root, "blobs", sha_man[:2], sha_man)))
        self.assertTrue(os.path.exists(os.path.join(self.root, "blobs", sha_link[:2], sha_link)))

    def test_gc_refuses_on_an_unreadable_manifest(self):
        KS.Store(self.root).commit()
        with open(os.path.join(self.root, "manifests", "bad.json"), "w") as f:
            f.write("{not json")
        with self.assertRaises(KS.StoreError):
            KS.gc(self.root, apply=True, log=lambda *a: None)

    def test_expired_manifest_no_longer_protects(self):
        st = KS.Store(self.root)
        sha = st.put_bytes(b"old manifest content")
        st.commit()
        m = os.path.join(self.root, "manifests", "old.json")
        with open(m, "w") as f:
            json.dump({"shas": [sha]}, f)
        old = time.time() - (KS.KEEP_DAYS + 1) * 86400
        os.utime(m, (old, old))
        out = KS.gc(self.root, apply=False, log=lambda *a: None)
        self.assertEqual(out["delete"], 1)


class InPlaceSrc(unittest.TestCase):
    """KIT-STAGE-1 11-13: KV kv3_pv x15 failed kit_rtl 'preferred HDL source missing: <kit_inputs>/<src>/rtl/...': the plan and
    as-built live in the wave src, were moved into the kit, and the bind resolved tree-relative files against the moved copy"""

    def setUp(self):
        self.t = os.path.realpath(tempfile.mkdtemp(prefix="kst"))
        self.old = KS.SCAN_PREFIX
        KS.SCAN_PREFIX = self.t
        self.root = os.path.join(self.t, "scratch/kit-store")
        self.src = os.path.join(self.t, "scratch/claude/kw45/src_kv_main_abc")
        self.lane = os.path.join(self.t, "scratch/claude/kit-ops-1/kvbind")

    def tearDown(self):
        KS.SCAN_PREFIX = self.old

    def test_src_inputs_stay_in_place_outside_inputs_move_in(self):
        plan = put(os.path.join(self.src, "physical/die_plan/kv/plan_c.json"), '{"p": 1}')
        ab = put(os.path.join(self.src, "physical/die_plan/kv/asbuilt.json"), '{"base": "x", "files": ["rtl/a.sv"]}')
        sv = put(os.path.join(self.src, "rtl/a.sv"), "module a; endmodule\n")
        ext = put(os.path.join(self.t, "scratch/claude/other-lane/views/b.sv"), "module b; endmodule\n")
        put(os.path.join(self.lane, "out/bind_report.json"), '{"errors": []}')
        put(os.path.join(self.lane, "out/bind.f"), sv + "\n" + ext + "\n")
        spec = {"in_place": [self.src], "inputs": [
            {"role": "plan", "path": plan, "kind": "file", "required": True, "siblings": ["r8"]},
            {"role": "asbuilt", "path": ab, "kind": "file", "required": True, "siblings": []},
            {"role": "bind_out", "path": os.path.join(self.lane, "out"), "kind": "dir", "required": True}]}
        ki = os.path.join(self.t, "kit/kit_inputs")
        man = KS.snapshot(spec, ki, store_root=self.root, log=lambda *a: None)
        self.assertNotIn(plan, man["map"])                    # read where it is: tree-relative files resolve in the src
        self.assertNotIn(ab, man["map"])
        self.assertIn(plan, man["in_place"])
        self.assertIn(sv, man["in_place"])
        self.assertEqual(len(man["in_place"][sv]), 64)        # recorded by content sha
        self.assertIn(ext, man["map"])                        # outside the src: copied into the kit
        bf = open(ki + os.path.join(self.lane, "out/bind.f")).read().split()
        self.assertEqual(bf, [sv, ki + ext])                  # the src line kept, the lane line kit-local
        self.assertTrue(os.path.exists(ki + ext))


class KitWaveOption(unittest.TestCase):
    def setUp(self):
        self.K = SourceFileLoader("kw_ks", str(HERE / "kit_wave.py")).load_module()

    def cfg(self, v, die=True):
        return {"dies": {"hbm": ({"kit_store": v} if die else {})}, **({} if die else {"kit_store": v})}

    def test_off_by_default(self):
        self.assertFalse(self.K.kit_store_on({"dies": {"hbm": {}}}, "hbm", "x"))

    def test_true_means_every_item(self):
        self.assertTrue(self.K.kit_store_on(self.cfg(True), "hbm", "anything"))

    def test_list_is_an_fnmatch_pilot(self):
        c = self.cfg(["kv3_pv_*", "hd_ctl"])
        self.assertTrue(self.K.kit_store_on(c, "hbm", "kv3_pv_v1"))
        self.assertTrue(self.K.kit_store_on(c, "hbm", "hd_ctl"))
        self.assertFalse(self.K.kit_store_on(c, "hbm", "q_b101"))


class Snap(unittest.TestCase):
    """KIT-FIX-F 11-13 (option kit_snap): one content-addressed, sha256-verified snapshot per input closure"""

    def setUp(self):
        self.t = os.path.realpath(tempfile.mkdtemp(prefix="ksn"))
        self.old = KS.SCAN_PREFIX
        KS.SCAN_PREFIX = self.t
        self.snaps = os.path.join(self.t, "scratch/kit-store/snaps")
        self.src = os.path.join(self.t, "scratch/claude/kw45/src_kv_main_abc")
        self.lane = os.path.join(self.t, "scratch/claude/kit-ops-1/kvbind")
        self.plan = put(os.path.join(self.src, "physical/die_plan/kv/plan_c.json"), '{"p": 1}')
        self.sv = put(os.path.join(self.src, "rtl/a.sv"), "module a; endmodule\n")
        self.ext = put(os.path.join(self.t, "scratch/claude/other-lane/views/b.sv"), "module b; endmodule\n")
        put(os.path.join(self.lane, "out/bind_report.json"), '{"errors": []}')
        put(os.path.join(self.lane, "out/bind.f"), self.sv + "\n" + self.ext + "\n")

    def tearDown(self):
        KS.SCAN_PREFIX = self.old

    def spec(self, extra=()):
        return {"in_place": [self.src], "inputs": [
            {"role": "plan", "path": self.plan, "kind": "file", "required": True, "siblings": ["r8"]},
            {"role": "bind_out", "path": os.path.join(self.lane, "out"), "kind": "dir", "required": True}] + list(extra)}

    def snap(self, **kw):
        return KS.snap(self.spec(**kw), self.snaps, log=lambda *a: None)

    def test_same_inputs_give_one_snapshot_and_the_second_item_reuses_it(self):
        a = self.snap()
        b = self.snap()
        self.assertEqual(a["id"], b["id"])
        self.assertFalse(a["reused"])
        self.assertTrue(b["reused"])
        self.assertEqual(len([n for n in os.listdir(self.snaps) if os.path.isdir(os.path.join(self.snaps, n))
                              and not n.startswith(".")]), 1)
        self.assertEqual(a["dir"], os.path.join(self.snaps, a["id"]))
        self.assertTrue(os.path.exists(os.path.join(a["dir"], ".verified")))
        man = json.load(open(os.path.join(a["dir"], "MANIFEST.json")))
        self.assertEqual(man["snap_id"], a["id"])
        self.assertEqual(len(man["files"][self.ext]), 64)                 # sha256 per file
        self.assertEqual(a["map"][self.ext], a["kit_inputs"] + self.ext)   # readers get the snapshot path
        bf = Path(a["kit_inputs"] + os.path.join(self.lane, "out/bind.f")).read_text().split()
        self.assertEqual(bf, [self.sv, a["kit_inputs"] + self.ext])       # src line in place, lane line inside the snapshot

    def test_changed_content_is_a_new_snapshot_and_the_old_one_is_untouched(self):
        a = self.snap()
        put(self.ext, "module b; wire x; endmodule\n")
        b = self.snap()
        self.assertNotEqual(a["id"], b["id"])
        self.assertEqual(Path(a["kit_inputs"] + self.ext).read_text(), "module b; endmodule\n")
        self.assertEqual(Path(b["kit_inputs"] + self.ext).read_text(), "module b; wire x; endmodule\n")

    def test_changed_file_in_the_pinned_src_tree_changes_the_id(self):
        a = self.snap()
        put(self.plan, '{"p": 2}')
        self.assertNotEqual(a["id"], self.snap()["id"])

    def test_missing_required_input_fails_fast_and_names_it(self):
        gone = os.path.join(self.t, "scratch/claude/pruned-lane/x/asbuilt.json")
        with self.assertRaises(KS.StoreError) as e:
            self.snap(extra=[{"role": "asbuilt", "path": gone, "kind": "file", "required": True}])
        self.assertIn("KIT-STORE MISSING asbuilt " + gone, str(e.exception))
        self.assertEqual([n for n in os.listdir(self.snaps) if re_hex(n)], [])   # nothing half-built is left as a snapshot

    def test_pruned_original_is_served_from_the_snapshot_store(self):
        a = self.snap()
        os.unlink(self.ext)                                                # cleanup deletes the lane file
        b = self.snap()
        self.assertEqual(a["id"], b["id"])
        self.assertEqual(Path(b["kit_inputs"] + self.ext).read_text(), "module b; endmodule\n")

    def test_verify_rejects_a_corrupt_copy_and_removes_the_marker(self):
        a = self.snap()
        f = a["kit_inputs"] + self.ext
        os.unlink(f)                                                       # a bad copy on another host (not the shared inode)
        put(f, "module b; /* corrupt */ endmodule\n")
        with self.assertRaises(KS.StoreError) as e:
            KS.verify(a["dir"])
        self.assertIn("differ from the manifest", str(e.exception))
        self.assertFalse(os.path.exists(os.path.join(a["dir"], ".verified")))
        b = self.snap()                                                    # no marker: the next item rebuilds it in place
        self.assertFalse(b["reused"])
        self.assertEqual(Path(f).read_text(), "module b; endmodule\n")

    def test_verify_refuses_a_snapshot_at_another_path(self):
        a = self.snap()
        moved = os.path.join(self.t, "elsewhere", a["id"])
        os.makedirs(os.path.dirname(moved))
        os.rename(a["dir"], moved)
        with self.assertRaises(KS.StoreError) as e:
            KS.verify(moved)
        self.assertIn("same absolute path", str(e.exception))

    def test_tree_takes_the_plan_directory_whole_and_a_large_one_stays_flat(self):
        """HEAD hd_spn canary: the kit_rtl script reads <plan dir>/native_domains/... by relative path"""
        prep = os.path.join(self.t, "scratch/claude/kit-ops-1/head/prep")
        plan = put(os.path.join(prep, "source_plan.json"), '{"h": 1}')
        nd = put(os.path.join(prep, "native_domains/parent_clock_contract.json"), '{"c": 1}')
        spec = {"inputs": [{"role": "plan", "path": plan, "kind": "file", "required": True, "siblings": ["r8"], "tree": True}]}
        a = KS.snap(spec, self.snaps, log=lambda *x: None)
        self.assertEqual(Path(a["kit_inputs"] + nd).read_text(), '{"c": 1}')
        self.assertEqual(a["map"][prep], a["kit_inputs"] + prep)
        old = KS.TREE_MAX_BYTES
        KS.TREE_MAX_BYTES = 4                                              # the directory is now "large"
        try:
            b = KS.snap(spec, self.snaps, log=lambda *x: None)
        finally:
            KS.TREE_MAX_BYTES = old
        self.assertFalse(os.path.exists(b["kit_inputs"] + nd))             # flat rule: own files + named subdirs only
        self.assertTrue(os.path.exists(b["kit_inputs"] + plan))
        spec["inputs"][0].pop("tree")                                      # kit_store (flag off) keeps its flat rule
        ki = os.path.join(self.t, "kitx/kit_inputs")
        KS.snapshot(spec, ki, store_root=os.path.dirname(self.snaps), log=lambda *x: None)
        self.assertFalse(os.path.exists(ki + nd))

    def test_view_refs_of_the_type_are_followed_and_a_missing_one_is_reported(self):
        """QC slw_su_l1 canary: <view>/provenance.json in the pinned src names the original kit (src/face_guard.json)"""
        kit = os.path.join(self.t, "scratch/claude/codex-qual/kit")
        fg = put(os.path.join(kit, "face_guard.json"), json.dumps({"netlist": os.path.join(kit, "n.v")}))
        nv = put(os.path.join(kit, "n.v"), "module n; endmodule\n")
        vd = os.path.join(self.src, "physical/views/hl")
        put(os.path.join(vd, "hl.lef"), "MACRO hl\n")
        put(os.path.join(vd, "provenance.json"), json.dumps({"src": kit}))
        od = os.path.join(self.src, "physical/views/other")
        put(os.path.join(od, "other.lef"), "MACRO other\n")
        put(os.path.join(od, "provenance.json"), json.dumps({"src": os.path.join(self.t, "scratch/claude/gone/kit")}))
        put(self.plan, json.dumps({"partition_types": {"T1": {"hard_cores": [{"lef": "physical/views/hl/hl.lef", "param_wrap": {"base": "ot_dp_clk_landing_ca"}}]},
                                                       "T2": {"hard_cores": [{"lef": "physical/views/other/other.lef", "param_wrap": {"base": "ot_dp_clk_landing_ca"}}]}}}))
        spec = dict(self.spec(), view_refs_type="T1")
        a = KS.snap(spec, self.snaps, log=lambda *x: None)
        self.assertEqual(a["view_refs_missing"], [])                       # T2's dead view does not concern T1
        self.assertGreaterEqual(a["view_refs"], 2)
        put(nv, "module n; wire w; endmodule\n")                          # the original kit is part of the content id
        self.assertNotEqual(KS.snap(spec, self.snaps, log=lambda *x: None)["id"], a["id"])
        os.unlink(fg)
        b = KS.snap(spec, self.snaps, log=lambda *x: None)
        self.assertEqual([m["path"] for m in b["view_refs_missing"]], [fg])
        self.assertTrue(b["view_refs_missing"][0]["by"].endswith("views/hl/provenance.json"))
        c = KS.snap(dict(self.spec(), view_refs_type="T2"), self.snaps, log=lambda *x: None)
        self.assertEqual(len(c["view_refs_missing"]), 1)

    def test_view_with_own_receipt_does_not_need_its_cleaned_original_record(self):
        """S81 LP views: provenance names the original record (signoff, lec, PROVENANCE.json); the view carries the receipt"""
        rec = os.path.join(self.t, "scratch/claude/die/sign/x/sign_m0")
        kit = put(os.path.join(self.t, "scratch/claude/die/sign/x/eco/i3/run/6_final.odb"), "odb")
        vd = os.path.join(self.src, "physical/views/lp")
        put(os.path.join(vd, "x.lef"), "MACRO x")
        put(os.path.join(vd, "signoff.json"), "{}")
        put(os.path.join(vd, "PROVENANCE.json"), "{}")
        put(os.path.join(vd, "provenance.json"), json.dumps({"src": os.path.dirname(kit), "export": {
            "odb": kit, "signoff": os.path.join(rec, "signoff/signoff.json"), "lec": os.path.join(rec, "lec/lec.json"),
            "note": "from the record " + os.path.join(rec, "PROVENANCE.json")}}))
        put(self.plan, json.dumps({"partition_types": {"T": {"hard_cores": [{"lef": "physical/views/lp/x.lef"}]}}}))
        vr = KS.view_refs(self.plan, "T", [self.src])
        self.assertEqual(vr["missing"], [])
        self.assertIn(kit, vr["present"])                                 # other originals still count
        lec = put(os.path.join(rec, "lec/lec.json"), "{}")                # a record file still present is taken
        self.assertIn(lec, KS.view_refs(self.plan, "T", [self.src])["present"])
        os.unlink(os.path.join(vd, "signoff.json"))                       # without its own receipt the record is needed
        miss = [m["path"] for m in KS.view_refs(self.plan, "T", [self.src])["missing"]]
        self.assertIn(os.path.join(rec, "signoff/signoff.json"), miss)
        self.assertIn(os.path.join(rec, "PROVENANCE.json"), miss)

    def test_ordinary_child_keeps_provenance_without_historical_netlist(self):
        vd = os.path.join(self.src, "physical/views/ordinary")
        put(os.path.join(vd, "x.lef"), "MACRO x")
        pv = put(os.path.join(vd, "provenance.json"), json.dumps({"src": "/gone/build"}))
        original = Path(pv).read_bytes()
        put(self.plan, json.dumps({"partition_types": {"T": {"hard_cores": [{"lef": "physical/views/ordinary/x.lef"}]}}}))
        self.assertEqual(KS.view_refs(self.plan, "T", [self.src])["missing"], [])
        self.assertEqual(Path(pv).read_bytes(), original)

    def test_landing_resolves_work_netlist_and_portable_evidence_skips_original(self):
        kit = os.path.join(self.t, "scratch/claude/old/kit")
        put(os.path.join(kit, "face_guard.json"), json.dumps({"netlist": "/work/run/1_synth.v"}))
        nv = put(os.path.join(kit, "run/1_synth.v"), "module x; endmodule")
        vd = os.path.join(self.src, "physical/views/hl")
        put(os.path.join(vd, "x.lef"), "MACRO x")
        put(os.path.join(vd, "provenance.json"), json.dumps({"src": kit}))
        put(self.plan, json.dumps({"partition_types": {"T": {"hard_cores": [{"lef": "physical/views/hl/x.lef", "param_wrap": {"base": "ot_dp_clk_landing_cas"}}]}}}))
        refs = KS.view_refs(self.plan, "T", [self.src])
        self.assertEqual(refs["missing"], [])
        self.assertIn(nv, refs["present"])
        os.unlink(nv)
        self.assertEqual(KS.view_refs(self.plan, "T", [self.src])["missing"][0]["path"], nv)
        os.makedirs(os.path.join(vd, "landing_evidence"))
        self.assertEqual(KS.view_refs(self.plan, "T", [self.src])["missing"], [])

    def test_moved_asbuilt_closes_exact_relative_clock_table(self):
        table = put(os.path.join(self.src, "physical/h2/table.json"), '{"rows": [1]}')
        folder = os.path.join(self.t, "scratch/claude/asbuilt")
        ab = put(os.path.join(folder, "a.json"), json.dumps({"base": os.path.relpath(self.src, folder), "clock_landing_table": "physical/h2/table.json"}))
        spec = dict(self.spec())
        spec["in_place"] = [self.src]
        # Actual KV eW: the gen --clock-landing input names this same source
        # table before asbuilt discovery. Required mirrored closure must win.
        spec["inputs"].insert(0, {"role": "gen_args", "path": table, "required": False})
        spec["inputs"].append({"role": "asbuilt", "path": ab, "required": True, "deep": False})
        a = KS.snap(spec, self.snaps, log=lambda *x: None)
        self.assertEqual(Path(a["kit_inputs"] + table).read_bytes(), Path(table).read_bytes())
        self.assertEqual(Path(a["kit_inputs"] + ab).read_bytes(), Path(ab).read_bytes())
        put(table, '{"rows": [2]}')
        self.assertNotEqual(KS.snap(spec, self.snaps, log=lambda *x: None)["id"], a["id"])
        put(ab, json.dumps({"base": self.src, "clock_landing_table": "absent.json"}))
        with self.assertRaises(KS.StoreError):
            KS.snap(spec, self.snaps, log=lambda *x: None)

    def test_snap_gc_deletes_only_snapshots_unused_past_the_window(self):
        a = self.snap()
        self.assertEqual(KS.snap_gc(self.snaps, apply=True, log=lambda *x: None)["delete"], 0)
        late = time.time() + 15 * 86400
        self.assertEqual(KS.snap_gc(self.snaps, now=late, log=lambda *x: None)["delete"], 1)     # dry run
        self.assertTrue(os.path.isdir(a["dir"]))
        KS.snap_gc(self.snaps, apply=True, now=late, log=lambda *x: None)
        self.assertFalse(os.path.exists(a["dir"]))

    def test_snap_gc_keeps_a_snapshot_a_live_process_names_and_takes_hours(self):
        a = self.snap()
        soon = time.time() + 7 * 3600
        self.assertEqual(KS.snap_gc(self.snaps, keep_days=0.25, now=soon, live={a["id"]}, log=lambda *x: None)["delete"], 0)
        self.assertEqual(KS.snap_gc(self.snaps, keep_days=0.25, now=soon, live=set(), log=lambda *x: None)["delete"], 1)

    def test_live_snap_ids_reads_a_proc_stand_in(self):
        pr = os.path.join(self.t if hasattr(self, "t") else tempfile.mkdtemp(), "proc123"); os.makedirs(pr + "/42")
        sid = "a" * 40
        open(pr + "/42/cmdline", "wb").write(("x\0" + self.snaps + "/" + sid + "/root/f\0").encode())
        self.assertEqual(KS.live_snap_ids(self.snaps, proc=pr), {sid})


def re_hex(n):
    import re
    return re.fullmatch(r"[0-9a-f]{40}", n)


class KitWaveSnap(unittest.TestCase):
    def setUp(self):
        self.K = SourceFileLoader("kw_ksn", str(HERE / "kit_wave.py")).load_module()
        self.t = os.path.realpath(tempfile.mkdtemp(prefix="kwsn"))
        self.old = KS.SCAN_PREFIX
        self.lane = os.path.join(self.t, "scratch/claude/lane")
        self.plan = put(os.path.join(self.lane, "p/plan.json"), '{"p": 1}')
        self.sp = {"die": "kv", "item": "kv3_pv_v1", "plan": self.plan, "src": "", "hosts": ["g1", "h2", "h3"],
                   "kit_rtl": {"mode": "bind", "asbuilt": "", "bind_out": ""}}
        self.W = os.path.join(self.t, "scratch/claude/wave/items/kv3_pv_v1/attempt_2")
        self.K.snap_root_of = lambda W: os.path.join(self.t, "scratch/kit-store/snaps")
        self.calls = []

    def local(self, argv):
        import subprocess
        import shlex
        cmd = argv[-1] if argv[0] != "ssh" else shlex.split(argv[-1])[2]   # ssh host "bash -c '<cmd>'"
        p = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True)
        return p.returncode, p.stdout + p.stderr

    def stage(self, answers):
        """answers: stage -> 'real' (run the command here) or (rc, text)"""
        def run(stage, argv, timeout=None, idempotent=False):
            self.calls.append((stage, argv))
            a = answers.get(stage, "real")
            return self.local(argv) if a == "real" else a
        res = {}
        mp, why = self.K.kit_snap_stage(self.sp, run, lambda cmd: ["bash", "-c", cmd], res, self.W, self.plan, "g1", "hub")
        return mp, why, res

    def test_option_is_off_by_default_and_follows_the_kit_store_forms(self):
        K = self.K
        self.assertFalse(K.kit_snap_on({"dies": {"kv": {}}}, "kv", "x"))
        self.assertTrue(K.kit_snap_on({"dies": {"kv": {"kit_snap": True}}}, "kv", "x"))
        self.assertTrue(K.kit_snap_on({"kit_snap": ["kv3_pv*"], "dies": {"kv": {}}}, "kv", "kv3_pv_v8"))
        self.assertFalse(K.kit_snap_on({"kit_snap": ["kv3_pv*"], "dies": {"kv": {}}}, "kv", "kv3_phy"))

    def test_snapshot_on_the_gen_host_maps_the_plan_into_the_snapshot(self):
        mp, why, res = self.stage({})
        self.assertEqual(why, "")
        self.assertTrue(mp[self.plan].endswith("/root" + self.plan))
        self.assertEqual(Path(mp[self.plan]).read_text(), '{"p": 1}')
        self.assertEqual([c[0] for c in self.calls], ["kit_snap"])
        self.assertEqual(len(res["kit_snap"]["id"]), 40)

    def test_input_missing_on_the_gen_host_is_built_on_a_donor_copied_and_verified(self):
        miss = (3, "KIT-STORE FAIL KIT-STORE MISSING plan %s: absent on g1 and never stored here" % self.plan)
        mp, why, res = self.stage({"kit_snap": miss, "kit_snap_fetch": (0, "KW_SNAP_COPIED h2 12 KB\nKW_KIT_SNAP_VERIFY {}")})
        self.assertEqual(why, "")
        self.assertEqual([c[0] for c in self.calls], ["kit_snap", "kit_snap_donor", "kit_snap_fetch"])
        self.assertEqual(self.calls[1][1][:7], ["ssh", "-o", "ConnectTimeout=20", "-o", "BatchMode=yes", "-o", "ControlPath=none"])
        self.assertEqual(self.calls[1][1][7], "h2")                        # first other die host
        fetch = self.calls[2][1][-1]
        header = fetch.splitlines()[0]
        self.assertIn(" fetch ", header)
        self.assertIn("--from-host h2", header)
        self.assertNotIn("rsync", header)  # the verified single-writer helper owns transport
        self.assertEqual(res["kit_snap"]["copied_from"], "h2")

    def test_copy_that_does_not_verify_stops_the_item(self):
        miss = (3, "KIT-STORE FAIL KIT-STORE MISSING plan %s: absent" % self.plan)
        mp, why, _ = self.stage({"kit_snap": miss, "kit_snap_fetch": (3, "KIT-STORE FAIL KIT-SNAP VERIFY x: 1 file(s) differ from the manifest")})
        self.assertIsNone(mp)
        self.assertIn("did not verify", why)
        self.assertEqual(self.K.classify("kit_snap", why)[0], "FLOW")

    def test_input_on_no_host_is_kit_input_missing_named_and_never_infra(self):
        p = os.path.join(self.lane, "outline_blocked/asbuilt.json")        # words the PLAN rules key on
        miss = (3, "KIT-STORE FAIL KIT-STORE MISSING asbuilt %s: absent on x and never stored here" % p)
        mp, why, _ = self.stage({"kit_snap": miss, "kit_snap_donor": miss})
        self.assertIsNone(mp)
        self.assertEqual([c[0] for c in self.calls], ["kit_snap", "kit_snap_donor", "kit_snap_donor"])
        cls, reason = self.K.classify("kit_snap", why)
        self.assertEqual(cls, "FLOW")
        self.assertIn("KIT_INPUT_MISSING", reason)
        self.assertIn(p, why)
        self.assertIn("g1, h2, h3", why)

    def test_unreachable_donor_is_not_a_missing_input_verdict(self):
        miss = (3, "KIT-STORE FAIL KIT-STORE MISSING plan %s: absent" % self.plan)
        mp, why, _ = self.stage({"kit_snap": miss, "kit_snap_donor": (255, "ssh: connect to host h2 port 22: Connection refused")})
        self.assertIsNone(mp)
        self.assertNotIn("KIT_INPUT_MISSING", why)
        self.assertEqual(self.K.classify("kit_snap", why)[0], "INFRA")

    def test_missing_view_ref_is_fetched_then_advisory_or_strict(self):
        import tempfile; os.environ["OT_RESTORE_QUEUE_DIR"] = tempfile.mkdtemp()      # never write the real hub queue from a test
        miss = [{"path": "/srv/x/kit/face_guard.json", "by": "/srv/src/views/hl/provenance.json"}]
        doc = {"id": "a" * 40, "dir": "/d", "map": {}, "n_files": 1, "view_refs_missing": miss}
        ans = {"kit_snap": (0, "KW_KIT_SNAP " + json.dumps(doc)), "kit_snap_refs": (0, "")}
        self.sp["kind"] = "type"
        mp, why, res = self.stage(ans)
        self.assertEqual((mp, why), ({}, ""))                               # advisory by default: the item goes on
        self.assertEqual([c[0] for c in self.calls], ["kit_snap", "kit_snap_refs", "kit_snap", "kit_snap_prov"])   # + the RESTORE-NEEDED request reads the views' provenance
        self.assertIn("rsync -a", self.calls[1][1][-1])
        self.assertIn("*/face_guard.json) rsync -a --max-size=50m", self.calls[1][1][-1])   # the kit's top-level files too
        self.assertEqual(res["kit_snap"]["view_refs_missing"], ["/srv/x/kit/face_guard.json"])
        self.sp["kit_snap_view_refs"] = "strict"
        mp, why, _ = self.stage(ans)
        self.assertIsNone(mp)
        self.assertEqual(self.K.classify("kit_snap", why)[0], "FLOW")
        self.assertIn("face_guard.json", why)

    def test_stage1_strict_snapshot_accepts_missing_later_records_only(self):
        from unittest.mock import patch

        self.sp.update(kind="type", kit_snap_view_refs="strict", restore_queue=False)
        ledger = "/srv/old-child/lec/lec.json"
        physical = "/srv/old-child/lec/6_final.odb"

        def stage(*paths):
            doc = {
                "id": "a" * 40, "dir": "/d", "map": {}, "n_files": 1,
                "view_refs_missing": [{"path": p, "by": "/srv/src/view/provenance.json"} for p in paths],
            }
            return self.stage({"kit_snap": (0, "KW_KIT_SNAP " + json.dumps(doc)), "kit_snap_refs": (0, "")})

        with patch.dict(os.environ, {"OT_STAGE": "1", "OT_STAGE1_STRICT": "0"}):
            mp, why, res = stage(ledger)
            self.assertEqual((mp, why), ({}, ""))
            self.assertEqual(res["kit_snap"]["view_refs_missing"], [ledger])
            mp, why, _ = stage(ledger, physical)
            self.assertIsNone(mp)
            self.assertIn(physical, why)
        with patch.dict(os.environ, {"OT_STAGE": "2"}):
            mp, why, _ = stage(ledger)
            self.assertIsNone(mp)
            self.assertIn(ledger, why)

    def test_flag_off_spec_has_no_snapshot_key(self):
        src = (HERE / "kit_wave.py").read_text()
        self.assertIn('| ({"kit_snap": True} if kit_snap_on(cfg, die, item) else {})', src)
        self.assertIn('snap_on = bool(sp.get("kit_snap")) and kit_store_applies(sp)', src)


if __name__ == "__main__":
    unittest.main()


def test_rehydrate_final_bind_requires_exact_verified_local_directory(tmp_path):
    root = tmp_path / "kit-store"
    bind = str(tmp_path / "lane" / "bind")
    payloads = {
        "bind_report.json": json.dumps({"schema": "opentallas.die_plan.bind.v1", "plan_sha256": "plan",
                                        "n_errors": 0, "errors": [], "probe_only": {"requested": ["hg"]}}),
        "native_topology.d/_context.json": json.dumps({"plan_sha256": "plan", "run_id": "current"}),
        "native_topology.d/_ended": json.dumps({"run_id": "current"}),
        "native_topology.json": "{}",
        "bind.f": f"{bind}/rtl/hg.sv\n",
        "rtl/hg.sv": "module hg; endmodule\n",
    }
    store = KS.Store(str(root))
    files = {rel: store.put_bytes(raw.encode()) for rel, raw in payloads.items()}
    store.remember(bind, "dir", files)
    completion = KS.bind_completion(lambda rel: store.blob(files[rel]))
    man = {"files": {f"{bind}/{rel}": sha for rel, sha in files.items()}}
    sid = KS.snap_id(man)
    snap = root / "snaps" / sid
    man.update(snap_id=sid, kit_inputs=str(snap / "root"))
    for rel, sha in files.items():
        KS.link_into(store, sha, str(snap / "root") + bind + "/" + rel)
    (snap / "MANIFEST.json").write_text(json.dumps(man))
    with pytest.raises(KS.StoreError, match="no verified snapshot"):
        KS.rehydrate_bind(bind, completion, str(root))
    KS.verify(str(snap))
    with pytest.raises(KS.StoreError, match="different completed run"):
        KS.rehydrate_bind(bind, dict(completion, **{"bind_report.json": "other"}), str(root))
    assert KS.rehydrate_bind(bind, completion, str(root)) == {"snapshot": sid, "files": len(files)}
    assert (Path(bind) / "bind.f").read_text() == payloads["bind.f"]
    assert (Path(bind) / "rtl" / "hg.sv").read_text() == payloads["rtl/hg.sv"]
    with pytest.raises(KS.StoreError, match="absent canonical"):
        KS.rehydrate_bind(bind, completion, str(root))
    store.commit()
