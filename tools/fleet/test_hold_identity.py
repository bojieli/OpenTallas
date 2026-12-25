"""ECO-SHORT 12-05 (COORD decision): COUNT-DO-NOT-COUNT holds cannot be evaded by copies.

Incident: cbx_q10__cl89936551 record 9c80533da34d was held beside its closed-kit copy and stayed counted through a scan copy under
ot-jobs/.../work/signoff/ (holds matched scan host + path only).  Now every HOLD row also holds by the record id it names, and a hold
for a defect of the geometry (real route short, shorted child core) also by the database hash it names.  Evidence holds (merged DRC
not run ...) never match by database hash: the S81 gapped wing 7458e2d025a5 signs the same ODB as held 2c87809913eb with passing
evidence and must stay countable."""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "autopilot"):
    sys.path.insert(0, str(p))
import merged_drc_gate as G  # noqa: E402
import release_tree_plan as R  # noqa: E402

REC = "9c80533da34d" + "a" * 52          # the held record
ODB = "6309770e162f" + "b" * 52          # its database
WING_ODB = "ee06d5df92cb" + "c" * 52
WING_OLD = "2c87809913ebd936" + "d" * 48
WING_NEW = "7458e2d025a5c202" + "e" * 48
ROWS = (
    "# comment\n"
    "epyc10:/closed/cbx89/kit/signoff/\tHOLD\tKNOWN-DEFECT[C-CHILD-CORE-SHORT]: cbx_q10__cl89936551 instantiates hard core qfd_tile_nl_a0c "
    "(core DEF ODB 68815b07d435, record 5799265f54a1) with a real M6 short (record 9c80533da34d / ODB 6309770e162f; export kept)\t2026-12-05\n"
    "epyc8:/WING-NM/s1/wing/signoff/\tHOLD\tMERGED-DRC-OPEN (COORD order 12-05): ot_s81_bfwing__t1 record 2c87809913ebd936 instantiates hard "
    "macros and its merged-layout DRC is not run (ODB ee06d5df92cb)\t2026-12-05\n"
    "epyc7:/old/short/signoff/\tCLEARED\tKNOWN-DEFECT[C-ROUTE-DRC-REAL]: fixed (record aaaaaaaaaaaa / ODB bbbbbbbbbbbb)\t2026-12-01\n"
    "epyc7:/lec/signoff/\tHOLD\tKNOWN-DEFECT[C-LEC-PROVEN-DIFF]: retro pass (record 871b33821849): 68 points differ; database ODB cccccccccccc\t2026-11-29\n"
)


def rec(host, path, store_id, odb, gen="g"):
    return dict(scan_host=host, path=path, name="n" + store_id[:6], top="t", generated=gen, store_id=store_id, odb_sha=odb)


def rows(tmp_path):
    f = tmp_path / "COUNT-DO-NOT-COUNT.tsv"
    f.write_text(ROWS)
    return R.dnc_rows(f)


def test_hold_ids_reads_record_ids_from_every_row_and_databases_only_from_geometry_rows():
    r, o = G.hold_ids(ROWS.splitlines()[1].split("\t")[2])
    assert r == {"9c80533da34d", "5799265f54a1"} and o == {"6309770e162f", "68815b07d435"}
    r, o = G.hold_ids(ROWS.splitlines()[2].split("\t")[2])
    assert r == {"2c87809913ebd936"} and o == set()                # evidence hold: never by database
    assert G.hold_ids("no main RTL") == (set(), set())
    assert G.id_match(REC, {"9c80533da34d"}) and not G.id_match("", {""}) and not G.id_match("9c80", {"9c80"})


def test_scan_copy_of_a_held_record_is_held_whatever_its_host_and_path(tmp_path):
    rs = rows(tmp_path)
    copy = rec("epyc10", "/ot-jobs/cbx89-route-3302142/work/signoff/signoff.json", REC, ODB)       # the 12:35 leak
    other_host = rec("epyc13", "/elsewhere/signoff/signoff.json", REC, None, "g2")
    assert R.dnc_hit(copy, rs)["dir"] == "/closed/cbx89/kit/signoff/" and R.dnc_hit(other_host, rs)
    kept, held = R.split_dnc([copy, other_host], rs)
    assert kept == [] and len(held) == 2 and "DO_NOT_COUNT" in held[0]["retired"]


def test_geometry_hold_reaches_every_record_of_the_same_database_bytes(tmp_path):
    rs = rows(tmp_path)
    resigned = rec("epyc9", "/resign/signoff/signoff.json", "f" * 64, ODB)          # another sign-off record of the shorted database
    core_copy = rec("epyc9", "/core/signoff/signoff.json", "1" * 64, "68815b07d435" + "0" * 52)
    assert R.dnc_hit(resigned, rs) and R.dnc_hit(core_copy, rs)


def test_negative_controls_nothing_else_is_held(tmp_path):
    rs = rows(tmp_path)
    # the new wing record: same database as the evidence-held one, other record id, other directory -> countable
    wing_new = rec("epyc8", "/WING-NM/s1/wing/signoff_gap40_rt193e/signoff.json", WING_NEW, WING_ODB)
    assert R.dnc_hit(wing_new, rs) is None
    # the old wing record itself, also as a copy elsewhere -> held (path, and record id)
    assert R.dnc_hit(rec("epyc8", "/WING-NM/s1/wing/signoff/signoff.json", WING_OLD, WING_ODB), rs)
    assert R.dnc_hit(rec("epyc9", "/copy/signoff/signoff.json", WING_OLD, WING_ODB), rs)
    # an unrelated record, a record of a CLEARED row, and the database a non-geometry row happens to name
    assert R.dnc_hit(rec("epyc7", "/x/signoff/signoff.json", "3" * 64, "4" * 64), rs) is None
    assert R.dnc_hit(rec("epyc9", "/y/signoff/signoff.json", "aaaaaaaaaaaa" + "5" * 52, "bbbbbbbbbbbb" + "5" * 52), rs) is None
    assert R.dnc_hit(rec("epyc9", "/z/signoff/signoff.json", "6" * 64, "cccccccccccc" + "5" * 52), rs) is None
    # records without ids (old scans) never match by identity
    assert R.dnc_hit(dict(scan_host="epyc9", path="/q/signoff/signoff.json"), rs) is None
    kept, held = R.split_dnc([wing_new], rs)
    assert kept == [wing_new] and held == []


def test_any_plan_count_holds_index_records_by_record_id_and_geometry_database(tmp_path):
    import count_hourly as C
    (tmp_path / "lanes").mkdir()
    (tmp_path / "lanes" / "COUNT-DO-NOT-COUNT.tsv").write_text(ROWS)

    def line(rid, odb, src="AUTO-EXPORT hostx:/nowhere/signoff/signoff.json"):
        return "\t".join(["qwen_compute", "el", "t", rid, "db", "rtx", "1", odb, "pack", "meta", "status", src])
    idx = [line(REC, ODB), line("f" * 64, ODB), line("3" * 64, "4" * 64), line(WING_NEW, WING_ODB), line(WING_OLD, WING_ODB),
           line("6" * 64, "cccccccccccc" + "5" * 52)]
    led = tmp_path / "ledger.json"
    led.write_text(json.dumps({"units": {}}))
    held = C.dnc_held_units(tmp_path, idx, ledger=led)
    assert held == {REC, "f" * 64, WING_OLD}                      # copy by id, same bytes by database, old wing by id; the rest counts
    (tmp_path / "lanes" / "COUNT-DO-NOT-COUNT.tsv").write_text(ROWS.replace("\tHOLD\t", "\tCLEARED\t"))
    assert C.dnc_held_units(tmp_path, idx, ledger=led) == set()
