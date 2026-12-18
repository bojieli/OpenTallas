"""FLEET-FIX 12-18: ot-sweep deleted LEASED trees (epyc13 S81-LEAF-OVF/t29g, intel3 KV-PV-REBUILD/v6e_s2close_epyc9) because it judged them under an alias spelling
(/srv/opentallas-scratch/claude is a symlink to scratch2/claude) and compared them with the lease's raw path string.  Also: one lease record per path + owner collapsed
the same path leased on two hosts; the lease list unreadable was read as "no leases"; ot-delete accepted a call with no caller."""
import glob
import importlib.machinery
import importlib.util
import json
import os
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ot_lease as L  # noqa: E402
import ot_delete_guard as G  # noqa: E402
import ot_sweep as SW  # noqa: E402


@pytest.fixture
def tree(tmp_path):
    """real <tmp>/scratch2/claude/LANE/t29g/base ; alias <tmp>/scratch -> scratch2 (symlink) so <tmp>/scratch/claude/LANE/t29g is the alias spelling"""
    real = tmp_path / "scratch2" / "claude" / "LANE" / "t29g" / "base"
    real.mkdir(parents=True)
    (real / "x.odb").write_text("x")
    os.symlink(tmp_path / "scratch2", tmp_path / "scratch")
    return tmp_path, tmp_path / "scratch" / "claude" / "LANE" / "t29g", tmp_path / "scratch2" / "claude" / "LANE" / "t29g"


@pytest.fixture
def ldir(tmp_path, monkeypatch):
    d = tmp_path / "leases"
    monkeypatch.setenv("OT_LEASE_DIR", str(d))
    return d


def test_the_incident_alias_candidate_meets_a_lease_keyed_on_the_real_path(tree, ldir):
    _, alias, real = tree
    L.take(str(real / "base"), "KV-LANE", 48)
    assert L.covering(str(alias), L.leases()) is not None                  # lease BELOW the (alias) candidate protects it
    assert G.lease_refusal(str(alias)) and "leased by KV-LANE" in G.lease_refusal(str(alias))
    assert G.lease_refusal(str(real)) is not None


def test_a_lease_at_above_and_below_the_candidate_all_protect_through_the_alias(tree, ldir):
    _, alias, real = tree
    for lease_path, cand in ((real, alias), (real / "base", alias), (real.parent, alias)):
        for f in ldir.glob("*.json") if ldir.exists() else []:
            f.unlink()
        L.take(str(lease_path), "LANE", 1)
        assert L.covering(str(cand), L.leases()) is not None, (lease_path, cand)


def test_a_lease_written_under_the_alias_spelling_protects_the_real_path(tree, ldir):
    _, alias, real = tree
    L.take(str(alias), "LANE", 1)
    assert L.covering(str(real), L.leases()) is not None


def test_scratch3_and_scratch_spellings_read_as_scratch2_even_without_a_symlink():
    rec = {"path": "/srv/opentallas-scratch2/claude/LANE/t29g/base", "owner": "A", "expires": time.time() + 99}
    for alias in ("/srv/opentallas-scratch/claude/LANE/t29g", "/srv/opentallas-scratch3/claude/LANE/t29g"):
        assert L.covering(alias, [rec]) is rec


def test_an_unrelated_tree_is_not_protected(tree, ldir):
    _, alias, real = tree
    L.take(str(real / "base"), "LANE", 1)
    (real.parent / "other").mkdir()
    assert L.covering(str(real.parent / "other"), L.leases()) is None


def test_a_container_lease_still_protects_only_the_container_through_an_alias():
    rec = {"path": "/srv/opentallas-scratch2/claude/kw45", "owner": "x", "expires": time.time() + 99}
    assert L.covering("/srv/opentallas-scratch/claude/kw45/snap_a/tree", [rec]) is None
    assert L.covering("/srv/opentallas-scratch/claude/kw45", [rec]) is rec


# ---- fail closed
def test_an_unreadable_lease_directory_refuses(tree, tmp_path, monkeypatch):
    _, alias, real = tree
    f = tmp_path / "notadir"
    f.write_text("x")
    monkeypatch.setenv("OT_LEASE_DIR", str(f))                            # exists, cannot be listed
    why = G.lease_refusal(str(alias))
    assert why and "fail closed" in why


def test_a_corrupt_lease_record_refuses_and_an_absent_directory_does_not(tree, ldir, monkeypatch):
    _, alias, _real = tree
    assert G.lease_refusal(str(alias)) is None                            # no lease directory at all = no leases
    ldir.mkdir()
    (ldir / "abc.json").write_text("{not json")
    why = G.lease_refusal(str(alias))
    assert why and "unreadable" in why


def test_a_missing_ot_lease_module_refuses(tree, ldir, monkeypatch):
    _, alias, _real = tree
    monkeypatch.setitem(sys.modules, "ot_lease", None)                    # import raises ImportError
    why = G.lease_refusal(str(alias))
    assert why and "fail closed" in why


def test_leases_strict_lists_live_records_and_skips_expired(tree, ldir):
    _, _alias, real = tree
    L.take(str(real), "A", 1)
    L.take(str(real / "base"), "B", 1, now=time.time() - 10 * 3600)
    assert [r["owner"] for r in L.leases_strict()] == ["A"]


# ---- host keying
def test_the_same_path_on_two_hosts_keeps_two_records(tree, ldir):
    _, _a, real = tree
    L.take(str(real), "KV-HUBC", 2, host="epyc7")
    L.take(str(real), "KV-HUBC", 2, host="epyc13")
    got = sorted(r["host"] for r in L.leases())
    assert got == ["epyc13", "epyc7"]


def test_release_removes_only_this_hosts_record(tree, ldir, monkeypatch):
    _, _a, real = tree
    L.take(str(real), "KV-HUBC", 2, host="epyc7")
    L.take(str(real), "KV-HUBC", 2, host="epyc13")
    assert L.release(str(real), "KV-HUBC", host="epyc7") is True
    assert [r["host"] for r in L.leases()] == ["epyc13"]
    assert L.release(str(real), "KV-HUBC", host="epyc7") is False


def test_a_record_written_before_the_migration_is_still_read_and_released(tree, ldir):
    import hashlib
    _, _a, real = tree
    ldir.mkdir()
    p = str(real)
    f = ldir / (hashlib.sha1(("%s\0%s" % (p, "OLD")).encode()).hexdigest()[:20] + ".json")
    f.write_text(json.dumps({"path": p, "owner": "OLD", "expires": time.time() + 3600, "taken": time.time(), "host": None}))
    assert [r["owner"] for r in L.leases()] == ["OLD"]                    # nothing is rewritten: no record is lost
    assert L.covering(str(real), L.leases()) is not None
    assert L.release(p, "OLD") is True and not f.exists()


def test_a_taken_lease_keeps_the_path_as_written_and_adds_the_real_one(tree, ldir):
    _, alias, real = tree
    r = L.take(str(alias), "A", 1)
    assert r["path"] == str(alias) and r["real"] == str(real) and r["host"] is None


# ---- the sweep walks the real root only
def test_roots_default_returns_the_real_spelling_and_each_root_once(tree, monkeypatch):
    tmp, _a, _r = tree
    (tmp / "scratch3" / "claude").mkdir(parents=True)
    pat = str(tmp / "scratch*" / "claude")
    real_glob = glob.glob
    monkeypatch.setattr(SW.glob, "glob", lambda p: sorted(real_glob(pat)))
    got = SW.roots_default()
    assert got == [str(tmp / "scratch2" / "claude"), str(tmp / "scratch3" / "claude")]


def test_run_normalises_explicit_alias_roots(tree, tmp_path):
    tmp, alias, real = tree
    seen = []
    orig = SW.free_gb
    SW.free_gb = lambda r: (seen.append(r) or 0.0)
    try:
        class A:
            roots = "%s,%s" % (tmp / "scratch" / "claude", tmp / "scratch2" / "claude")
            log = ""
            max_seconds = 0
            apply = False
        try:
            SW.run(A)
        except Exception:
            pass
    finally:
        SW.free_gb = orig
    assert set(seen) == {str(tmp / "scratch2" / "claude")}


# ---- ot-delete caller record
def _delete_mod():
    ld = importlib.machinery.SourceFileLoader("ot_delete_cli_1218", str(HERE / "ot-delete"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_delete_cli_1218", ld))
    ld.exec_module(m)
    return m


def test_ot_delete_refuses_a_delete_with_no_caller(tree, monkeypatch, capsys):
    tmp, alias, real = tree
    m = _delete_mod()
    monkeypatch.delenv("OT_DELETE_WHO", raising=False)
    monkeypatch.setattr(m, "_caller", lambda: "")
    assert m.main([str(real)]) == 2
    assert "no caller recorded" in capsys.readouterr().err
    assert real.exists()


def test_ot_delete_refuses_a_bare_interactive_shell_parent(tree, monkeypatch, capsys):
    tmp, alias, real = tree
    m = _delete_mod()
    monkeypatch.delenv("OT_DELETE_WHO", raising=False)
    monkeypatch.setattr(m, "_caller", lambda: "bash")
    assert m.main([str(real)]) == 2


def test_ot_delete_accepts_who_and_records_it_and_a_dry_run_needs_none(tree, monkeypatch, capsys):
    tmp, alias, real = tree
    m = _delete_mod()
    monkeypatch.delenv("OT_DELETE_WHO", raising=False)
    monkeypatch.setattr(m, "_caller", lambda: "")
    assert m.main(["--dry", str(real)]) in (0,)
    rows = []

    class FakeG:
        EVID = {}
        def refuse(self, t, *a): return "stop here"
        def log_liveness(self, row): rows.append(row)
        def liveness_row(self, t, tool, act, caller=""): return {"caller": caller}
    assert m.main(["--who", "KV-HUBC", str(real)], guard=FakeG()) == 0
    assert m.main(["--who"], guard=FakeG()) == 2


def test_ot_delete_who_lands_in_the_liveness_row(tree, monkeypatch):
    tmp, alias, real = tree
    m = _delete_mod()
    rows = []

    class FakeG:
        EVID = {}
        def refuse(self, t, *a): return None
        def live_usage_refusal(self, t, fresh=False): return None
        def log_liveness(self, row): rows.append(row)
        def liveness_row(self, t, tool, act, caller=""): return {"caller": caller}
    monkeypatch.setattr(m, "_caller", lambda: "")
    monkeypatch.setattr(m, "manifest", lambda t: None)
    monkeypatch.setattr(m, "predelete", lambda t: None)
    m.main(["--who", "KV-HUBC", str(real)], guard=FakeG(), rmtree=lambda t, *a, **k: None)
    assert rows and rows[0]["caller"].startswith("who=KV-HUBC")


def test_a_legacy_record_without_a_real_field_is_compared_under_its_spellings(tree):
    _, alias, real = tree
    rec = {"path": str(alias), "owner": "OLD", "expires": time.time() + 99}      # written before 12-18 through the alias, no "real"
    assert L.covering(str(real), [rec]) is rec


def test_release_leaves_a_legacy_record_written_for_another_host(tree, ldir):
    import hashlib
    _, _a, real = tree
    ldir.mkdir()
    p = str(real)
    f = ldir / (hashlib.sha1(("%s\0%s" % (p, "OLD")).encode()).hexdigest()[:20] + ".json")
    f.write_text(json.dumps({"path": p, "owner": "OLD", "expires": time.time() + 3600, "taken": time.time(), "host": "epyc13"}))
    assert L.release(p, "OLD", host="epyc7") is False and f.exists()
    assert L.release(p, "OLD", host="epyc13") is True and not f.exists()
