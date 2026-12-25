"""The hub fork's behaviour kept in main's signed_store_ingest (12-16 fork ported 12-24): live host list, lean store reads, pins manifest."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import signed_store as SS
import signed_store_ingest as SI


def test_dead_hosts_are_not_scanned():
    assert "intel1" not in SI.LIVE and "epyc2" not in SI.LIVE and "intel2" in SI.LIVE
    assert "intel1" not in SI.ORDER and "epyc2" not in SI.ORDER


def test_stored_identities_skip_origin_main_and_keep_no_file_lists(monkeypatch):
    scan = {"scan_host": "epyc7", "path": "/p", "name": "n", "top": "t", "generated": "g"}
    entries = [{"origin": "epyc7:/p", "scan": scan, "files": [["big", 1]], "aliases": ["a"]},
               {"origin": "origin/main:x", "scan": scan}]
    monkeypatch.setattr(SS, "iter_entries", lambda store=None: iter(entries))
    got = SI.stored_identities()
    assert got == {SI.identity(scan)}


def test_pin_backfill_manifest_is_the_pinless_live_entries_sorted(monkeypatch):
    es = [{"id": "b", "origin": "epyc7:/x", "pins": None, "scan": {}, "files": [1]},
          {"id": "a", "origin": "epyc8:/x", "pins": None, "scan": {}},
          {"id": "c", "origin": "epyc7:/x", "pins": {"k": 1}},
          {"id": "d", "origin": "intel1:/x", "pins": None}]
    monkeypatch.setattr(SS, "iter_entries", lambda store=None: iter(es))
    got = SI.pin_backfill_manifest()
    assert [e["id"] for e in got] == ["a", "b"] and set(got[0]) == {"id", "origin", "scan"}


def test_iter_entries_matches_read_manifest(tmp_path):
    import gzip, json
    d = tmp_path / "records" / "ab"
    d.mkdir(parents=True)
    for i in ("ab2", "ab1"):
        (d / (i + ".json.gz")).write_bytes(gzip.compress(json.dumps({"id": i}).encode()))
    assert [e["id"] for e in SS.read_manifest(str(tmp_path))] == ["ab1", "ab2"]
    assert sorted(e["id"] for e in SS.iter_entries(str(tmp_path))) == ["ab1", "ab2"]


def test_stored_identities_origin_main_entry_is_excluded_on_its_own(monkeypatch):
    scan = {"scan_host": "x", "path": "/p", "name": "n", "top": "t", "generated": "g"}
    monkeypatch.setattr(SS, "iter_entries", lambda store=None: iter([{"origin": "origin/main:x", "scan": scan}]))
    assert SI.stored_identities() == set()


def test_pin_manifest_drops_a_dead_host_and_keeps_a_live_one(monkeypatch):
    monkeypatch.setattr(SS, "iter_entries", lambda store=None: iter([{"id": "1", "origin": "intel1:/x", "pins": None}]))
    assert SI.pin_backfill_manifest() == []
    monkeypatch.setattr(SS, "iter_entries", lambda store=None: iter([{"id": "1", "origin": "epyc9:/x", "pins": None}]))
    assert [e["id"] for e in SI.pin_backfill_manifest()] == ["1"]


def test_coord_dir_env_overrides_the_parent_of_the_tool_folder():
    import subprocess
    out = subprocess.run([sys.executable, "-c", "import os,sys; sys.path.insert(0,%r); os.environ['OT_COORD_DIR']='/x/coord'; import signed_store_ingest as S; print(S.COORD)" % os.path.dirname(os.path.abspath(__file__))],
                         capture_output=True, text=True, env=dict(os.environ))
    assert out.stdout.strip().endswith("/x/coord"), out.stderr[-300:]
