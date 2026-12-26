import hashlib, json, os, shutil, tempfile, unittest
import export_restore as E
from test_export_restore import mk_export


class Queue(unittest.TestCase):
    def setUp(self):
        self.root, self.rid = mk_export(); self.t = tempfile.mkdtemp(); self.q = self.t + "/restore_needed.jsonl"
        self.prov = {"kit": {"module": "elemA"}, "export": {"signoff_sha256": self.rid, "odb": "/x/xbase/6_final.odb", "signoff": "/x/signoff/signoff.json", "base": "/x/xbase"}}

    def rows(self, paths, host="epyc10"):
        return E.restore_rows([(p, "by.json") for p in paths], lambda b: self.prov, host, now=1.0)

    def test_rows_carry_module_record_path_host_and_a_non_export_path_is_an_original_kit_row(self):
        rows = self.rows(["/x/xbase/6_final.odb", "/not/an/export/path"])
        self.assertEqual([(r["module"], r["key"], r["host"], r["status"]) for r in rows], [("elemA", "odb", "epyc10", "NEEDED"), ("elemA", "original-kit", "epyc10", "NEEDED")])

    def test_queue_append_dedups_per_host_and_path_and_skips_done(self):
        r = self.rows(["/x/xbase/6_final.odb"])
        self.assertEqual(E.queue_append(self.q, r), 1); self.assertEqual(E.queue_append(self.q, r), 0)
        self.assertEqual(E.queue_append(self.q, self.rows(["/x/xbase/6_final.odb"], "epyc8")), 1)           # another host is another request
        self.assertEqual(E.queue_append(self.q, self.rows(["/x/signoff/signoff.json"]), done=[dict(r[0], status="DONE")]), 1)
        self.assertEqual(len(E.read_jsonl(self.q)), 3)

    def test_worker_pushes_verified_files_marks_done_and_is_idempotent(self):
        rows = self.rows(["/x/xbase/6_final.odb", "/x/signoff/signoff.json", "/x/xbase"]); pushed = []
        done = E.work(rows, [], E.load_index(self.root), self.root, lambda h, s, d: pushed.append((h, s and os.path.basename(s), d)))
        self.assertEqual(sorted(r["status"] for r in done), ["DONE"] * 3)
        self.assertIn(("epyc10", "6_final.odb", "/x/xbase/6_final.odb"), pushed); self.assertIn(("epyc10", None, "/x/xbase"), pushed)
        self.assertEqual(E.work(rows, done, E.load_index(self.root), self.root, lambda *a: pushed.append(a)), [])        # nothing pending twice

    def test_a_corrupt_export_file_is_never_pushed_and_an_unknown_record_is_unrestorable(self):
        rows = self.rows(["/x/xbase/6_final.odb"]); pushed = []
        open(self.root + "/s81/elemA/6_final.odb", "wb").write(b"CORRUPT")
        done = E.work(rows, [], E.load_index(self.root), self.root, lambda *a: pushed.append(a))
        self.assertEqual((pushed, done[0]["status"]), ([], "UNRESTORABLE")); self.assertIn("does not match", done[0]["why"])
        rows[0]["record"] = "f" * 64
        self.assertIn("no signed export row", E.work(rows, [], E.load_index(self.root), self.root, lambda *a: 0)[0]["why"])

    def zst_only(self, data=b"ODBDATA"):
        import subprocess
        p = self.root + "/s81/elemA/6_final.odb"
        os.unlink(p)
        open(p + ".zst", "wb").write(subprocess.run(["zstd", "-q", "-c"], input=data, capture_output=True).stdout)

    def test_a_zst_only_unit_is_pushed_as_the_plain_hash_checked_bytes(self):             # TOOLFIX 12-24: was UNRESTORABLE 'export file missing'
        self.zst_only(); rows = self.rows(["/x/xbase/6_final.odb"]); got = []
        done = E.work(rows, [], E.load_index(self.root), self.root, lambda h, s, d: got.append((h, open(s, "rb").read(), d)))
        self.assertEqual((done[0]["status"], got), ("DONE", [("epyc10", b"ODBDATA", "/x/xbase/6_final.odb")]))
        self.assertEqual(sorted(os.listdir(self.root + "/s81/elemA")), ["6_final.odb.zst", "signoff.json"])      # the work temp is gone, the archive untouched

    def test_a_zst_only_unit_with_wrong_bytes_or_a_broken_zst_is_never_pushed(self):
        pushed = []; self.zst_only(b"OTHER"); rows = self.rows(["/x/xbase/6_final.odb"])
        d = E.work(rows, [], E.load_index(self.root), self.root, lambda *a: pushed.append(a))
        self.assertEqual(d[0]["status"], "UNRESTORABLE"); self.assertIn("does not match", d[0]["why"])
        open(self.root + "/s81/elemA/6_final.odb.zst", "wb").write(b"junk")
        d = E.work(rows, [], E.load_index(self.root), self.root, lambda *a: pushed.append(a))
        self.assertEqual(d[0]["status"], "UNRESTORABLE"); self.assertIn("broken", d[0]["why"])
        os.unlink(self.root + "/s81/elemA/6_final.odb.zst")                                   # neither name: still 'missing'
        d = E.work(rows, [], E.load_index(self.root), self.root, lambda *a: pushed.append(a))
        self.assertIn("export file missing", d[0]["why"]); self.assertEqual(pushed, [])

    def test_the_zst_is_streamed_from_the_archive_not_copied_first(self):
        self.zst_only(); rows = self.rows(["/x/xbase/6_final.odb"]); seen = []
        orig = E.zstd_stream
        E.zstd_stream = lambda z, d: seen.append(z) or orig(z, d)
        try:
            done = E.work(rows, [], E.load_index(self.root), self.root, lambda *a: 0)
        finally:
            E.zstd_stream = orig
        self.assertEqual((done[0]["status"], seen), ("DONE", [self.root + "/s81/elemA/6_final.odb.zst"]))

    def test_too_little_free_space_is_a_clear_unrestorable_with_numbers_and_nothing_is_pushed(self):
        import subprocess
        p = self.root + "/s81/elemA/6_final.odb"; os.unlink(p)
        raw = p + ".raw"; open(raw, "wb").write(b"ODBDATA" * 1000)
        subprocess.run(["zstd", "-q", "-f", raw, "-o", p + ".zst"], check=True); os.unlink(raw)       # a file frame: carries the content size
        self.assertEqual(E.zst_plain_size(p + ".zst"), 7000)
        sha = hashlib.sha256(b"ODBDATA" * 1000).hexdigest()                                          # the SIGNED bytes: a missing 'continue' would really push
        idx = self.root + "/INDEX.tsv"; txt = open(idx).read().replace(hashlib.sha256(b"ODBDATA").hexdigest(), sha); open(idx, "w").write(txt)
        rows = self.rows(["/x/xbase/6_final.odb"]); pushed = []
        orig = shutil.disk_usage
        shutil.disk_usage = lambda d: type("U", (), {"free": E.ZST_MARGIN + 6999})()
        try:
            d = E.work(rows, [], E.load_index(self.root), self.root, lambda *a: pushed.append(a))
        finally:
            shutil.disk_usage = orig
        self.assertEqual((d[0]["status"], pushed), ("UNRESTORABLE", []))
        self.assertIn("not enough free space", d[0]["why"]); self.assertIn("need 7000", d[0]["why"]); self.assertIn("%d bytes free" % (E.ZST_MARGIN + 6999), d[0]["why"])
        self.assertEqual(sorted(os.listdir(self.root + "/s81/elemA")), ["6_final.odb.zst", "signoff.json"])

    def test_exactly_need_plus_margin_is_accepted_and_the_work_dir_is_the_chosen_one(self):
        import subprocess
        p = self.root + "/s81/elemA/6_final.odb"; os.unlink(p)
        raw = p + ".raw"; open(raw, "wb").write(b"ODBDATA" * 1000)
        subprocess.run(["zstd", "-q", "-f", raw, "-o", p + ".zst"], check=True); os.unlink(raw)
        sha = hashlib.sha256(b"ODBDATA" * 1000).hexdigest()
        idx = self.root + "/INDEX.tsv"; txt = open(idx).read().replace(hashlib.sha256(b"ODBDATA").hexdigest(), sha); open(idx, "w").write(txt)
        rows = self.rows(["/x/xbase/6_final.odb"]); where = []
        orig = shutil.disk_usage
        shutil.disk_usage = lambda d: type("U", (), {"free": E.ZST_MARGIN + 7000})()
        try:
            d = E.work(rows, [], E.load_index(self.root), self.root, lambda h, s, dd: where.append(os.path.dirname(os.path.dirname(s))))
        finally:
            shutil.disk_usage = orig
        self.assertEqual((d[0]["status"], where), ("DONE", [self.root + "/s81/elemA"]))     # beside the export, and the margin boundary is >=

    def test_pick_workdir_boundaries_and_the_unknown_size_factor(self):
        old = tempfile.gettempdir; tempfile.gettempdir = lambda: "/t"
        try:
            need = 1000
            self.assertEqual(E.pick_workdir("/a/x", need, {"/a": need + E.ZST_MARGIN, "/t": 0}.__getitem__), ("/a", None))
            self.assertIsNone(E.pick_workdir("/a/x", need, {"/a": need + E.ZST_MARGIN - 1, "/t": 0}.__getitem__)[0])
            self.assertEqual(E.ZST_MARGIN, 1 << 30)
        finally:
            tempfile.gettempdir = old
        self.zst_only(b"\0" * 1000000); z = self.root + "/s81/elemA/6_final.odb.zst"; csz = os.path.getsize(z)
        rows = self.rows(["/x/xbase/6_final.odb"])
        for free, ok in ((E.ZST_MARGIN + 20 * csz - 1, False), (E.ZST_MARGIN + 20 * csz, True)):
            orig = shutil.disk_usage
            shutil.disk_usage = lambda d, f=free: type("U", (), {"free": f})()
            try:
                d = E.work(rows, [], E.load_index(self.root), self.root, lambda *a: 0)
            finally:
                shutil.disk_usage = orig
            self.assertEqual(d[0]["status"] == "UNRESTORABLE" and "not enough free space" in d[0]["why"], not ok, (free, d))

    def test_a_decompression_oserror_is_a_message_and_nothing_is_pushed(self):
        self.zst_only(); rows = self.rows(["/x/xbase/6_final.odb"]); pushed = []
        orig = E.zstd_stream
        def boom(z, d): raise OSError("no such zstd")
        E.zstd_stream = boom
        try:
            d = E.work(rows, [], E.load_index(self.root), self.root, lambda *a: pushed.append(a))
        finally:
            E.zstd_stream = orig
        self.assertEqual((d[0]["status"], pushed), ("UNRESTORABLE", [])); self.assertIn("cannot decompress", d[0]["why"]); self.assertIn("no such zstd", d[0]["why"])

    def test_a_frame_without_a_content_size_is_bounded_by_the_compressed_size(self):
        self.zst_only(b"\0" * 1000000); rows = self.rows(["/x/xbase/6_final.odb"]); pushed = []
        z = self.root + "/s81/elemA/6_final.odb.zst"; self.assertIsNone(E.zst_plain_size(z))          # written from a pipe
        orig = shutil.disk_usage
        shutil.disk_usage = lambda d: type("U", (), {"free": E.ZST_MARGIN + 10})()
        try:
            d = E.work(rows, [], E.load_index(self.root), self.root, lambda *a: pushed.append(a))
        finally:
            shutil.disk_usage = orig
        self.assertEqual((d[0]["status"], pushed), ("UNRESTORABLE", [])); self.assertIn("not enough free space", d[0]["why"])

    def test_the_work_dir_is_beside_the_export_when_it_has_room_else_the_system_temp(self):
        free = {"/a": 10 << 30, "/t": 10 << 30}
        old = tempfile.gettempdir
        tempfile.gettempdir = lambda: "/t"
        try:
            self.assertEqual(E.pick_workdir("/a/6_final.odb", 1000, free.__getitem__), ("/a", None))
            free["/a"] = 100
            self.assertEqual(E.pick_workdir("/a/6_final.odb", 1000, free.__getitem__), ("/t", None))
            free["/t"] = 100
            d, why = E.pick_workdir("/a/6_final.odb", 1000, free.__getitem__)
            self.assertIsNone(d); self.assertIn("/a: 100 bytes free", why); self.assertIn("/t: 100 bytes free", why)
            def boom(d): raise OSError("stat failed")
            d, why = E.pick_workdir("/a/6_final.odb", 1000, boom)
            self.assertIsNone(d); self.assertIn("stat failed", why)                       # an OSError is a message, not a crash
        finally:
            tempfile.gettempdir = old

    def test_a_down_host_stays_pending(self):
        rows = self.rows(["/x/xbase/6_final.odb"])
        def push(h, s, d): raise OSError("host down")
        self.assertEqual(E.work(rows, [], E.load_index(self.root), self.root, push), [])


class OriginalKit(unittest.TestCase):
    def setUp(self):
        self.root, self.rid = mk_export(); os.makedirs(self.root + "/s81/elemA/view"); open(self.root + "/s81/elemA/view/face_guard.json", "w").write("FG")
        self.sha = hashlib.sha256(b"FG").hexdigest()

    def prov(self, by):
        return {"kit": {"module": "elemA"}, "export": {"signoff_sha256": self.rid, "odb": "/x/6_final.odb"}}

    def test_every_missing_path_is_queued_original_kit_rows_carry_the_store_sha_and_skips_are_reasoned(self):
        rows, skips = E.restore_rows_ex([("/orig/kit/face_guard.json", "by1"), ("/x/6_final.odb", "by2"), ("/orig/y", "by3")], lambda b: None if b == "by3" else self.prov(b), "epyc10",
                                       sha_of=lambda rid, p: self.sha)
        self.assertEqual([(r["key"], r["module"]) for r in rows], [("original-kit", "elemA"), ("odb", "elemA")])
        self.assertEqual(rows[0]["sha256"], self.sha); self.assertEqual(len(skips), 1); self.assertIn("unreadable", skips[0][1])

    def test_a_row_without_a_record_id_is_skipped_with_the_reason(self):
        rows, skips = E.restore_rows_ex([("/orig/z", "by")], lambda b: {"kit": {}, "export": {}}, "h")
        self.assertEqual(rows, []); self.assertIn("no export.signoff_sha256", skips[0][1])

    def test_worker_restores_an_original_kit_file_by_name_and_expected_hash_only(self):
        row = E.restore_rows([("/orig/kit/face_guard.json", "by")], self.prov, "epyc10", sha_of=lambda r, p: self.sha)[0]
        pushed = []
        done = E.work([row], [], E.load_index(self.root), self.root, lambda h, s, d: pushed.append((s and os.path.basename(s), d)))
        self.assertEqual((done[0]["status"], pushed), ("DONE", [("face_guard.json", "/orig/kit/face_guard.json")]))
        bad = dict(row, sha256="0" * 64, path="/orig/kit/other_fg.json"); bad["path"] = "/orig/kit/face_guard.json"
        d2 = E.work([bad], [], E.load_index(self.root), self.root, lambda *a: pushed.append(a))
        self.assertEqual(d2[0]["status"], "UNRESTORABLE"); self.assertIn("recorded sha256", d2[0]["why"])

    def test_unknown_hash_is_accepted_only_for_a_unique_name(self):
        row = E.restore_rows([("/orig/kit/face_guard.json", "by")], self.prov, "h", sha_of=lambda r, p: "")[0]
        self.assertIn("expected hash unknown", row["note"])
        self.assertEqual(E.work([row], [], E.load_index(self.root), self.root, lambda *a: 0)[0]["status"], "DONE")
        open(self.root + "/s81/elemA/face_guard.json", "w").write("OTHER")                   # a second candidate: ambiguous, never guessed
        self.assertEqual(E.work([row], [], E.load_index(self.root), self.root, lambda *a: 0)[0]["status"], "UNRESTORABLE")


class SplitArchive(unittest.TestCase):
    def test_mirror_database_resolves_when_archive_has_only_metadata(self):
        row = {
            "record": "c" * 64,
            "db": "",
            "rtx_db": f"{E.MIRROR_ROOT}/s81/elem/6_final.odb",
            "meta": f"{E.ARCHIVE_ROOT}/s81/elem/signoff.json",
            "sha256": "f" * 64,
        }
        odb = "/kit/6_final.odb"
        request = {"record": row["record"], "key": "odb", "path": odb}
        self.assertEqual(
            E.resolve(request, [row], "/mirror"),
            ("odb", "/mirror/s81/elem/6_final.odb", row["sha256"]),
        )
        items, bad = E.plan(
            [(odb, "/view/provenance.json")],
            lambda _: {"export": {"odb": odb, "signoff_sha256": row["record"]}},
            [row], "/mirror",
        )
        self.assertEqual((items, bad), ([(odb, "odb", "/mirror/s81/elem/6_final.odb", row["sha256"])], []))
        # 12-25: an empty db column means the folder of the row; absent there is a refusal, never a guess
        self.assertEqual(E.resolve(request, [row], E.ARCHIVE_ROOT), ("odb", f"{E.ARCHIVE_ROOT}/s81/elem/6_final.odb", row["sha256"]))
        kind, why, _ = E.resolve(request, [row], E.ARCHIVE_ROOT, exists=lambda p: False)
        self.assertIsNone(kind)
        self.assertIn("export file missing", why)
        self.assertEqual(
            E.resolve(dict(request, key="signoff"), [row], E.ARCHIVE_ROOT),
            ("signoff", row["meta"], f'id:{row["record"]}'),
        )
