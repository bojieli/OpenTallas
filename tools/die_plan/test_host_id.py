"""host_id.host_ids(): identity without a user namespace, `unshare -r` translation, unmappable ids; lec.via_docker passes them."""
import argparse
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import host_id  # noqa: E402
import lec  # noqa: E402

IDENT = "         0          0 4294967295\n"


def _proc(tmp_path, umap, gmap):
    (tmp_path / "uid_map").write_text(umap)
    (tmp_path / "gid_map").write_text(gmap)
    return str(tmp_path)


def test_identity_map_returns_the_same_ints(tmp_path):
    p = _proc(tmp_path, IDENT, IDENT)
    for u, g in [(0, 0), (1000, 1000), (1234, 4321), (65534, 65534)]:
        assert host_id.host_ids(u, g, proc=p) == (u, g)


def test_unshare_r_style_map_translates_inside_zero(tmp_path):
    p = _proc(tmp_path, "         0       1000          1\n", "         0       1001          1\n")
    assert host_id.host_ids(0, 0, proc=p) == (1000, 1001)      # uid and gid map separately: a swap would show here


def test_range_map_offsets(tmp_path):
    p = _proc(tmp_path, "0 100000 65536\n", "0 200000 65536\n")
    assert host_id.host_ids(5, 7, proc=p) == (100005, 200007)


def test_unmappable_id_is_a_clear_error(tmp_path):
    p = _proc(tmp_path, "0 1000 1\n", "0 1000 1\n")
    with pytest.raises(host_id.HostIdError, match="uid 5 is not mapped"):
        host_id.host_ids(5, 0, proc=p)
    with pytest.raises(host_id.HostIdError, match="gid 5 is not mapped"):
        host_id.host_ids(0, 5, proc=p)


def test_missing_or_empty_map_keeps_the_inside_ids(tmp_path):
    assert host_id.host_ids(7, 8, proc=str(tmp_path / "nope")) == (7, 8)
    p = _proc(tmp_path, "", "\n")
    assert host_id.host_ids(7, 8, proc=p) == (7, 8)


def test_defaults_are_this_process_and_equal_getuid_outside_a_namespace():
    if Path("/proc/self/uid_map").read_text().split()[:3] != ["0", "0", "4294967295"]:
        pytest.skip("running inside a user namespace")
    assert host_id.host_ids() == (os.getuid(), os.getgid())


def _via_docker(tmp_path, monkeypatch, ids):
    seen = {}

    class R:
        returncode = 0

    monkeypatch.setattr(lec.subprocess, "run", lambda cmd, *a, **k: seen.setdefault("cmd", cmd) and R())
    monkeypatch.setattr(host_id, "host_ids", lambda *a, **k: ids)
    kit = tmp_path / "kit"; kit.mkdir()
    args = argparse.Namespace(kit=str(kit), out=str(tmp_path / "out"), conflicts=1, jobs=1, netlist=None, reuse=False,
                              gold_frontend=None, hints=None, port_map=None, guidance=None)
    assert lec.via_docker(args, "img", 1) == 0
    return seen["cmd"]


def test_lec_container_gets_the_host_ids(tmp_path, monkeypatch):
    cmd = _via_docker(tmp_path, monkeypatch, (4242, 2424))
    assert "HUID=4242" in cmd and "HGID=2424" in cmd
    assert f"HUID={os.getuid()}" not in cmd or os.getuid() == 4242
    assert "chown -R $HUID:$HGID /lecout" in cmd[-1]


def test_lec_container_ids_unchanged_without_a_namespace(tmp_path, monkeypatch):
    if Path("/proc/self/uid_map").read_text().split()[:3] != ["0", "0", "4294967295"]:
        pytest.skip("running inside a user namespace")
    seen = {}

    class R:
        returncode = 0

    monkeypatch.setattr(lec.subprocess, "run", lambda cmd, *a, **k: seen.setdefault("cmd", cmd) and R())
    kit = tmp_path / "kit"; kit.mkdir()
    args = argparse.Namespace(kit=str(kit), out=str(tmp_path / "out"), conflicts=1, jobs=1, netlist=None, reuse=False,
                              gold_frontend=None, hints=None, port_map=None, guidance=None)
    lec.via_docker(args, "img", 1)
    assert f"HUID={os.getuid()}" in seen["cmd"] and f"HGID={os.getgid()}" in seen["cmd"]


def test_range_boundaries_are_exact(tmp_path):
    # PR-REVIEW fake maps: the first id past a range and the last id inside it
    assert host_id.translate(0, "0 1000 1\n") == 1000
    with pytest.raises(host_id.HostIdError):
        host_id.translate(5, "0 1000 1\n")
    with pytest.raises(host_id.HostIdError):
        host_id.translate(1, "0 1000 1\n")                          # id == a + n
    assert host_id.translate(1000, "0 0 4294967295\n") == 1000
    assert host_id.translate(0, "0 100000 65536\n") == 100000
    assert host_id.translate(65535, "0 100000 65536\n") == 165535
    with pytest.raises(host_id.HostIdError):
        host_id.translate(65536, "0 100000 65536\n")                # id == a + n
    # a second line does not widen the first
    assert host_id.translate(7, "0 10 5\n5 500 10\n") == 502
    with pytest.raises(host_id.HostIdError):
        host_id.translate(4, "0 10 4\n5 500 10\n")                 # gap id 4 between ranges
    with pytest.raises(host_id.HostIdError):
        host_id.translate(15, "0 10 5\n5 500 10\n")                # 5+10 first past the second range
    p = _proc(tmp_path, "0 100000 65536\n", "0 100000 65536\n")
    with pytest.raises(host_id.HostIdError):
        host_id.host_ids(65536, 0, proc=p)
