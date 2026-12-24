"""COORD 12-23: rt-pins.tsv on the hub (sha, until, reason, set_by).  Every prune (hub, and the build hosts through the text the hub sends) keeps a pinned snapshot until its day has passed;
a missing, unreadable or malformed file means NOTHING is deleted."""
import calendar
import time

import pytest
from test_ot_tools_sync_refs import load

A, B, C = "a1b2c3d4e5f6", "b1b2c3d4e5f7", "c1b2c3d4e5f8"
HDR = "# sha\tuntil\treason\tset_by\n"


def day(offset):
    return time.strftime("%Y-%m-%d", time.gmtime(time.time() + offset * 86400))


def test_a_pin_holds_through_its_whole_day_and_not_after(monkeypatch, tmp_path):
    m = load(monkeypatch)
    f = tmp_path / "rt-pins.tsv"
    f.write_text(HDR + f"{A}\t{day(0)}\ttoday\tCOORD\n{B}\t{day(-1)}\tyesterday\tCOORD\n{C}\t{day(9)}\tlater\tCOORD\n\n")
    t = m.pins_file_text(f)
    assert f"rt/{A}" in t and f"rt/{C}" in t and f"rt/{B}" not in t and m.RT_PINS_UNREADABLE not in t


@pytest.mark.parametrize("body", ["zz\t2999-01-01\twhy\tme\n", f"{A}\t2999-13-01\twhy\tme\n", f"{A}\t2999-01-01\twhy\n", f"{A}\tsoon\twhy\tme\n", f"{A}\t2999-01-01\t\tme\n"])
def test_a_malformed_line_is_unreadable(monkeypatch, tmp_path, body):
    m = load(monkeypatch)
    f = tmp_path / "rt-pins.tsv"
    f.write_text(HDR + f"{B}\t2999-01-01\tfine\tme\n" + body)
    assert m.pins_file_text(f) == m.RT_PINS_UNREADABLE


def test_a_missing_file_is_unreadable_not_no_pins(monkeypatch, tmp_path):
    m = load(monkeypatch)
    assert m.pins_file_text(tmp_path / "nope.tsv") == m.RT_PINS_UNREADABLE


def snaps(root, names):
    for i, n in enumerate(names):
        d = root / n
        d.mkdir(parents=True)
        (d / "x").write_text("x")
        import os
        os.utime(d, (1 + i, 1 + i))


def prune(m, tmp_path, monkeypatch, pins_file):
    root = tmp_path / "rt"
    root.mkdir()
    names = ["%012x" % (i + 0xabc000) for i in range(9)] + [A]
    snaps(root, names[:0] + [A] + names[:9])         # A is the OLDEST
    for n in ("pins_live_text", "permit_text", "private_spec_text", "live_reference_text"):
        monkeypatch.setattr(m, n, lambda *a, **k: "")
    monkeypatch.setattr(m, "refs_text", lambda *a, **k: "")
    monkeypatch.setattr(m, "COORD", tmp_path / "coord")
    monkeypatch.setattr(m, "RT_PINS_FILE", pins_file)
    monkeypatch.setattr(m, "RT_MIN_AGE_S", 0)
    monkeypatch.setattr(m, "in_use", lambda d: False)
    monkeypatch.setattr(m, "materialized_fresh", lambda *a: False)
    monkeypatch.setattr(m, "current", lambda root=None: "abc000000000")
    gone = m.prune_snapshots(root, keep=3)
    return root, gone


def test_the_oldest_snapshot_is_pruned_without_a_pin_and_kept_with_one(monkeypatch, tmp_path):
    m = load(monkeypatch)
    pins = tmp_path / "pins.tsv"
    pins.write_text(HDR + f"{B}\t{day(5)}\tother\tCOORD\n")
    root, gone = prune(m, tmp_path, monkeypatch, pins)
    assert A in gone and not (root / A).exists()                           # control: the prune works and A is old enough to go
    m2 = load(monkeypatch)
    pins2 = tmp_path / "pins2.tsv"
    pins2.write_text(HDR + f"{A}\t{day(5)}\tHEAD kit 2h\tCOORD\n")
    tmp2 = tmp_path / "second"
    tmp2.mkdir()
    root2, gone2 = prune(m2, tmp2, monkeypatch, pins2)
    assert A not in gone2 and (root2 / A).exists() and gone2             # A stays, the others still go


def test_a_missing_or_broken_pin_file_deletes_nothing(monkeypatch, tmp_path):
    m = load(monkeypatch)
    root, gone = prune(m, tmp_path, monkeypatch, tmp_path / "does-not-exist.tsv")
    assert gone == [] and len([d for d in root.iterdir() if d.is_dir()]) == 10
    m2 = load(monkeypatch)
    bad = tmp_path / "bad.tsv"
    bad.write_text("garbage\n")
    t2 = tmp_path / "second"
    t2.mkdir()
    root2, gone2 = prune(m2, t2, monkeypatch, bad)
    assert gone2 == [] and len([d for d in root2.iterdir() if d.is_dir()]) == 10
