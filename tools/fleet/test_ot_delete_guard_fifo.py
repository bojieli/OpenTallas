"""a FIFO named like a file the guard reads (signoff.json, a spool record, an odb) must never block the guard, and a record that cannot be read PROTECTS
(never reads as absent); a SYMLINKED record is followed and protects like a plain one (epyc10 39-minute ot-delete hang, PR #63 review)"""
import json
import os
import pathlib
import subprocess
import sys

import pytest

H = pathlib.Path(__file__).resolve().parent


def _run(code, *args):
    try:
        return subprocess.run([sys.executable, "-c", "import sys, os; sys.path.insert(0, %r); import ot_delete_guard as g\n%s" % (str(H), code), *map(str, args)],
                              capture_output=True, text=True, timeout=20)
    except subprocess.TimeoutExpired:
        pytest.fail("ot_delete_guard blocked opening a FIFO")


def test_open_regular_follows_symlinks_and_refuses_fifo(tmp_path):
    os.mkfifo(tmp_path / "f")
    (tmp_path / "ok").write_text("x")
    os.symlink(tmp_path / "ok", tmp_path / "l")
    os.symlink(tmp_path / "f", tmp_path / "lf")
    r = _run("""
p = sys.argv[1]
assert g.open_regular(p + '/ok').read() == b'x'
assert g.open_regular(p + '/l').read() == b'x'
for n in ('f', 'lf'):
    try:
        g.open_regular(p + '/' + n)
    except g.NotRegular:
        continue
    raise SystemExit('opened ' + n)
print('ok')
""", tmp_path)
    assert r.stdout.strip() == "ok", r.stdout + r.stderr


def test_symlinked_signed_signoff_still_protects_attempt(tmp_path):
    real = tmp_path / "real.json"
    real.write_text(json.dumps({"verdict": "SIGNED"}))
    ad = tmp_path / "attempt_1"
    ad.mkdir()
    os.symlink(real, ad / "signoff.json")
    r = _run("print(g.attempt_signed(sys.argv[1]))", ad)
    assert r.stdout.strip() == "True", r.stdout + r.stderr


def test_fifo_signoff_protects_attempt_without_hanging(tmp_path):
    ad = tmp_path / "attempt_1"
    ad.mkdir()
    os.mkfifo(ad / "signoff.json")
    r = _run("print(g.attempt_signed(sys.argv[1]))", ad)
    assert r.stdout.strip() == "True", r.stdout + r.stderr


def test_symlinked_signed_signoff_holds_recovery_tier_odb(tmp_path):
    t = tmp_path / "recovery" / "kit"
    (t / "signoff").mkdir(parents=True)
    real = tmp_path / "real.json"
    real.write_text(json.dumps({"verdict": "SIGNED"}))
    os.symlink(real, t / "signoff" / "a.json")
    (t / "6_final.odb").write_bytes(b"db")
    r = _run("print(g.recovery_tier_refusal(sys.argv[1], index={'0' * 64}))", tmp_path / "recovery")
    assert "not in the artifact INDEX" in r.stdout, r.stdout + r.stderr


def test_fifo_signoff_refuses_recovery_tier_delete(tmp_path):
    t = tmp_path / "recovery" / "kit"
    (t / "signoff").mkdir(parents=True)
    os.mkfifo(t / "signoff" / "a.json")
    r = _run("print(g.recovery_tier_refusal(sys.argv[1], index={'0' * 64}))", tmp_path / "recovery")
    assert "fail closed" in r.stdout, r.stdout + r.stderr


def test_symlinked_spool_record_protects_its_signoff_and_fifo_record_refuses(tmp_path):
    spool = tmp_path / "spool"
    spool.mkdir()
    real = tmp_path / "rec.json"
    real.write_text(json.dumps({"signoff": "/srv/a/b/c/d/e/signoff.json"}))
    os.symlink(real, spool / "u1.json")
    env_code = "os.environ['OT_AUTO_EXPORT_SPOOL'] = sys.argv[1]\nprint(g.spool_refusal('/srv/a/b/c/d/e'))"
    r = _run(env_code, spool)
    assert "still needs it" in r.stdout, r.stdout + r.stderr
    spool2 = tmp_path / "spool2"
    spool2.mkdir()
    os.mkfifo(spool2 / "u2.json")
    r = _run(env_code, spool2)
    assert "fail closed" in r.stdout, r.stdout + r.stderr


def test_fifo_signed_record_name_is_not_exported_so_delete_is_refused(tmp_path):
    t = tmp_path / "kit"
    t.mkdir()
    os.mkfifo(t / "signoff.json")
    r = _run("print(g.signed_records(sys.argv[1]), g.own_signed_records(sys.argv[1]))", t)
    assert r.returncode == 0 and "non-regular:signoff.json" in r.stdout, r.stdout + r.stderr
