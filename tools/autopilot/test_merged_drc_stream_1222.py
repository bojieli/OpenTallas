"""PR #679 review: merged_drc_queue.exports() lists a STREAMED unit (ARCHIVED-STREAM, empty rtx_db, no local copy) from the archive's signoff.json"""
import json
import subprocess

import merged_drc_queue as Q

HEAD = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc\n"
SHA = "a" * 64


def setup(tmp_path, monkeypatch, status="ARCHIVED-STREAM", listed=True):
    exp = tmp_path / "exp"
    exp.mkdir(exist_ok=True)
    row = "\t".join(["d", "e", "t", "r" * 8, "/archive/x/d/u1/6_final.odb", "", "5", SHA, "", "/archive/x/d/u1/signoff.json", status, "h:/p/signoff.json"])
    (exp / "INDEX.tsv").write_text(HEAD + row + "\n")
    monkeypatch.setattr(Q, "EXPORT", exp)
    monkeypatch.setattr(Q, "ARCHIVE", "u@h:/arch")
    monkeypatch.setattr(Q, "_ARCHIVED", [{"d/u1/signoff.json", "d/u1/6_final.odb"} if listed else set()])
    monkeypatch.setattr(Q, "archive_cmd", lambda cmd: ["sh", "-c", cmd.replace("/arch", str(tmp_path / "arch"))])
    (tmp_path / "arch" / "d" / "u1").mkdir(parents=True, exist_ok=True)
    (tmp_path / "arch" / "d" / "u1" / "signoff.json").write_text(json.dumps({"verdict": "SIGNED"}))
    return exp


def test_a_streamed_unit_is_listed_with_its_archive_signoff(tmp_path, monkeypatch):
    exp = setup(tmp_path, monkeypatch)
    out = Q.exports(export=exp)
    assert len(out) == 1 and out[0]["odb_sha"] == SHA and out[0]["signoff"] == {"verdict": "SIGNED"}
    assert out[0]["dir"] == str(exp / "d" / "u1")
    assert Q.present(out[0]["dir"], "6_final.odb") is True          # and the database is found on the archive by that dir


def test_a_row_with_another_status_or_no_archive_listing_is_not_listed(tmp_path, monkeypatch):
    assert Q.exports(export=setup(tmp_path, monkeypatch, status="ARCHIVED-BOTH")) == []
    assert Q.exports(export=setup(tmp_path, monkeypatch, listed=False)) == []
    exp = setup(tmp_path, monkeypatch)
    monkeypatch.setattr(Q, "ARCHIVE", "")
    assert Q.exports(export=exp) == []                              # no MDRC_ARCHIVE: a unit with no local copy cannot be read
