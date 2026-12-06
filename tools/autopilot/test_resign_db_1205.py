"""COUNT-INTEG 12-05 (COORD): a re-sign record carries the database hash and inherits that database's merged-DRC verdict."""
import base64
import gzip
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "fleet", HERE.parent / "die_plan"):
    sys.path.insert(0, str(p))
import merged_drc_gate as G  # noqa: E402
import signed_store as S  # noqa: E402

BAD, OTHER = "00bf38a3f49e" + "a" * 52, "39fba597d827" + "b" * 52


def test_record_db_sha_sources_and_disagreement():
    assert G.record_db_sha(dict(inputs=dict(odb_sha256=BAD))) == BAD
    assert G.record_db_sha(dict(checks=dict(drc=dict(odb_sha256=BAD)))) == BAD
    assert G.record_db_sha(dict(checks=dict(drc=dict(odb_sha256=BAD), short_scan=dict(odb_sha256=OTHER)))) is None
    assert G.record_db_sha({}, "2b8090627b37" + "0" * 52, {"2b8090627b37": BAD}) == BAD
    assert G.record_db_sha({}, "ffffffffffff" + "0" * 52, {"2b8090627b37": BAD}) is None
    assert G.record_db_sha(None) is None


def test_sidecar_reader(tmp_path):
    p = tmp_path / "RECORD-DB.tsv"
    p.write_text("# c\n2b8090627b37\t%s\tx\nshort\t%s\n2b8090627b38\tnothex\n" % (BAD, BAD))
    assert G.load_record_dbs(p) == {"2b8090627b37": BAD}


def test_resign_entry_without_database_file_gets_the_hash(tmp_path, monkeypatch):
    rec = json.dumps(dict(name="x", inputs=dict(odb_sha256=BAD)))
    entry = dict(id="2b8090627b37" + "0" * 52, origin="h:/k/sign_je/signoff.json", scan={}, files=[],
                 signoff_json=base64.b64encode(gzip.compress(rec.encode())).decode())
    old = dict(id="8e4373f79727" + "0" * 52, origin="h:/k2/signoff.json", scan={}, files=[])
    (tmp_path / "lanes").mkdir()
    (tmp_path / "lanes" / "RECORD-DB.tsv").write_text("8e4373f79727\t%s\n" % OTHER)
    monkeypatch.setattr(S, "read_manifest", lambda store=None: [entry, old])
    monkeypatch.setattr(S, "unblob", lambda b: gzip.decompress(base64.b64decode(b)).decode())
    recs, _ = S.load_records(str(tmp_path / "signed-store"))
    got = {r["path"]: r.get("odb_sha") for r in recs}
    assert got == {"/k/sign_je/signoff.json": BAD, "/k2/signoff.json": OTHER}
    verdicts = tmp_path / "v.tsv"
    verdicts.write_text("\t".join([BAD, "r", "h:/k", "kv", "qkd_ahub", "FAIL", "89", "d"]) + "\n")
    assert G.latest_verdicts(G._rows(verdicts))[got["/k/sign_je/signoff.json"]][5] == "FAIL"


def test_a_false_pass_hold_follows_the_database_other_evidence_holds_do_not():
    why = G.LOGIC_EMPTY_HOLD + ": cbf: node empty; record 38d05ccfc27a database 61d58a295f71"
    assert G.hold_ids(why) == ({"38d05ccfc27a"}, {"61d58a295f71"})
    assert G.hold_ids("KNOWN-DEFECT[C-PARENT-PAIR]: x; record 38d05ccfc27a database 61d58a295f71")[1] == set()
