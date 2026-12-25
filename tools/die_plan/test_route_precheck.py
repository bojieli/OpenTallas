"""route_precheck.py: positive and negative controls for R1-R4 (ROUTE-PRECHECK 12-06); the t60 numbers are the measured LEAF-FTSTRIP ones"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import route_precheck as P  # noqa: E402

W, H = 100.0, 200.0
YA = [1 + 0.192 * i for i in range(64)]
YB = [30 + 0.192 * i for i in range(64)]


def _pins(tmp, name, face, ys):
    x = W - 0.012 if face == "E" else 0.012
    (tmp / name).write_text(json.dumps({"pins": [{"name": "d[%d]" % i, "layer": "M4", "x": x, "y": y} for i, y in enumerate(ys)]}))
    return name


def _core(tmp, inst, x, face, ys, lef=None):
    h = dict(inst=inst, module="m_" + inst, origin_um=[x, 0.0], outline_um=[W, H], orient="R0", pins_file=_pins(tmp, inst + ".json", face, ys))
    if lef:
        h["lef"] = lef
    return h


def _plan(tmp, gap, a_ys=YA, b_ys=YB, **extra):
    a = _core(tmp, "a", 0.0, "E", a_ys)
    b = _core(tmp, "b", W + gap, "W", b_ys)
    t = dict(outline_um=[W * 2 + gap, H], hard_cores=[a, b])
    t.update(extra)
    return dict(die=dict(name="t"), partition_types=dict(col=t))


def _run(tmp, raw, **kw):
    return P.analyze(raw, tmp, repo=tmp, signed=kw.pop("signed", set()), **kw)["col"]


# ---------------------------------------------------------------- R1
def test_r1_abutted_column_form_flags_and_gapped_form_passes(tmp_path):
    r = _run(tmp_path, _plan(tmp_path, 0.0, YA, YA), rules=("R1",))
    assert len(r["R1"]) == 1 and r["R1"][0]["why"] == "abutted" and r["R1"][0]["need"] == 10.8
    assert _run(tmp_path, _plan(tmp_path, 12.96, YA[:8], YA[:8]), rules=("R1",))["R1"] == []       # sparse pins, gapped >= 10.8


def test_r1_gap_must_cover_unrouted_pins_and_signed_record_allows_gap_zero(tmp_path):
    r = _run(tmp_path, _plan(tmp_path, 12.96), rules=("R1",))["R1"]         # 128 unrouted: need 128 x 0.048 / 1.8 = 3.4 -> floor 10.8 -> gap ok
    assert r == []
    many = [1 + 0.05 * i for i in range(1700)]
    r = _run(tmp_path, _plan(tmp_path, 12.96, many, [x + 0.02 for x in many]), rules=("R1",))["R1"]
    assert len(r) == 1 and r[0]["need"] > 12.96 and r[0]["why"] == "narrow"
    assert _run(tmp_path, _plan(tmp_path, 0.0, YA, YA), rules=("R1",), signed={frozenset(("m_a", "m_b"))})["R1"] == []


def test_r1_overlap_flags(tmp_path):
    assert _run(tmp_path, _plan(tmp_path, -0.5), rules=("R1",))["R1"][0]["why"] == "overlap"


# ---------------------------------------------------------------- R2
def _t60_like(tmp, strip, bits):
    """one core with a strip of width `strip` um to the W outline and an ft bundle of `bits` wires running down the strip (t60 control: 17.28 um, 1,932 bits)"""
    core = dict(inst="u_m", module="m", origin_um=[strip, 0.0], outline_um=[200.0, 800.0], orient="R0", obs_max="M5")
    ft = dict(name="ft0", width=bits, regs_um=[[strip / 2, 700.0], [strip / 2, 100.0]])
    return dict(die=dict(name="t"), partition_types=dict(col=dict(outline_um=[strip + 400.0, 800.0], hard_cores=[core], ft_slots=[ft], internal_stations=[])))


def test_r2_t60_strip_control_flags_and_wide_band_form_passes(tmp_path):
    bad = P.analyze(_t60_like(tmp_path, 17.28, 1932), tmp_path, repo=tmp_path, rules=("R2",), signed=set())["col"]["R2"]["channels"]
    assert len(bad) == 1 and bad[0]["b"] == "OUTLINE_W" and bad[0]["ft_use"] > 1.5 and bad[0]["need_um"] > 40
    ok = P.analyze(_t60_like(tmp_path, 77.76, 3036), tmp_path, repo=tmp_path, rules=("R2",), signed=set())["col"]["R2"]["channels"]
    assert ok == []
    ok2 = P.analyze(_t60_like(tmp_path, 17.28, 100), tmp_path, repo=tmp_path, rules=("R2",), signed=set())["col"]["R2"]["channels"]
    assert ok2 == []                                                      # a narrow strip with a thin bus is fine


def test_r2_core_to_core_channel(tmp_path):
    a = dict(inst="a", origin_um=[0.0, 0.0], outline_um=[100.0, 400.0], obs_max="M5")
    b = dict(inst="b", origin_um=[108.0, 0.0], outline_um=[100.0, 400.0], obs_max="M5")
    ft = dict(name="f", width=600, regs_um=[[104.0, 380.0], [104.0, 20.0]])
    raw = dict(die=dict(name="t"), partition_types=dict(col=dict(outline_um=[208.0, 400.0], hard_cores=[a, b], ft_slots=[ft])))
    ch = P.analyze(raw, tmp_path, repo=tmp_path, rules=("R2",), signed=set())["col"]["R2"]["channels"]
    assert [c for c in ch if c["a"] == "a" and c["b"] == "b" and c["gap_um"] == 8.0]


# ---------------------------------------------------------------- R3
def test_r3_pile_flags_a_dense_corner_and_not_a_spread_row(tmp_path):
    cell = [1.404, 0.27]
    dense = [[10.0 + 0.001 * i, 10.0] for i in range(600)]               # 600 flops on one 10 um bin (175 um2 > 0.5 x 100)
    raw = dict(die=dict(name="t"), partition_types=dict(col=dict(outline_um=[400.0, 400.0], hard_cores=[], ft_slots=[dict(name="f", width=600, bit_site_cell_um=cell, bit_sites_um=[dense])])))
    r3 = P.analyze(raw, tmp_path, repo=tmp_path, rules=("R3",), signed=set())["col"]["R3"]
    assert r3 and max(b["site_util"] for b in r3) > 0.5
    spread = [[10.0 + 1.5 * (i % 60), 10.0 + 0.5 * (i // 60) * 8.0] for i in range(60)]
    raw["partition_types"]["col"]["ft_slots"][0]["bit_sites_um"] = [spread]
    assert P.analyze(raw, tmp_path, repo=tmp_path, rules=("R3",), signed=set())["col"]["R3"] == []


# ---------------------------------------------------------------- R4
LEF = """MACRO m_a
  SIZE 100 BY 200 ;
  PIN d
    PORT
      LAYER M4 ;
        RECT 0.05 10 99.95 10.024 ;
    END
  END d
END m_a
"""


def test_r4_line_end_short_of_the_boundary_flags_only_on_a_facing_seam(tmp_path):
    (tmp_path / "a.lef").write_text(LEF)
    raw = _plan(tmp_path, 0.0, YA, YA)
    raw["partition_types"]["col"]["hard_cores"][0]["lef"] = "a.lef"
    r4 = _run(tmp_path, raw, rules=("R4",))["R4"]
    assert r4 and r4[0]["kind"] == "line_end" and r4[0]["core"] == "a"
    raw2 = _plan(tmp_path, 40.0, YA, YA)
    raw2["partition_types"]["col"]["hard_cores"][0]["lef"] = "a.lef"
    assert _run(tmp_path, raw2, rules=("R4",))["R4"] == []                  # a wide gap is not a seam


def test_r4_relay_site_on_a_seam(tmp_path):
    raw = _plan(tmp_path, 6.48, YA, YA, relay_sites={"r[0]": [W + 3.0, 50.0]})
    r4 = _run(tmp_path, raw, rules=("R4",))["R4"]
    assert [x["kind"] for x in r4] == ["seam_site"]


# ---------------------------------------------------------------- CLI
def test_cli_is_advisory_unless_block(tmp_path, capsys):
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(_plan(tmp_path, 0.0, YA, YA)))
    assert P.main([str(p), "--repo", str(tmp_path), "--rules", "R1"]) == 0
    out = capsys.readouterr().out
    assert "FLAG col R1=1" in out and "SUMMARY" in out
    assert P.main([str(p), "--repo", str(tmp_path), "--rules", "R1", "--block"]) == 1
    p.write_text(json.dumps(_plan(tmp_path, 12.96, YA[:8], YA[:8])))
    assert P.main([str(p), "--repo", str(tmp_path), "--rules", "R1", "--block"]) == 0
