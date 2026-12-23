"""DB-ZST (PR A, readers only): a stored <name>.zst counts for <name> where the archive is read -- by the DECOMPRESSED size and sha256, never by the
compressed bytes; a broken or truncated .zst is a mismatch (never 'missing', never ok).  Nothing writes a .zst here: the writer is a later PR."""
import hashlib
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import auto_export as AE  # noqa: E402
from test_auto_export_archive_stream_1222 import agi_shim  # noqa: E402

BODY = b"".join(hashlib.sha256(str(i).encode()).digest() for i in range(6000))      # incompressible-ish: the .zst is long enough to corrupt in the middle


def sha(b):
    return hashlib.sha256(b).hexdigest()


def zst(path, body=BODY):
    path.write_bytes(subprocess.run(["zstd", "-q", "-c"], input=body, capture_output=True).stdout)


def chk(path, want=None, size=len(BODY)):
    return AE.bytes_check(str(path), size, want or sha(BODY), {}, time.time(), 3600, time.time() + 60)[0]


def test_a_zst_is_checked_by_its_decompressed_size_and_sha(tmp_path):
    f = tmp_path / "6_final.odb.zst"; zst(f)
    assert chk(f) == "ok"
    assert chk(f, want="0" * 64) == "sha"
    assert chk(tmp_path / "nothing.odb.zst") == "missing"


def test_the_sha_of_the_compressed_bytes_is_never_accepted(tmp_path):
    f = tmp_path / "6_final.odb.zst"; zst(f)
    assert chk(f, want=sha(f.read_bytes())) == "sha"            # a reader that hashed the .zst itself would say ok here


def test_a_truncated_or_corrupt_zst_is_a_mismatch_not_ok_and_not_missing(tmp_path):
    f = tmp_path / "6_final.odb.zst"; zst(f)
    good = f.read_bytes()
    f.write_bytes(good[:len(good) // 2])
    assert chk(f) == "sha"
    f.write_bytes(good[:100] + bytes([good[100] ^ 1]) + good[101:])
    assert chk(f) == "sha"
    zst(f, BODY[:-1])                                           # a valid .zst of one byte less: the size differs
    assert chk(f) == "sha"


def test_the_lookup_finds_a_database_stored_as_zst_through_the_index_hint(tmp_path):
    d = tmp_path / "die" / "u1"; d.mkdir(parents=True)
    zst(d / "6_final.odb.zst")
    res = AE.archive_lookup([[sha(BODY), len(BODY), [str(d / "6_final.odb")]]], str(tmp_path), str(tmp_path / "c.json"), 60, 3600)
    assert res[0][1] == "ok" and res[0][2] == str(d / "6_final.odb.zst")
    res = AE.archive_lookup([[sha(BODY), len(BODY), []]], str(tmp_path), str(tmp_path / "c2.json"), 60, 3600)
    assert res[0][1] == "none"                                  # with no INDEX hint the size walk cannot see a compressed file: it stays 'not archived' (fail closed)
    (d / "6_final.odb.zst").write_bytes(b"not zstd")
    res = AE.archive_lookup([[sha(BODY), len(BODY), [str(d / "6_final.odb")]]], str(tmp_path), str(tmp_path / "c3.json"), 60, 3600)
    assert res[0][1] == "sha"                                   # broken: a mismatch, loud in the header counts


def test_the_plain_file_still_wins_and_checks_as_before(tmp_path):
    d = tmp_path / "die" / "u1"; d.mkdir(parents=True)
    (d / "6_final.odb").write_bytes(BODY)
    res = AE.archive_lookup([[sha(BODY), len(BODY), [str(d / "6_final.odb")]]], str(tmp_path), str(tmp_path / "c.json"), 60, 3600)
    assert res[0][1] == "ok" and res[0][2] == str(d / "6_final.odb")


def receipt(tmp_path, monkeypatch, place):
    root = agi_shim(tmp_path, monkeypatch)
    d = root / "d" / "u1"; d.mkdir(parents=True)
    place(d)
    u = dict(die="d", unit="u1", odb_sha=sha(BODY), odb_size=len(BODY))
    path = "%s/d/u1/6_final.odb" % root
    return AE.archive_stream_receipt_ok(u, dict(archive_stream=dict(sha=sha(BODY), size=len(BODY), path=path)))


def test_the_stream_receipt_reads_a_stored_zst_and_refuses_a_broken_one(tmp_path, monkeypatch):
    for n in "abce":
        (tmp_path / n).mkdir()
    assert receipt(tmp_path / "a", monkeypatch, lambda d: (d / "6_final.odb").write_bytes(BODY))
    assert receipt(tmp_path / "b", monkeypatch, lambda d: zst(d / "6_final.odb.zst"))
    assert not receipt(tmp_path / "c", monkeypatch, lambda d: (d / "6_final.odb.zst").write_bytes(b"junk"))
    assert not receipt(tmp_path / "e", monkeypatch, lambda d: None)                        # nothing stored: not ok


def test_a_wrong_expected_size_is_a_mismatch_even_when_the_sha_matches(tmp_path):
    f = tmp_path / "6_final.odb.zst"; zst(f)
    assert chk(f, size=len(BODY) + 1) == "sha"
