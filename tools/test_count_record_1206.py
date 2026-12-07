"""S1-TALLY 12-06 (unified counter): the any-plan count needs a readable record and counts a module-named unit with its signed type."""
import base64
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path

spec = importlib.util.spec_from_file_location("count_hourly_hub", Path(__file__).resolve().parent / "count_hourly.py")
H = importlib.util.module_from_spec(spec)
spec.loader.exec_module(H)

HEAD = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc"


def row(el, rid, meta):
    return "\t".join(["s81", el, "t", rid, "/d", "", "1", "a" * 64, "", meta, "ARCHIVED-BOTH", "x"])


def test_row_needs_a_readable_record_only_when_the_listing_carries_bodies(tmp_path, monkeypatch):
    monkeypatch.setattr(H, "COORD", tmp_path)
    monkeypatch.setattr(H, "STATE", tmp_path)
    monkeypatch.setattr(H, "index_record_counts", lambda listing, row: True)
    monkeypatch.setattr(H, "revoked_odb_shas", lambda coord: set())
    raw = json.dumps({"verdict": "SIGNED"}).encode()
    rid = hashlib.sha256(raw).hexdigest()
    blob = base64.b64encode(gzip.compress(raw)).decode()
    lines = [HEAD, row("by_id", rid, "/m/1"), row("by_meta", "", "/m/2"), row("none", "f" * 64, "/m/3"), row("bad_id", "e" * 64, "/m/4")]
    index = tmp_path / "i.json"
    listing = {"agidock_index_tsv": "\n".join(lines), "agidock_record_blobs": {rid: blob, "meta:/m/2": blob, "e" * 64: blob}}
    index.write_text(json.dumps(listing))
    assert sorted(r[1] for r in H.index_rows(index)) == ["by_id", "by_meta"]
    del listing["agidock_record_blobs"]
    index.write_text(json.dumps(listing))
    assert len(H.index_rows(index)) == 4


def test_module_named_unit_of_a_signed_type_is_not_deferred():
    cache = {"plans": {"p": {"die": "s81", "plan_types": {"hd_ctl_n": "mod_strip"}, "signed_types": {"hd_ctl_n": []}}}}
    assert H.any_plan_members(cache, [("s81", "mod_strip", "t")]) == {"defer": {}, "retired": {}}
    cache["plans"]["p"]["signed_types"] = {}
    assert list(H.any_plan_members(cache, [("s81", "mod_strip", "t")])["defer"]) == [("s81", "hd_ctl_n")]      # under its type name
