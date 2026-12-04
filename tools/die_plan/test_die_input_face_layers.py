from types import SimpleNamespace

import check
from schema import DIE_PART


def test_three_layer_die_input_uses_destination_face_without_interior_regression():
    layers = ["M3", "M5", "M7"]
    parts = {
        "sink": {"face_layers": {"S": layers}},
        "driver": {"face_layers": {"N": layers}},
        "no_permission": {"face_layers": {"N": layers}},
    }
    ports = {
        "external": dict(src=dict(part=DIE_PART), dst=dict(part="sink"),
                         face="S", width=1, window_um=[0, 10], layers=layers),
        "interior": dict(src=dict(part="driver"), dst=dict(part="sink"),
                         face="N", width=1, window_um=[0, 10], layers=layers),
        "external_wrong_face": dict(src=dict(part=DIE_PART),
                                    dst=dict(part="no_permission"), face="S", width=1,
                                    window_um=[0, 10], layers=layers),
        "interior_wrong_face": dict(src=dict(part="driver"), dst=dict(part="no_permission"),
                                   face="N", width=1, window_um=[0, 10], layers=layers),
    }
    plan = SimpleNamespace(budgets=dict(face_window_um=10, face_pin_layers=2), layers={}, ports=ports,
                           ptype=parts.__getitem__, type_face=lambda _, face: face)
    rejected = []
    report = SimpleNamespace(err=lambda check, diagnostic, **scope: rejected.append(scope["port"]))
    check.check_faces(plan, report, {})
    assert rejected == ["external_wrong_face", "interior_wrong_face"]
