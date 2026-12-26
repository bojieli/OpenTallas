"""12-25: a paths.d line that names one FILE must hold it.  Until now the holder opened folders only, so 5,300 such lines protected nothing."""
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_delete_guard as G  # noqa: E402
import ot_input_holder as H  # noqa: E402


@pytest.fixture
def lane(tmp_path):
    d = tmp_path / "a/b/lane/kit/base"
    d.mkdir(parents=True)
    (d / "6_final.odb").write_bytes(b"db")
    (d / "other.odb").write_bytes(b"x")
    held = {}
    yield d, held
    for fd in held.values():
        os.close(fd)


def open_files(held):
    return "\n".join(os.readlink("/proc/self/fd/%d" % fd) for fd in held.values())


def test_a_file_line_is_held_and_the_guard_refuses_it_and_every_folder_above(lane, monkeypatch):
    d, held = lane
    f = str(d / "6_final.odb")
    assert H.sync(held, {f: "why"}) == [] and list(held) == [f]
    monkeypatch.setattr(G, "live_text", lambda *a, **k: open_files(held))
    monkeypatch.setattr(G, "container_mount_text", lambda *a, **k: "")
    assert "uses it" in G.live_usage_refusal(f)
    assert G.live_usage_refusal(str(d)) and G.live_usage_refusal(str(d.parent))
    assert G.live_usage_refusal(str(d / "other.odb")) is None            # its neighbour stays free


def test_a_replaced_file_is_opened_again_and_a_deleted_one_let_go(lane):
    d, held = lane
    f = d / "6_final.odb"
    H.sync(held, {str(f): ""})
    old = os.fstat(held[str(f)]).st_ino
    (d / "new").write_bytes(b"db2")
    os.replace(d / "new", f)
    assert H.sync(held, {str(f): ""}) == []
    assert os.fstat(held[str(f)]).st_ino == f.stat().st_ino != old
    f.unlink()
    assert H.sync(held, {str(f): ""}) == [str(f)] and not held           # no descriptor keeps the space of a deleted file


def test_a_line_that_is_dropped_lets_the_file_go(lane):
    d, held = lane
    H.sync(held, {str(d / "6_final.odb"): ""})
    H.sync(held, {})
    assert not held


def test_symlinks_and_special_files_are_never_opened(lane):
    d, held = lane
    (d / "link.odb").symlink_to(d / "6_final.odb")
    (d / "linkdir").symlink_to(d)
    os.mkfifo(d / "pipe")
    want = {str(d / n): "" for n in ("link.odb", "linkdir", "pipe", "missing")}
    assert sorted(H.sync(held, want)) == sorted(want) and not held


def test_folders_as_before(lane):
    d, held = lane
    assert H.sync(held, {str(d): ""}) == [] and list(held) == [str(d)]
