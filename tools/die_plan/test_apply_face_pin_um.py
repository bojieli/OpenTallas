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
    bus = lambda n, d, w: dict(name=n, dir=d, kind="data", width=w)
    return {"partitions": [dict(name="pv_S_3", type="T", orient="R0", origin_um=[0.0, OY]), dict(name="pv_S_3e", type="T2", orient="R0", origin_um=[2160.0, OY])],
            "partition_types": {"T": {"outline_um": [2160.0, 1520.64], "buses": [bus("o_x_p", "out", width), bus("o_other", "out", 1)]},
                                "T2": {"outline_um": [2160.0, 1520.64], "buses": [bus("i_x_p", "in", width), bus("i_other", "in", 1)]}},
            "ports": [port, other]}


def _csv(tmp_path, ys, bus="o_x_p"):
    p = tmp_path / "pins.csv"
    with open(p, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["v3_pin", "layer_c5", "y_c5_um", "layer_real_v3e_partner", "y_required_um", "dy_um", "rect_y0", "rect_y1"])
        for b, (y, ln) in enumerate(ys):
            w.writerow([f"{bus}[{b}]", ln, 0, ln, y, 0, 0, 0])
    return p


class FakePlan:
    """the two Plan methods the tool relies on, as schema.py writes them for an R0 part: _resolve_port (a port without face / layers /
    window_um takes them from the type bus declaration of its src, else dst end) and port_pins (type-geometry ports: pins in the type frame,
    shifted by the part's origin y)"""

    def __init__(self, raw, path=None):
        self.layers = LAYERS
        self.parts = {p["name"]: p for p in raw["partitions"]}
        self.types = raw["partition_types"]
        self.ports = {}
        for pr in raw["ports"]:
            q = dict(pr)
            if not all(k in pr for k in ("face", "layers", "window_um")):
                for side in ("src", "dst"):
                    g = self._geom(pr[side]["part"], pr[side]["bus"])
                    if g:
                        q.setdefault("face", g["face"] if side == "src" else M.OPP[g["face"]])
                        q.setdefault("window_um", g["window_um"])
                        q.setdefault("layers", g["layers"])
                        q.setdefault("order", g["order"])
                        q["_geom_from"] = side
                        break
            self.ports[pr["id"]] = q

    def _geom(self, part, bus):
        for b in self.types[self.parts[part]["type"]].get("buses", []):
            if b["name"] == bus and "window_um" in b and "face" in b and "layers" in b:
                return dict(face=b["face"], window_um=b["window_um"], layers=b["layers"], order=b.get("order", "lsb_low"))
        return None

    def port_pins(self, pid):
        pr = self.ports[pid]
        side = pr.get("_geom_from")
        if not side:
            return S.pin_positions(pr, self.layers)
        part = pr[side]["part"]
        tp = dict(pr)
        for b in self.types[self.parts[part]["type"]]["buses"]:
            if b["name"] == pr[side]["bus"] and "pin_um" in b:
                tp["pin_um"] = b["pin_um"]
        oy = self.parts[part]["origin_um"][1]
        return sorted((b, ln, round(oy + c, 6)) for b, ln, c in S.pin_positions(tp, self.layers))


def test_pins_take_csv_positions(tmp_path):
    raw = _plan(3)
    ys = _good_ys(4)                                  # width 3 + epoch pin
    by = M.read_csv(_csv(tmp_path, ys))
    ch = M.apply(raw, by, "pv_S_3", "E", plan_cls=FakePlan)
    assert [c["port"] for c in ch] == ["P1"] and ch[0]["pins"] == 4
    P = FakePlan(raw)
    assert [c for b, ln, c in P.port_pins("P1")] == [round(y + OY, 6) for y, _ in ys]       # bit order kept, epoch pin last
    tb = raw["partition_types"]["T"]["buses"][0]
    assert tb["pin_um"] == [y for y, _ in ys] and tb["window_um"] == [min(y for y, _ in ys), max(y for y, _ in ys)]
    assert "window_um" not in raw["ports"][0]                                                # the type now owns the geometry


@pytest.mark.parametrize("bad,msg", [("layer", "csv layer"), ("outline", "outside the type outline"), ("count", "csv has bits"),
                                    ("track", "off the|plan derives|shares"), ("share", "shares")])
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
        M.apply(raw, by, "pv_S_3", "E", plan_cls=FakePlan)


def test_pin_shared_with_unnamed_port_is_refused(tmp_path):
    raw = _plan(3)
    ys = _good_ys(4)
    c2 = S.pin_positions(dict(raw["ports"][1]), LAYERS)[0][2]              # where the port the csv does not name puts its only M4 pin
    ys[0] = (round(c2 - OY, 6), "M4")                                       # ... and bit 0 of the named port is asked to stand there too
    by = M.read_csv(_csv(tmp_path, ys))
    with pytest.raises(M.FacePinError, match="share"):
        M.apply(raw, by, "pv_S_3", "E", plan_cls=FakePlan)


def test_csv_sha_and_cli_write_receipt(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "Plan", FakePlan)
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


def test_type_with_two_instances_is_refused(tmp_path):
    raw = _plan(3)
    raw["partitions"].append(dict(name="pv_S_9", type="T", orient="R0", origin_um=[0.0, 5000.0]))
    by = M.read_csv(_csv(tmp_path, _good_ys(4)))
    with pytest.raises(M.FacePinError, match="more than one instance"):
        M.apply(raw, by, "pv_S_3", "E", plan_cls=FakePlan)


def test_plan_that_does_not_derive_the_csv_positions_is_refused(tmp_path):
    class Ignoring(FakePlan):
        def port_pins(self, pid):                      # a plan loader that dropped pin_um would spread the pins over the window
            pr = dict(self.ports[pid])
            return super().port_pins(pid) if "_geom_from" not in pr else [(b, ln, c + 0.5) for b, ln, c in super().port_pins(pid)]
    by = M.read_csv(_csv(tmp_path, _good_ys(4)))
    with pytest.raises(M.FacePinError, match="plan derives"):
        M.apply(_plan(3), by, "pv_S_3", "E", plan_cls=Ignoring)


# --- the refusals the docstring promises ("Refuses (rc 1, writes nothing) unless ..."), one test each (PR-REVIEW 12-22) ---
def _refused(raw, tmp_path, ys=None, **kw):
    by = M.read_csv(_csv(tmp_path, ys or _good_ys(4)))
    return pytest.raises(M.FacePinError, **kw), by


def test_port_leaving_on_another_face_is_refused(tmp_path):
    raw = _plan(3)
    raw["ports"][0]["face"] = "N"
    ctx, by = _refused(raw, tmp_path, match="leaves pv_S_3 on face N, not E")
    with ctx:
        M.apply(raw, by, "pv_S_3", "E", plan_cls=FakePlan)


def test_bus_on_two_port_ends_is_refused(tmp_path):
    raw = _plan(3)
    raw["ports"].append(dict(raw["ports"][0], id="P3"))
    ctx, by = _refused(raw, tmp_path, match="more than one port end")
    with ctx:
        M.apply(raw, by, "pv_S_3", "E", plan_cls=FakePlan)


def test_rotated_part_is_refused(tmp_path):
    raw = _plan(3)
    raw["partitions"][0]["orient"] = "MY"
    ctx, by = _refused(raw, tmp_path, match="R0 type frame")
    with ctx:
        M.apply(raw, by, "pv_S_3", "E", plan_cls=FakePlan)


def test_csv_bus_without_port_end_is_refused(tmp_path):
    raw = _plan(3)
    by = M.read_csv(_csv(tmp_path, _good_ys(4)))
    by["o_nope"] = {0: (50.0, "M4")}
    with pytest.raises(M.FacePinError, match="no port end on pv_S_3"):
        M.apply(raw, by, "pv_S_3", "E", plan_cls=FakePlan)


def test_port_with_segments_is_refused(tmp_path):
    raw = _plan(3)
    raw["ports"][0]["segments"] = [dict(x=1)]
    ctx, by = _refused(raw, tmp_path, match="die-frame segments")
    with ctx:
        M.apply(raw, by, "pv_S_3", "E", plan_cls=FakePlan)


@pytest.mark.parametrize("ptype,bus", [("T", 0), ("T2", 0)])
def test_type_bus_with_own_geometry_is_refused_on_either_end(tmp_path, ptype, bus):
    raw = _plan(3)
    raw["partition_types"][ptype]["buses"][bus]["pin_um"] = [1.0, 2.0, 3.0, 4.0]
    ctx, by = _refused(raw, tmp_path, match="already declares type geometry")
    with ctx:
        M.apply(raw, by, "pv_S_3", "E", plan_cls=FakePlan)


def test_existing_output_is_refused_and_left_alone(tmp_path):
    ys = _good_ys(4)
    c = _csv(tmp_path, ys)
    plan = tmp_path / "in.json"
    plan.write_text(json.dumps(_plan(3)) + "\n")
    out = tmp_path / "out.json"
    out.write_text("KEEP")
    sha = hashlib.sha256(c.read_bytes()).hexdigest()
    assert M.main([str(plan), str(out), "--csv", str(c), "--expect-csv-sha256", sha, "--part", "pv_S_3", "--face", "E", "--why", "t"]) == 1
    assert out.read_text() == "KEEP"
