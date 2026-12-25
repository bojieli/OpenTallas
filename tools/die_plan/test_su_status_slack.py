"""su_status_slack: the pad-depth check for the su_c status-net pipeline rows.  python3 -m pytest -q tools/die_plan/test_su_status_slack.py"""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import su_status_slack as S  # noqa: E402


def _rtl(pads=((7, "a"), (6, "b")), dly_d=None):
    names = [f"pd{n}_x_{t}_i_1" for n, t in pads]
    conn = ", ".join(f"{w}[0]" for w in names)
    body = "".join(f"    ot_dp_dly #(.W(1), .D({(dly_d if dly_d is not None else n)})) u_{w} (.clk(clk), .d(q), .q({w}));\n"
                   for (n, _t), w in zip(pads, names))
    return body + f"    qfd_dv_s8_suvm_rp1 u_u_suvm (\n        .l_retire({{{conn}}}),\n        .rst_n(rst_n)\n    );\n"


def test_slack_from_the_smallest_pad():
    assert S.max_busy_depth(_rtl()) == 6 - S.RISE_LAT - 1 == 4
    assert S.max_busy_depth(_rtl(pads=((3, "a"), (9, "b")))) == 1


def test_accepts_the_planned_rows_and_refuses_the_rest():
    r = _rtl()
    assert S.check(r, {"rf": 2, "rb": 2}) == []
    assert S.check(r, {}) == []                                   # no rows = nothing to refuse
    assert any(e.startswith("STATUS-SLACK-EXCEEDED class=rb depth=5 > max=4") for e in S.check(r, {"rf": 2, "rb": 5}))
    assert any(e.startswith("STATUS-ORDER-VIOLATION") for e in S.check(r, {"rf": 2}))         # rf alone: the fault could outlive the busy
    assert any(e.startswith("STATUS-ORDER-VIOLATION") for e in S.check(r, {"rf": 3, "rb": 2}))
    assert S.check(r, {"rf": 2, "rb": 2, "rv": 2}) == []
    assert any(e.startswith("STATUS-SLACK-EXCEEDED class=rv depth=5 > max=4") for e in S.check(r, {"rf": 2, "rb": 2, "rv": 5}))


def test_unproven_pad_is_refused():
    with pytest.raises(ValueError, match="STATUS-SLACK-PAD-UNPROVEN"):
        S.retire_pad_depths(_rtl(dly_d=2))                          # the wire name says 7/6, the register says 2
    with pytest.raises(ValueError, match="STATUS-SLACK-NO-L_RETIRE"):
        S.retire_pad_depths("module m; endmodule")
    with pytest.raises(ValueError, match="STATUS-SLACK-NO-PAD"):
        S.retire_pad_depths("    u (.l_retire({x[0], y[0]}), .a(b));")


def _strap(fixed=1, fmt="{w}[0]", bank=True):
    w = "r8b_strap_r8pad_u_suvm_u_su8_l_retire"
    cnt = (f"    ot_dp_dly_cnt #(.W(1), .DMAX(1)) u_{w} (.clk(clk), .strap_cnt(strap_r8pad_u_suvm_u_su8_l_retire), .d({w}_f), .q({w}));\n" if bank else "")
    return (f"    ot_dp_dly #(.W(1), .D({fixed})) u_{w}_f (.clk(clk), .d(x_su_l0_i_q[87]), .q({w}_f));  // fixed common pad\n" + cnt
            + f"    qfd_dv_s8_su8 u_u_suvm (\n        .l_retire({fmt.format(w=w)}),\n        .rst_n(rst_n)\n    );\n")


def test_single_wire_form_of_the_bound_slw_su_c():
    """slw_su_c__cl92142dac / __cl19bb38ef: `.l_retire(pd29_x_su_l0_i_87[0])`, no braces"""
    r = _rtl(pads=((29, "su_l0"),))
    r = r.replace("{pd29_x_su_l0_i_1[0]}", "pd29_x_su_l0_i_1[0]")
    assert "{" not in r and S.retire_pad_depths(r) == {"pd29_x_su_l0_i_1": 29}
    assert S.check(r, {"rf": 3, "rb": 3, "rv": 3}) == []


def test_strap_form_of_the_bound_sle_su_c_counts_the_strap_at_zero():
    """sle_su_c: fixed pad 1, then a 0..1 strap bank: minimum 1, so no stage at all is allowed on busy / rd_v"""
    for fmt in ("{w}[0]", "{{{w}[0]}}"):
        r = _strap(fmt=fmt)
        assert list(S.retire_pad_depths(r).values()) == [1] and S.max_busy_depth(r) == -1
        e = S.check(r, {"rf": 3, "rb": 3, "rv": 3})
        assert any(x.startswith("STATUS-SLACK-EXCEEDED class=rb") for x in e) and any("class=rv" in x for x in e)
    assert S.max_busy_depth(_strap(fixed=9)) == 7
    with pytest.raises(ValueError, match="STATUS-SLACK-PAD-UNPROVEN"):
        S.retire_pad_depths(_strap(bank=False))


def test_a_pin_without_a_pad_beside_padded_pins_is_refused():
    with pytest.raises(ValueError, match="STATUS-SLACK-PAD-UNPROVEN raw_q"):
        S.retire_pad_depths(_rtl().replace(".l_retire({", ".l_retire({raw_q[3], "))


REAL = HERE.parent.parent / "physical/die_plan/qwen_compute/bind/bound_r8/rtl"


@pytest.mark.skipif(not (REAL / "qfd_qc_slw_su_c.sv").exists(), reason="bound_r8 RTL not in this checkout")
@pytest.mark.parametrize("f", ["qfd_qc_slw_su_c.sv", "qfd_qc_sle_su_c.sv", "qfd_qc_slw_su_c_v1.sv", "qfd_qc_sle_su_c_v1.sv", "qfd_qc_slw_su_c_v2.sv"])
def test_real_bound_rtl_has_pads_6_and_7(f):
    t = (REAL / f).read_text()
    d = S.retire_pad_depths(t)
    assert sorted(d.values()) == [6] * 4 + [7] * 4
    assert S.max_busy_depth(t) == 4
    assert S.check(t, {"rf": 2, "rb": 2}) == []


def test_mutants_turn_red():
    src = Path(S.__file__).read_text()
    def run(old, new):
        assert src.count(old) == 1, old
        ns = {"__name__": "mut"}
        exec(compile(src.replace(old, new), "mut", "exec"), ns)
        return ns
    r = _rtl()
    # slack off by one (the strict "before" lost)
    m = run("values()) - RISE_LAT - 1", "values()) - RISE_LAT")
    assert m["check"](r, {"rf": 5, "rb": 5}) == [] and S.check(r, {"rf": 5, "rb": 5})
    # order rule dropped
    m = run("if rf > rb:", "if False:")
    assert m["check"](r, {"rf": 2}) == [] and S.check(r, {"rf": 2})
    # slack rule dropped
    m = run("if rb > mx:", "if False:")
    assert m["check"](r, {"rb": 9}) == [] and S.check(r, {"rb": 9})
    # rv slack dropped
    m = run("if rv > mx:", "if False:")
    assert m["check"](r, {"rv": 9}) == [] and S.check(r, {"rv": 9})
    # pad depth taken from the wire name only (register depth ignored)
    m = run("or d != int(pd.group(1))", "or False")
    assert m["retire_pad_depths"](_rtl(dly_d=2)) and True
    with pytest.raises(ValueError):
        S.retire_pad_depths(_rtl(dly_d=2))


def test_command_line_says_not_checked_when_it_cannot_read_the_pads(tmp_path):
    import subprocess
    def run(text):
        f = tmp_path / "x.sv"
        f.write_text(text)
        return subprocess.run([sys.executable, S.__file__, str(f), "rf=2", "rb=2"], capture_output=True, text=True)
    r = run(_rtl())
    assert r.returncode == 0 and "NOT-CHECKED" not in r.stdout
    for bad in ("module m; endmodule", "    u (.l_retire(foo ? a : b), .c(d));", _strap(bank=False)):
        r = run(bad)
        assert r.returncode == 2 and r.stdout.startswith("STATUS-SLACK NOT-CHECKED "), r
        assert "max_busy_depth" not in r.stdout
