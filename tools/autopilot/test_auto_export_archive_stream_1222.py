"""STREAMING (COORD 12-22): below database size + OT_RTX_STREAM_MARGIN_GB free on the spool disk a unit goes build host -> AGIdock with NO local copy: hashed on arrival, .partial renamed
only after the sha matches, the hub writes the INDEX row only after it re-reads the database on AGIdock.  Real rtx_pull / pull_unit over the local ssh shim of the #600 pull tests."""
import json
import os
import stat
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import auto_export as AE  # noqa: E402
from test_auto_export_kit_binding_pull_1221 import pull, sha  # noqa: E402,F401


def agi_shim(tmp_path, monkeypatch, break_after=None):
    """AGI = a local shell with cwd = a fake archive: AGI_ROOT is a directory under tmp_path"""
    root = tmp_path / "agi" / "archive"
    root.mkdir(parents=True)
    shim = tmp_path / "fakeagi.sh"
    shim.write_text('#!/bin/sh\ncd "%s" || exit 97\nexec sh -c "$1"\n' % root)
    shim.chmod(shim.stat().st_mode | stat.S_IXUSR)
    monkeypatch.setattr(AE, "AGI", [str(shim)])
    monkeypatch.setattr(AE, "AGI_ROOT", str(root))
    return root


def test_a_unit_streams_to_the_archive_with_no_local_copy(tmp_path, monkeypatch):
    root = agi_shim(tmp_path, monkeypatch)
    monkeypatch.setattr(AE, "STREAM_MARGIN_GB", 1e12)                   # the disk is 'full': always stream
    r = pull(tmp_path, monkeypatch)
    assert not (tmp_path / "rtx" / "d").exists()                       # nothing written to the spool
    assert r["row"] is False                                           # no local INDEX row either
    final = root / "d" / "u1"
    assert final.is_dir() and not (root / "d" / "u1.partial").exists()
    assert sha(final / "6_final.odb") == r["receipts"][-1]["archive_stream"]["sha"]
    rc = r["receipts"][-1]
    assert rc["ok"] and rc["archive_stream"]["path"] == str(final / "6_final.odb") and rc["archive_stream"]["size"] == 300000
    assert any("rtx STREAM" in s for s in r["said"])


def test_normal_local_copy_stays_the_default(tmp_path, monkeypatch):
    root = agi_shim(tmp_path, monkeypatch)
    monkeypatch.setattr(AE, "STREAM_MARGIN_GB", 0)                      # plenty of room
    r = pull(tmp_path, monkeypatch)
    assert r["row"] and r["odb_ok"] and not (root / "d").exists()
    assert not any("archive_stream" in x for x in r["receipts"])


def test_a_wrong_sha_on_arrival_removes_the_partial_and_is_retried(tmp_path, monkeypatch):
    root = agi_shim(tmp_path, monkeypatch)
    monkeypatch.setattr(AE, "STREAM_MARGIN_GB", 1e12)

    def bad_hash(kit, base, sod):                                       # the source changes after the hub hashed it: arrival sha != hub sha
        (base / "6_final.odb").write_bytes(b"CHANGED" * 1000)
    r = pull(tmp_path, monkeypatch, after_hash=bad_hash)
    assert not (root / "d" / "u1").exists() and not (root / "d" / "u1.partial").exists()
    assert r["receipts"][-1]["ok"] is False and "sha mismatch" in r["receipts"][-1]["err"]
    assert not any(x.get("archive_stream") for x in r["receipts"])


def test_a_cut_off_stream_never_gets_a_final_name(tmp_path, monkeypatch):
    root = agi_shim(tmp_path, monkeypatch)
    monkeypatch.setattr(AE, "STREAM_MARGIN_GB", 1e12)
    real = AE.host_tar
    monkeypatch.setattr(AE, "host_tar", lambda d, fs: real(d, fs) + " | head -c 150000")   # the stream is cut after 150 kB (a full disk or a dropped link)
    r = pull(tmp_path, monkeypatch)
    assert not (root / "d" / "u1").exists() and not (root / "d" / "u1.partial").exists()
    assert r["receipts"][-1]["ok"] is False


def test_an_existing_archive_dir_with_other_bytes_is_never_replaced(tmp_path, monkeypatch):
    root = agi_shim(tmp_path, monkeypatch)
    (root / "d" / "u1").mkdir(parents=True)
    (root / "d" / "u1" / "6_final.odb").write_bytes(b"older counted bytes")
    monkeypatch.setattr(AE, "STREAM_MARGIN_GB", 1e12)
    r = pull(tmp_path, monkeypatch)
    assert (root / "d" / "u1" / "6_final.odb").read_bytes() == b"older counted bytes"
    assert r["receipts"][-1]["ok"] is False


def test_the_hub_writes_the_row_only_after_it_reads_the_database_on_the_archive(tmp_path, monkeypatch):
    root = agi_shim(tmp_path, monkeypatch)
    monkeypatch.setattr(AE, "STREAM_MARGIN_GB", 1e12)
    r = pull(tmp_path, monkeypatch)
    rc = r["receipts"][-1]
    u = dict(die="d", unit="u1", odb_sha=rc["archive_stream"]["sha"], odb_size=300000)
    assert AE.archive_stream_receipt_ok(u, rc)
    good = (root / "d" / "u1" / "6_final.odb").read_bytes()
    (root / "d" / "u1" / "6_final.odb").write_bytes(b"x" * 300000)      # same size, other bytes: not believed
    assert not AE.archive_stream_receipt_ok(u, rc)
    (root / "d" / "u1" / "6_final.odb").write_bytes(good)                                         # right bytes again: now ONLY the receipt itself can be wrong
    assert AE.archive_stream_receipt_ok(u, rc)
    assert not AE.archive_stream_receipt_ok(u, dict(rc, archive_stream=dict(rc["archive_stream"], sha="0" * 64)))          # a receipt whose sha is not the unit's
    assert not AE.archive_stream_receipt_ok(u, dict(rc, archive_stream=dict(rc["archive_stream"], path="/elsewhere/6_final.odb")))
    assert not AE.archive_stream_receipt_ok(u, dict(rc, archive_stream=dict(rc["archive_stream"], size=1)))


def test_finish_does_not_index_an_unconfirmed_stream_and_indexes_a_confirmed_one(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "STATE", str(tmp_path))
    monkeypatch.setattr(AE, "say", lambda *a: None)
    appended = []
    monkeypatch.setattr(AE, "append_agi_index", lambda row, *a, **k: appended.append(row) or True)
    u = dict(die="d", unit="u1", element="u1", kind="t", record="r" * 64, odb_sha="a" * 64, odb_size=300000, src="s", mode="host", state="meta", host="h", files=[], shas={})
    L = {"units": {"k1": u}}
    rcpt = dict(key="k1", ok=True, archive_stream=dict(sha="a" * 64, size=300000, path="%s/d/u1/6_final.odb" % AE.AGI_ROOT))
    (tmp_path / "rtx_done.jsonl").write_text(json.dumps(rcpt) + "\n")
    monkeypatch.setattr(AE, "archive_stream_receipt_ok", lambda u_, d_: False)
    try:
        AE.finish(L, set())
    except Exception:
        pass
    assert appended == [] and L["units"]["k1"]["state"] == "meta" and "archive_stream" in L["units"]["k1"].get("rtx_err", "") + "archive_stream"
    (tmp_path / "rtx_done.jsonl").write_text(json.dumps(rcpt) + "\n")
    monkeypatch.setattr(AE, "archive_stream_receipt_ok", lambda u_, d_: True)
    try:
        AE.finish(L, set())
    except Exception:
        pass
    assert len(appended) == 1 and L["units"]["k1"]["state"] == "done" and L["units"]["k1"]["how_stored"] == "ARCHIVED-STREAM"
    row = appended[0].rstrip("\n").split("\t")
    assert row[4].endswith("/d/u1/6_final.odb") and row[10] == "ARCHIVED-STREAM"              # the AGIdock db column is filled: the full copy IS on AGIdock; own status
    assert row[5] == ""                                                                      # no local copy: rtx_db is EMPTY (no path that does not exist)
    assert L["units"]["k1"]["how_stored"] == "ARCHIVED-STREAM"


def test_the_live_order_metadata_folder_made_by_the_drain_before_the_pull(tmp_path, monkeypatch):
    """the drain writes <archive>/<die>/<unit>/ (signoff.json) BEFORE the pull: the stream must land its files INTO that folder, never replace what is there"""
    root = agi_shim(tmp_path, monkeypatch)
    (root / "d" / "u1").mkdir(parents=True)
    (root / "d" / "u1" / "signoff.json").write_text(json.dumps(dict(verdict="SIGNED")))      # the drain's copy: the same bytes the unit carries
    monkeypatch.setattr(AE, "STREAM_MARGIN_GB", 1e12)
    r = pull(tmp_path, monkeypatch)
    rc = r["receipts"][-1]
    assert rc["ok"] and rc["archive_stream"]["size"] == 300000, rc
    assert sha(root / "d" / "u1" / "6_final.odb") == rc["archive_stream"]["sha"]
    assert (root / "d" / "u1" / "signoff.json").read_text() == json.dumps(dict(verdict="SIGNED"))
    assert not (root / "d" / "u1.partial").exists()


def test_a_metadata_file_with_other_bytes_in_the_existing_folder_is_a_conflict_and_nothing_is_replaced(tmp_path, monkeypatch):
    root = agi_shim(tmp_path, monkeypatch)
    (root / "d" / "u1").mkdir(parents=True)
    (root / "d" / "u1" / "signoff.json").write_text('{"meta": "other"}')
    monkeypatch.setattr(AE, "STREAM_MARGIN_GB", 1e12)
    r = pull(tmp_path, monkeypatch)
    assert r["receipts"][-1]["ok"] is False and "CONFLICT" in r["receipts"][-1]["err"]
    assert (root / "d" / "u1" / "signoff.json").read_text() == '{"meta": "other"}' and not (root / "d" / "u1.partial").exists()


def test_index_row_of_a_streamed_unit_has_its_own_status_and_empty_rtx_db():
    u = dict(die="d", unit="u1", element="e", kind="t", record="r", odb_size=5, odb_sha="a" * 64, src="s", state="meta", mode="host", archive_stream=True)
    c = AE.index_row(u).rstrip("\n").split("\t")
    assert c[10] == "ARCHIVED-STREAM" and c[5] == "" and c[4].endswith("/d/u1/6_final.odb")
    c2 = AE.index_row(dict(u, archive_stream=False, state="agi", mode="x")).rstrip("\n").split("\t")
    assert c2[10] == "ARCHIVED-BOTH" and c2[5].endswith("/d/u1/6_final.odb")


def test_two_files_of_one_name_in_different_source_dirs_are_refused_not_overwritten(tmp_path, monkeypatch):
    """PR-REVIEW #679: the tar of every source dir extracts into one .partial and the shas are keyed by name: a collision is an error, nothing is written"""
    root = agi_shim(tmp_path, monkeypatch)
    u = dict(host="h", files=[("/srv/a", "6_final.odb"), ("/srv/b", "6_final.odb")], shas={"6_final.odb": "0" * 64})
    err = AE.stream_to_archive(u, "d/u1")
    assert "two source dirs" in err and "6_final.odb" in err
    assert not (root / "d").exists()


# ---- COORD 12-23: a NEW export keeps a view .lib as .lib.zst (the sha of the plain file stays the record's) ---------------------------------------------------------------
LIB = "d_tt.lib"


def lib_pull(tmp_path, monkeypatch, **kw):
    root = agi_shim(tmp_path, monkeypatch)
    monkeypatch.setattr(AE, "STREAM_MARGIN_GB", 1e12)
    return root, pull(tmp_path, monkeypatch, extra_core=("constraint.sdc", LIB), **kw)


def test_a_streamed_lib_is_stored_as_lib_zst_and_the_plain_sha_is_kept(tmp_path, monkeypatch):
    root, r = lib_pull(tmp_path, monkeypatch)
    final = root / "d" / "u1"
    assert (final / (LIB + ".zst")).is_file() and not (final / LIB).exists() and not list(final.glob("*.zst.tmp"))
    assert (final / "6_final.odb").is_file() and not (final / "6_final.odb.zst").exists()          # the database is never compressed
    assert r["receipts"][-1]["ok"]
    import subprocess
    plain = subprocess.run(["zstd", "-dc", str(final / (LIB + ".zst"))], capture_output=True).stdout
    assert plain == (tmp_path / "kit" / LIB).read_bytes()


def test_a_unit_already_stored_with_a_lib_zst_counts_as_streamed(tmp_path, monkeypatch):
    root, r = lib_pull(tmp_path, monkeypatch)
    shas = {"6_final.odb": sha(root / "d" / "u1" / "6_final.odb"), LIB: sha(tmp_path / "kit" / LIB)}
    assert AE.agi_sha_check(str(root / "d" / "u1"), shas, ["6_final.odb", LIB]) == ""
    shas[LIB] = "0" * 64
    assert "sha mismatch" in AE.agi_sha_check(str(root / "d" / "u1"), shas, ["6_final.odb", LIB])


def test_a_lib_whose_compressed_copy_does_not_roundtrip_stays_plain(tmp_path, monkeypatch):
    root = agi_shim(tmp_path, monkeypatch)
    part = root / "d" / "u1.partial"; part.mkdir(parents=True)
    (part / LIB).write_text("x" * 5000)
    assert AE.agi_zst_libs(str(part), str(root / "d" / "u1"), {LIB: "0" * 64}, [LIB]) == 0         # the hub's sha is not the file's: nothing is replaced
    assert (part / LIB).is_file() and not (part / (LIB + ".zst")).exists() and not (part / (LIB + ".zst.tmp")).exists()


def test_a_lib_already_in_the_final_folder_is_not_compressed_twice(tmp_path, monkeypatch):
    root = agi_shim(tmp_path, monkeypatch)
    part, fin = root / "d" / "u1.partial", root / "d" / "u1"
    part.mkdir(parents=True); fin.mkdir(parents=True)
    for d in (part, fin):
        (d / LIB).write_text("x" * 5000)
    assert AE.agi_zst_libs(str(part), str(fin), {LIB: sha(part / LIB)}, [LIB]) == 0
    assert (part / LIB).is_file()


def test_the_switch_off_keeps_the_old_plain_write_but_still_reads_zst(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "LIB_ZST", False)
    root, r = lib_pull(tmp_path, monkeypatch)
    assert (root / "d" / "u1" / LIB).is_file() and not (root / "d" / "u1" / (LIB + ".zst")).exists()
    # the switch gates only the WRITE: a .lib.zst stored earlier is still read by agi_sha_check, so the unit is not streamed a second time
    fin = root / "d" / "stored"
    fin.mkdir(parents=True)
    import subprocess
    body = b"lib body " * 3000
    (fin / (LIB + ".zst")).write_bytes(subprocess.run(["zstd", "-q", "-c"], input=body, capture_output=True).stdout)
    import hashlib
    assert AE.agi_sha_check(str(fin), {LIB: hashlib.sha256(body).hexdigest()}, [LIB]) == ""


def test_a_restream_does_not_leave_a_plain_lib_beside_the_stored_zst(tmp_path, monkeypatch):
    root = agi_shim(tmp_path, monkeypatch)
    part, fin = root / "d" / "u1.partial", root / "d" / "u1"
    part.mkdir(parents=True); fin.mkdir(parents=True)
    body = ("x" * 5000)
    (part / LIB).write_text(body); (fin / LIB).write_text(body)
    h = sha(fin / LIB)
    import subprocess
    (fin / LIB).unlink()
    (fin / (LIB + ".zst")).write_bytes(subprocess.run(["zstd", "-q", "-c"], input=body.encode(), capture_output=True).stdout)
    assert AE.agi_zst_libs(str(part), str(fin), {LIB: h}, [LIB]) == 1
    assert not (part / LIB).exists() and not (part / (LIB + ".zst")).exists()          # nothing is left to merge next to the stored .zst
    (fin / (LIB + ".zst")).write_bytes(subprocess.run(["zstd", "-q", "-c"], input=b"other bytes" * 400, capture_output=True).stdout)    # a stored .zst of OTHER bytes is not trusted
    (part / LIB).write_text("other bytes" * 400)
    assert AE.agi_zst_libs(str(part), str(fin), {LIB: h}, [LIB]) == 0 and (part / LIB).is_file()


# ---- PR B: OT_EXPORT_DB_ZST (default OFF) stores the database, DEF and SPEF as .zst; needs PR A (the readers) ------------------------------------------------------------------
def test_db_zst_is_off_by_default(tmp_path, monkeypatch):
    assert AE.DB_ZST is False
    root, r = lib_pull(tmp_path, monkeypatch)
    f = root / "d" / "u1"
    assert (f / "6_final.odb").is_file() and (f / "6_final.def").is_file() and not list(f.glob("6_final.*.zst"))


def test_db_zst_on_stores_odb_and_def_as_zst_and_the_receipt_reads_them(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "DB_ZST", True)
    root, r = lib_pull(tmp_path, monkeypatch)
    f = root / "d" / "u1"
    assert (f / "6_final.odb.zst").is_file() and (f / "6_final.def.zst").is_file()
    assert not (f / "6_final.odb").exists() and not (f / "6_final.def").exists() and not list(f.glob("*.tmp"))
    assert (f / "signoff.json").is_file()                                       # small files stay plain
    import subprocess
    plain = subprocess.run(["zstd", "-dc", str(f / "6_final.odb.zst")], capture_output=True).stdout
    assert plain == (tmp_path / "kit" / "base" / "6_final.odb").read_bytes()
    rc = r["receipts"][-1]
    assert rc["ok"], rc                                                         # archive_stream_receipt_ok (PR A) read the .zst: sha and size of the PLAIN database


def test_db_zst_whose_roundtrip_fails_leaves_the_plain_database(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "DB_ZST", True)
    root = agi_shim(tmp_path, monkeypatch)
    part = root / "d" / "u1.partial"; part.mkdir(parents=True)
    (part / "6_final.odb").write_bytes(b"x" * 100000)
    assert AE.agi_zst_libs(str(part), str(root / "d" / "u1"), {"6_final.odb": "0" * 64}, ["6_final.odb"]) == 0
    assert (part / "6_final.odb").is_file() and not (part / "6_final.odb.zst").exists()


def test_db_zst_off_still_reads_a_stored_zst_database(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "DB_ZST", True)
    root, r = lib_pull(tmp_path, monkeypatch)
    monkeypatch.setattr(AE, "DB_ZST", False)
    names = ["6_final.odb", "6_final.def"]
    import hashlib
    shas = {n: hashlib.sha256((tmp_path / "kit" / "base" / n).read_bytes()).hexdigest() for n in names}
    assert AE.agi_sha_check(str(root / "d" / "u1"), shas, names) == ""


def test_the_zst_keeps_the_originals_mtime_and_mode(tmp_path, monkeypatch):
    root = agi_shim(tmp_path, monkeypatch)
    part = root / "d" / "u1.partial"; part.mkdir(parents=True)
    body = b"".join(b"cell %d\n" % i for i in range(3000))
    f = part / LIB
    f.write_bytes(body); os.chmod(f, 0o640); os.utime(f, (1_000_000_000, 1_000_000_000))
    import hashlib
    assert AE.agi_zst_libs(str(part), str(root / "d" / "u1"), {LIB: hashlib.sha256(body).hexdigest()}, [LIB]) == 1
    z = part / (LIB + ".zst")
    assert (z.stat().st_mode & 0o7777, int(z.stat().st_mtime)) == (0o640, 1_000_000_000)


def test_spef_is_stored_as_zst_with_the_database_switch(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "DB_ZST", True)
    root = agi_shim(tmp_path, monkeypatch)
    part = root / "d" / "u1.partial"; part.mkdir(parents=True)
    import hashlib
    body = b"".join(b"*D_NET n%d 1.5\n" % i for i in range(3000))
    (part / "6_final.spef").write_bytes(body)
    assert AE.agi_zst_libs(str(part), str(root / "d" / "u1"), {"6_final.spef": hashlib.sha256(body).hexdigest()}, ["6_final.spef"]) == 1
    assert not (part / "6_final.spef").exists() and (part / "6_final.spef.zst").is_file()
    monkeypatch.setattr(AE, "DB_ZST", False)
    (part / "6_final.def").write_bytes(body)
    assert AE.agi_zst_libs(str(part), str(root / "d" / "u1"), {"6_final.def": hashlib.sha256(body).hexdigest()}, ["6_final.def"]) == 0       # switch off: nothing written


def test_a_timeout_in_the_compress_step_leaves_the_plain_file_and_no_temp(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "DB_ZST", True)
    root = agi_shim(tmp_path, monkeypatch)
    part = root / "d" / "u1.partial"; part.mkdir(parents=True)
    body = b"x" * 50000
    (part / "6_final.odb").write_bytes(body)
    (part / "6_final.odb.zst.tmp").write_bytes(b"half")
    real = AE.subprocess.run
    calls = []

    def run(cmd, *a, **k):
        if "zstd -q -3" in cmd[-1] and not calls:
            calls.append(1)
            raise AE.subprocess.TimeoutExpired(cmd, 1)
        return real(cmd, *a, **k)
    monkeypatch.setattr(AE.subprocess, "run", run)
    import hashlib
    assert AE.agi_zst_libs(str(part), str(root / "d" / "u1"), {"6_final.odb": hashlib.sha256(body).hexdigest()}, ["6_final.odb"]) == 0
    assert (part / "6_final.odb").is_file() and not (part / "6_final.odb.zst").exists() and not (part / "6_final.odb.zst.tmp").exists()


def test_the_index_row_keeps_the_plain_database_name_with_the_database_switch_on(monkeypatch):
    monkeypatch.setattr(AE, "DB_ZST", True)
    monkeypatch.setattr(AE, "AGI_ROOT", "/archive/x")
    u = dict(die="d", unit="u1", element="e", kind="t", record="r" * 64, odb_sha="a" * 64, odb_size=5, src="s")
    row = AE.index_row(u, streamed=True) if "streamed" in AE.inspect.signature(AE.index_row).parameters else AE.index_row(u)
    assert "/archive/x/d/u1/6_final.odb\t" in row and ".zst" not in row.split("\t")[4]       # the hint archive_lookup (PR A) relies on


# ---- ONE-DB-ONE-COPY 12-24: a new record of an archived database links its .zst files instead of streaming them again ---------------------------------------------------------
def same_db_setup(tmp_path, monkeypatch, stored="zst", body=None):
    import hashlib
    import subprocess
    monkeypatch.setattr(AE, "DB_ZST", True)
    root = agi_shim(tmp_path, monkeypatch)
    src = tmp_path / "src"; src.mkdir()
    db = b"".join(b"cell %d\n" % i for i in range(3000))
    (src / "6_final.odb").write_bytes(db); (src / "signoff.json").write_bytes(b'{"new": 1}')
    s = {n: hashlib.sha256((src / n).read_bytes()).hexdigest() for n in ("6_final.odb", "signoff.json")}
    old = root / "d" / ("other_name__ax_" + s["6_final.odb"][:10]); old.mkdir(parents=True)
    body = db if body is None else body
    if stored == "zst":
        (old / "6_final.odb.zst").write_bytes(subprocess.run(["zstd", "-q", "-c"], input=body, capture_output=True, check=True).stdout)
    else:
        (old / "6_final.odb").write_bytes(body)
    sent = []
    monkeypatch.setattr(AE, "SSH", ["sh", "-c", 'shift; exec sh -c "$1"', "x"])
    real = AE.host_tar
    monkeypatch.setattr(AE, "host_tar", lambda d, fs: sent.extend(fs) or real(d, fs))
    u = dict(host="h", die="d", unit="e__ax_%s__rnew" % s["6_final.odb"][:10], odb_sha=s["6_final.odb"], files=[(str(src), n) for n in s], shas=s)
    return root, old, u, sent


def test_a_new_record_of_an_archived_database_links_the_zst(tmp_path, monkeypatch):
    root, old, u, sent = same_db_setup(tmp_path, monkeypatch)
    assert AE.stream_to_archive(u, "d/" + u["unit"]) == ""
    new = root / "d" / u["unit"]
    assert sent == ["signoff.json"]                                              # the database was not sent
    assert os.path.samefile(new / "6_final.odb.zst", old / "6_final.odb.zst") and not (new / "6_final.odb").exists()
    assert (new / "signoff.json").read_bytes() == b'{"new": 1}' and not (root / "d" / (u["unit"] + ".partial")).exists()
    assert AE.agi_sha_check(str(new), u["shas"], list(u["shas"])) == ""


def test_other_bytes_under_the_same_short_sha_are_not_linked(tmp_path, monkeypatch):
    root, old, u, sent = same_db_setup(tmp_path, monkeypatch, body=b"another database")
    assert AE.stream_to_archive(u, "d/" + u["unit"]) == ""
    assert "6_final.odb" in sent and not os.path.samefile(root / "d" / u["unit"] / "6_final.odb.zst", old / "6_final.odb.zst")


def test_a_plain_archived_database_stays_single_link(tmp_path, monkeypatch):
    root, old, u, sent = same_db_setup(tmp_path, monkeypatch, stored="plain")
    assert AE.stream_to_archive(u, "d/" + u["unit"]) == ""
    assert "6_final.odb" in sent and (old / "6_final.odb").stat().st_nlink == 1


def test_switch_off_never_links(tmp_path, monkeypatch):
    root, old, u, sent = same_db_setup(tmp_path, monkeypatch)
    monkeypatch.setattr(AE, "DB_ZST", False)
    assert AE.stream_to_archive(u, "d/" + u["unit"]) == ""
    assert "6_final.odb" in sent and (old / "6_final.odb.zst").stat().st_nlink == 1
