"""lib_corner_guard: an FF liberty must look like FF (header corner differs from TT; clock-to-output well below TT)."""
import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib_corner_guard as G  # noqa: E402
import real_views as V  # noqa: E402
import die_sta_related as R  # noqa: E402


def lib(path, temp, volt, c2o, n=10, edge="rising", split=False):
    """n clock-to-output arcs; c2o is a number or a list (one per arc).  edge falling: timing_type falling_edge + cell_fall only.
    split: the three table values on three lines (values("a", \\ "b", \\ "c"))."""
    cell = "cell_rise" if edge == "rising" else "cell_fall"
    arcs = ""
    for i in range(n):
        b = c2o[i] if isinstance(c2o, list) else c2o
        vals = f'values("{b}", \\\n            "{b + 5}", \\\n            "{b + 9}");' if split else f'values("{b},{b + 5},{b + 9}");'
        arcs += f'''
    pin("o{i}") {{
      timing() {{
        related_pin : "clk";
        timing_type : {edge}_edge;
        {cell}(template_1) {{
          index_1("1,2,3");
          {vals}
        }}
        rise_transition(template_1) {{
          index_1("1,2,3");
          values("1,1,1");
        }}
      }}
    }}'''
    Path(path).write_text(f"library (m) {{\n  nom_process : 1.0;\n  nom_temperature : {temp};\n  nom_voltage : {volt};\n{arcs}\n}}\n")


def pair(tmp_path, tt, ff, **kw):
    lib(tmp_path / "t.lib", 25.0, 0.70, tt, **{k: v for k, v in kw.items() if k != "ffhead"})
    h = kw.get("ffhead", (0.0, 0.77))
    lib(tmp_path / "f.lib", h[0], h[1], ff, **{k: v for k, v in kw.items() if k != "ffhead"})
    return tmp_path / "t.lib", tmp_path / "f.lib"


def test_real_ff_is_ok(tmp_path):
    r = G.check(*pair(tmp_path, 500.0, 410.0))
    assert r["status"] == "OK" and r["gap_ps"] == -90.0 and r["arcs"] == 10


def test_same_header_refused_first(tmp_path):
    r = G.check(*pair(tmp_path, 500.0, 410.0, ffhead=(25.0, 0.70)))           # right delays, TT header
    assert r["status"] == "REFUSED" and "header equals TT" in r["reason"]


def test_tt_like_clock_to_output_refused_even_with_another_header(tmp_path):
    r = G.check(*pair(tmp_path, 500.0, 496.0))                                # the kp4_dchn kit BC: -3.6 ps
    assert r["status"] == "REFUSED" and "median FF - TT = -4.0 ps" in r["reason"]


def test_exactly_minus_30_passes_minus_29_is_refused(tmp_path):
    assert G.check(*pair(tmp_path, 500.0, 470.0))["status"] == "OK"
    assert G.check(*pair(tmp_path, 500.0, 471.0))["status"] == "REFUSED"


def test_the_gap_is_a_median_not_a_mean(tmp_path):
    ff = [410.0] * 6 + [800.0] * 2                                            # gaps -90 x6, +300 x2: median -90, mean 0
    assert G.check(*pair(tmp_path, 500.0, ff, n=8))["status"] == "OK"
    ff = [496.0] * 6 + [100.0] * 2                                            # gaps -4 x6, -400 x2: median -4, mean -103
    assert G.check(*pair(tmp_path, 500.0, ff, n=8))["status"] == "REFUSED"


def test_falling_edge_arcs_are_read(tmp_path):
    r = G.check(*pair(tmp_path, 500.0, 496.0, edge="falling"))
    assert r["status"] == "REFUSED" and r["arcs"] == 10


def test_multi_line_values_are_read_whole(tmp_path):
    # three lines: the median of the three numbers is b+5; reading only the first line would give b
    a = pair(tmp_path, 500.0, 410.0, split=True)
    assert G.check(*a)["gap_ps"] == -90.0
    assert G._read(a[0])[1][0] == 505.0


def test_arc_count_mismatch_refused(tmp_path):
    lib(tmp_path / "t.lib", 25.0, 0.70, 500.0, n=10)
    lib(tmp_path / "f.lib", 0.0, 0.77, 410.0, n=9)
    r = G.check(tmp_path / "t.lib", tmp_path / "f.lib")
    assert r["status"] == "REFUSED" and "differ in count" in r["reason"]


def test_few_arcs_are_unchecked_not_ok_and_the_header_test_still_applies(tmp_path):
    r = G.check(*pair(tmp_path, 500.0, 499.0, n=3))
    assert r["status"] == "UNCHECKED" and "gap not looked at" in r["reason"]
    assert G.check(*pair(tmp_path, 500.0, 410.0, n=3, ffhead=(25.0, 0.70)))["status"] == "REFUSED"


def test_files_with_no_arcs_and_no_header_are_unchecked(tmp_path):
    (tmp_path / "t.lib").write_text("library(x) {}\n")
    (tmp_path / "f.lib").write_text("library(x) {}\n")
    assert G.check(tmp_path / "t.lib", tmp_path / "f.lib")["status"] == "UNCHECKED"


def _allow(tmp_path, ff, **row):
    sha = hashlib.sha256(ff.read_bytes()).hexdigest()
    base = dict(ff_sha256=sha, reason="blackbox PHY, FF header 0 C / 0.77 V, setup/hold differ from TT", measured_gap_ps=-9.0, approved_by="COORD")
    base.update(row)
    p = tmp_path / "allow.json"
    p.write_text(json.dumps({"schema": "ot_lib_corner_allowances/1", "allow": [base]}))
    return p


def test_allowance_by_sha256_lets_a_small_gap_through_and_says_so(tmp_path):
    t, f = pair(tmp_path, 500.0, 491.0)
    assert G.check(t, f)["status"] == "REFUSED"
    r = G.check(t, f, allow_file=_allow(tmp_path, f))
    assert r["status"] == "ALLOWED" and "allowed by sha256" in r["reason"] and r["allowance"]["measured_gap_ps"] == -9.0


def test_allowance_is_not_by_name_not_without_reason_not_for_another_file(tmp_path):
    t, f = pair(tmp_path, 500.0, 491.0)
    assert G.check(t, f, allow_file=_allow(tmp_path, f, reason=""))["status"] == "REFUSED"
    p = _allow(tmp_path, f, ff_sha256="0" * 64)
    assert G.check(t, f, allow_file=p)["status"] == "REFUSED"
    t2, f2 = pair(tmp_path, 500.0, 410.0, ffhead=(25.0, 0.70))                # an allowance does not cover the header test
    assert G.check(t2, f2, allow_file=_allow(tmp_path, f2))["status"] == "REFUSED"


def test_shipped_allowance_file_is_empty_until_coord_approves_rows():
    assert json.loads(G.ALLOW_FILE.read_text())["allow"] == []


def test_problem_is_the_refusal_reason_or_none(tmp_path):
    assert G.problem(*pair(tmp_path, 500.0, 410.0)) is None
    assert "header" in G.problem(*pair(tmp_path, 500.0, 410.0, ffhead=(25.0, 0.70)))
    assert G.problem(*pair(tmp_path, 500.0, 499.0, n=3)) is None


def test_core_view_with_tt_like_ff_stays_contract_and_real_ff_records_the_check(tmp_path, monkeypatch):
    from test_real_views import _plan_tree, PINS
    monkeypatch.setattr(R, "parse_etm", lambda path, load: {})
    plan, root = _plan_tree(tmp_path, PINS, PINS)
    vd = root / "cmod"
    lib(vd / "cmod_tt.lib", 25.0, 0.70, 500.0)
    lib(vd / "cmod_ff.lib", 25.0, 0.70, 497.0)
    args, st = V.resolve_cores(json.loads(plan.read_text()), plan, [root], tmp_path / "rv")
    assert args == [] and st["cmod"]["status"] == "CONTRACT"
    assert "FF library is not an FF library (FF header equals TT header" in st["cmod"]["reasons"][-1]
    lib(vd / "cmod_ff.lib", 0.0, 0.77, 410.0)
    args, st = V.resolve_cores(json.loads(plan.read_text()), plan, [root], tmp_path / "rv2")
    assert st["cmod"]["status"] == "REAL" and st["cmod"]["lib_corner"]["status"] == "OK"


def test_core_view_with_unchecked_ff_is_real_but_says_unchecked(tmp_path, monkeypatch):
    from test_real_views import _plan_tree, PINS
    monkeypatch.setattr(R, "parse_etm", lambda path, load: {})
    plan, root = _plan_tree(tmp_path, PINS, PINS)                              # the dummy libs of the existing tests
    args, st = V.resolve_cores(json.loads(plan.read_text()), plan, [root], tmp_path / "rv")
    assert st["cmod"]["status"] == "REAL" and st["cmod"]["lib_corner"]["status"] == "UNCHECKED"


@pytest.mark.parametrize("body", ["{not json", '{"allow": 5}', '{"allow": [1]}', "[]",
                                  '{"allow": [{"ff_sha256": ["x"], "reason": "r", "measured_gap_ps": 1}]}',
                                  '{"allow": [{"ff_sha256": {"a": 1}, "reason": "r", "measured_gap_ps": 1}]}'])
def test_corrupt_allowance_file_is_a_refusal_with_a_reason_not_a_crash(tmp_path, body):
    t, f = pair(tmp_path, 500.0, 491.0)
    p = tmp_path / "allow.json"
    p.write_text(body)
    r = G.check(t, f, allow_file=p)
    assert r["status"] == "REFUSED" and "allowance file unreadable" in r["reason"] and str(p) in r["reason"]


def test_corrupt_allowance_file_does_not_matter_when_no_gap_refusal_is_pending(tmp_path):
    t, f = pair(tmp_path, 500.0, 410.0)
    p = tmp_path / "allow.json"
    p.write_text("{not json")
    assert G.check(t, f, allow_file=p)["status"] == "OK"


def test_allowance_path_that_is_a_directory_is_a_refusal_not_a_crash(tmp_path):
    t, f = pair(tmp_path, 500.0, 491.0)
    d = tmp_path / "allowdir"
    d.mkdir()
    r = G.check(t, f, allow_file=d)
    assert r["status"] == "REFUSED" and "allowance file unreadable" in r["reason"]
