"""COORD 12-19 (durable old-stack fix): the old-stack mark of a counted record is DERIVED at every publish from the record's OWN wire census
(checks.route_layer.wire_layers, else short_scan.wire_layers): signal wire on M12 or above => old_stack (reroute owed).  OWNER 12-22 / #635 follow-up: wire on M10 / M11 is the 124 nm stack13's current stack and needs no exception row; the census has no pitch, so an
off-pitch M10 / M11 database is marked by the measured rows (OLD-STACK.tsv), not by the census.  Not from a hand-kept
OLD-STACK.tsv (layers_measured left 5369 of 6637 counted databases UNMEASURED, and rewrites the file each run, so a hand row is dropped).  An exception row bound to the
database (unit + die + the sha12 it names) suppresses it; M12+ is never excepted; an arm / provisional row grants nothing at the count.
End to end: record -> routed_tier.classify_record (wire_top) -> the REAL publish (stage1_tally.write) -> the mark, the summary line.
    python3 -m pytest -q tools/autopilot/test_old_stack_from_record.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import routed_tier as RT  # noqa: E402
import stage1_tally as S  # noqa: E402
from test_routed_tier import ROW as TROW, rec as trec  # noqa: E402
from test_stage1_tally import CACHE, by_unit, item, seed_required_ledgers  # noqa: E402

SHA = {u: c * 64 for u, c in (("mod_d", "a"), ("core_x", "b"), ("b", "c"), ("c", "d"))}
EXC_HEAD = "# unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n"
V2NE = {"M2": 2204, "M4": 1980, "M9": 320, "M10": 7167, "M11": 1904}                       # the counted kv3_pv_v2ne record's census
SRC = "x:/ECTLK/q3__302.4x172.8/signoff.json"


def record(layers):
    r = trec()
    r["checks"]["route_layer"] = {"verdict": "PASS", "max_routing_layer": "M11", "grt_max_layer": "M11", "wire_layers": layers}
    return r


def test_wire_top_reads_the_records_own_census():
    assert RT.wire_top(record(V2NE)) == 11
    assert RT.wire_top(record({"M2": 5, "M9": 3})) == 9
    assert RT.wire_top(record({"M2": 5, "M10": 0, "M11": 0})) == 2                           # a layer with no wire does not count
    assert RT.wire_top(record({"M12": 4})) == 12
    r = trec()
    r["short_scan"] = {"wire_layers": {"M3": 1, "M10": 9}}
    assert RT.wire_top(r) == 10                                                              # no route_layer check: the short-scan census
    assert RT.wire_top(trec()) == 0 and RT.wire_top(None) == 0 and RT.wire_top({"checks": {"route_layer": {"wire_layers": "x"}}}) == 0
    assert RT.wire_top(record({"X10": 3, "m11": 2})) == 0                                    # only M<n> layer names


def test_classify_record_carries_wire_top():
    assert RT.classify_record(record(V2NE), TROW)["wire_top"] == 11
    assert "wire_top" in RT.COLS and "wire_top" in RT.to_tsv([RT.classify_record(record(V2NE), TROW)]).splitlines()[0]


def publish(tmp_path, layers_by_unit):
    """each unit's record goes through the REAL classify_record; its wire_top rides into the REAL publish (stage1_tally.write)"""
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    items = [item(u, src=SRC if u == "mod_d" else "", odb_sha256=SHA[u], wire_top=RT.classify_record(record(l), TROW)["wire_top"]) for u, l in layers_by_unit.items()]
    return by_unit(S.write(items, cache, tmp_path, "now"))


def test_a_counted_record_with_m10_m11_wire_and_no_exception_row_is_not_marked_and_m12_is(tmp_path):
    """the v2ne case under OWNER 12-22: record wire on M10 / M11, no OLD-STACK.tsv row, no exception row: counted, NOT marked (124 nm stack13); M12 is marked, from the record alone"""
    seed_required_ledgers(tmp_path)
    lanes = tmp_path / "lanes"
    assert not (lanes / "OLD-STACK.tsv").exists() or "mod_d" not in (lanes / "OLD-STACK.tsv").read_text()
    rows = publish(tmp_path, {"mod_d": V2NE, "core_x": {"M2": 9, "M9": 4}, "b": {"M2": 3, "M12": 2}, "c": {"M2": 7, "M10": 5}})
    assert [rows[u]["old_stack"] for u in ("d", "core_x", "b", "c")] == ["", "", "yes", ""], {u: r["old_stack"] for u, r in rows.items()}
    assert all(rows[u]["stage1"] == "yes" for u in ("d", "core_x", "b", "c"))               # a mark, never a count change
    assert "reroute pending; counted below, shown apart): stage 1 1," in (lanes / "STAGE1-SUMMARY.txt").read_text()


def test_an_exception_row_changes_nothing_for_m10_m11_and_never_clears_m12(tmp_path):
    seed_required_ledgers(tmp_path)
    lanes = tmp_path / "lanes"
    layers = {"mod_d": V2NE, "core_x": V2NE, "b": {"M12": 2}, "c": {"M12": 2, "M11": 1}}
    (lanes / "M10-M11-EXCEPTIONS.tsv").write_text(
        EXC_HEAD
        + "d\tM11\tstack13 arm\tKV\tcounted at stage 1 (cited db)\tkv\t%s\n" % SHA["mod_d"][:12]
        + "b\tM12\tabove the grant ceiling\tKV\tcounted\tKV\t-\n"                                                       # M12 is never excepted
        + "c\tM11\tcounted\tKV\tcounted\tKV\t%s\n" % SHA["c"][:12])                                                    # a grant at M11 does not clear an M12 database
    rows = publish(tmp_path, layers)
    assert [rows[u]["old_stack"] for u in ("d", "core_x", "b", "c")] == ["", "", "yes", "yes"]
    (lanes / "M10-M11-EXCEPTIONS.tsv").write_text(EXC_HEAD)                                  # no row at all: M10 / M11 still not marked
    assert [publish(tmp_path, layers)[u]["old_stack"] for u in ("d", "core_x")] == ["", ""]


def test_the_derived_and_the_listed_mark_are_one_mark_and_old_records_are_unchanged(tmp_path):
    seed_required_ledgers(tmp_path)
    lanes = tmp_path / "lanes"
    (lanes / "OLD-STACK.tsv").write_text("# h\n%s\tKV\tmod_d\tM11\n" % SHA["mod_d"])
    rows = publish(tmp_path, {"mod_d": V2NE, "core_x": {"M2": 1}})
    assert rows["d"]["old_stack"] == "yes" and rows["core_x"]["old_stack"] == ""
    assert "reroute pending; counted below, shown apart): stage 1 1," in (lanes / "STAGE1-SUMMARY.txt").read_text()
    # a record with no census at all (counted before the check) is marked only by the listed file, exactly as before
    cache = tmp_path / "c2.json"
    cache.write_text(json.dumps(CACHE))
    one = lambda: by_unit(S.write([item("mod_d", src=SRC, odb_sha256=SHA["mod_d"])], cache, tmp_path, "now"))["d"]["old_stack"]
    assert one() == "yes"
    (lanes / "OLD-STACK.tsv").write_text("# h\n")
    assert one() == ""


def test_a_malformed_wire_top_never_marks_and_never_crashes(tmp_path):
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    for bad in ("", "x", None, "11.5", "M11"):
        rows = by_unit(S.write([item("mod_d", src=SRC, odb_sha256=SHA["mod_d"], wire_top=bad)], cache, tmp_path, "now"))
        assert rows["d"]["old_stack"] == "", bad


def test_the_threshold_is_m12(tmp_path):
    seed_required_ledgers(tmp_path)
    rows = publish(tmp_path, {"mod_d": {"M2": 1, "M9": 400}, "core_x": {"M9": 1, "M10": 1}, "b": {"M9": 1, "M11": 1}, "c": {"M9": 1, "M12": 1}})
    assert [rows[u]["old_stack"] for u in ("d", "core_x", "b", "c")] == ["", "", "", "yes"]


def test_a_census_record_with_no_pitch_measured_is_not_marked_but_a_measured_off_pitch_row_still_is(tmp_path):
    """M10 / M11 census, nothing measured: not marked (the census has no pitch).  The same database listed by layers_measured as off-pitch (p11 = 123) IS marked, through the listed file"""
    seed_required_ledgers(tmp_path)
    lanes = tmp_path / "lanes"
    assert publish(tmp_path, {"mod_d": V2NE, "core_x": {"M10": 3}})["d"]["old_stack"] == ""
    import layers_measured as L
    assert L.classify(11, 124, 123) and L.classify(10, 123, 0) and L.classify(11, 124, 124) is None
    (lanes / "OLD-STACK.tsv").write_text("# h\n%s\tKV\tmod_d\tM11\n" % SHA["mod_d"])
    rows = publish(tmp_path, {"mod_d": V2NE, "core_x": {"M10": 3}})
    assert rows["d"]["old_stack"] == "yes" and rows["core_x"]["old_stack"] == ""


def test_the_net_line_and_the_old_stack_line_count_the_derived_marks(tmp_path):
    """the summary lines used only the listed file's shas: a derived mark must be subtracted from NET and counted in the OLD-STACK line too"""
    seed_required_ledgers(tmp_path)
    lanes = tmp_path / "lanes"
    rows = publish(tmp_path, {"mod_d": dict(V2NE, M12=4), "core_x": {"M2": 1}})
    text = (lanes / "STAGE1-SUMMARY.txt").read_text()
    assert " - 1 old-stack - " in text and "reroute pending; counted below, shown apart): stage 1 1," in text
    assert not (lanes / "OLD-STACK.tsv").exists() or "mod_d" not in (lanes / "OLD-STACK.tsv").read_text()
    only = [dict(die="KV", unit="u", stage1="yes", basis="EVIDENCE", odb_sha256="9" * 64, signed="no", old_stack="yes")]
    assert S.net_line(only, lanes).startswith("NET stage 1 (active four): 0 = 1 - 1 old-stack") and "stage 1 1, of which" in S.old_stack_line(only, lanes)
    only[0]["old_stack"] = ""
    assert S.net_line(only, lanes).startswith("NET stage 1 (active four): 1 = 1 - 0 old-stack") and "stage 1 0, of which" in S.old_stack_line(only, lanes)


def test_an_alias_credited_member_inherits_the_representatives_wire_top(tmp_path):
    """apply_aliases copies the representative's record: its wire census rides with it, so the credited member is marked like the record it is credited from"""
    rep = dict(die="KV", unit="rep", stage1="yes", basis=S.EVIDENCE, record="r1", odb_sha256="7" * 64, drc_router=0, wire_top=11)
    mem = dict(die="KV", unit="mem", stage1="no", basis="", record="", odb_sha256="", drc_router="")
    out = {r["unit"]: r for r in S.apply_aliases([rep, mem], {("KV", "mem"): "rep"})}
    assert out["mem"]["stage1"] == "yes" and out["mem"]["wire_top"] == 11 and out["mem"]["odb_sha256"] == "7" * 64


def test_the_old_stack_line_needs_no_listed_file_when_a_row_is_marked(tmp_path):
    lanes = tmp_path / "bare"
    lanes.mkdir()                                                                             # no OLD-STACK.tsv at all
    rows = [dict(die="KV", unit="u", stage1="yes", basis="EVIDENCE", odb_sha256="9" * 64, signed="no", old_stack="yes")]
    assert "stage 1 1, of which" in S.old_stack_line(rows, lanes)
    rows[0]["old_stack"] = ""
    assert "not listed yet" in S.old_stack_line(rows, lanes)


# ---- review of #375: records with no wire evidence are said, not silent -------------------------------------------------------------------------------
def test_the_wire_census_line_counts_counted_records_with_no_census_by_die(tmp_path):
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    items = [item("mod_d", src=SRC, odb_sha256=SHA["mod_d"], wire_top=RT.classify_record(record(V2NE), TROW)["wire_top"]),     # has a census
             item("core_x", odb_sha256=SHA["core_x"], wire_top=RT.classify_record(trec(), TROW)["wire_top"]),                   # a record with no census: wire_top 0
             item("b", odb_sha256=SHA["b"])]                                                                                    # no wire_top at all (alias / no record id)
    S.write(items, cache, tmp_path, "now")
    summ = (tmp_path / "lanes" / "STAGE1-SUMMARY.txt").read_text()
    line = next(ln for ln in summ.splitlines() if ln.startswith("WIRE CENSUS:"))
    assert line.startswith("WIRE CENSUS: 3 of 4 counted records carry no wire census (old-stack not derivable from the record; only OLD-STACK.tsv can mark them) (KV 3)"), line


def test_the_wire_census_line_function_cases():
    base = dict(die="KV", stage1="yes")
    rows = [dict(base, wire_top=11), dict(base, wire_top=9), dict(base, wire_top=0), dict(base, wire_top=""), dict(base), dict(base, wire_top="x"),
            dict(die="HBM", stage1="yes", wire_top=0), dict(die="QC", stage1="no", wire_top=0), dict(die="QC", stage1="yes", wire_top=0)]
    line = S.wire_census_line(rows)
    assert line.startswith("WIRE CENSUS: 5 of 7 counted records carry no wire census") and line.rstrip().endswith("(KV 4, QC 1)"), line     # HBM and uncounted rows are out
    assert S.wire_census_line([dict(base, wire_top=10)]).rstrip().endswith("(none)") and S.wire_census_line([]).startswith("WIRE CENSUS: 0 of 0")
