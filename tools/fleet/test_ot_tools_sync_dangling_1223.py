"""TOOLFIX 12-23 (epyc13: 93 dangling rt/<sha> links): a link whose data tree is gone is removed with its <sha>.manifest.json and <sha>.materialized by a real prune;
a link that still resolves, a tree, the current / candidate names and foreign names stay; a recorded (dry) run removes nothing."""
import os

from test_ot_tools_sync_refs import load

GONE, LIVE, CUR, CAND = "aaaaaaaaaaaa", "bbbbbbbbbbbb", "cccccccccccc", "dddddddddddd"


def build(tmp_path):
    root, data = tmp_path / "rt", tmp_path / "rt-data"
    root.mkdir(); data.mkdir()
    (data / LIVE).mkdir(); (data / LIVE / "f").write_text("x")
    for n in (GONE, LIVE, CUR, CAND):
        os.symlink(data / n, root / n)                         # GONE, CUR, CAND point at nothing
        (root / f"{n}.manifest.json").symlink_to(data / f"{n}.manifest.json")
        (root / f"{n}.materialized").write_text("1")
    (root / "current").symlink_to(CUR)
    (root / "candidate").symlink_to(CAND)
    (root / "notasha").symlink_to(data / "nowhere")
    return root


def test_only_dangling_snapshot_links_and_their_markers_go(monkeypatch, tmp_path):
    m = load(monkeypatch)
    root = build(tmp_path)
    monkeypatch.setattr(m, "current", lambda r=None: CUR)
    assert m.unlink_dangling(root) == [GONE]
    left = sorted(p.name for p in root.iterdir())
    assert not [n for n in left if n.startswith(GONE)]
    assert {LIVE, f"{LIVE}.manifest.json", f"{LIVE}.materialized", CUR, CAND, f"{CUR}.materialized", f"{CAND}.materialized", "current", "candidate", "notasha"} <= set(left)
    assert (tmp_path / "rt-data" / LIVE / "f").exists()


def test_a_real_prune_runs_it_and_a_recorded_prune_does_not(monkeypatch, tmp_path):
    m = load(monkeypatch)
    for n in ("pins_live_text", "permit_text", "private_spec_text", "live_reference_text", "refs_text"):
        monkeypatch.setattr(m, n, lambda *a, **k: "")
    monkeypatch.setattr(m, "COORD", tmp_path / "coord")
    monkeypatch.setattr(m, "in_use", lambda d: False)
    monkeypatch.setattr(m, "current", lambda r=None: CUR)
    root = build(tmp_path)
    m.prune_snapshots(root, keep=3, text="", rm=lambda d: None)
    assert (root / GONE).is_symlink()                                    # recorded run: nothing removed
    m.prune_snapshots(root, keep=3, text="")
    assert not os.path.lexists(root / GONE) and not os.path.lexists(root / f"{GONE}.manifest.json") and not (root / f"{GONE}.materialized").exists()
    assert (root / LIVE).is_symlink() and (root / LIVE).exists()


def test_dry_run_lists_what_a_real_run_removes_and_changes_nothing(monkeypatch, tmp_path):
    m = load(monkeypatch)
    for n in ("pins_live_text", "permit_text", "private_spec_text", "live_reference_text", "refs_text"):
        monkeypatch.setattr(m, n, lambda *a, **k: "")
    monkeypatch.setattr(m, "COORD", tmp_path / "coord")
    monkeypatch.setattr(m, "in_use", lambda d: False)
    monkeypatch.setattr(m, "RT_MIN_AGE_S", 0)
    monkeypatch.setattr(m, "materialized_fresh", lambda *a: False)
    monkeypatch.setattr(m, "current", lambda r=None: "000000000000")
    root = tmp_path / "rt"; root.mkdir()
    names = ["%012x" % (0xabc000 + i) for i in range(6)]
    for i, n in enumerate(names):
        (root / n).mkdir(); (root / n / "f").write_text("x"); os.utime(root / n, (1 + i, 1 + i))
        (root / f"{n}.materialized").write_text("1")
    os.symlink(tmp_path / "nowhere", root / GONE)
    before = sorted(os.listdir(root))
    listed = m.prune_snapshots(root, keep=3, text="", rm=m.DRY_RUN)
    assert sorted(listed) == names[:3] and sorted(x for x in os.listdir(root) if x != ".prune.lock") == [x for x in before if x != ".prune.lock"]
    assert (root / f"{names[0]}.materialized").exists() and os.path.lexists(root / GONE)      # markers and dangling links untouched
    real = m.prune_snapshots(root, keep=3, text="")
    assert sorted(real) == sorted(listed) and not (root / names[0]).exists()                                  # the real run removes exactly the dry list
