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
