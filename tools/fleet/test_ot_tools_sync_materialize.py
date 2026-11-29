"""materialize: NON-FLIPPING build of RT/<sha12> (+ copy to hosts); a .materialized marker keeps it out of prune"""
import importlib.machinery
import importlib.util
import os
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
FULL = "a" * 12 + "b" * 28


def load():
    loader = importlib.machinery.SourceFileLoader("otts_mat", str(HERE / "ot-tools-sync"))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    m = importlib.util.module_from_spec(spec)
    loader.exec_module(m)
    return m


def setup(m, monkeypatch, tmp_path):
    rt = tmp_path / "rt"
    (rt / ("c" * 12)).mkdir(parents=True)
    os.symlink("c" * 12, rt / "current")
    monkeypatch.setattr(m, "RT", rt)
    monkeypatch.setattr(m, "git", lambda *a, **k: FULL + "\n")
    monkeypatch.setattr(m, "log", lambda *a, **k: None)
    calls = {"mat": 0, "smoke": 0, "host": [], "flip": 0}

    def fake_mat(full):
        calls["mat"] += 1
        (rt / full[:12]).mkdir()
        (rt / f"{full[:12]}.manifest.json").write_text("{}")
        return rt / full[:12]

    def fake_smoke(d, tests=True):
        calls["smoke"] += 1
        return []

    def fake_host(h, name, prev, do_flip=True, **k):
        calls["host"].append((h, name, do_flip))
        return True, "smoked"

    class R:
        returncode, stdout, stderr = 1, "", ""     # host lacks the snapshot; marker write is the second ssh and also "fails" unless patched

    monkeypatch.setattr(m, "materialize", fake_mat)
    monkeypatch.setattr(m, "smoke", fake_smoke)
    monkeypatch.setattr(m, "host_sync", fake_host)
    monkeypatch.setattr(m, "flip", lambda *a: calls.__setitem__("flip", calls["flip"] + 1))

    def fake_run(cmd, **k):
        r = R()
        r.returncode = 1 if "manifest.json" in " ".join(cmd) else 0
        return r
    monkeypatch.setattr(m, "run", fake_run)
    return rt, calls


def test_builds_copies_and_never_flips(monkeypatch, tmp_path):
    m = load()
    rt, calls = setup(m, monkeypatch, tmp_path)
    lines, failed = m.materialize_only(["aaaaaaaaaaaa"], ["epyc7"])
    assert not failed
    assert lines == [f"{FULL[:12]} hub built", f"{FULL[:12]} epyc7 copied"]
    assert calls["host"] == [("epyc7", FULL[:12], False)] and calls["flip"] == 0
    assert os.readlink(rt / "current") == "c" * 12
    assert (rt / f"{FULL[:12]}.materialized").is_file()


def test_existing_snapshot_is_not_rebuilt(monkeypatch, tmp_path):
    m = load()
    rt, calls = setup(m, monkeypatch, tmp_path)
    (rt / FULL[:12]).mkdir()
    (rt / f"{FULL[:12]}.manifest.json").write_text("{}")
    lines, failed = m.materialize_only([FULL], ["intel1"])
    assert not failed and lines[0] == f"{FULL[:12]} hub present"
    assert calls["mat"] == 0 and calls["smoke"] == 0 and calls["flip"] == 0


def test_smoke_failure_is_reported(monkeypatch, tmp_path):
    m = load()
    rt, calls = setup(m, monkeypatch, tmp_path)
    monkeypatch.setattr(m, "smoke", lambda d, tests=True: ["boom"])
    lines, failed = m.materialize_only([FULL], ["epyc7"])
    assert failed and "FAILED smoke" in lines[0] and calls["host"] == []
    assert not (rt / f"{FULL[:12]}.materialized").exists()


def test_bad_sha_fails(monkeypatch, tmp_path):
    m = load()
    rt, calls = setup(m, monkeypatch, tmp_path)
    def nope(*a, **k):
        raise RuntimeError("unknown revision")
    monkeypatch.setattr(m, "git", nope)
    lines, failed = m.materialize_only(["zzzz"])
    assert failed and "FAILED not a commit" in lines[0]


def test_prune_keeps_fresh_marker_and_drops_stale(monkeypatch, tmp_path):
    m = load()
    rt = tmp_path / "rt"
    names = [f"{c}" * 12 for c in "123456"]
    for i, n in enumerate(names):
        (rt / n).mkdir(parents=True)
        os.utime(rt / n, (1000 + i, 1000 + i))
    os.symlink(names[-1], rt / "current")
    monkeypatch.setattr(m, "RT", rt)
    monkeypatch.setattr(m, "log", lambda *a, **k: None)
    monkeypatch.setattr(m, "in_use", lambda d: [])
    (rt / f"{names[0]}.materialized").write_text("x")             # fresh: kept
    (rt / f"{names[1]}.materialized").write_text("x")             # stale: pruned
    old = time.time() - 100 * 3600
    os.utime(rt / f"{names[1]}.materialized", (old, old))
    gone = m.prune_snapshots(rt, keep=3, text="", rm=lambda d: None)
    assert names[0] not in gone and names[1] in gone
