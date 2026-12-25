"""12-07: storing a file the store already holds writes nothing."""
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ot_store as OS


def test_second_put_writes_nothing(tmp_path, monkeypatch):
    store = str(tmp_path / "store")
    f = tmp_path / "f"
    f.write_bytes(os.urandom(100000))
    sha = OS.put_file(store, str(f))
    assert OS.have(store, sha) and open(OS.obj_path(store, sha), "rb").read() == f.read_bytes()

    def no_write(*a, **k):
        raise AssertionError("wrote a temp copy of a stored object")
    monkeypatch.setattr(tempfile, "mkstemp", no_write)
    assert OS.put_file(store, str(f)) == sha
