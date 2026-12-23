"""COORD 12-23: a counted unit whose database came from a kit with a measurement marker is LABELLED (named label, bound by database sha), the count never changes.
Test over the full publish path (S.write) with a row of the new class (feedback: test new classes live)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_marker_label as K  # noqa: E402
import test_stage1_tally as T  # noqa: E402

DB = "ab" * 32
OTHER = "cd" * 32
SRC = "x:/ECTLK/q3__302.4x172.8/signoff.json"


def put(coord, lines):
    lanes = Path(coord) / "lanes"
    lanes.mkdir(parents=True, exist_ok=True)
    (lanes / K.NAME).write_text("\n".join(lines) + "\n")


def row(sha, marker="LAYER_PROBE", author="alice (file owner)", when="2026-12-22T10:00:00Z (file mtime)"):
    return "\t".join([sha, marker, "ef" * 32, "/srv/x/kit", "epyc7", author, when])


def count(rows):
    return (sum(r["stage1"] == "yes" for r in rows), sum(r["signed"] == "yes" for r in rows))


def test_read_binds_by_database_sha_only_and_reports_bad_rows():
    import tempfile
    d = tempfile.mkdtemp()
    put(d, ["# c", row(DB), "mod_d\tLAYER_PROBE\t" + "ef" * 32, row(OTHER, marker="NOT_A_MARKER"), row("xyz")])
    warn = []
    got = K.read(Path(d) / "lanes", warn)
    assert list(got) == [DB] and "KIT-MARKER LAYER_PROBE" in got[DB] and "alice" in got[DB] and "2026-12-22T10:00:00Z" in got[DB]
    assert len(warn) == 3 and all("ignored" in w for w in warn)           # a folder / unit name, a bad marker name and a short sha: all refused, never a label


def test_label_goes_through_the_real_publish_path_and_changes_no_count(tmp_path):
    base, lanes0 = T._publish(tmp_path / "before", [T.item("mod_d", src=SRC, odb_sha256=DB)])
    (tmp_path / "after").mkdir()
    put(tmp_path / "after", [row(DB)])
    rows, lanes1 = T._publish(tmp_path / "after", [T.item("mod_d", src=SRC, odb_sha256=DB)])
    d = T.by_unit(rows)["d"]
    assert d["kit_marker"].startswith("KIT-MARKER LAYER_PROBE") and d["stage1"] == "yes"
    assert T.by_unit(base)["d"]["kit_marker"] == ""
    assert count(rows) == count(base)                                                      # a label, no count change
    head = lambda lanes: [ln for ln in (lanes / "PUBLISHED-COUNT.txt").read_text().splitlines() if ln.startswith("SIGNED OFF") or ln.startswith("ROUTED, stage 1")]
    assert head(lanes1) == head(lanes0) and head(lanes1)
    tsv = (lanes1 / "STAGE1-TALLY.tsv").read_text().splitlines()
    assert "kit_marker" in tsv[1].split("\t") and any("KIT-MARKER LAYER_PROBE" in ln for ln in tsv)
    assert "KIT-MARKER (label only, the count is NOT changed): 1 counted" in (lanes1 / "PUBLISHED-COUNT.txt").read_text() + (lanes1 / "STAGE1-SUMMARY.txt").read_text()
    assert "KIT-MARKER" not in (lanes0 / "STAGE1-TALLY.tsv").read_text()


def test_a_marker_row_for_another_database_labels_nothing(tmp_path):
    put(tmp_path, [row(OTHER)])
    rows, _ = T._publish(tmp_path, [T.item("mod_d", src=SRC, odb_sha256=DB)])
    assert T.by_unit(rows)["d"]["kit_marker"] == ""


def test_scan_finds_the_kit_marker_and_binds_the_database_sha(tmp_path):
    kit = tmp_path / "kit"
    (kit / "gen" / "u1").mkdir(parents=True)
    (kit / "gen" / "u1" / "LAYER_PROBE").write_text("DO_NOT_COUNT until the arm row is written\n")
    odb = kit / "results" / "asap7" / "u1" / "base" / "6_final.odb"
    odb.parent.mkdir(parents=True)
    odb.write_bytes(b"db-bytes")
    rows = K.scan(kit)
    assert len(rows) == 1 and rows[0][0] == K.sha256(odb) and rows[0][1] == "LAYER_PROBE" and "(file owner)" in rows[0][5] and "(file mtime)" in rows[0][6]
    assert K.scan(tmp_path / "nokit") == []


def test_scan_reports_a_marker_without_a_database_and_one_that_is_too_deep(tmp_path):
    kit = tmp_path / "kit"
    kit.mkdir()
    (kit / "LAYER_PROBE").write_text("x")
    w = []
    assert K.scan(kit, w) == [] and len(w) == 1 and "UNKNOWN" in w[0] and "no 6_final.odb" in w[0]       # not silently unmarked
    deep = tmp_path / "kit2"
    (deep / "a" / "b" / "c").mkdir(parents=True)
    (deep / "a" / "b" / "c" / "LAYER_PROBE").write_text("x")
    (deep / "6_final.odb").write_bytes(b"d")
    w = []
    assert K.scan(deep, w) == [] and any("UNKNOWN" in x and "deeper" in x for x in w)


def test_a_short_sha_is_never_accepted():
    import tempfile
    d = tempfile.mkdtemp()
    put(d, [row(DB[:12]), row(DB + "0"), row(DB.upper())])
    warn = []
    assert K.read(Path(d) / "lanes", warn) == {} and len(warn) == 3


def test_two_markers_on_one_database_are_both_kept():
    import tempfile
    d = tempfile.mkdtemp()
    put(d, [row(DB, marker="LAYER_PROBE"), row(DB, marker="DO_NOT_COUNT")])
    got = K.read(Path(d) / "lanes")
    assert "LAYER_PROBE" in got[DB] and "DO_NOT_COUNT" in got[DB]


def test_only_a_stage_1_row_carries_the_label(tmp_path):
    put(tmp_path, [row(DB)])
    rows, _ = T._publish(tmp_path, [T.item("mod_d", src=SRC, odb_sha256=DB), T.item("b", routed=False, odb_sha256=DB)])
    by = T.by_unit(rows)
    assert by["d"]["stage1"] == "yes" and by["d"]["kit_marker"]
    assert by["b"]["stage1"] != "yes" and by["b"]["kit_marker"] == ""


def test_a_row_that_is_not_stage_1_gets_no_label_even_with_a_database_sha(tmp_path):
    """PR-REVIEW-2: the earlier test never gave a non-stage-1 row a database sha, so it could not fail; the real tally_marks.apply() gets one that has it"""
    import tally_marks as TM
    T.seed_required_ledgers(tmp_path)
    put(tmp_path, [row(DB)])
    rows = [dict(die="KV", unit="n", kind="type", stage1="no", basis="", signed="no", odb_sha256=DB, record="rn"),
            dict(die="KV", unit="y", kind="type", stage1="yes", basis="x", signed="no", odb_sha256=DB, record="ry")]
    TM.apply(rows, tmp_path / "lanes")
    assert rows[0]["kit_marker"] == "" and rows[1]["kit_marker"].startswith("KIT-MARKER")
