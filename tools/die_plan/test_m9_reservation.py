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


SHA = "ab" * 32


def _kit_m9_no_reservation(tmp_path):
    k = tmp_path / "k"; k.mkdir()
    (k / "config.mk").write_text("export MAX_ROUTING_LAYER = M9\n")
    return str(k)


def test_m9_unused_by_the_routed_database_passes_but_a_used_m9_still_fails(tmp_path, monkeypatch):
    """COORD 12-11: a plain-M9 kit with no die reservation is not stopped when the record's census of THIS database has no net on M9"""
    import signoff as SO
    monkeypatch.delenv("OT_M9_UNUSED_PASS", raising=False)
    kit = _kit_m9_no_reservation(tmp_path)
    chk = SO.m9_reservation_check(kit)
    assert chk["verdict"] == "FAIL" and chk["m9_obstructions"] == 0
    scan = lambda **k: dict({"verdict": "PASS", "odb_sha256": SHA, "wire_layers": {"M2": 900, "M3": 700, "M8": 136}}, **k)
    r = SO.reservation_geometry(kit, chk, scan(), SHA)
    assert r["verdict"] == "PASS" and r["kit_reservation_missing"] is True and "no signal / clock net" in r["evidence"]
    # a net on M9 on an unreserved track MUST still fail
    assert SO.reservation_geometry(kit, chk, scan(wire_layers={"M2": 900, "M8": 136, "M9": 1}), SHA)["verdict"] == "FAIL"
    # census of another database, unknown record sha, no / empty census, no scan: unchanged FAIL
    assert SO.reservation_geometry(kit, chk, scan(odb_sha256="cd" * 32), SHA)["verdict"] == "FAIL"
    assert SO.reservation_geometry(kit, chk, scan(), None)["verdict"] == "FAIL"
    assert SO.reservation_geometry(kit, chk, scan(odb_sha256=None), SHA)["verdict"] == "FAIL"
    assert SO.reservation_geometry(kit, chk, {"verdict": "PASS", "odb_sha256": SHA}, SHA)["verdict"] == "FAIL"
    assert SO.reservation_geometry(kit, chk, scan(wire_layers={}), SHA)["verdict"] == "FAIL"
    assert SO.reservation_geometry(kit, chk, None, SHA)["verdict"] == "FAIL"
    monkeypatch.setenv("OT_M9_UNUSED_PASS", "0")
    assert SO.reservation_geometry(kit, chk, scan(), SHA)["verdict"] == "FAIL"


def test_m9_unused_rule_does_not_touch_a_kit_with_the_reservation(tmp_path):
    import signoff as SO
    kit = _kit_m9_no_reservation(tmp_path)
    (Path(kit) / "pdn.tcl").write_text("set lay [[ord::get_db_tech] findLayer M9]\n" + "odb::dbObstruction_create $blk $lay 0 0 10 10\n" * 8)
    chk = SO.m9_reservation_check(kit)
    assert chk["verdict"] == "PASS"
    r = SO.reservation_geometry(kit, chk, {"verdict": "PASS", "odb_sha256": SHA, "wire_layers": {"M2": 5}}, SHA)
    assert r["verdict"] == "PASS" and "kit_reservation_missing" not in r


def test_the_guard_reads_the_record_database_sha(tmp_path, monkeypatch):
    """the record's inputs.odb_sha256 is the sha the census must carry; a record whose census is of another database stays NOT SIGNED"""
    import signoff as SO
    monkeypatch.delenv("OT_M9_UNUSED_PASS", raising=False)
    kit = _kit_m9_no_reservation(tmp_path)
    rec = lambda cs: {"verdict": "SIGNED", "reasons": [], "inputs": {"kit": kit, "odb_sha256": SHA}, "checks": {},
                      "short_scan": {"verdict": "PASS", "odb_sha256": cs, "wire_layers": {"M2": 5, "M8": 1}}}
    ok = SO.m9_reservation_guard(rec(SHA))
    assert ok["verdict"] == "SIGNED" and ok["checks"]["m9_reservation"]["verdict"] == "PASS"
    bad = SO.m9_reservation_guard(rec("cd" * 32))
    assert bad["verdict"] == "NOT SIGNED" and any(r.startswith("m9_reservation:") for r in bad["reasons"])


def test_override_export_m9_rejects_unreserved_stage1(tmp_path):
    k = kit(tmp_path, "M8", M8)
    with (k / "config.mk").open("a") as f:
        f.write("override export MAX_ROUTING_LAYER = M9\n")
    rec = _stage1(tmp_path, k)
    assert rec["tier"] == "NOT-ROUTED"
    assert rec["checks"]["m9_reservation"]["verdict"] == "FAIL"
    assert not auto_export.routed_tier_pass(rec)


def test_override_only_enforces_stack_reservations_and_pad_scan(tmp_path):
    k = kit(tmp_path)
    (k / "config.mk").write_text("override export MAX_ROUTING_LAYER := M9  # ECO kit\n")
    (k / "stack13_kit.json").write_text("{}")
    assert signoff.die_pad_rule(k) == "enforce"
    assert signoff.m9_reservation_check(k)["verdict"] == "FAIL"
    assert signoff.route_layer_check(k, {"wire_layers": {"M10": 1}})["verdict"] == "FAIL"


def test_literal_override_precedence_consistent_across_layer_checks(tmp_path):
    k = kit(tmp_path, "M7", GRANT)
    cfg = k / "config.mk"
    with cfg.open("a") as f:
        f.write("override export MAX_ROUTING_LAYER = M9\n"
                "export MAX_ROUTING_LAYER = M7\n"
                "override MAX_ROUTING_LAYER ?= M6\n")
    assert signoff.m9_reservation_check(k)["verdict"] == "PASS"
    assert signoff.die_pad_rule(k) == "report"
    assert signoff.route_layer_check(k, {"wire_layers": {"M9": 1}})["verdict"] == "PASS"
    with cfg.open("a") as f:
        f.write("override export MAX_ROUTING_LAYER = M7\n")
    assert signoff.m9_reservation_check(k)["verdict"] == "NA"
    assert signoff.die_pad_rule(k) is None
    assert signoff.route_layer_check(k, {"wire_layers": {"M9": 1}})["verdict"] == "FAIL"


def test_m9_override_alternate_make_syntax(tmp_path):
    k = kit(tmp_path, "M8", M8)
    cfg = k / "config.mk"
    base = cfg.read_text()
    for line in ("export override MAX_ROUTING_LAYER = M9",
                 "override export MAX_ROUTING_LAYER ::= M9",
                 "override export MAX_ROUTING_LAYER = \\\n M9"):
        cfg.write_text(base + line + "\n")
        assert signoff.m9_reservation_check(k)["verdict"] == "FAIL"
        assert signoff.die_pad_rule(k) == "report"


def test_unresolved_layer_blocks_export_and_does_not_skip_pads(tmp_path):
    k = kit(tmp_path, "M8", M8)
    cfg = k / "config.mk"
    for text in ("export MAX_ROUTING_LAYER = M8\nTOP := M9\noverride export MAX_ROUTING_LAYER := $(TOP)",
                 "export MAX_ROUTING_LAYER = $(strip M9)",
                 "MAX_ROUTING_LAYER :=\nMAX_ROUTING_LAYER += M9",
                 "MAX_ROUTING_LAYER = M9\nifeq (a,b)\nMAX_ROUTING_LAYER = M8\nendif"):
        cfg.write_text(text + "\n")
        assert signoff.die_pad_rule(k) == "enforce"
        assert signoff.route_layer_check(k, {})["verdict"] == "FAIL"
        rec = _stage1(tmp_path, k)
        assert rec["tier"] == "NOT-ROUTED"
        assert not auto_export.routed_tier_pass(rec)


def test_ignored_assignments_and_undefine(tmp_path):
    k = kit(tmp_path, "M9", GRANT)
    cfg = k / "config.mk"
    cfg.write_text("override MAX_ROUTING_LAYER = M9\nexport MAX_ROUTING_LAYER = $(IGNORED)\n"
                   "export MAX_ROUTING_LAYER ?= M7\n")
    assert signoff.m9_reservation_check(k)["verdict"] == "PASS"
    with cfg.open("a") as f:
        f.write("override undefine MAX_ROUTING_LAYER\nexport MAX_ROUTING_LAYER = M8\n")
    assert signoff.m9_reservation_check(k) == dict(verdict="NA", max_routing_layer="M8")
