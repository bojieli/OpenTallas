"""REBIND 12-25 (QC-SIGN-B): a record of a kitless.py session names its libraries as /nomcap/X and /work/macros/X; rebind hashes the host files, and refuses a changed one"""
import hashlib, os, sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import signoff as S                                                               # noqa: E402


@pytest.fixture
def case(tmp_path, monkeypatch):
    kit, nom = tmp_path / "kit", tmp_path / "nomcap"
    files = {"/nomcap/inv.lib.gz": nom / "inv.lib.gz", "/work/nomcap/seq.lib": nom / "seq.lib", "/work/macros/ram.lib": kit / "macros/ram.lib", "/work/kit/a.lib": kit / "a.lib", "/kit/b.lib": kit / "b.lib"}
    for i, f in enumerate(files.values()):
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(b"library %d" % i)
    monkeypatch.setattr(S, "nomcap_dir", lambda: nom)
    base = tmp_path / "base"
    base.mkdir()
    rows = [dict(path=p, sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for p, f in files.items()]
    old = dict(corners=dict(TT=dict(done=True)), library_files=dict(TT=rows))
    return files, lambda: [w for w in S.rebind_refusals(old, dict(base=str(base), kit=str(kit))) if w.startswith("library")]


def test_every_library_of_a_kitless_session_is_found(case):
    files, refused = case
    assert refused() == []
    assert {p: S.rebind_lib_host(p, files["/kit/b.lib"].parent) for p in files} == files


@pytest.mark.parametrize("path", ("/nomcap/inv.lib.gz", "/work/macros/ram.lib"))
def test_a_changed_or_missing_library_still_refuses(case, path):
    files, refused = case
    files[path].write_bytes(b"changed")
    assert refused() == ["library sha256 differs: " + path]
    files[path].unlink()
    assert refused() == ["library %s cannot be hashed now" % path]
