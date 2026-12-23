"""NOTREAL-GATE 12-22 (COORD): count_hourly refuses a database named in lanes/NOTREAL-MASTER.tsv: index_row_states calls it revoked-class, stop_rows holds odb:<sha>;
a counter-signed record on it is stage1=no in the tally (test_stage1_tally)."""
import base64
import gzip
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import count_hourly as CH

HEAD = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc"
PH, REAL = "a" * 64, "b" * 64


def _index(tmp_path, monkeypatch, tsv_text):
    monkeypatch.setattr(CH, "COORD", tmp_path)
    monkeypatch.setattr(CH, "STATE", tmp_path)
    (tmp_path / "lanes").mkdir(exist_ok=True)
    if tsv_text is not None:
        (tmp_path / "lanes" / "NOTREAL-MASTER.tsv").write_text(tsv_text)
    blobs, lines = {}, [HEAD]
    for name, sha in (("placeholder", PH), ("real", REAL)):
        raw = json.dumps({"verdict": "SIGNED", "n": name}).encode()
        rid = hashlib.sha256(raw).hexdigest()
        blobs[rid] = base64.b64encode(gzip.compress(raw)).decode()
        lines.append("\t".join(["s81", name, "t", rid, "/d", "", "1", sha, "", "/m/" + name, "ARCHIVED-BOTH", "explorer"]))
    index = tmp_path / "i.json"
    index.write_text(json.dumps({"agidock_index_tsv": "\n".join(lines), "agidock_record_blobs": blobs}))
    return index


def test_an_index_row_on_a_placeholder_database_is_not_a_signed_unit(tmp_path, monkeypatch):
    index = _index(tmp_path, monkeypatch, "2026-12-22T10:00\tepyc13\t/x/6_final.odb\t%s\tOT_NOTREAL_START_STAGE_CLK_ANCHOR\n" % PH)
    got = {r["element"]: w for r, w in CH.index_row_states(index)}
    assert got["placeholder"] and "placeholder database" in got["placeholder"]
    assert got["real"] is None                                                     # another database is unaffected


def test_without_the_file_the_same_row_counts(tmp_path, monkeypatch):               # control: the refusal comes from the file
    index = _index(tmp_path, monkeypatch, None)
    assert {r["element"]: w for r, w in CH.index_row_states(index)}["placeholder"] is None


def test_stop_rows_hold_the_placeholder_database(tmp_path):
    (tmp_path / "lanes").mkdir()
    (tmp_path / "lanes" / "NOTREAL-MASTER.tsv").write_text("# c\n2026-12-22T10:00\th\t/o\t%s\twhy\n" % PH)
    assert "odb:" + PH in CH.stop_rows(tmp_path)[1] and "odb:" + REAL not in CH.stop_rows(tmp_path)[1]
    assert not [h for h in CH.stop_rows(tmp_path / "none")[1] if h.endswith(PH)]


def test_notreal_shas_ignores_blank_and_dash_and_short_rows(tmp_path):
    (tmp_path / "lanes").mkdir()
    (tmp_path / "lanes" / "NOTREAL-MASTER.tsv").write_text("a\tb\tc\t-\td\n\n#x\ta\tb\n1\t2\t3\t%s\t5\n" % PH)
    assert CH.notreal_shas(tmp_path) == {PH}
