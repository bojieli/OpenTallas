"""DB-ZST: the layout store's locate() finds a database stored as <path>.zst (localhost path of the element page) and _cut_local decompresses it; a broken .zst fails loudly."""
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
pytest.importorskip("brotli")
import layout_store as L  # noqa: E402

BODY = b"".join(os.urandom(32) for _ in range(500))


def zst(b):
    return subprocess.run(["zstd", "-q", "-c"], input=b, capture_output=True).stdout


def page(monkeypatch, tmp_path):
    monkeypatch.setattr(L, "element_json", lambda el: {"job": "j", "db": "localhost:%s/6_final.odb" % tmp_path})
    monkeypatch.setattr(L, "ARCHIVE", tmp_path / "no_closed_archive")


def test_locate_finds_a_database_stored_only_as_zst_with_its_plain_size(tmp_path, monkeypatch):
    page(monkeypatch, tmp_path)
    (tmp_path / "6_final.odb.zst").write_bytes(zst(BODY))
    src = L.locate("el")
    assert src and src["kind"] == "archive" and src["path"] == str(tmp_path / "6_final.odb.zst") and src["size"] == len(BODY)


def test_a_plain_database_still_wins_and_nothing_stored_is_none(tmp_path, monkeypatch):
    page(monkeypatch, tmp_path)
    monkeypatch.setattr(L, "JOBS", tmp_path / "nojobs")
    assert L.locate("el") is None
    (tmp_path / "6_final.odb").write_bytes(BODY)
    (tmp_path / "6_final.odb.zst").write_bytes(zst(b"other"))
    assert L.locate("el")["path"] == str(tmp_path / "6_final.odb")


def test_cut_local_decompresses_a_zst_database_and_a_broken_one_raises(tmp_path, monkeypatch):
    monkeypatch.setattr(L, "WORK", tmp_path / "work")
    monkeypatch.setattr(L, "LOCAL_LOCK", tmp_path / "lock")
    seen = {}

    real_run = subprocess.run

    def fake_run(cmd, *a, **k):
        if cmd[0] == "bash":                                            # the decompress step: run it for real
            return real_run(cmd, *a, **k)
        seen["odb"] = next(Path(x.split("=", 1)[1]) for x in cmd if str(x).startswith("OT_DB="))
        raise RuntimeError("stop before docker")
    z = tmp_path / "6_final.odb.zst"; z.write_bytes(zst(BODY))
    monkeypatch.setattr(L.subprocess, "run", fake_run)
    with pytest.raises(RuntimeError, match="stop before docker"):
        L._cut_local("el", z, tmp_path / "out.lvp", "{}", lambda **k: None)
    assert (tmp_path / "work" / "el" / "6_final.odb").read_bytes() == BODY
    (tmp_path / "work" / "el" / "6_final.odb").unlink()
    z.write_bytes(b"junk")
    with pytest.raises(RuntimeError, match="zstd"):
        L._cut_local("el", z, tmp_path / "out.lvp", "{}", lambda **k: None)
