"""REVIEW-SVC-LO 12-26: budgets.rank_line_types {inserted: true} also seats FLOAT station chains (sites=float) on rank lines.

Every svc_lo type plans its bus stations sites=float, so the kit's istations.tcl seated none ("OT_ISTATIONS placed 0") and
GPL piled each 500-2154-bit station / landing pad round one point (t5/t7 pack_check PACKED-SEVERE, 240-300k cells on
macros).  Before this change the float branches of kit_istations printed "stages left to placement" and never reached
inserted_rank_lines, so the plan key gave svc_lo 0 lines.  Geometry below is the svc_lo t6 plan (t291b) attn_i0 / attn_o0
rows, trimmed to three stages."""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_kit_istation_forms as F  # noqa: E402
import test_kit_istations as TK  # noqa: E402

T6_OUTLINE = [3136.32, 4017.6]
# svc_lo t6 attn_i0 (face E, 2154 b): from the E face, three stations going W then N
T6_IN = dict(from_um=[3136.32, 856.11], regs_um=[[3000.0, 866.11], [2892.0, 866.11], [2784.0, 974.11]], to_um=[2468.0, 1835.0])


def _plan(st, bus, key):
    t = dict(outline_um=T6_OUTLINE, contents=[], buses=[bus], internal_stations=[st])
    budgets = {} if key is None else dict(rank_line_types={"^t$": key})
    return dict(partition_types=dict(t=t), budgets=budgets)


def _run(tmp_path, name, bound, plan):
    kd = F.kit(tmp_path, bound, name)
    r = F.run_ist(tmp_path, plan, kd)
    assert r.returncode == 0, r.stderr + r.stdout
    return r, (kd / "istations.tcl").read_text()


def _lines(tcl):
    return [ln for ln in tcl.splitlines() if ln.startswith("rs_rank_line ")]


def _before_close(tcl):
    i = tcl.rfind("close $is_fh")
    return all(tcl.find(ln) < i for ln in _lines(tcl)) and i > 0


def test_float_packed_landing_pad_gets_lines_only_with_inserted(tmp_path):
    """u_lpad_<bus> (ot_dp_dly, the svc_lo in-bus form): stage j -> rank r[j], last stage also q (Yosys names it q[b])"""
    st = dict(T6_IN, conn="bus:i", sites="float")
    bus = dict(name="i", dir="in", width=6, face="E", kind="data")
    key = dict(min_bits=4, span_um=180.0, min_um=40.0, inserted=True)
    r, tcl = _run(tmp_path, "on", F.IN_BOUND_LPAD, _plan(st, bus, key))
    got = _lines(tcl)
    assert [g.split("}")[0] for g in got] == ["rs_rank_line {u_lpad_i.r[0]", "rs_rank_line {u_lpad_i.r[1]",
                                               "rs_rank_line {u_lpad_i.r[2] u_lpad_i.q"]
    # stage 0 sits on a straight E->W hop: a vertical line, 180 um, centred on the planned point
    assert got[0].endswith("3000.000 776.110 3000.000 956.110 asc") or got[0].endswith("3000.000 956.110 3000.000 776.110 desc")
    assert "proc rs_rank_line" in tcl and _before_close(tcl)
    assert "is_place_alt" not in tcl                                   # still float: no FIRM point sites
    assert "RANK-SEAT 3 station ranks" in r.stdout
    # the same float plan without inserted / without the key: byte-equal to the old generator (no lines)
    _, tcl_off = _run(tmp_path, "off", F.IN_BOUND_LPAD, _plan(st, bus, dict(key, inserted=False)))
    _, tcl_none = _run(tmp_path, "none", F.IN_BOUND_LPAD, _plan(st, bus, None))
    assert _lines(tcl_off) == [] and _lines(tcl_none) == [] and tcl_off == tcl_none
    # narrower than min_bits: none
    _, tcl_narrow = _run(tmp_path, "narrow", F.IN_BOUND_LPAD, _plan(st, bus, dict(key, min_bits=64)))
    assert _lines(tcl_narrow) == []


def test_float_inserted_stations_get_lines_only_with_inserted(tmp_path):
    """u_ist_<bus>_<j> inserted by the generator on a float chain (the svc_lo out-bus form): rank u_ist_<bus>_<j>.q"""
    st = dict(T6_IN, conn="bus:i_a", sites="float")
    bus = dict(name="i_a", dir="in", width=1, face="E", kind="data")
    key = dict(min_bits=1, span_um=180.0, min_um=40.0, inserted=True)
    r, tcl = _run(tmp_path, "on", TK.BOUND, _plan(st, bus, key))
    assert [g.split("}")[0] for g in _lines(tcl)] == [f"rs_rank_line {{u_ist_i_a_{j}.q" for j in range(3)]
    assert "is_place {*u_ist_i_a_0" not in tcl and _before_close(tcl)
    assert "sites=float, 3 stages left to placement" in r.stdout
    _, tcl_none = _run(tmp_path, "none", TK.BOUND, _plan(st, bus, dict(key, inserted=False)))
    assert _lines(tcl_none) == []


def test_point_seated_packed_pad_unchanged(tmp_path):
    """control: a NON-float packed pad keeps its old behaviour (lines with or without inserted, plus is_place_alt)"""
    st = dict(T6_IN, conn="bus:i")
    bus = dict(name="i", dir="in", width=6, face="E", kind="data")
    key = dict(min_bits=4, span_um=180.0, min_um=40.0)
    _, tcl = _run(tmp_path, "pt", F.IN_BOUND_LPAD, _plan(st, bus, key))
    assert len(_lines(tcl)) == 3 and tcl.count("\nis_place_alt {*") == 3
    _, tcl2 = _run(tmp_path, "pt2", F.IN_BOUND_LPAD, _plan(st, bus, dict(key, inserted=True)))
    assert _lines(tcl2) == _lines(tcl)
