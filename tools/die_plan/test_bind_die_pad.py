"""DIEPAD 12-24: the real binder on the tiny die: pad stages of a sink unit become die-top stations (asbuilt.land_pad_at_die).

snk.d0[0:4] has an r8 pad of 3.  Plain r8: the unit module carries ot_dp_dly D=3.  With a land_r8_extra member that owes
die_pad=1 and land_pad_at_die: the module keeps D=2 (what the counted unit was built with), the die top carries one
station, the total latency of the bit is unchanged (bind_sinks pad 3), and the proof still holds."""
import copy
import hashlib
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_bind as TB  # noqa: E402  (tiny-die helpers; skips without Yosys)

pytestmark = [TB.pytestmark, pytest.mark.skipif(not hasattr(hashlib, "file_digest"), reason="bind needs python >= 3.11")]


def _geometry(p):
    for tn, v in p["partition_types"].items():
        v["outline_um"] = [100.0, 100.0]
    for i, part in enumerate(p["partitions"]):
        part["origin_um"] = [1000.0 * i, 0.0]
        part["orient"] = "R0"


def _plan_edit(tmp_path, extra=None, at_die=False):
    """cell-aligned lanes die, switched to an r8 table (pad 3 on snk.d0[0:4]) so that align_r8 runs"""
    def members(first_pad, die_pad=None):
        ms = []
        for sink, sp, src, port, bits, source, asb, bound, pad, lane in [
                ("p0.u_a", "A0", "A1", "i", [[0, 7]], "p1.u_b.o", 1, 2, 0, "a1y"),
                ("p1.u_a", "A1", "A0", "i", [[0, 7]], "p0.u_b.o", 2, 3, 0, "a0y"),
                ("snk", "S", "A0", "d0", [[0, 4]], "p0.u_b.o", 0, 2, first_pad, "a0s"),
                ("snk", "S", "A0", "d0", [[5, 7]], "p0.u_b.o", 0, 5, 0, "a1s"),
                ("snk", "S", "A1", "d1", [[0, 7]], "p1.u_b.o", 0, 2, 0, "a1s")]:
            b = ",".join(f"{a}:{c}" for a, c in bits)
            m = dict(id=f"{sink}.{port}[{b}]<-{source}@{asb}", sink=sink, sink_part=sp, src_part=src, sink_port=port,
                     sink_bits=bits, source=source, asbuilt=asb, bound=bound, pad=pad, landed=bound + pad, lane=lane)
            ms.append(m)
        return ms
    base = dict(die="bind_tiny_lanes", exempt=[], members=members(3))
    (tmp_path / "r8.json").write_text(json.dumps(base))
    xtra = []
    if extra is not None:
        m = [x for x in members(3) if x["sink"] == "snk" and x["sink_port"] == "d0" and x["sink_bits"] == [[0, 4]]][0]
        m["die_pad"] = extra
        (tmp_path / "r8x.json").write_text(json.dumps(dict(die="bind_tiny_lanes", members=[m])))
        xtra = [str(tmp_path / "r8x.json")]

    def edit(p):
        p["asbuilt"]["land_align"] = "r8"
        p["asbuilt"]["land_r8"] = str(tmp_path / "r8.json")
        if xtra:
            p["asbuilt"]["land_r8_extra"] = xtra
        if at_die:
            p["asbuilt"]["land_pad_at_die"] = True
        for x in p["ports"]:
            if x["id"] == "a0s__0":
                x["width"] = 5
            if x["id"] == "a1s__0":
                x["width"] = 16
        for b in p["partition_types"]["ta"]["buses"]:
            if b["name"] == "ys_o":
                b["width"] = 16
        for b in p["partition_types"]["ts"]["buses"]:
            if b["name"] == "d1_i":
                b["width"] = 16
        _geometry(p)
    return edit


def _bind(tmp_path, **kw):
    out = tmp_path / "o"
    rc = TB.run(TB.plan_copy(tmp_path, "die_plan_lanes.json", _plan_edit(tmp_path, **kw)), out, "elab", "bind")
    return rc, out


def _pads(text):
    return sorted(int(m) for m in re.findall(r"ot_dp_dly #\(\.W\(1\), \.D\((\d+)\)\) u_pd\d+_", text))


def test_plain_r8_pads_inside_the_unit(tmp_path):
    rc, out = _bind(tmp_path)
    assert rc == 0 and not TB.report(out)["errors"], TB.report(out)["errors"][:5]
    assert _pads((out / "rtl" / "bt_ts.sv").read_text()).count(3) == 5      # five bits, three stages each, inside
    assert not (out / "bind_die_pads.json").exists()


def test_die_pad_moves_stages_to_the_top(tmp_path):
    rc, out = _bind(tmp_path, extra=1, at_die=True)
    r = TB.report(out)
    assert rc == 0 and not r["errors"], r["errors"][:5]
    ts = (out / "rtl" / "bt_ts.sv").read_text()
    assert _pads(ts).count(2) == 5 and 3 not in _pads(ts)                    # the unit keeps its built 2 stages
    top = next((out / "rtl").glob("*_bound_top.sv")).read_text()
    assert len(re.findall(r"u_dpad_\w+_a1_s0", top)) == 1 and "ot_die_pad_site" in top
    assert re.search(r"ot_dp_dly #\(\.W\(5\), \.D\(1\)\)", top)             # the five bits as one die station of 1 stage
    # total latency of the bit is unchanged: the sink table still carries 3 padded stages
    sinks = json.loads((out / "bind_sinks.json").read_text())
    assert {sinks[f"snk.d0[{i}]"][2] for i in range(8)} == {5}
    rep = json.loads((out / "bind_die_pads.json").read_text())
    assert rep["lanes"][0]["dst"] == "S" and rep["lanes"][0]["bits"] == {"1": [0, 1, 2, 3, 4]} and rep["stages"] == 5
    assert max(rep["lanes"][0]["plans"]["1"]["hops_um"]) <= 405.0
    # the Yosys re-elaboration + connectivity proof of the bound die (with the station in the top) still passes
    assert TB.run(tmp_path / "die_plan_lanes.json", out, "verify") == 0 and TB.verify(out)["verdict"] == "PASS"


def test_die_pad_without_the_key_is_refused(tmp_path):
    rc, out = _bind(tmp_path, extra=1, at_die=False)
    errs = " ".join(TB.report(out)["errors"])
    assert "DIEPAD" in errs and "does not select" in errs                 # never pad the counted unit instead


def test_die_pad_larger_than_pad_is_refused(tmp_path):
    rc, out = _bind(tmp_path, extra=4, at_die=True)
    assert "DIEPAD" in " ".join(TB.report(out)["errors"])
