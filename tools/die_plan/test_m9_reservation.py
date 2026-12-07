"""M9-RESERVE 12-07 (OWNER "1 yes" + COORD): a kit that routes M9 must carry the die's M9 reservation as obstructions; a route without
them gets no stage-1 tier ROUTED record, no sign-off and no export.  Local, no OpenROAD.
    python3 -m pytest -q tools/die_plan/test_m9_reservation.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "autopilot"))
import signoff  # noqa: E402
import auto_export  # noqa: E402

H = "a" * 64
GRANT = ("# M9 GRANT 513951bd9adcaab3 (tools/die_plan/m8_grant.py): the type routes M9 only on its 3140 of 13500 tracks; die tracks "
         "(PG 10138, die reserve 0, die route 222) are obstructed\nset blk [ord::get_db_block]\nset dbu [$blk getDbUnitsPerMicron]\n"
         "set lay [[ord::get_db_tech] findLayer M9]\n" + "odb::dbObstruction_create $blk $lay 0 0 10 10\n" * 5)
M8 = "set lay [[ord::get_db_tech] findLayer M8]\n" + "odb::dbObstruction_create $blk $lay 0 0 10 10\n" * 7


def kit(tmp_path, top="M9", pdn=""):
    k = tmp_path / "kit"
    k.mkdir(exist_ok=True)
    (k / "config.mk").write_text("export MIN_ROUTING_LAYER = M2\nexport MAX_ROUTING_LAYER = %s\n" % top)
    (k / "pdn.tcl").write_text(pdn)
    return k


def test_m8_kit_is_not_judged(tmp_path):
    assert signoff.m9_reservation_check(kit(tmp_path, "M8", M8))["verdict"] == "NA"
    assert signoff.m9_reservation_check(None)["verdict"] == "NA"


def test_m9_kit_with_grant_obstructions_passes(tmp_path):
    c = signoff.m9_reservation_check(kit(tmp_path, "M9", M8 + GRANT))
    assert c["verdict"] == "PASS" and c["m9_obstructions"] == 5
    assert c["grant"] == dict(sha="513951bd9adcaab3", type_tracks=3140, n_tracks=13500, pg_tracks=10138, die_reserve_tracks=0, die_route_tracks=222)


def test_m9_kit_with_only_m8_obstructions_fails(tmp_path):
    c = signoff.m9_reservation_check(kit(tmp_path, "M9", M8))       # tonight's y3m9k / z4m9k kits: 2 M8 lines, no M9
    assert c["verdict"] == "FAIL" and c["m9_obstructions"] == 0 and "reservation" in c["reason"]


def _stage1(tmp_path, k):
    disc = dict(base=str(tmp_path / "base"), odb=None, kit=str(k), design="t", metrics=None)
    prior = dict(name="t", checks=dict(drc=dict(count=3, source="5_2_route.json")))
    scan = lambda *a: dict(verdict="PASS", shorts=0, odb_sha256=H)
    pg = lambda *a: dict(verdict="PASS")
    return signoff.stage1_record(disc, tmp_path / "out", prior=prior, scan=scan, pg=pg)


def test_stage1_record_refuses_unreserved_m9_route(tmp_path):
    rec = _stage1(tmp_path, kit(tmp_path, "M9", M8))
    assert rec["tier"] == "NOT-ROUTED" and any(r.startswith("m9_reservation: FAIL") for r in rec["reasons"])
    assert not auto_export.routed_tier_pass(rec)


def test_stage1_record_exports_reserved_m9_route_and_m8_route(tmp_path):
    rec = _stage1(tmp_path, kit(tmp_path, "M9", GRANT))
    assert rec["tier"] == "ROUTED" and rec["checks"]["m9_reservation"]["verdict"] == "PASS" and auto_export.routed_tier_pass(rec)
    rec = _stage1(tmp_path, kit(tmp_path, "M8", M8))
    assert rec["tier"] == "ROUTED" and "m9_reservation" not in rec["checks"] and auto_export.routed_tier_pass(rec)


def test_export_predicate_refuses_a_failed_check_in_any_record():
    rec = dict(checks=dict(drc=dict(count=0, source="5_2_route.json"), short_scan=dict(verdict="PASS", shorts=0, odb_sha256=H),
                           pg_connectivity=dict(verdict="PASS"), m9_reservation=dict(verdict="FAIL")), inputs=dict(odb_sha256=H))
    assert not auto_export.routed_tier_pass(rec)
    rec["checks"]["m9_reservation"]["verdict"] = "PASS"
    assert auto_export.routed_tier_pass(rec)


def test_signoff_guard_blocks_under_every_profile(tmp_path):
    rec = dict(verdict="SIGNED", reasons=[], inputs=dict(kit=str(kit(tmp_path, "M9", M8))), checks={})
    signoff.m9_reservation_guard(rec)
    assert rec["verdict"] == "NOT SIGNED" and rec["checks"]["m9_reservation"]["verdict"] == "FAIL"
    rec = dict(verdict="SIGNED", reasons=[], inputs=dict(kit=str(kit(tmp_path, "M8", M8))), checks={})
    assert signoff.m9_reservation_guard(rec)["verdict"] == "SIGNED" and "m9_reservation" not in rec["checks"]


def test_one_hand_strap_without_a_grant_is_not_the_reservation(tmp_path):
    one = "set lay [[ord::get_db_tech] findLayer M9]\nodb::dbObstruction_create $blk $lay 0 0 10 10\n"
    c = signoff.m9_reservation_check(kit(tmp_path, "M9", M8 + one))          # PV y3m9k / y4m9k
    assert c["verdict"] == "FAIL" and c["m9_obstructions"] == 1
    bands = "set lay [[ord::get_db_tech] findLayer M9]\n" + "odb::dbObstruction_create $blk $lay 0 0 10 10\n" * 8
    assert signoff.m9_reservation_check(kit(tmp_path, "M9", bands))["verdict"] == "PASS"      # die PG bands, no grant header
