"""COORD ruling 11-29: the any-plan count honours COUNT-DO-NOT-COUNT HOLD rows."""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import count_hourly as ch  # noqa: E402

HEAD = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc"


def row(el, rid, sha, src):
    return "\t".join(["s81", el, "t", rid, "", "", "1", sha, "", "m", "ARCHIVED", src])


def test_held_units_leave_the_any_plan_rows(tmp_path, monkeypatch):
    (tmp_path / "lanes").mkdir()
    (tmp_path / "lanes/COUNT-DO-NOT-COUNT.tsv").write_text(
        "# h\nepyc2:/w/probe/signoff\tHOLD\tprobe\t11-29\nepyc2:/w/clean/signoff\tCLEARED\tx\t11-29\n")
    idx = tmp_path / "agidock_archive_index.json"
    lines = [HEAD, row("a", "a" * 64, "1" * 64, "epyc2:/w/probe/signoff/signoff.json"),
             row("b", "b" * 64, "2" * 64, "epyc2:/w/clean/signoff/signoff.json"),
             row("c", "c" * 64, "3" * 64, "AUTO-EXPORT")]
    idx.write_text(json.dumps({"agidock_index_tsv": "\n".join(lines)}))
    monkeypatch.setattr(ch, "COORD", tmp_path)
    monkeypatch.setattr(ch, "HOME", tmp_path)
    monkeypatch.setattr(ch, "revoked_odb_shas", lambda c: set())
    assert [r[1] for r in ch.index_rows(idx)] == ["b", "c"]
    assert [r[1] for r in ch.index_rows(idx, honour_holds=False)] == ["a", "b", "c"]


def test_index_identity_row_holds_a_record_with_no_host_path(tmp_path, monkeypatch):
    (tmp_path / "lanes").mkdir()
    (tmp_path / "lanes/COUNT-DO-NOT-COUNT.tsv").write_text("INDEX:s81/v\tHOLD\tview only\t11-29\n")
    idx = tmp_path / "agidock_archive_index.json"
    idx.write_text(json.dumps({"agidock_index_tsv": "\n".join([HEAD, row("v", "d" * 64, "4" * 64, "AUTO-EXPORT"), row("w", "e" * 64, "5" * 64, "AUTO-EXPORT")])}))
    monkeypatch.setattr(ch, "COORD", tmp_path)
    monkeypatch.setattr(ch, "HOME", tmp_path)
    monkeypatch.setattr(ch, "revoked_odb_shas", lambda c: set())
    assert [r[1] for r in ch.index_rows(idx)] == ["w"]
