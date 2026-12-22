"""apply_face_pin_um.py (KV-PV-REBUILD 12-22): the east pins of the placeholder part take the CSV positions (die port pin_um + window), judged by
schema.pin_positions; refusals write nothing.  The contract tested: the pin coordinates schema.pin_positions derives from the written plan
equal the CSV's y (+ the part's origin y) per bit, on the layers' track pitch, and every refusal is a named one."""
import csv
import hashlib
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import apply_face_pin_um as M  # noqa: E402
import schema as S  # noqa: E402

LAYERS = {L["name"]: L for L in S.ASAP7_LAYERS}
OY = 1008.0


def _track(ln, y):
    L = LAYERS[ln]
    k = round((y - L["offset_um"]) / L["pitch_um"])
    return round(L["offset_um"] + k * L["pitch_um"], 6)


def _good_ys(n, start=40.0):
    """n y values (type frame) on the tracks of M4/M6 alternately, off the PG bands, one per layer track"""
    out, y, i = [], start, 0
    while len(out) < n:
        ln = ("M4", "M6")[len(out) % 2]
        c = _track(ln, y + 0.001 * i)
        i += 1
        y = c + 0.07
        if not S.pg_blocked_any(LAYERS[ln], ln, c + OY) and not S.pg_blocked_any(LAYERS[ln], ln, c):
            out.append((c, ln))
    return out


def _plan(width=3):
    port = dict(id="P1", src=dict(part="pv_S_3", bus="o_x_p"), dst=dict(part="pv_S_3e", bus="i_x_p"), face="E", kind="data", width=width,
                layers=["M4", "M6"], order="lsb_low", window_um=[OY + 10.0, OY + 60.0])
    other = dict(id="P2", src=dict(part="pv_S_3", bus="o_other"), dst=dict(part="pv_S_3e", bus="i_other"), face="E", kind="data", width=1,
                 layers=["M4"], order="lsb_low", window_um=[OY + 500.0, OY + 520.0])
    return {"partitions": [dict(name="pv_S_3", type="T", orient="R0", origin_um=[0.0, OY]), dict(name="pv_S_3e", type="T2", origin_um=[2160.0, OY])],
            "partition_types": {"T": {"outline_um": [2160.0, 1520.64]}, "T2": {"outline_um": [2160.0, 1520.64]}},
            "ports": [port, other]}


def _csv(tmp_path, ys, bus="o_x_p"):
    p = tmp_path / "pins.csv"
    with open(p, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["v3_pin", "layer_c5", "y_c5_um", "layer_real_v3e_partner", "y_required_um", "dy_um", "rect_y0", "rect_y1"])
        for b, (y, ln) in enumerate(ys):
            w.writerow([f"{bus}[{b}]", ln, 0, ln, y, 0, 0, 0])
    return p


@pytest.fixture(autouse=True)
def stub_plan(monkeypatch):
    class P:
        def __init__(self, raw, path=None):
            self.layers = LAYERS
    monkeypatch.setattr(S, "Plan", P)


def test_pins_take_csv_positions(tmp_path):
    raw = _plan(3)
    ys = _good_ys(4)                                  # width 3 + epoch pin
    by = M.read_csv(_csv(tmp_path, ys))
    ch = M.apply(raw, by, "pv_S_3", "E")
    assert [c["port"] for c in ch] == ["P1"] and ch[0]["pins"] == 4
    got = {b: c for b, ln, c in S.pin_positions(dict(raw["ports"][0]), LAYERS)}
    assert [got[b] for b in range(4)] == [round(y + OY, 6) for y, _ in ys]
    assert raw["ports"][0]["window_um"] == [round(min(y for y, _ in ys) + OY, 6), round(max(y for y, _ in ys) + OY, 6)]


@pytest.mark.parametrize("bad,msg", [("layer", "csv layer"), ("outline", "outside the type outline"), ("count", "csv has bits"),
                                    ("track", "off the"), ("share", "shares")])
def test_refusals_are_named(tmp_path, bad, msg):
    raw = _plan(3)
    ys = _good_ys(4)
    if bad == "layer":
        ys[1] = (ys[1][0], "M4")
    elif bad == "outline":
        ys[2] = (1600.0, ys[2][1])
    elif bad == "count":
        ys = ys[:3]
    elif bad == "track":
        ys[0] = (ys[0][0] + 0.011, ys[0][1])
    elif bad == "share":
        ys[2] = (ys[0][0], ys[0][1])
    by = M.read_csv(_csv(tmp_path, ys))
    with pytest.raises((M.FacePinError, ValueError), match=msg):
        M.apply(raw, by, "pv_S_3", "E")


def test_pin_shared_with_unnamed_port_is_refused(tmp_path):
    raw = _plan(3)
    ys = _good_ys(4)
    c2 = S.pin_positions(dict(raw["ports"][1]), LAYERS)[0][2]              # where the port the csv does not name puts its only M4 pin
    ys[0] = (round(c2 - OY, 6), "M4")                                       # ... and bit 0 of the named port is asked to stand there too
    by = M.read_csv(_csv(tmp_path, ys))
    with pytest.raises(M.FacePinError, match="share"):
        M.apply(raw, by, "pv_S_3", "E")


def test_csv_sha_and_cli_write_receipt(tmp_path):
    ys = _good_ys(4)
    c = _csv(tmp_path, ys)
    plan = tmp_path / "in.json"
    plan.write_text(json.dumps(_plan(3), separators=(",", ":")) + "\n")
    out = tmp_path / "out.json"
    sha = hashlib.sha256(c.read_bytes()).hexdigest()
    assert M.main([str(plan), str(out), "--csv", str(c), "--expect-csv-sha256", "0" * 64, "--part", "pv_S_3", "--face", "E", "--why", "t"]) == 1
    assert not out.exists()
    assert M.main([str(plan), str(out), "--csv", str(c), "--expect-csv-sha256", sha, "--part", "pv_S_3", "--face", "E", "--why", "t"]) == 0
    rec = json.loads(Path(str(out) + ".face_pins.receipt.json").read_text())
    assert rec["csv_sha256"] == sha and rec["changes"][0]["pins"] == 4
