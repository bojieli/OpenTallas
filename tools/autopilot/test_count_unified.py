"""one count_hourly (S1-TALLY 12-06, COORD): per-record re-judging, alias / retired tables, latest merged-DRC verdict of a database."""
import base64
import gzip
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import count_hourly as CH

HEAD = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc"


def test_rows_are_rejudged_from_a_readable_record(tmp_path, monkeypatch):
    monkeypatch.setattr(CH, "COORD", tmp_path)
    monkeypatch.setattr(CH, "STATE", tmp_path)
    blobs, lines = {}, [HEAD]
    for name, record in (("good", {"verdict": "SIGNED"}), ("bad", {"verdict": "NOT SIGNED"}), ("gone", None)):
        raw = json.dumps(record or {"x": name}).encode()
        rid = hashlib.sha256(raw).hexdigest()
        if record:
            blobs[rid] = base64.b64encode(gzip.compress(raw)).decode()
        lines.append("\t".join(["s81", name, "t", rid, "/d", "", "1", "a" * 64, "", "/m/" + name, "ARCHIVED-BOTH", "explorer"]))
    index = tmp_path / "i.json"
    index.write_text(json.dumps({"agidock_index_tsv": "\n".join(lines), "agidock_record_blobs": blobs}))
    assert {r["element"]: w for r, w in CH.index_row_states(index)} == {
        "good": None, "bad": "record re-judged: not signed", "gone": "no readable sign-off record"}


def test_alias_and_retired_tables(monkeypatch):
    cache = {"plans": {"p": {"die": "qwen_compute", "plan_types": {"hd": "mod"}, "signed_types": {}}}}
    monkeypatch.setattr(CH.count_alias, "aliases", lambda path=None: {("qwen_compute", "other"): "hd"})
    monkeypatch.setattr(CH.count_alias, "retired", lambda path=None: {("qwen_compute", "coll_ucie"): ("m", "owner")})
    m = CH.any_plan_members(cache, [("qwen_compute", n, "t") for n in ("mod", "other", "coll_ucie")])
    assert list(m["defer"]) == [("qwen_compute", "hd")] and m["retired"] == {}


def test_the_latest_merged_verdict_of_a_database_wins(tmp_path):
    p = tmp_path / "MERGED-DRC.tsv"
    row = "odb1\trec\th:/d\tx\ty\t%s\n"
    p.write_text(row % "FAIL" + row % "PASS")
    assert "odb1" in CH.merged_drc_gate.load_passed(p)
    p.write_text(row % "PASS" + row % "FAIL")
    assert "odb1" not in CH.merged_drc_gate.load_passed(p)
