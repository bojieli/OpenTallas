"""cut_one.sh: a unit is cut from a plain database or from its .zst (DB-ZST), also for the AGIdock kind; nothing else is accepted."""
import hashlib
import os
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
SH = HERE / "tools" / "cut_one.sh"
pytestmark = pytest.mark.skipif(subprocess.run(["which", "zstd"], capture_output=True).returncode != 0, reason="zstd missing")
BODY = b"ODB-BYTES-" * 5000
SHA = hashlib.sha256(BODY).hexdigest()


def env(tmp_path):
    bin_ = tmp_path / "bin"; bin_.mkdir()
    (bin_ / "ot-heavy").write_text('#!/bin/bash\n# ot-heavy --mem N -- python3 -I design_export.py cut ... --db DB ... --db-label L ...\n'
                                   'shift 3\nwhile [ $# -gt 0 ]; do case "$1" in --db) db=$2;; --db-label) lab=$2;; --work) w=$2;; esac; shift; done\n'
                                   'echo "db=$db label=$lab bytes=$(wc -c < "$db") sha=$(sha256sum < "$db"|cut -c1-12)" > "$w/seen"\nexit ${FAKE_RC:-0}\n')
    (bin_ / "ot-heavy").chmod(0o755)
    (bin_ / "node").write_text("#!/bin/bash\n"); (bin_ / "node").chmod(0o755)
    e = dict(os.environ, PATH="%s:%s" % (bin_, os.environ["PATH"]), CUT_W=str(tmp_path / "W"))
    (tmp_path / "W" / "tools" / "fleet_viz").mkdir(parents=True)
    (tmp_path / "W" / "tools" / "fleet_viz" / "design_export.py").write_text("")
    return e


def run(tmp_path, e, arg, node="n1", sha=SHA):
    return subprocess.run(["bash", str(SH), node, arg] + ([sha] if sha else []), capture_output=True, text=True, env=e)


def seen(tmp_path, node="n1"):
    return (tmp_path / "W" / "cut" / node / "seen").read_text()


def test_a_plain_database_is_used_in_place_and_a_zst_is_decompressed_then_the_work_file_removed(tmp_path):
    e = env(tmp_path)
    plain = tmp_path / "u" / "6_final.odb"; plain.parent.mkdir(); plain.write_bytes(BODY)
    r = run(tmp_path, e, "signed-export-1114|%s" % plain)
    assert r.returncode == 0 and "db=%s " % plain in seen(tmp_path) and "label=rtx-pro:" in seen(tmp_path), r.stdout + r.stderr
    z = tmp_path / "u" / "6_final.odb"; plain.unlink()
    subprocess.run(["zstd", "-q", "-f", "-o", str(z) + ".zst", "-"], input=BODY, check=True)
    for arg in ("opentallas-signed-1114|%s" % z, "opentallas-signed-1114|%s.zst" % z):          # the plain name with only the .zst there, or the .zst named
        r = run(tmp_path, e, arg, node="n2" if arg.endswith("odb") else "n3")
        assert r.returncode == 0, r.stdout + r.stderr
    for node in ("n2", "n3"):
        s = seen(tmp_path, node)
        assert "bytes=%d" % len(BODY) in s and "label=agidock:" in s and "/W/db/%s/6_final.odb" % node in s
        assert not (tmp_path / "W" / "db" / node).exists()                                          # the decompressed work copy is gone


def test_a_broken_zst_and_a_missing_database_and_an_unknown_kind_cut_nothing(tmp_path):
    e = env(tmp_path)
    z = tmp_path / "u" / "6_final.odb.zst"; z.parent.mkdir(); z.write_bytes(b"junk")
    r = run(tmp_path, e, "opentallas-signed-1114|%s" % z)
    assert r.returncode == 2 and "UNZSTD_FAIL" in r.stdout and not (tmp_path / "W" / "db" / "n1").exists()
    r = run(tmp_path, e, "opentallas-signed-1114|%s" % (tmp_path / "none" / "6_final.odb"))
    assert r.returncode == 4 and "SKIP no local copy" in r.stdout
    r = run(tmp_path, e, "somewhere-else|%s" % z)
    assert r.returncode == 4 and "SKIP no local archive copy" in r.stdout
    assert not (tmp_path / "W" / "cut" / "n1" / "seen").exists()


def test_a_closed_archive_zst_still_works(tmp_path):
    e = env(tmp_path)
    z = tmp_path / "c" / "6_final.odb.zst"; z.parent.mkdir()
    subprocess.run(["zstd", "-q", "-f", "-o", str(z), "-"], input=BODY, check=True)
    r = run(tmp_path, e, "closed_archive|%s" % z)
    assert r.returncode == 0 and "bytes=%d" % len(BODY) in seen(tmp_path), r.stdout + r.stderr


def test_a_leftover_work_file_is_never_reused_and_the_copy_is_checked_against_the_sha(tmp_path):
    e = env(tmp_path)
    z = tmp_path / "u" / "6_final.odb.zst"; z.parent.mkdir()
    subprocess.run(["zstd", "-q", "-f", "-o", str(z), "-"], input=BODY, check=True)
    left = tmp_path / "W" / "db" / "n1"; left.mkdir(parents=True)
    (left / "6_final.odb").write_bytes(b"x" * 100); (left / "6_final.odb.tmp").write_bytes(b"y" * 7)       # an old, unchecked leftover
    r = run(tmp_path, e, "opentallas-signed-1114|%s" % z)
    assert r.returncode == 0 and "bytes=%d" % len(BODY) in seen(tmp_path) and "sha=%s" % SHA[:12] in seen(tmp_path), r.stdout + r.stderr
    (tmp_path / "W" / "cut" / "n1" / "seen").unlink()
    r = run(tmp_path, e, "opentallas-signed-1114|%s" % z, sha="0" * 64)                                       # a valid zst of other bytes
    assert r.returncode == 2 and "expected sha256" in r.stdout and not (tmp_path / "W" / "db" / "n1").exists()
    assert not (tmp_path / "W" / "cut" / "n1" / "seen").exists()


def test_no_expected_sha_refuses_a_zst_and_the_ax_token_of_the_path_is_the_default(tmp_path):
    e = env(tmp_path)
    z = tmp_path / "u" / "6_final.odb.zst"; z.parent.mkdir()
    subprocess.run(["zstd", "-q", "-f", "-o", str(z), "-"], input=BODY, check=True)
    r = run(tmp_path, e, "opentallas-signed-1114|%s" % z, sha=None)
    assert r.returncode == 5 and "no expected sha256" in r.stdout and not (tmp_path / "W" / "cut" / "n1" / "seen").exists()
    d = tmp_path / "v" / ("unit__ax_%s" % SHA[:10]); d.mkdir(parents=True)
    subprocess.run(["zstd", "-q", "-f", "-o", str(d / "6_final.odb.zst"), "-"], input=BODY, check=True)
    r = run(tmp_path, e, "opentallas-signed-1114|%s" % (d / "6_final.odb.zst"), node="n4", sha=None)
    assert r.returncode == 0 and "sha=%s" % SHA[:12] in seen(tmp_path, "n4"), r.stdout
    d2 = tmp_path / "v" / "unit2__ax_ffffffffff"; d2.mkdir()
    subprocess.run(["zstd", "-q", "-f", "-o", str(d2 / "6_final.odb.zst"), "-"], input=BODY, check=True)
    assert run(tmp_path, e, "opentallas-signed-1114|%s" % (d2 / "6_final.odb.zst"), node="n5", sha=None).returncode == 2


def test_a_plain_database_that_does_not_match_the_sha_is_not_cut(tmp_path):
    e = env(tmp_path)
    p = tmp_path / "u" / "6_final.odb"; p.parent.mkdir(); p.write_bytes(BODY[:-1])
    r = run(tmp_path, e, "signed-export-1114|%s" % p)
    assert r.returncode == 5 and "does not match" in r.stdout and not (tmp_path / "W" / "cut" / "n1" / "seen").exists()
