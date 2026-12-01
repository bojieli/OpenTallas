"""A du size scan is not a user of the trees it names (DISK 12-01); any other command still is."""
import build_protected_live as B


def proc(tmp_path, pid, argv):
    d = tmp_path / str(pid)
    d.mkdir()
    (d / "cmdline").write_bytes(bytes(1).join(a.encode() for a in argv) + bytes(1))


def test_du_scan_does_not_protect(tmp_path):
    proc(tmp_path, 1, ["timeout", "120", "du", "-s", "/srv/opentallas-scratch2/claude/flow-canary/sources"])
    proc(tmp_path, 2, ["python3", "x.py", "/srv/opentallas-scratch2/claude/lane/tree"])
    out = set()
    B.live_cmd_paths(out, lambda p: p, str(tmp_path), unit_dirs=())
    assert out == {"/srv/opentallas-scratch2/claude/lane/tree"}
