"""QC-PARENT-ECO 12-05 (FABLE-REVIEW-R3 Q4): the export census sees a parent record that was signed against an older
child generation than the newest exported child record (slw_su_l0 + 11-24 lane cores), by Liberty sha256 only."""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import child_binding_census as C  # noqa: E402

COLS = "die element kind record db rtx_db size sha256 pack meta status src".split()


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def export(tmp, records):
    """records: (element, tag, generated, {master: consumed ff lib text}, own ff view lib text | None)"""
    lines = ["\t".join(COLS)]
    for element, tag, generated, models, view in records:
        d = tmp / "die" / f"{element}__{tag}"
        d.mkdir(parents=True)
        doc = dict(verdict="SIGNED", generated=generated, corners=dict(ff=dict(clock_endpoint_coverage=dict(models=[
            dict(master=m, liberty_sha256=digest(text)) for m, text in models.items()]))))
        (d / "signoff.json").write_text(json.dumps(doc))
        if view is not None:
            (d / "views").mkdir()
            (d / "views" / f"{element}_ff.lib").write_text(view)
        row = dict.fromkeys(COLS, "")
        row.update(die="die", element=element, kind="t", record=digest("rec" + tag), sha256=digest("odb" + tag),
                   rtx_db=f"/home/x/signed-export-1114/die/{element}__{tag}/6_final.odb")
        lines.append("\t".join(row[c] for c in COLS))
    (tmp / "INDEX.tsv").write_text("\n".join(lines) + "\n")
    return tmp


def rows(tmp):
    return {(r["parent"], r["parent_record"], r["master"]): r for r in C.census(tmp)}


def test_parent_on_old_child_generation_is_stale(tmp_path):
    root = export(tmp_path, [
        ("lane", "old", "2026-11-04T10:00:00+00:00", {}, None),                    # 11-04 core: no exported view
        ("lane", "new", "2026-11-24T22:29:00+00:00", {}, "new lane ff"),          # counted 11-24 core
        ("parent", "p1", "2026-11-25T02:18:00+00:00", {"lane": "old lane ff"}, None),
        ("parent", "p2", "2026-12-05T23:00:00+00:00", {"lane": "new lane ff"}, None)])
    got = rows(root)
    stale = got[("parent", digest("recp1")[:12], "lane")]
    assert stale["status"] == "STALE" and stale["newest_child_record"] == digest("recnew")[:12]
    assert stale["child_newer_than_parent"] is False               # signed after the new child, still on the old view
    fresh = got[("parent", digest("recp2")[:12], "lane")]
    assert fresh["status"] == "MATCH-NEWEST" and fresh["matched_child_record"] == digest("recnew")[:12]


def test_unresolved_and_missing_child(tmp_path):
    root = export(tmp_path, [
        ("lane", "old", "2026-11-04T10:00:00+00:00", {}, None),
        ("parent", "p1", "2026-11-25T02:18:00+00:00", {"lane": "old lane ff", "rom": "rom ff"}, None)])
    got = rows(root)
    assert got[("parent", digest("recp1")[:12], "lane")]["status"] == "UNRESOLVED"
    assert got[("parent", digest("recp1")[:12], "rom")]["status"] == "NO-CHILD-RECORD"


def test_older_exported_view_matches_older(tmp_path):
    root = export(tmp_path, [
        ("lane", "a", "2026-11-04T10:00:00+00:00", {}, "lane a ff"),
        ("lane", "b", "2026-11-24T10:00:00-08:00", {}, None),                       # newest (offset aware), no view exported
        ("parent", "p1", "2026-11-10T00:00:00+00:00", {"lane": "lane a ff"}, None)])
    row = rows(root)[("parent", digest("recp1")[:12], "lane")]
    assert row["status"] == "MATCH-OLDER" and row["child_newer_than_parent"] is True


def test_index_and_children_block(tmp_path):
    root = export(tmp_path, [("lane", "new", "2026-11-24T22:29:00+00:00", {}, "new lane ff")])
    libs = C.view_libs(root, C.index_rows(root))
    assert libs[digest("new lane ff")]["odb_sha256"] == digest("odbnew") and libs[digest("new lane ff")]["corner"] == "ff"
    out = tmp_path / "idx.json"
    assert C.main(["index", str(root), str(out)]) == 0 and json.loads(out.read_text())["schema"] == "opentallas.child_index.v1"
    doc = dict(children=dict(masters=[dict(master="lane", libs=dict(ff="aa", tt="bb"))]))
    assert C.parent_models(doc) == {"lane": {"ff": "aa", "tt": "bb"}}       # a current record's children block is read first


def test_newest_child_without_view_is_not_called_stale(tmp_path):
    """S81 col_h9/h10 12-05: the newest child record exported no view and the consumed Liberty matches no exported
    view: nothing can be compared, so the row is UNRESOLVED, never STALE"""
    root = export(tmp_path, [
        ("lane", "a", "2026-11-04T10:00:00+00:00", {}, "lane a ff"),
        ("lane", "b", "2026-12-03T10:00:00+00:00", {}, None),
        ("parent", "p1", "2026-11-29T00:00:00+00:00", {"lane": "some unexported lane ff"}, None)])
    assert rows(root)[("parent", digest("recp1")[:12], "lane")]["status"] == "UNRESOLVED"


def test_a_streamed_row_without_rtx_db_has_no_record_dir_and_is_never_read_from_cwd(tmp_path, monkeypatch):
    """PR-REVIEW #679: ARCHIVED-STREAM rows have an empty rtx_db; Path("").parent is '.', so the census used to read ./signoff.json of the cwd"""
    assert C.record_dir(tmp_path, dict(rtx_db="")) is None and C.record_dir(tmp_path, {}) is None
    cwd = tmp_path / "cwd"
    cwd.mkdir()
    (cwd / "signoff.json").write_text(json.dumps(dict(verdict="SIGNED", generated="2026-12-01T00:00:00+00:00", corners=dict(ff=dict(
        clock_endpoint_coverage=dict(models=[dict(master="child", liberty_sha256=digest("x"))]))))))
    (cwd / "views").mkdir()
    (cwd / "views" / "child_ff.lib").write_text("x")
    exp = tmp_path / "exp"
    exp.mkdir()
    row = dict.fromkeys(COLS, "")
    row.update(die="die", element="p", kind="t", record=digest("r"), sha256=digest("o"), db="/agi/die/p__1/6_final.odb", status="ARCHIVED-STREAM")
    (exp / "INDEX.tsv").write_text("\t".join(COLS) + "\n" + "\t".join(row[c] for c in COLS) + "\n")
    monkeypatch.chdir(cwd)
    assert C.census(exp) == [] and C.view_libs(exp, C.index_rows(exp)) == {}
