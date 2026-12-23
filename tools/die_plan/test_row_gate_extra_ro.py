"""--extra-ro: a file outside the sealed source (as-built, landing sidecar) is read inside the --cow tree through a read-only mount."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import row_gate_cow as cow
from test_row_gate_cow import RT, materialized_view, sealed

REL = "physical/asbuilt_extra.json"


def make_extra(tmp_path, text='{"x": 1}\n'):
    p = tmp_path / "outside" / "asbuilt_extra.json"
    p.parent.mkdir(exist_ok=True)
    p.write_text(text)
    return p, hashlib.sha256(text.encode()).hexdigest()


def test_parse_extra_records_path_and_sha(tmp_path):
    src = tmp_path / "source"
    sealed(src)
    p, digest = make_extra(tmp_path)
    got = cow.parse_extra([f"{REL}={p}", f"physical/side.json={p}:{digest}"], src)
    assert got[0] == dict(rel=REL, path=str(p), sha256=digest)
    assert got[1]["sha256"] == digest
    assert cow.parse_extra([], src) == [] and cow.parse_extra(None, src) == []


def test_parse_extra_missing_file_is_refused(tmp_path):
    src = tmp_path / "source"
    sealed(src)
    with pytest.raises(ValueError, match="not an existing regular file"):
        cow.parse_extra([f"{REL}={tmp_path / 'nope.json'}"], src)
    link = tmp_path / "link.json"
    p, _ = make_extra(tmp_path)
    link.symlink_to(p)
    with pytest.raises(ValueError, match="regular file"):
        cow.parse_extra([f"{REL}={link}"], src)


def test_parse_extra_wrong_sha_is_refused(tmp_path):
    src = tmp_path / "source"
    sealed(src)
    p, digest = make_extra(tmp_path)
    with pytest.raises(ValueError, match="differs from the pinned"):
        cow.parse_extra([f"{REL}={p}:{'0' * 64}"], src)
    assert cow.parse_extra([f"{REL}={p}:{digest}"], src)


def test_parse_extra_refuses_shadowing_and_bad_paths(tmp_path):
    src = tmp_path / "source"
    sealed(src)
    p, _ = make_extra(tmp_path)
    with pytest.raises(ValueError, match="shadow a sealed file"):
        cow.parse_extra([f"physical/asbuilt.json={p}"], src)
    for rel in ("/abs/x.json", "../x.json", "a/../../x.json"):
        with pytest.raises(ValueError, match="relative path inside the tree"):
            cow.parse_extra([f"{rel}={p}"], src)
    with pytest.raises(ValueError, match="twice"):
        cow.parse_extra([f"{REL}={p}", f"{REL}={p}"], src)
    with pytest.raises(ValueError, match="REL=ABSOLUTE"):
        cow.parse_extra(["nonsense"], src)


def test_prepare_proves_the_mounted_file_inside_the_tree(tmp_path):
    src, view, _ = materialized_view(tmp_path)
    p, digest = make_extra(tmp_path)
    extras = cow.parse_extra([f"{REL}={p}"], src)
    with pytest.raises(ValueError, match="extra read-only file"):          # missing in the tree
        cow.prepare(src, view, RT, "physical/base.json", REL, "TEST", lambda *_: (None, []), extras)
    (view / 'physical').chmod(0o755)
    shutil.copy(p, view / REL)
    assert cow.prepare(src, view, RT, "physical/base.json", REL, "TEST", lambda *_: (None, []), extras)
    (view / REL).write_text("tampered\n")                                  # another sha in the tree than the one recorded
    with pytest.raises(ValueError, match="extra read-only file"):
        cow.prepare(src, view, RT, "physical/base.json", REL, "TEST", lambda *_: (None, []), extras)
    assert (src / "physical/base.json").read_text() == "original\n" and not (src / REL).exists()


def test_mount_extra_read_only_and_lower_untouched(tmp_path):
    bwrap = shutil.which("bwrap")
    if not bwrap or subprocess.run([bwrap, "--unshare-user", "--ro-bind", "/", "/", "true"], capture_output=True).returncode:
        pytest.skip("bubblewrap user namespace unavailable")
    if tmp_path.is_relative_to("/tmp"):
        pytest.skip("test requires pytest --basetemp on scratch, outside inner /tmp")
    src, out = tmp_path / "source", tmp_path / "output"
    sealed(src)
    before = sorted(str(q.relative_to(src)) for q in src.rglob("*"))
    p, digest = make_extra(tmp_path)
    extras = cow.parse_extra([f"{REL}={p}"], src)
    command = """
from pathlib import Path
import sys
sys.path.insert(0, sys.argv[1])
import row_gate_cow as cow
src, out, rt, extra = [Path(x) for x in sys.argv[2:6]]
assert cow.mounted(out)
view = out / 'tree'
facts = cow.prepare(src, view, rt, 'physical/base.json', 'physical/asbuilt_extra.json', 'TEST', lambda *_: (None, []),
                    [dict(rel='physical/asbuilt_extra.json', path=str(extra), sha256=sys.argv[6])])
assert (view / 'physical/asbuilt_extra.json').read_text() == extra.read_text()
try:
    (view / 'physical/asbuilt_extra.json').write_text('tamper')
except OSError:
    pass
else:
    raise AssertionError('the mounted file was writable')
(out / 'receipt.json').write_text('ok')
"""
    assert cow.run(["-c", command, str(Path(cow.__file__).parent), str(src), str(out), str(RT), str(p), digest], src, out, None, extras) == 0
    assert (out / "receipt.json").read_text() == "ok"
    assert p.read_text() == '{"x": 1}\n'                                    # the outside file is unchanged
    assert sorted(str(q.relative_to(src)) for q in src.rglob("*")) == before    # the lower tree gained no mount point and no file
    assert not (src / REL).exists()
