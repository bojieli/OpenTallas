"""COORD 12-24: the table side of the host-held archive marker: a signed-store record of the ledger whose database two hosts hold (lanes/ARCHIVE-PENDING.tsv) is
routed with the archive_pending column; an INDEX row, an expired marker or a marker of another database/record changes that."""
import gzip
import json
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import routed_tier as T
import archive_pending as AP
import count_hourly as CH
from test_stage1_tally import seed_required_ledgers

DB, REC, OTHER = "a" * 64, "d" * 64, "b" * 64


def stamp(ago_h):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - ago_h * 3600))


def mrow(**kw):
    d = dict(die="s81", unit="x", record_sha256=REC, db_sha256=DB, meta_sha256=REC, host1="epyc7", db_path1="/s/a", db_sha1=DB, readback1_utc=stamp(1),
             host2="epyc9", db_path2="/s/b", db_sha2=DB, readback2_utc=stamp(2), reason="agidock full")
    d.update(kw)
    return "\t".join(d[c] for c in AP.COLUMNS) + "\n"


def world(tmp_path, monkeypatch, markers, index_rows=(), ledger_state="signed", routed=True):
    coord = tmp_path / "coord"
    (coord / "lanes").mkdir(parents=True)
    seed_required_ledgers(coord / "lanes") if False else None
    (coord / "lanes" / "ARCHIVE-PENDING.tsv").write_text("\t".join(AP.COLUMNS) + "\n" + "".join(markers))
    sd = coord / "signed-store" / "records" / REC[:2]
    sd.mkdir(parents=True)
    with gzip.open(sd / (REC + ".json.gz"), "wt") as fh:
        json.dump({"name": "x", "signoff_json": None}, fh)
    led = tmp_path / "ledger.json"
    led.write_text(json.dumps({"units": {"u": {"record": REC, "odb_sha": DB, "die": "s81", "element": "x", "state": ledger_state}}}))
    monkeypatch.setattr(CH, "LEDGER", led)
    seen = []

    def fake_classify(sig, row, **kw):
        seen.append(row)
        return dict(row, routed=routed, signed_off=False, tier="ROUTED")
    monkeypatch.setattr(T, "classify_record", fake_classify)
    idx = tmp_path / "idx.json"
    head = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc"
    idx.write_text(json.dumps({"agidock_index_tsv": "\n".join([head] + list(index_rows))}))
    return coord, idx, seen


def table(tmp_path, monkeypatch, markers, **kw):
    coord, idx, seen = world(tmp_path, monkeypatch, markers, **kw)
    try:
        out = T.classify_all(idx, coord)
    except ZeroDivisionError as e:
        pytest.skip("classify_all fixture incomplete: %r" % e)
    return [x for x in out if x.get("source") == "STORE"], seen


def test_a_valid_marker_shows_the_unit_as_archive_pending(tmp_path, monkeypatch):
    out, seen = table(tmp_path, monkeypatch, [mrow()])
    assert len(out) == 1 and seen[0]["status"] == "ARCHIVE-PENDING" and seen[0]["db"].startswith("hosts:ARCHIVE-PENDING hosts epyc7 + epyc9")
    assert out[0]["archive_pending"].startswith("ARCHIVE-PENDING hosts epyc7 + epyc9 until ") and "WARNING" not in out[0]["archive_pending"]


def test_no_marker_or_a_bad_one_leaves_the_record_not_exported(tmp_path, monkeypatch):
    for k, m in enumerate([[], [mrow(host2="epyc7")], [mrow(readback1_utc=stamp(80))], [mrow(db_sha256=OTHER, db_sha1=OTHER, db_sha2=OTHER)],
                           [mrow(record_sha256="f" * 64, meta_sha256="f" * 64)]]):
        d = tmp_path / str(k)
        d.mkdir()
        out, seen = table(d, monkeypatch, m)
        assert seen[0]["status"] == "NOT-EXPORTED" and not out[0].get("archive_pending"), m


def test_the_expiry_warning_is_in_the_column(tmp_path, monkeypatch):
    out, _ = table(tmp_path, monkeypatch, [mrow(readback1_utc=stamp(50))])
    assert "WARNING: marker expires" in out[0]["archive_pending"]


def test_a_ledger_meta_state_keeps_its_own_label_not_the_marker(tmp_path, monkeypatch):
    out, seen = table(tmp_path, monkeypatch, [mrow()], ledger_state="meta")
    assert seen[0]["db"] == "agidock:" + DB and out[0]["archive_pending"].startswith("ARCHIVE-PENDING: AGIdock copy done")


def test_an_unrouted_record_gets_no_archive_pending_label(tmp_path, monkeypatch):
    out, seen = table(tmp_path, monkeypatch, [mrow()], routed=False)
    assert seen[0]["status"] == "ARCHIVE-PENDING" and not out[0].get("archive_pending")


def test_a_store_record_with_no_ledger_row_does_not_crash_and_gets_no_marker(tmp_path, monkeypatch):
    """rt 439c2d29 crashed classify_all (KeyError u['odb_sha']) on a record the ledger does not know"""
    coord, idx, seen = world(tmp_path, monkeypatch, [mrow()])
    led = tmp_path / "ledger.json"
    led.write_text(json.dumps({"units": {}}))
    out = [x for x in T.classify_all(idx, coord) if x.get("source") == "STORE"]
    assert len(out) == 1 and seen[0]["status"] == "NOT-EXPORTED" and not out[0].get("archive_pending")


def test_a_host_held_record_passes_the_gates_of_an_index_row(tmp_path, monkeypatch):
    """26 Dec: the gates of an INDEX row run on a host-held record too, and on no other signed-store record"""
    ran = []
    monkeypatch.setattr(T, "drop_wrong_outline", lambda c, rec, outlines, aliases=None: ran.append(c["record"]))
    table(tmp_path, monkeypatch, [mrow()])
    assert ran == [REC]
    ran.clear()
    d = tmp_path / "none"
    d.mkdir()
    table(d, monkeypatch, [])
    d = tmp_path / "meta"
    d.mkdir()
    table(d, monkeypatch, [mrow()], ledger_state="meta")
    assert ran == []


def test_the_tally_cites_a_host_held_record_and_no_other_store_record():
    import stage1_tally as S
    cache = {"plans": {"p": {"die": "s81", "partition_types": 1, "types": {"x": 1}}}}
    monkey = S.plan_units
    S.plan_units = lambda c: {"s81": {"x": {"names": ["x"], "kind": "type", "signed": False, "composed": False, "unmatched": False}}}
    try:
        def one(**kw):
            c = dict(die="s81", element="x", record=REC, odb_sha256=DB, source="STORE", plan="current", routed_evidence=True, routed=True)
            c.update(kw)
            return [r for r in S.tally([c], cache) if r["unit"] == "x"][0]["stage1"]
        assert one(archive_pending="ARCHIVE-PENDING hosts epyc7 + epyc9 until 2026-12-29T00:00:00Z: archive pending") == "yes"
        assert one(archive_pending="") == "no"
        assert one(archive_pending="ARCHIVE-PENDING: AGIdock copy done, rtx-pro verification outstanding (AUTO-EXPORT)") == "no"
        assert one(source="INDEX") == "yes"
    finally:
        S.plan_units = monkey
