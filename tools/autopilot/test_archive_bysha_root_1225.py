"""FLEET 12-25: counted databases whose only archived copy lies in <trials>/by-sha/<2 digits>/<sha>.odb.zst count as archived; nothing else outside AGI_ROOT does."""
import hashlib
import os
import subprocess
import sys
import time

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_export as AE   # noqa: E402

DATA = b"database " * 500
SHA = hashlib.sha256(DATA).hexdigest()


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "AGI_VERIFY_CACHE", str(tmp_path / "cache.json"))
    monkeypatch.setattr(AE, "agi", lambda c, input=None, timeout=None: subprocess.run(["bash", "-c", c], input=input, capture_output=True, text=True, timeout=timeout))
    (tmp_path / "arch").mkdir()
    monkeypatch.setattr(AE, "AGI_ROOT", str(tmp_path / "arch"))
    monkeypatch.setattr(AE, "AGI_BYSHA", str(tmp_path / "trials/by-sha"))
    (tmp_path / "rtx.txt").write_text("%s %d root=/r files=0\n" % (AE.RTX_REPORT_HEADER, int(time.time())))
    return tmp_path


def listed(env, rel, data=DATA, zst=True):
    f = env / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(data)
    if zst:
        subprocess.run(["zstd", "-q", "--rm", str(f)], check=True)
    rows = [["qc", "u", "t", "", str(f), "", str(len(DATA)), SHA, "", "", "ARCHIVED-STREAM", ""]]
    t = AE.build_guard_archived(rows, rtx_report=str(env / "rtx.txt"), counted={SHA}, now=int(time.time()))
    assert t.startswith(AE.ARCHIVED_HEADER + " "), t
    return [ln.split("\t")[2] for ln in t.splitlines()[1:] if ln.startswith(SHA)]


def test_the_by_sha_copy_counts(env):
    rel = "trials/by-sha/%s/%s.odb" % (SHA[:2], SHA)
    assert listed(env, rel) == [str(env / rel) + ".zst"]


@pytest.mark.parametrize("rel", ("trials/%s/%s.odb" % (SHA[:2], SHA),                 # beside the folder
                                 "trials/by-sha/%s/copy/%s.odb" % (SHA[:2], SHA),     # below it
                                 "trials/by-sha/%s/6_final.odb" % SHA[:2],            # another name
                                 "trials/by-sha/zz/%s.odb" % SHA,                     # another folder
                                 "trials/by-sha-old/%s/%s.odb" % (SHA[:2], SHA)))
def test_the_right_bytes_in_any_other_place_do_not_count(env, rel):
    assert listed(env, rel) == []


def test_the_right_name_with_other_bytes_does_not_count(env):
    assert listed(env, "trials/by-sha/%s/%s.odb" % (SHA[:2], SHA), data=DATA[:-1] + b"x") == []


def test_the_name_of_another_database_does_not_count():
    other = "b" * 64
    assert not AE.agi_archive_path("%s/%s/%s.odb.zst" % (AE.AGI_BYSHA, other[:2], other), SHA)
    assert not AE.agi_archive_path("%s/%s/../%s/%s.odb" % (AE.AGI_BYSHA, SHA[:2], SHA[:2], SHA), SHA)


def test_the_archive_itself_still_counts(env):
    assert listed(env, "arch/qc/u/6_final.odb") == [str(env / "arch/qc/u/6_final.odb.zst")]
