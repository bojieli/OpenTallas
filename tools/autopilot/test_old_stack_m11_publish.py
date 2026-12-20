"""COORD 12-19 (URGENT): kv3_pv_v2ne was COUNTED at stage 1 with signal wire on M10 (7167) and M11 (1904), grt_max_layer M11, and carried NO old-stack mark: the OLD-STACK
generator (tools/die_plan/layers_measured.classify) listed only wire on M12+ or on M10 / M11 at a pitch other than 124 nm, so stack13's 124 nm M10 / M11 was "current stack".
OWNER 12-17 / 12-08: the default stack is M1-M9; M10 / M11 signal wire is allowed ONLY as a listed exception (lanes/M10-M11-EXCEPTIONS.tsv).  classify now lists top M10 / M11
at 124 nm too; tally_marks.old_stack (the one count-side reader) drops the rows a `counted` exception grants.

These tests run the class END TO END (lesson 12-16, test new classes live): a DEF text through the generator's own awk -> LAYERS-MEASURED row -> write_old_stack writes
OLD-STACK.tsv -> the REAL publish (stage1_tally.write) -> the old_stack mark on the record, the STAGE1-SUMMARY line, and the NET line; then an exception row clears it.
    python3 -m pytest -q tools/autopilot/test_old_stack_m11_publish.py"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import layers_measured as L  # noqa: E402
import stage1_tally as S  # noqa: E402
from test_stage1_tally import CACHE, by_unit, item, seed_required_ledgers  # noqa: E402

DEF = """UNITS DISTANCE MICRONS 1000 ;
TRACKS X 40 DO 10 STEP 124 LAYER M10 ;
TRACKS X 40 DO 10 STEP 124 LAYER M11 ;
SPECIALNETS 1 ;
- VDD + ROUTED M13 720 ( 0 0 ) ( 0 9 ) ;
END SPECIALNETS
NETS 1 ;
- a ( u0 A ) + ROUTED M2 ( 0 0 ) ( 0 9 )
  NEW %s ( 0 9 ) ( 9 9 ) ;
END NETS
"""
SHA = {u: c * 64 for u, c in (("mod_d", "a"), ("core_x", "b"), ("b", "c"), ("c", "d"))}
EXC_HEAD = "# unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n"


def measure(top):
    """a routed DEF whose highest signal wire is on `top`, through the generator's own awk"""
    got = L.parse_awk(subprocess.run(["awk", L.AWK], input=DEF % top, capture_output=True, text=True, check=True).stdout)
    return ["M%d" % got[0], str(got[1]), str(got[2]), "def"]


def generate(lanes, tops):
    """LAYERS-MEASURED rows for the counted databases -> OLD-STACK.tsv (the generator's write path, run for real)"""
    rows = [[SHA[u], "KV", u] + measure(t) for u, t in tops.items()]
    return L.write_old_stack(str(lanes), rows, {r[0]: 1 for r in rows})


def publish(tmp_path):
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    return by_unit(S.write([item("mod_d", src="x:/ECTLK/q3__302.4x172.8/signoff.json", odb_sha256=SHA["mod_d"]), item("core_x", odb_sha256=SHA["core_x"]),
                            item("b", odb_sha256=SHA["b"]), item("c", odb_sha256=SHA["c"])], cache, tmp_path, "now"))


def test_the_measured_124nm_m11_record_is_listed_and_marked_through_the_real_publish(tmp_path):
    seed_required_ledgers(tmp_path)
    lanes = tmp_path / "lanes"
    (lanes / "M10-M11-EXCEPTIONS.tsv").write_text(EXC_HEAD)                                     # no exception row at all (the v2ne state)
    old, unm = generate(lanes, {"mod_d": "M11", "core_x": "M10", "b": "M9", "c": "M12"})
    assert measure("M11")[1:3] == ["124", "124"]                                                # the DEF is stack13 at 124 nm: the case the old classify called current stack
    assert sorted(r[2] for r in old) == ["c", "core_x", "mod_d"] and not unm                    # M11 and M10 at 124 nm are listed now; M9 is not
    rows = publish(tmp_path)
    assert [rows[u]["old_stack"] for u in ("d", "core_x", "b", "c")] == ["yes", "yes", "", "yes"], {u: r["old_stack"] for u, r in rows.items()}
    assert all(rows[u]["stage1"] == "yes" for u in ("d", "core_x", "b", "c"))                    # a mark, never a count change
    assert "reroute pending; counted below, shown apart): stage 1 3," in (lanes / "STAGE1-SUMMARY.txt").read_text()


def test_a_listed_exception_clears_the_mark_and_only_for_its_layer(tmp_path):
    seed_required_ledgers(tmp_path)
    lanes = tmp_path / "lanes"
    generate(lanes, {"mod_d": "M11", "core_x": "M11", "b": "M9", "c": "M11"})
    (lanes / "M10-M11-EXCEPTIONS.tsv").write_text(
        EXC_HEAD
        + "mod_d\tM11\tstack13 M11 arm\tKV\tcounted at stage 1 (cited db)\tkv\t%s\n" % SHA["mod_d"][:12]                  # granted at M11, the sha matches
        + "core_x\tM10\tgranted at M10 only\tKV\tcounted\tKV\t-\n"                                                          # the record is on M11: above the grant
        + "c\tM11\tan ARM row, not counted\tKV\tarm (not counted; basis=PROVISIONAL)\tKV\t-\n")                           # an unconfirmed / arm row grants nothing at the count
    rows = publish(tmp_path)
    assert [rows[u]["old_stack"] for u in ("d", "core_x", "b", "c")] == ["", "yes", "", "yes"]


def test_a_plain_m9_database_is_never_listed(tmp_path):
    seed_required_ledgers(tmp_path)
    old, _ = generate(tmp_path / "lanes", {"mod_d": "M9"})
    assert old == [] and publish(tmp_path)["d"]["old_stack"] == ""


def test_a_database_that_is_no_longer_counted_is_skipped_and_named_in_the_header(tmp_path):
    """COUNT-AUDIT 12-19: 7 of 13 listed rows were uncounted M12 databases.  A counted M11 row stays; an uncounted listed row is dropped and the header says so"""
    lanes = tmp_path / "lanes"
    lanes.mkdir()
    (lanes / "OLD-STACK.tsv").write_text("# h\n%s\tKV\tgone_a\tM12\n%s\tKV\tgone_b\tM12\n" % ("9" * 64, "8" * 64))
    rows = [[SHA["mod_d"], "KV", "mod_d"] + measure("M11")]
    L.write_old_stack(str(lanes), rows, {SHA["mod_d"]: 1})
    text = (lanes / "OLD-STACK.tsv").read_text()
    assert SHA["mod_d"] in text and "9" * 64 not in text and "8" * 64 not in text and text.startswith("# odb sha256")
    assert "# skipped 2 rows: db not counted: gone_a, gone_b\n" in text


def test_the_header_note_is_written_on_every_run_even_with_nothing_skipped(tmp_path):
    lanes = tmp_path / "lanes"
    lanes.mkdir()
    rows = [[SHA["mod_d"], "KV", "mod_d"] + measure("M11")]
    L.write_old_stack(str(lanes), rows, {SHA["mod_d"]: 1})
    assert "# skipped 0 rows: db not counted: none\n" in (lanes / "OLD-STACK.tsv").read_text()


def test_a_listed_row_of_a_still_counted_database_is_not_reported_as_skipped(tmp_path):
    """a counted database that is now clean (no longer old stack) leaves the file as before, but it is not 'not counted'"""
    lanes = tmp_path / "lanes"
    lanes.mkdir()
    (lanes / "OLD-STACK.tsv").write_text("# h\n%s\tKV\tmod_d\tM11\n" % SHA["mod_d"])
    rows = [[SHA["mod_d"], "KV", "mod_d"] + measure("M9")]
    old, _ = L.write_old_stack(str(lanes), rows, {SHA["mod_d"]: 1})
    text = (lanes / "OLD-STACK.tsv").read_text()
    assert old == [] and SHA["mod_d"] not in text and "# skipped 0 rows" in text


def test_the_skipped_names_are_capped_and_the_note_is_one_line(tmp_path):
    lanes = tmp_path / "lanes"
    lanes.mkdir()
    (lanes / "OLD-STACK.tsv").write_text("# h\n" + "".join("%064x\tKV\tu%02d\tM12\n" % (i + 1, i) for i in range(45)))
    L.write_old_stack(str(lanes), [], {})
    notes = [ln for ln in (lanes / "OLD-STACK.tsv").read_text().splitlines() if ln.startswith("# skipped")]
    assert len(notes) == 1 and notes[0].startswith("# skipped 45 rows: db not counted: u00, u01") and notes[0].endswith("... (5 more)")
    assert "u39" in notes[0] and "u40" not in notes[0]                                          # exactly the first 40 names


def test_classify_reasons_name_the_exception_rule():
    why = L.classify(11, 124, 124)
    assert "M11" in why and "listed M10-M11 exception" in why
    assert "M10" in L.classify(10, 124, 0)
    assert L.classify(11, 80, 80).startswith("wire on M11 at")                                  # the old reasons are unchanged
    assert L.classify(12, 124, 124).startswith("signal wire on M12")


def test_an_unmeasured_database_is_reported_not_listed_and_never_crashes(tmp_path):
    lanes = tmp_path / "lanes"
    lanes.mkdir()
    rows = [[SHA["mod_d"], "KV", "mod_d", "UNMEASURED", "0", "0", ""], [SHA["core_x"], "KV", "core_x"] + measure("M11")]
    old, unm = L.write_old_stack(str(lanes), rows, {r[0]: 1 for r in rows})
    assert [r[2] for r in old] == ["core_x"] and [r[2] for r in unm] == ["mod_d"]
    assert SHA["mod_d"] not in (lanes / "OLD-STACK.tsv").read_text()


def test_the_old_pitch_reasons_of_m10_are_unchanged():
    assert L.classify(10, 80, 0).startswith("wire on M10 at 80 nm pitch")
    assert L.classify(11, 124, 80).startswith("wire on M11 at 80 nm pitch")
