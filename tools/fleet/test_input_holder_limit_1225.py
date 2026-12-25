"""COORD 12-25: the holder read at most 4,000 lines and dropped the rest without a word, with two hosts at 3,600.  Now it reads far more, and whatever it can't hold is loud."""
import importlib.machinery
import importlib.util
import json
import os
import subprocess
import sys
import time

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ot_input_holder as H  # noqa: E402


@pytest.fixture
def files(tmp_path, monkeypatch):
    monkeypatch.setattr(H, "OK_PATH", H.re.compile(r"^/.+"))
    d = tmp_path / "lane"
    d.mkdir()
    out = [d / ("f%02d.odb" % i) for i in range(12)]
    for f in out:
        f.write_bytes(b"x")
    (tmp_path / "paths.d").mkdir()
    return tmp_path, [str(f) for f in out]


def lines(tmp, paths, name="a.txt"):
    (tmp / "paths.d" / name).write_text("".join("%s\twhy\n" % p for p in paths))


def test_far_more_than_4000_lines_are_read(files):
    tmp, _ = files
    lines(tmp, ["/lane/kit%05d" % i for i in range(20001)])
    dropped = []
    assert len(H.read_lists(str(tmp / "paths.d"), dropped)) == 20001 and dropped == []


def test_the_fds_are_bounded_and_every_path_without_one_is_named():
    held, full = {}, []
    want = {p: "" for p in ("/usr", "/etc", "/no/such", "/var", "/tmp")}
    try:
        assert H.sync(held, want, 2, full) == ["/no/such"]
        assert list(held) == ["/usr", "/etc"] and full == ["/var", "/tmp"]
        full.clear()
        assert H.sync(held, want, 4, full) == ["/no/such"] and full == [] and len(held) == 4
    finally:
        for fd in held.values():
            os.close(fd)


def test_an_explicit_line_takes_the_place_of_a_kit_rule_hold():
    held, full = {}, []
    try:
        H.sync(held, {"/usr": "kit"}, 1, full)
        H.sync(held, {"/etc": "line", "/usr": "kit"}, 1, full)
        assert list(held) == ["/etc"] and full == ["/usr"]
    finally:
        for fd in held.values():
            os.close(fd)


def test_the_kernels_own_limit_is_reported_too_not_called_absent(monkeypatch):
    def no(*_a, **_k):
        raise OSError(H.errno.EMFILE, "Too many open files")
    monkeypatch.setattr(H.os, "open", no)
    full = []
    assert H.sync({}, {"/usr": ""}, 10, full) == [] and full == ["/usr"]


def once(tmp, capfd):
    held = H.hold(str(tmp / "paths.d"), state=str(tmp), once=True)
    for fd in held.values():
        os.close(fd)
    return list(held), json.loads((tmp / "status.json").read_text()), capfd.readouterr().err


@pytest.mark.parametrize("how", ("lines", "descriptors"))
def test_the_service_says_it_in_its_log_its_status_and_its_check(files, monkeypatch, capfd, how):
    tmp, fs = files
    lines(tmp, fs)
    if how == "lines":
        monkeypatch.setattr(H, "MAX_PATHS", 10)
    else:
        monkeypatch.setattr(H, "FD_SPARE", 0)
        monkeypatch.setattr(H.resource, "getrlimit", lambda _w: (10, 10))
        monkeypatch.setattr(H.resource, "setrlimit", lambda *_a: None)
    held, st, err = once(tmp, capfd)
    assert held == fs[:10] and st["not_held"] == 2 and st["not_held_examples"] == fs[10:]
    assert "HOLDER-FULL" in err and fs[10] in err
    ok, msg = H.check(str(tmp), procs=[1], restart=True, runner=lambda _c: pytest.fail("a full holder must not be restarted"))
    assert not ok and "HOLDER-FULL" in msg and "2 listed" in msg


def test_a_holder_with_room_is_quiet(files, capfd):
    tmp, fs = files
    lines(tmp, fs)
    held, st, err = once(tmp, capfd)
    assert held == fs and st["not_held"] == 0 and err == "" and H.check(str(tmp))[0]


def test_a_repeated_path_at_the_limit_is_not_reported(files, monkeypatch, capfd):
    tmp, fs = files
    monkeypatch.setattr(H, "MAX_PATHS", len(fs))
    lines(tmp, fs)
    lines(tmp, fs[:3], "b.txt")
    assert once(tmp, capfd)[1]["not_held"] == 0


def test_kits_beyond_the_line_limit_are_reported(monkeypatch):
    monkeypatch.setattr(H, "MAX_PATHS", 1)
    over = []
    want, _ = H.want_with_kits({"/a": ""}, {"/k": "young kit"}, {}, over)
    assert want == {"/a": ""} and over == ["/k"]


@pytest.fixture(scope="module")
def otrun():
    loader = importlib.machinery.SourceFileLoader("ot_run_holder", os.path.join(HERE, "ot-run"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_run_holder", loader))
    loader.exec_module(m)
    return m


@pytest.mark.parametrize("st,want", (
    (dict(not_held=7), "HOLDER FULL: 7 listed paths NOT held"), (dict(not_held=0), None), ({}, None),
    (dict(t=1), "HOLDER NOT RUNNING"), (dict(pid=2 ** 30), "HOLDER NOT RUNNING"), (None, "HOLDER state unreadable")))
def test_ot_run_status_shows_it(otrun, tmp_path, st, want):
    d = tmp_path / ".local/state/ot-input-holder"
    d.mkdir(parents=True)
    if st is not None:
        (d / "status.json").write_text(json.dumps({"t": time.time(), "pid": os.getpid(), **st}))

    def run(argv, **k):
        assert argv[0] == "ssh" and argv[-2] == "hostx"
        return subprocess.run(argv[-1], shell=True, env={"HOME": str(tmp_path), "PATH": "/usr/bin:/bin"}, **k)
    note = otrun.holder_note("hostx", run)
    assert (want in note) if want else note == ""


def test_the_status_line_carries_the_note(otrun, monkeypatch, capsys):
    monkeypatch.setattr(otrun, "probe", lambda h, d: (h, None if h == "gone" else {"admit_gb": 1, "free_gb": 1, "avail_gb": 2, "waiting": 0, "running": 0, "ncpu": 8, "disk_gb": 1}))
    monkeypatch.setattr(otrun, "held_hosts", lambda: {"h2": "maintenance"})
    monkeypatch.setattr(otrun, "holder_note", lambda h: " HOLDER FULL: 7 listed paths NOT held")
    monkeypatch.setattr(otrun, "host_refusal", lambda r: "")
    monkeypatch.setattr(otrun, "default_dir_refusal", lambda r: "")
    monkeypatch.setattr(otrun, "memory_charge_note", lambda r: "")
    monkeypatch.setattr(otrun, "load1", lambda r: 0)
    monkeypatch.setattr(otrun, "blocked_tickets", lambda: [])
    otrun.status(["h1", "h2", "gone"])
    a, b, c = capsys.readouterr().out.split(" | ")[:3]
    assert "HOLDER FULL" in a and "HOLDER FULL" in b and "HOLDER" not in c
