"""ROUTE-LAYER 12-07: an export routed above its kit's MAX_ROUTING_LAYER is refused (granted and pin layers excluded)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "autopilot"))
import signoff as S
import auto_export as AE
import routed_tier as RT

SCAN = dict(wire_layers={"M2": 10, "M5": 4, "M6": 5}, pin_layers=["M4"])


def kit(tmp_path, text):
    (tmp_path / "config.mk").write_text(text)
    return str(tmp_path)


def test_above_the_ceiling_fails_and_unsigns_the_record(tmp_path):
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M5\n")
    c = S.route_layer_check(k, SCAN)
    assert c["verdict"] == "FAIL" and c["above"] == {"M6": 5}
    rec = S.route_layer_guard(dict(verdict="SIGNED", inputs=dict(kit=k), short_scan=SCAN, reasons=[]))
    assert rec["verdict"] == "NOT SIGNED" and rec["reasons"][0].startswith("route_layer: FAIL")
    assert not AE.routed_tier_pass(dict(rec, checks=dict(rec["checks"], drc=dict(count=0, source="5_2_route.json"))))


def test_granted_pin_and_old_records(tmp_path):
    assert S.route_layer_check(kit(tmp_path, "export MAX_ROUTING_LAYER = M6\n"), SCAN)["verdict"] == "PASS"
    assert S.route_layer_check(kit(tmp_path, "export MAX_ROUTING_LAYER = M5\nexport OT_GRANTED_LAYERS = M6\n"), SCAN)["verdict"] == "PASS"
    assert S.route_layer_check(kit(tmp_path, "export MAX_ROUTING_LAYER = M5\n"), dict(SCAN, pin_layers=["M6"]))["verdict"] == "PASS"
    assert S.route_layer_check(str(tmp_path), dict(shorts=0))["verdict"] == "NA"


def test_superseded_hold_leaves_every_routed_tier(tmp_path):
    (tmp_path / "lanes").mkdir()
    (tmp_path / "lanes" / "COUNT-DO-NOT-COUNT.tsv").write_text(
        "h:/d/\tHOLD\tKNOWN-DEFECT[C-SUPERSEDED-EXPORT]: record 376936d6db4f ODB d4527f497fd2 superseded\t2026-12-07\n")
    held = RT.known_short_ids(tmp_path)
    got = dict(record="376936d6db4f" + "0" * 52, odb_sha256="d4527f497fd2" + "0" * 52, routed=True, signed_off=False)
    RT.drop_known_short(got, held, {})
    assert got["routed"] is False


SCAN9 = dict(wire_layers={"M2": 10, "M8": 4, "M9": 10}, pin_layers=[])


def _rec(k, res=None):
    chk = {} if res is None else {"m9_reservation": res}
    return dict(verdict="SIGNED", local_verdict="SIGNED", release_qualified=True, inputs=dict(kit=k), short_scan=SCAN9, reasons=[], checks=chk)


def test_die_layer_grant_without_reservation_evidence_is_not_signed(tmp_path):       # GRANT-UNVERIFIED 12-18 (eng__t1: signed on an M9 grant, m9_reservation null)
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M8\nexport OT_GRANTED_LAYERS = M9\n")
    assert S.route_layer_check(k, SCAN9)["grant_used"] == ["M9"]
    rec = S.route_layer_guard(_rec(k))                                            # reservation did not run
    assert rec["verdict"] == "NOT SIGNED" and "GRANT-UNVERIFIED" in rec["reasons"][0] and rec["release_qualified"] is False
    rec = S.route_layer_guard(_rec(k, dict(verdict="NA")))                        # NA is not evidence either
    assert rec["verdict"] == "NOT SIGNED" and "GRANT-UNVERIFIED" in rec["reasons"][0]
    rec = S.route_layer_guard(_rec(k, dict(verdict="FAIL")))
    assert rec["verdict"] == "NOT SIGNED"


def test_die_layer_grant_with_reservation_pass_stays_signed_and_low_grants_are_untouched(tmp_path):
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M8\nexport OT_GRANTED_LAYERS = M9\n")
    rec = S.route_layer_guard(_rec(k, dict(verdict="PASS")))
    assert rec["verdict"] == "SIGNED" and rec["checks"]["route_layer"]["verdict"] == "PASS" and not rec["reasons"]
    k2 = kit(tmp_path, "export MAX_ROUTING_LAYER = M5\nexport OT_GRANTED_LAYERS = M6\n")
    assert "grant_used" not in S.route_layer_check(k2, SCAN)
    assert S.route_layer_guard(dict(verdict="SIGNED", inputs=dict(kit=k2), short_scan=SCAN, reasons=[]))["verdict"] == "SIGNED"


def test_stack13_m11_ceiling_kit_is_unaffected_by_the_grant_guard(tmp_path):         # the 12-18 M11 exception is MAX_ROUTING_LAYER = M11 (stack13.py patches it), not grant lines
    cfg = "export MIN_ROUTING_LAYER = M2\nexport MAX_ROUTING_LAYER = M11\nexport OT_CONS_SIGNAL_MAX = M11\nexport DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer\n"
    k = kit(tmp_path, cfg)
    scan = dict(wire_layers={"M2": 9, "M9": 4, "M10": 3, "M11": 2}, pin_layers=[])
    c = S.route_layer_check(k, scan)
    assert c["verdict"] == "PASS" and "grant_used" not in c
    rec = S.route_layer_guard(dict(verdict="SIGNED", inputs=dict(kit=k), short_scan=scan, reasons=[]))
    assert rec["verdict"] == "SIGNED" and not rec["reasons"]


def test_grant_lines_with_lists_m10_m11_and_case(tmp_path):
    scan = dict(wire_layers={"M2": 9, "M9": 4, "M10": 3}, pin_layers=[])
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M8\nexport OT_GRANTED_LAYERS = M9, M10\n")
    assert S.route_layer_check(k, scan)["grant_used"] == ["M10", "M9"]
    assert S.route_layer_guard(dict(verdict="SIGNED", inputs=dict(kit=k), short_scan=scan, reasons=[], checks={}))["verdict"] == "NOT SIGNED"
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M8\nOT_GRANTED_LAYERS ?= M11 M10 M9\n")
    assert S.route_layer_check(k, dict(scan, wire_layers={"M11": 1}))["grant_used"] == ["M11"]
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M8\nexport OT_GRANTED_LAYERS = m9\n")                 # lower case is not a grant: the wires fail as above-ceiling (fail safe)
    assert S.route_layer_check(k, scan)["verdict"] == "FAIL"
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M8\nexport OT_GRANTED_LAYERS = M9\n")
    assert S.route_layer_check(k, dict(scan, pin_layers=["M9", "M10"]))["verdict"] == "PASS" and "grant_used" not in S.route_layer_check(k, dict(scan, pin_layers=["M9", "M10"]))


def test_grant_at_or_below_the_kit_ceiling_is_not_a_used_grant(tmp_path):             # reviewer gap: the `> top` condition
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M9\nexport OT_GRANTED_LAYERS = M8 M9\n")
    c = S.route_layer_check(k, SCAN9)
    assert c["verdict"] == "PASS" and "grant_used" not in c
    rec = S.route_layer_guard(_rec(k))                                                 # no reservation evidence, but the wires are inside the ceiling
    assert rec["verdict"] == "SIGNED" and not rec["reasons"]


def test_guard_sets_the_route_layer_check_to_fail_with_the_reason(tmp_path):          # reviewer gap: checks.route_layer.verdict after the guard
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M8\nexport OT_GRANTED_LAYERS = M9\n")
    rec = S.route_layer_guard(_rec(k))
    assert rec["checks"]["route_layer"]["verdict"] == "FAIL" and rec["checks"]["route_layer"]["reason"].startswith("GRANT-UNVERIFIED")
    assert rec["reasons"] == [("route_layer: FAIL " + rec["checks"]["route_layer"]["reason"])[:420]]


def test_stack13_kit_with_grant_and_passing_reservation_stays_signed_and_missing_text_is_specific(tmp_path):
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M8\nexport OT_GRANTED_LAYERS = M9\n")
    (tmp_path / "stack13_kit.json").write_text("{}")
    rec = S.route_layer_guard(_rec(k, dict(verdict="PASS", stack=13)))
    assert rec["verdict"] == "SIGNED" and not rec["reasons"]
    rec = S.route_layer_guard(_rec(k))                                              # no reservation key at all
    assert rec["verdict"] == "NOT SIGNED"
    assert "m9_reservation: missing result" in rec["reasons"][0]
    assert "without a stack" not in rec["reasons"][0]
