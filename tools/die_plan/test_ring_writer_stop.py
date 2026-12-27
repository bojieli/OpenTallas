"""RING-WRITER-STOP (KV-PC-ROWS 12-26): a bind stops when the write stages of a bound ring differ from what strap K counts."""
import json

import pytest

import clock_landings as CL
import start_reg_rows as SRR
from test_bind_stream import EX, HAVE_YOSYS

LITE = ".W(2), .DEPTH(4), .WFALL(1), .NARROW(1), .LITE(1)"


def _plan(entry):
    return dict(partition_types=dict(B=dict(clock=dict(landing_ring_wreg=entry) if entry else {})))


def _rtl(par, flop, bus="y"):
    ff = f'    (* keep = "true" *) ot_meso_wen_ff #(.NEG(1)) u_cland_ws_{bus} (.clk(c), .d(s), .q(w));\n' if flop else ""
    return f"module dp_B (a);\n{ff}    ot_dp_clk_landing_cas #({par}) u_cland_{bus} (\n        .fclk(c));\nendmodule\n"


BOTH = dict(buses=["y"], dsrep=1, start_reg_buses=["y"])
WREG = dict(buses=["y"], dsrep=1)


@pytest.mark.parametrize("entry, par, flop, bad", [
    (None, LITE, False, 0), (WREG, LITE + ", .WREG(1)", False, 0), (BOTH, LITE + ", .WREG(1)", True, 0),
    (None, LITE + ", .WREG(1)", False, 1), (WREG, LITE, False, 1), (BOTH, LITE, True, 1),       # K one off, no START register involved
    (BOTH, LITE + ", .WREG(1)", False, 2), (WREG, LITE + ", .WREG(1)", True, 2)])                # START register missing / not counted
def test_every_one_off_is_found(entry, par, flop, bad):
    r = CL.ring_writer_mismatch(_plan(entry), "B", _rtl(par, flop))
    assert len(r) == bad and all("B.y" in x for x in r)
    if bad:
        assert "without a fault (LITE ring)" in r[-1]


def test_a_ring_it_cannot_read_is_a_finding():
    for bad in (_rtl(LITE, False).replace(".W(2)", ".W((1+(1)))"), _rtl(LITE, False).replace("u_cland_y", "u_other_y"),
                _rtl(LITE, False).replace(f"#({LITE}) ", "")):
        assert any("not checked" in x for x in CL.ring_writer_mismatch(_plan(None), "B", bad))
    assert CL.ring_writer_mismatch(_plan(None), "B", "// ot_dp_clk_landing_cas #(x)\n" + _rtl(LITE, False)) == []


def test_files_of_the_bind(tmp_path):
    types = dict(B=dict(module="dp_B"), B__v1=dict(module="dp_B_v1", split_of="B"))      # the bind's own variant is not in the plan
    for m in ("dp_B", "dp_B_v1"):
        (tmp_path / f"{m}.sv").write_text(_rtl(LITE + ", .WREG(1)", False))
    assert SRR.bind_stops(_plan(WREG), types, tmp_path) == []
    r = SRR.bind_stops(_plan(BOTH), types, tmp_path)
    assert len(r) == 4                                                                    # both files, two findings each
    (tmp_path / "dp_B_v1.sv").write_text(_rtl(LITE, False))
    assert len(SRR.bind_stops(_plan(WREG), types, tmp_path)) == 1
    (tmp_path / "dp_B.sv").unlink()
    assert any("not checked" in x for x in SRR.bind_stops(_plan(WREG), types, tmp_path))
    assert SRR.bind_stops(_plan(None), dict(B=types["B"]), tmp_path) == []


def test_a_split_types_part_module_is_found(tmp_path):
    """the bind names a split type's module and file <x>_part: the lookup strips the suffix the file keys lost"""
    types = dict(B=dict(module="dp_B_part"))
    (tmp_path / "dp_B_part.sv").write_text(_rtl(LITE + ", .WREG(1)", False))
    assert SRR.bind_stops(_plan(WREG), types, tmp_path) == []
    (tmp_path / "dp_B_part.sv").write_text(_rtl(LITE, False))                             # and the found file is still judged
    r = SRR.bind_stops(_plan(WREG), types, tmp_path)
    assert len(r) == 1 and "not checked" not in r[0]


def test_bind_calls_it_before_the_error_list_is_written():
    import inspect

    import bind
    s = inspect.getsource(bind)
    i = s.index("start_reg_rows.bind_stops(")
    assert "B.errors.extend(" in s[i - 30:i] and i < s.index('rep["errors"], rep["n_errors"] = B.errors[:2000], len(B.errors)', i)


@pytest.mark.skipif(not HAVE_YOSYS, reason="no Yosys (OT_BIND_YOSYS) and no docker")
@pytest.mark.parametrize("scoped", [False, True])
def test_a_planted_ring_stops_the_whole_bind(tmp_path, monkeypatch, scoped):
    """One landing ring with a write stage K does not count, put into the RTL a real bind just wrote: the bind ends red, full and scoped."""
    import bind
    plan = EX / "die_plan_lanes.json"
    tn = sorted(json.loads(plan.read_text())["partition_types"])[0]
    monkeypatch.delenv("OT_BIND_ONLY_TYPES", raising=False)
    if scoped:
        monkeypatch.setenv("OT_BIND_ONLY_TYPES", tn)
    real, plant = SRR.bind_stops, [False]

    def stops(p, types, rtl):
        assert tn in types
        if plant[0]:
            f = next(rtl.glob(f"{types[tn]['module']}*.sv"))
            f.write_text(f.read_text() + _rtl(LITE + ", .WREG(1)", False))
        return real(p, types, rtl)
    monkeypatch.setattr(SRR, "bind_stops", stops)
    seen = []
    for plant[0] in (False, True):
        out = tmp_path / str(plant[0])
        assert bind.main(["elab", str(plan), "--out", str(out), "--mem", "4"]) == 0
        rc = bind.main(["bind", str(plan), "--out", str(out), "--mem", "4", "--strict"])
        r = json.loads((out / "bind_report.json").read_text())
        seen.append((rc != 0, [e for e in r["errors"] if "RING_WRITER_STOP" in e]))
    assert seen[0] == (False, []) and seen[1][0] and len(seen[1][1]) == 1 and "without a fault" in seen[1][1][0]
