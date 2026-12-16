"""a FIFO named like a file the guard reads (signoff.json, an odb, a json) must be skipped, never opened blocking: epyc10 39-minute ot-delete hang"""
import os
import pathlib
import subprocess
import sys

import pytest

H = pathlib.Path(__file__).resolve().parent


def _run(code, tree):
    try:
        return subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, %r); import ot_delete_guard as g\n%s" % (str(H), code), str(tree)],
                              capture_output=True, text=True, timeout=20)
    except subprocess.TimeoutExpired:
        pytest.fail("ot_delete_guard blocked opening a FIFO")


def test_open_regular_refuses_fifo_and_symlink_without_blocking(tmp_path):
    os.mkfifo(tmp_path / "f")
    (tmp_path / "ok").write_text("x")
    os.symlink(tmp_path / "ok", tmp_path / "l")
    r = _run("""
p = sys.argv[1]
assert g.open_regular(p + '/ok').read() == b'x'
for n in ('f', 'l'):
    try:
        g.open_regular(p + '/' + n)
    except OSError:
        continue
    raise SystemExit('opened ' + n)
print('ok')
""", tmp_path)
    assert r.stdout.strip() == "ok", r.stdout + r.stderr


def test_signed_record_scans_skip_fifos(tmp_path):
    t = tmp_path / "kit"
    t.mkdir()
    os.mkfifo(t / "signoff.json")
    os.mkfifo(t / "x.signoff.json")
    r = _run("print(g.signed_records(sys.argv[1]), g.own_signed_records(sys.argv[1]))", t)
    assert r.returncode == 0 and r.stdout.startswith("[] []"), r.stdout + r.stderr
