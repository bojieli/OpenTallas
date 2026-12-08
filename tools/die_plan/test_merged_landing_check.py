"""MDRC-CORES 12-08: a parent pad on a macro pin of another net must be a violation (negative controls)."""
import merged_landing_check as L

PIN = ("M4", (0, 0, 24, 200), "u0", "d[0]", "net_a", "SIGNAL")


def run(shapes, pin=PIN):
    c = L.Landing([pin])
    for s in shapes:
        c.feed(*s)
    return c.result()


def test_own_net_landing_is_legal():
    r = run([("M4", (0, 100, 24, 400), "net_a", "SIGNAL")])
    assert (r["violations"], r["landed_pin_shapes"]) == (0, 1)


def test_pad_of_another_net_on_the_pin_fails():
    r = run([("M4", (0, 100, 24, 400), "net_b", "SIGNAL")])
    assert r["violations"] == 1 and r["examples"][0]["parent_net"] == "net_b"


def test_abutment_fails_and_a_corner_touch_does_not():
    assert run([("M4", (24, 50, 60, 74), "net_b", "SIGNAL")])["violations"] == 1
    assert run([("M4", (24, 200, 60, 224), "net_b", "SIGNAL")])["violations"] == 0


def test_other_layer_and_distant_metal_are_ignored():
    assert run([("M5", (0, 0, 24, 200), "net_b", "SIGNAL"), ("M4", (48, 0, 72, 200), "net_b", "SIGNAL")])["violations"] == 0


def test_signal_on_an_unconnected_pin_fails_and_supply_pins_take_their_supply():
    nc = PIN[:4] + (None, "SIGNAL")
    assert run([("M4", (0, 0, 24, 50), "net_b", "SIGNAL")], nc)["violations"] == 1
    vdd = ("M5", (0, 0, 100, 24), "u0", "VDD", None, "POWER")
    assert run([("M5", (0, 0, 100, 24), "VDD", "POWER")], vdd)["violations"] == 0
    assert run([("M5", (0, 0, 100, 24), "VSS", "GROUND")], vdd)["violations"] == 1


def test_record_fails_a_pass_with_a_wrong_net_landing(tmp_path, monkeypatch):
    import json
    import merged_drc_record as R
    monkeypatch.setattr(R, "landing_check", lambda odb, out: dict(violations=2))
    monkeypatch.setattr(R, "extract", lambda odb, out, **kw: out.mkdir(parents=True, exist_ok=True) or (out / "views.json").write_text(json.dumps(dict(design="p", views={}))) and out)
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"x")
    assert R.main(["--odb", str(odb), "--out", str(tmp_path / "o"), "--landing-check"]) == 1
    rec = json.loads((tmp_path / "o" / "record.json").read_text())
    assert rec["verdict"] == "FAIL" and "another net" in rec["why"]
