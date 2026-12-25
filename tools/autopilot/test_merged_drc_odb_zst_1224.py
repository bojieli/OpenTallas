"""DB-ZST 12-24: a unit whose database the archive stores only as 6_final.odb.zst is found by the merged-DRC queue and reaches the build host as the plain 6_final.odb"""
import hashlib
import subprocess

import pytest

import merged_drc_queue as Q

DATA = b"database bytes " * 5000


def setup(tmp_path, monkeypatch, plain=None, zst=DATA):
    """a real archive tree listed by the real archived(); ssh to the archive and to the build host both run locally"""
    arch, exp = tmp_path / "arch", tmp_path / "exp"
    u = arch / "d" / "u1"
    u.mkdir(parents=True)
    (exp / "d" / "u1").mkdir(parents=True)
    (u / "signoff.json").write_text("{}")
    if plain is not None:
        (u / "6_final.odb").write_bytes(plain)
    if zst is not None:
        (u / "6_final.odb.zst").write_bytes(subprocess.run(["zstd", "-3", "-c"], input=zst, capture_output=True, check=True).stdout)
    monkeypatch.setattr(Q, "EXPORT", exp)
    monkeypatch.setattr(Q, "ARCHIVE", "u@h:%s" % arch)
    monkeypatch.setattr(Q, "_ARCHIVED", [])
    monkeypatch.setattr(Q, "archive_cmd", lambda cmd: ["sh", "-c", cmd])
    monkeypatch.setattr(Q, "SSH", ["sh", "-c", 'shift; exec sh -c "$1"', "x"])      # SSH + [host, cmd] -> runs cmd here
    monkeypatch.setenv("OT_BULK_COPY_LOCK", str(tmp_path / "lock"))
    return str(exp / "d" / "u1"), tmp_path / "host" / "rec"


def test_a_database_stored_only_as_zst_is_present_and_pushed_plain(tmp_path, monkeypatch):
    d, dst = setup(tmp_path, monkeypatch)
    assert Q.present(d, "6_final.odb") is True
    assert Q.archive_rel(d, "6_final.odb") == "d/u1/6_final.odb.zst"
    Q.push(d, str(dst))
    got = dst / "6_final.odb"
    assert hashlib.sha256(got.read_bytes()).hexdigest() == hashlib.sha256(DATA).hexdigest()
    assert sorted(p.name for p in dst.iterdir()) == ["6_final.odb", "signoff.json"]        # no temp name, no .zst left


def test_a_core_build_stored_only_as_zst_is_offered(tmp_path, monkeypatch):
    d, _ = setup(tmp_path, monkeypatch)
    units = [dict(element="core__ax_1", odb_sha="ab" * 32, dir=d)]
    assert Q.core_exports(units, {"core"}, store=tmp_path / "none") == {"core__abababab": d}


def test_the_plain_database_wins_over_the_zst(tmp_path, monkeypatch):
    d, dst = setup(tmp_path, monkeypatch, plain=b"plain bytes")
    assert Q.archive_rel(d, "6_final.odb") == "d/u1/6_final.odb"
    Q.push(d, str(dst))
    assert (dst / "6_final.odb").read_bytes() == b"plain bytes"


def test_no_database_at_all_is_not_present(tmp_path, monkeypatch):
    d, dst = setup(tmp_path, monkeypatch, zst=None)
    assert Q.present(d, "6_final.odb") is False
    Q.push(d, str(dst))
    assert not (dst / "6_final.odb").exists()


def test_a_cut_zst_leaves_no_database_on_the_build_host(tmp_path, monkeypatch):
    d, dst = setup(tmp_path, monkeypatch)
    z = tmp_path / "arch" / "d" / "u1" / "6_final.odb.zst"
    z.write_bytes(z.read_bytes()[:-20])
    with pytest.raises(subprocess.CalledProcessError):
        Q.push(d, str(dst))
    assert [p.name for p in dst.iterdir()] == []
