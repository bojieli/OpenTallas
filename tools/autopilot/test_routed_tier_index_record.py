"""COUNT 12-26: lanes/INDEX-RECORD.tsv names the record of an INDEX row that carries none; a wrong body, database or an already named row changes nothing."""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import routed_tier as T

DB, OTHER = "a" * 64, "b" * 64


def run(tmp_path, body=None, db=DB, row_record="", tamper=False):
    raw = json.dumps(body if body is not None else {"verdict": "SIGNED", "inputs": {}}).encode()
    rid = hashlib.sha256(raw).hexdigest()
    (tmp_path / "signoff.json").write_bytes(raw + (b" " if tamper else b""))
    (tmp_path / "t.tsv").write_text("# c\ns81\tx\t%s\t%s\t%s\twhy\n" % (db, rid, tmp_path / "signoff.json"))
    rows, bodies = [dict(die="s81", element="x", sha256=DB, record=row_record)], {}
    n = T.index_record_rows(tmp_path / "t.tsv", rows, bodies)
    return n, rows[0]["record"], bodies, rid


def test_names_the_record(tmp_path):
    n, rec, bodies, rid = run(tmp_path)
    assert (n, rec) == (1, rid) and bodies[rid]["verdict"] == "SIGNED"


def test_record_of_the_same_database(tmp_path):
    n, rec, _, rid = run(tmp_path, body={"inputs": {"odb_sha256": DB}})
    assert (n, rec) == (1, rid)


def test_refused(tmp_path):
    for kw in (dict(tamper=True), dict(body={"inputs": {"odb_sha256": OTHER}}), dict(db=OTHER), dict(row_record="c" * 64)):
        n, rec, bodies, _ = run(tmp_path, **kw)
        assert n == 0 and not bodies and rec == kw.get("row_record", ""), kw


def test_absent_table(tmp_path):
    assert T.index_record_rows(tmp_path / "none.tsv", [], {}) == 0
