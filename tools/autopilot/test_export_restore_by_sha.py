"""export_restore finds a database by its sha256: one case per class of the 12-25 census (COUNT: 104 of 847 counted databases were found) and red controls with wrong bytes."""
import contextlib, hashlib, io, os, shutil, subprocess, tempfile, unittest
import export_restore as E
import restore_worker as W

HDR = "die element kind record db rtx_db size sha256 pack meta status src".split()
A, M, S = E.ARCHIVE_ROOT, E.MIRROR_ROOT, "/archive/opentallas-trials-1223"
DATA = b"ODBDATA" * 1000
SHA = hashlib.sha256(DATA).hexdigest()
OTHER = b"another design"
RID, RID2 = "a" * 64, "b" * 64


def row(**kw):
    return dict(dict.fromkeys(HDR, ""), **dict({"sha256": SHA, "record": RID, "status": "ARCHIVED-BOTH", "size": str(len(DATA))}, **kw))


def req(**kw):
    return dict({"host": "h", "path": "/kit/6_final.odb", "key": "odb", "record": RID, "module": "elem"}, **kw)


def zst(b):
    return subprocess.run(["zstd", "-q", "-c"], input=b, capture_output=True, check=True).stdout


class Tree(unittest.TestCase):
    """an archive host in a temp dir: every archive path is served from self.t + path"""
    def setUp(self):
        self.t = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.t, True); self.pushed = []; self.read = []

    def put(self, path, data=DATA):
        os.makedirs(os.path.dirname(self.t + path), exist_ok=True)
        with open(self.t + path, "wb") as f:
            f.write(data)

    def store(self, rows, cat=None):
        me = self

        class St:
            dirs = [tempfile.mkdtemp(dir=me.t)]

            def sizes(self, paths):
                return {p: os.path.getsize(me.t + p) for p in paths if os.path.isfile(me.t + p)}

            def cat(self, p):
                me.read.append(p)
                return cat(p) if cat else ["cat", me.t + p]
        St.rows = rows
        self.work = St.dirs[0]
        return St()

    def go(self, rows, request=None, corrections=(), cat=None, local=()):
        def push(h, src, dst):
            with open(src, "rb") as f:
                self.pushed.append(f.read())
        with contextlib.redirect_stdout(io.StringIO()):
            done = E.work([request or req()], [], list(local), self.t + "/no-local", push, corrections=corrections, store=self.store(rows, cat))
        self.assertEqual(os.listdir(self.work), [])                      # the work copy is always gone
        return done

    def ok(self, rows, path, **kw):
        done = self.go(rows, **kw)
        self.assertEqual(([d["status"] for d in done], self.pushed, self.read[-1:]), (["DONE"], [DATA], [path]), done)

    def refused(self, rows, *words, **kw):
        done = self.go(rows, **kw)
        self.assertEqual(([d["status"] for d in done], self.pushed), (["UNRESTORABLE"], []))
        for w in words:
            self.assertIn(w, done[0]["why"])


class Classes(Tree):
    def test_found_by_the_db_column(self):
        self.put(A + "/s81/e/6_final.odb"); self.ok([row(db=A + "/s81/e/6_final.odb")], A + "/s81/e/6_final.odb")

    def test_empty_db_column_takes_the_folder_of_the_row_plain_or_zst(self):
        r = row(rtx_db=M + "/s81/e__ax_1/6_final.odb", status="RTX-FULL-AGI-META")
        self.put(A + "/s81/e__ax_1/6_final.odb"); self.ok([r], A + "/s81/e__ax_1/6_final.odb")
        self.pushed.clear(); os.unlink(self.t + A + "/s81/e__ax_1/6_final.odb")
        self.put(A + "/s81/e__ax_1/6_final.odb.zst", zst(DATA)); self.ok([r], A + "/s81/e__ax_1/6_final.odb.zst")

    def test_empty_db_and_rtx_db_columns_take_the_folder_of_the_sign_off_file(self):
        self.put(A + "/s81/e/6_final.odb"); self.ok([row(meta=A + "/s81/e/signoff.json")], A + "/s81/e/6_final.odb")

    def test_a_unit_without_a_record_id_is_found_by_its_database_sha(self):
        self.put(A + "/s81/e/6_final.odb")
        rows = [row(record=RID2, sha256="0" * 64, db=A + "/s81/x/6_final.odb"), row(record="", db=A + "/s81/e/6_final.odb")]
        self.ok(rows, A + "/s81/e/6_final.odb", request=req(record="", db_sha256=SHA))

    def test_the_named_sha_wins_over_the_first_row_of_the_record(self):
        self.put(A + "/s81/old/6_final.odb", OTHER); self.put(A + "/s81/e/6_final.odb")
        rows = [row(sha256=hashlib.sha256(OTHER).hexdigest(), db=A + "/s81/old/6_final.odb"), row(db=A + "/s81/e/6_final.odb")]
        self.ok(rows, A + "/s81/e/6_final.odb", request=req(db_sha256=SHA))
        self.pushed.clear(); self.refused(rows, "names 2 databases", "ask by database sha256")          # record only: never a guess

    def test_only_a_zst_file_is_hashed_as_the_unpacked_stream(self):
        self.put(A + "/s81/e/6_final.odb.zst", zst(DATA)); self.ok([row(db=A + "/s81/e/6_final.odb")], A + "/s81/e/6_final.odb.zst")

    def test_a_by_sha_path_of_the_side_store(self):
        p = "%s/by-sha/%s/%s.odb" % (S, SHA[:2], SHA)
        self.put(p + ".zst", zst(DATA)); self.ok([row(db=p)], p + ".zst")

    def test_paths_outside_the_stores_are_never_read(self):
        for bad in ("/etc/passwd", A + "/../../etc/passwd", S + "/../x/6_final.odb", S + "x/6_final.odb", "-", "relative/6_final.odb"):
            self.assertIsNone(E.rebase(bad, A), bad)
        self.assertIsNone(E.rebase(S + "/by-sha/x.odb", "/mirror"))       # the side stores are on the archive host only
        self.refused([row(db="/etc/passwd")], "no indexed database path")


class RedControls(Tree):
    def test_wrong_bytes_are_never_pushed_plain_or_zst(self):
        p = A + "/s81/e/6_final.odb"
        self.put(p, OTHER); self.refused([row(db=p)], p, "does not match " + SHA[:12])
        os.unlink(self.t + p); self.put(p + ".zst", zst(OTHER)); self.refused([row(db=p)], p + ".zst", "does not match " + SHA[:12])

    def test_wrong_bytes_in_the_first_place_the_next_place_is_tried(self):
        self.put(A + "/s81/e/6_final.odb", OTHER); self.put(A + "/s81/e2/6_final.odb")
        self.ok([row(db=A + "/s81/e/6_final.odb"), row(db=A + "/s81/e2/6_final.odb")], A + "/s81/e2/6_final.odb")
        self.assertEqual(self.read, [A + "/s81/e/6_final.odb", A + "/s81/e2/6_final.odb"])

    def test_a_broken_zst_is_a_final_answer_and_a_lost_connection_is_not(self):
        p = A + "/s81/e/6_final.odb"; self.put(p + ".zst", b"junk" * 100000)
        self.refused([row(db=p)], "is broken")
        self.put(p + ".zst", zst(DATA))
        self.assertEqual(self.go([row(db=p)], cat=lambda q: ["sh", "-c", "head -c 20 '%s'; exit 255" % (self.t + q)]), [])      # stays pending
        os.unlink(self.t + p + ".zst"); self.put(p)
        self.assertEqual(self.go([row(db=p)], cat=lambda q: ["sh", "-c", "cat '%s'; exit 255" % (self.t + q)]), [])
        self.assertEqual(self.pushed, [])

    def test_absent_names_every_place_and_a_deletion_the_index_knows(self):
        rows = [row(db=A + "/s81/e/6_final.odb"), row(db=A + "/s81/e/6_final.odb", status="DELETED-SUPERSEDED", src="deleted 2026-12-24, superseded by b2a5")]
        self.refused(rows, "at none of its 1 indexed places", A + "/s81/e/6_final.odb", "DELETED-SUPERSEDED", "superseded by b2a5")

    def test_unknown_sha_bad_sha_and_unknown_record_have_their_own_message(self):
        self.refused([row(db=A + "/s81/e/6_final.odb")], "no index row for database cccccccccccc", request=req(db_sha256="c" * 64))
        self.refused([row(db=A + "/s81/e/6_final.odb")], "is not a sha256", request=req(db_sha256="abc"))
        self.refused([row()], "no signed export row for record bbbbbbbbbbbb", request=req(record=RID2))
        self.refused([row(sha256="")], "index row without a sha256")

    def test_too_little_space_reads_nothing(self):
        self.put(A + "/s81/e/6_final.odb.zst", zst(DATA)); old = E.pick_workdir
        E.pick_workdir = lambda src, need, dirs=None: old(src, need, lambda d: E.ZST_MARGIN + 6999, dirs)
        try:
            self.refused([row(db=A + "/s81/e/6_final.odb")], "not enough free space", "need 7000")
        finally:
            E.pick_workdir = old
        self.assertEqual(self.read, [])


class Corrections(Tree):
    TXT = ("# comment\nindex_line\tdie\tname_in_index_or_folder\tright_name\todb_sha256\tfolder\tproof\n"
           "7\tqc\tsle_ctl\tsle_cland\t%s\tqwen_compute/sle_ctl__ax\tp\n" % SHA)

    def test_a_wrongly_named_database_is_refused_by_name_and_given_by_sha(self):
        c = E.parse_corrections(self.TXT); rows = [row(element="sle_ctl", db=A + "/qc/x/6_final.odb")]; self.put(A + "/qc/x/6_final.odb")
        self.refused(rows, "sle_ctl", "the design in it is sle_cland", request=req(module="sle_ctl"), corrections=c)
        self.ok(rows, A + "/qc/x/6_final.odb", request=req(module="sle_cland"), corrections=c); self.pushed.clear()
        self.ok(rows, A + "/qc/x/6_final.odb", request=req(module="sle_ctl", db_sha256=SHA), corrections=c)

    def test_an_old_core_is_still_given_to_the_record_that_names_it(self):
        c = E.parse_corrections(self.TXT.replace("sle_cland", "OLD CORE x, not the counted one")); self.put(A + "/qc/x/6_final.odb")
        self.ok([row(db=A + "/qc/x/6_final.odb")], A + "/qc/x/6_final.odb", request=req(module="sle_ctl"), corrections=c)

    def test_the_folder_of_the_corrections_file_is_a_place(self):
        self.put(A + "/qwen_compute/sle_ctl__ax/6_final.odb")
        self.ok([row()], A + "/qwen_compute/sle_ctl__ax/6_final.odb", request=req(db_sha256=SHA), corrections=E.parse_corrections(self.TXT))

    def test_a_file_without_the_header_is_an_error(self):
        self.assertRaises(ValueError, E.parse_corrections, "x\ty\n")


class LocalFirst(Tree):
    def test_the_local_export_is_used_before_the_archive_and_its_sha_pins_the_archive_lookup(self):
        loc = [row(db=A + "/s81/e/6_final.odb")]; os.makedirs(self.t + "/no-local/s81/e")
        with open(self.t + "/no-local/s81/e/6_final.odb", "wb") as f:
            f.write(DATA)
        self.assertEqual(self.go([], local=loc)[0]["status"], "DONE"); self.assertEqual((self.pushed, self.read), ([DATA], []))
        self.pushed.clear(); os.unlink(self.t + "/no-local/s81/e/6_final.odb")
        self.put(A + "/new/6_final.odb", OTHER); self.put(A + "/s81/e/6_final.odb")                   # the archive's index knows another database for this record: not taken
        self.ok([row(sha256=hashlib.sha256(OTHER).hexdigest(), db=A + "/new/6_final.odb"), row(record="", db=A + "/s81/e/6_final.odb")], A + "/s81/e/6_final.odb", local=loc)

    def test_a_record_the_local_index_refuses_is_not_asked_on_the_archive(self):
        self.put(A + "/s81/e/6_final.odb")
        self.refused([row(db=A + "/s81/e/6_final.odb")], "names 2 databases", local=[row(), row(sha256="d" * 64)]); self.assertEqual(self.read, [])

    def test_each_finished_row_is_reported_at_once(self):
        seen = []
        out = E.work([req(path="/a"), req(path="/b")], [], [], self.t, None, on_done=lambda r: seen.append(r["path"]))
        self.assertEqual((seen, len(out)), (["/a", "/b"], 2))


class Requests(unittest.TestCase):
    def prov(self, **ex):
        return lambda by: {"kit": {"module": "elem"}, "export": dict({"signoff_sha256": RID, "odb": "/kit/6_final.odb"}, **ex)}

    def test_queue_and_plan_carry_the_database_sha_of_the_provenance_or_the_store_record(self):
        rows = [row(sha256="d" * 64, db=A + "/s81/x/6_final.odb"), row(db=A + "/s81/e/6_final.odb")]
        for prov, sha_of in ((self.prov(odb_sha256=SHA), lambda r, p: ""), (self.prov(), lambda r, p: SHA if (r, p) == (RID, "/kit/6_final.odb") else "")):
            q = E.restore_rows([("/kit/6_final.odb", "by")], prov, "h", sha_of=sha_of)
            self.assertEqual(q[0]["db_sha256"], SHA)
            items, bad = E.plan([("/kit/6_final.odb", "by")], prov, rows, A, sha_of=sha_of)
            self.assertEqual((items, bad), ([("/kit/6_final.odb", "odb", A + "/s81/e/6_final.odb", SHA)], []))

    def test_plan_takes_the_first_place_that_exists(self):
        rows = [row(db=A + "/s81/gone/6_final.odb"), row(db=A + "/s81/e/6_final.odb")]; no = lambda r, p: ""
        items, _ = E.plan([("/kit/6_final.odb", "by")], self.prov(), rows, A, exists=lambda p: p == A + "/s81/e/6_final.odb.zst", sha_of=no)
        self.assertEqual(items[0][2], A + "/s81/e/6_final.odb")
        _, bad = E.plan([("/kit/6_final.odb", "by")], self.prov(), rows, A, exists=lambda p: False, sha_of=no)
        self.assertIn("at none of its 2 indexed places", bad[0][1])

    def test_full_record_ids_must_be_equal_short_ones_match_by_prefix(self):
        self.assertFalse(E.same_record("a" * 63 + "b", "a" * 64)); self.assertTrue(E.same_record("a" * 12, "a" * 64))
        self.assertFalse(E.same_record("", "")); self.assertFalse(E.same_record("a" * 11, "a" * 64))


class Locate(unittest.TestCase):
    def test_locate_prints_the_stored_name_per_sha(self):
        d = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, d, True)
        with open(d + "/INDEX.tsv", "w") as f:
            f.write("\t".join(HDR) + "\n" + "\t".join(row(db=A + "/s81/e/6_final.odb")[h] for h in HDR) + "\n")
        with open(d + "/ls", "w") as f:
            f.write(A + "/s81/e/6_final.odb.zst\t5\n")
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            rc = E.main(["locate", "--index", d + "/INDEX.tsv", "--listing", d + "/ls", SHA, "e" * 64])
        a, b = out.getvalue().splitlines()
        self.assertEqual((rc, a), (1, "\t".join(("", SHA, "FOUND", A + "/s81/e/6_final.odb.zst")))); self.assertIn("NOT-FOUND", b)


class Worker(Tree):
    def test_the_archive_store_reads_index_sizes_and_bytes_through_its_command(self):
        self.put(A + "/s81/e/6 final.odb.zst", zst(DATA))
        st = W.ArchiveStore(["sh", "-c"])  # the 'ssh' of this test is a shell: remote paths are given with the temp prefix
        p = self.t + A + "/s81/e/6 final.odb.zst"
        self.assertEqual(st.sizes([p, p + ".no"]), {p: os.path.getsize(p)})
        self.assertEqual(E.stream_sha(st.cat(p), True, self.t + "/out"), (SHA, None))
        self.assertRaises(OSError, st.text, "exit 255")

    def run_main(self, corr_rc=0):
        calls = []; self.put(A + "/s81/e/6_final.odb"); me = self
        os.makedirs(self.t + "/exp")
        with open(self.t + "/exp/INDEX.tsv", "w") as f:
            f.write("\t".join(HDR) + "\n")
        class R:
            def __init__(self, out="", rc=0): self.stdout, self.returncode, self.stderr = out, rc, ""
        def fake(cmd, **kw):
            calls.append((cmd[-1], kw.get("input")))
            return R(Corrections.TXT if "CORRECTIONS" in cmd[-1] else "", corr_rc if "CORRECTIONS" in cmd[-1] else 0)
        st = self.store([row(db=A + "/s81/e/6_final.odb")])
        old = W.subprocess, W.ssh_read, W.push, W.ArchiveStore
        W.subprocess = type("P", (), {"run": staticmethod(fake)})
        W.ssh_read = lambda hub, rel: [req()] if rel == W.QUEUE else []
        def push(h, src, dst):
            with open(src, "rb") as f:
                me.pushed.append(f.read())
        W.push, W.ArchiveStore = push, lambda ssh: st
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                W.main(["--export", self.t + "/exp"])
        finally:
            W.subprocess, W.ssh_read, W.push, W.ArchiveStore = old
        return calls

    def test_the_worker_pushes_from_the_archive_and_writes_the_done_row(self):
        calls = self.run_main()
        self.assertEqual(self.pushed, [DATA]); self.assertIn("restore_done", calls[-1][0]); self.assertIn('"status": "DONE"', calls[-1][1])

    def test_without_the_corrections_file_the_worker_stops(self):
        self.assertRaises(OSError, self.run_main, 1); self.assertEqual(self.pushed, [])


if __name__ == "__main__":
    unittest.main()
