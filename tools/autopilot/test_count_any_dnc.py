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
    monkeypatch.setattr(ch, "index_record_counts", lambda a, row: True)
    assert [r["element"] for r in ch.archived_index_rows(idx)] == ["b", "c"]
    assert [r["element"] for r in ch.archived_index_rows(idx, honour_holds=False)] == ["a", "b", "c"]


def test_child_hold_blocks_only_the_bound_parent_generations(tmp_path, monkeypatch):
    (tmp_path / "lanes").mkdir()
    hold = tmp_path / "lanes/COUNT-DO-NOT-COUNT.tsv"
    hold.write_text("epyc8:/test/held/signoff\tHOLD\tshort\t12-05\n")
    def bound(child):
        return {"child_odb_bindings": {"m": {"corners": {"ff": [{"odb_sha256": child}]}}}}
    records = {"a": {}, "b": bound("1"*64), "c": bound("2"*64), "d": bound("9"*64)}
    idx = tmp_path / "index.json"
    lines = [HEAD] + [row(el, el*64, str(i)*64, "epyc8:/test/held/signoff/signoff.json" if el=="a" else "AUTO")
                      for i, el in enumerate("abcd", 1)]
    idx.write_text(json.dumps({"agidock_index_tsv": "\n".join([lines[0], *reversed(lines[1:])])}))
    monkeypatch.setattr(ch, "COORD", tmp_path)
    monkeypatch.setattr(ch, "HOME", tmp_path)
    monkeypatch.setattr(ch, "revoked_odb_shas", lambda c: set())
    monkeypatch.setattr(ch, "index_record_counts", lambda a, r: True)
    monkeypatch.setattr(ch, "index_record", lambda a, r: records[r["element"]])
    assert [r["element"] for r in ch.archived_index_rows(idx)] == ["d"]
    assert len(list(ch.archived_index_rows(idx, honour_holds=False))) == 4
