import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import parent_hold_buf as B

HDR = "die\ttype\trecord12\tclass\tport_or_lane_input\tsender\tinsts\tneg_bits_or_ep\tparent_worst_ff_hold_ps\tparent_min_arrival_ps_ff\trequired_min_arrival_ps_ff\trequired_added_min_delay_ps\tkit_in_min_assumed_ps\tkit_ff_hold_at_in_min_ps\tcounted_type_status\tnote\n"


def row(die, t, port, need):
    return f"{die}\t{t}\t-\tINPUT-PORT-START\t{port}\ts\t1\t1\t-1\t0\t0\t{need}\t-\t-\tx\tn\n"


TOP = """module p (clk);
    input clk;
    wire [3:0] w_a;
    wire w_b;
    wire w_c;
    wire [1:0] w_keep;
    rx_t u0 (
        .clk(clk),
        .x_i(w_a),
        .f_i(w_b),
        .keep_i(w_keep),
        .ok_i(w_c)
    );
    other_t u1 (
        .x_i(w_a)
    );
endmodule
"""


@pytest.fixture
def contracts(tmp_path):
    p = tmp_path / "c.tsv"
    p.write_text(HDR + row("HEAD", "rx_t", "x_i", 100.0) + row("HEAD", "rx_t", "x_i", 120.0)
                 + row("HEAD", "rx_t", "f_i", 258.5) + row("HEAD", "rx_t", "ok_i", 0) + row("QC", "other_t", "x_i", 50))
    return p


def test_sizing_and_worst_sender(contracts):
    c = B.load_contracts(contracts, "HEAD")
    assert c == {"rx_t": {"x_i": 120.0, "f_i": 258.5}}          # max over rows, zero ask dropped, other die excluded
    assert B.stages(258.5) == 8 and B.stages(120.0) == 4 and B.stages(0) == 0
    assert B.stages(37.41 - 5) == 1 and B.stages(37.41 * 2 - 5 + 0.1) == 3


def test_apply_bus_and_scalar(contracts):
    c = B.load_contracts(contracts, "HEAD")
    out, rec = B.apply(TOP, c)
    assert rec["cells"] == 4 * 4 + 1 * 8 and rec["ports"] == 2 and rec["types"] == ["rx_t"]
    assert ".x_i(phb_u0_x_i_s3)" in out and ".f_i(phb_u0_f_i_s7)" in out
    assert ".keep_i(w_keep)" in out and ".ok_i(w_c)" in out        # untouched ports
    assert "other_t u1 (\n        .x_i(w_a)" in out                # other types untouched
    assert "wire [3:0] phb_u0_x_i_s0;" in out and "wire phb_u0_f_i_s0;" in out
    # bit order: msb of the net lands on the msb of the chain bus
    assert "HB4xp67_ASAP7_75t_R phb_u0_x_i_b3_h0 (.A(w_a[3]), .Y(phb_u0_x_i_s0[3]));" in out
    assert "phb_u0_x_i_b0_h3 (.A(phb_u0_x_i_s2[0]), .Y(phb_u0_x_i_s3[0]));" in out
    assert not B.check(out, c) and B.check(TOP, c)
    again, rec2 = B.apply(out, c)                                  # idempotent
    assert again == out and rec2["cells"] == 0 and len(rec2["skipped"]) == 2


def test_complex_connection_refused(contracts):
    c = B.load_contracts(contracts, "HEAD")
    with pytest.raises(ValueError):
        B.apply(TOP.replace(".f_i(w_b)", ".f_i({w_b, w_c})"), c)


def test_cli(tmp_path, contracts):
    top = tmp_path / "t.v"
    top.write_text(TOP)
    out = tmp_path / "o.v"
    rc = B.main(["apply", "--top", str(top), "--contracts", str(contracts), "--die", "HEAD", "--out", str(out), "--receipt", str(tmp_path / "r.json")])
    assert rc == 0 and B.main(["check", "--top", str(out), "--contracts", str(contracts), "--die", "HEAD"]) == 0
    assert B.main(["check", "--top", str(top), "--contracts", str(contracts), "--die", "HEAD"]) == 1


def test_module_form(contracts, tmp_path):
    c = B.load_contracts(contracts, "HEAD")
    out, rec = B.apply(TOP, c, form="module")
    assert sorted(rec["modules"]) == ["phbchain_w1_k8", "phbchain_w4_k4"] and rec["cells"] == 24
    assert "phbchain_w4_k4 phb_u0_x_i (\n        .a(w_a),\n        .y(phb_u0_x_i_o)\n    );" in out and ".x_i(phb_u0_x_i_o)" in out
    assert "phbchain_w1_k8 phb_u0_f_i (\n        .a(w_b),\n        .y(phb_u0_f_i_o)\n    );" in out and not B.check(out, c)
    v = rec["modules"]["phbchain_w4_k4"]
    assert "input [3:0] a;" in v and "HB4xp67_ASAP7_75t_R h3_3 (.A(s2[3]), .Y(y[3]));" in v and "h0_0 (.A(a[0]), .Y(s0[0]))" in v
    top = tmp_path / "t.v"; top.write_text(TOP)
    assert B.main(["apply", "--top", str(top), "--contracts", str(contracts), "--die", "HEAD", "--form", "module",
                   "--out", str(tmp_path / "o.v"), "--chains-v", str(tmp_path / "c.v"), "--receipt", str(tmp_path / "r.json")]) == 0
    assert (tmp_path / "c.v").read_text().count("endmodule") == 2
    d = tmp_path / "parts"
    assert B.main(["apply", "--top", str(top), "--contracts", str(contracts), "--die", "HEAD", "--form", "module",
                   "--out", str(tmp_path / "o2.v"), "--chains-v", str(d)]) == 0
    assert (d / "phbchain_w4_k4" / "6_final.v").is_file() and (d / "phbchain_w1_k8" / "source_ilm.json").is_file()


def test_refine_adds_extra_for_thin_hold_margin():

    rc = {"chains": [dict(inst="sp0", type="hd_spn", port="cland_dn_fault_x_i"),
                     dict(inst="sp1", type="hd_spn", port="ok_i")]}
    ds = {"corners": {"FF": {"seams": {
        "ctl->phb_sp0_cland_dn_fault_x_i/a": {"min": {"worst": -24.1}},
        "phb_sp0_cland_dn_fault_x_i->sp0/cland_dn_fault_x_i": {"min": {"worst": -24.1}},
        "ctl->phb_sp1_ok_i/a": {"min": {"worst": 12.0}}}}}}
    adj = B.refine(rc, ds, 10.0)
    assert adj == {"hd_spn": {"cland_dn_fault_x_i": 34.1}}
    assert B.stages(65.7 + 34.1) > B.stages(65.7)


def test_unmeasured_sentinel_is_loud_and_never_a_pass(tmp_path, capsys):
    p = tmp_path / "u.tsv"
    p.write_text(HDR + row("HEAD", "rx_t", "x_i", 100.0) + row("HEAD", "rx_t", "u1_i", "") + row("HEAD", "rx_t", "u2_i", "NA")
                 + row("HEAD", "rx_t", "u3_i", "UNMEASURED") + row("HEAD", "rx_t", "z_i", 0) + row("QC", "other_t", "q_i", ""))
    assert B.is_unmeasured("") and B.is_unmeasured(" na ") and B.is_unmeasured("Unmeasured")
    assert not B.is_unmeasured("0.0") and not B.is_unmeasured("12")
    assert B.load_contracts(p, "HEAD") == {"rx_t": {"x_i": 100.0}}      # sentinel rows are not read as 0 and do not crash
    assert sorted(B.load_unmeasured(p, "HEAD")["rx_t"]) == ["u1_i", "u2_i", "u3_i"]
    rc = B.main(["plan", "--contracts", str(p), "--die", "HEAD"])
    cap = capsys.readouterr()
    assert rc == 3
    assert "rx_t\tx_i\t100.0" in cap.out
    assert cap.out.count("UNMEASURED\trx_t") == 3 and "other_t" not in cap.out          # die filter holds
    assert "unmeasured, no stages computed; this is NOT a pass" in cap.out
    assert B.main(["plan", "--contracts", str(p), "--die", "HEAD", "--allow-unmeasured"]) == 0
    assert B.main(["plan", "--contracts", str(p), "--die", "QC", "--types", "nothing_t"]) == 0   # type filter: none in scope


def test_check_with_unmeasured_ports_fails_closed(tmp_path, capsys):
    p = tmp_path / "u.tsv"
    p.write_text(HDR + row("HEAD", "rx_t", "u1_i", ""))
    top = tmp_path / "t.v"
    top.write_text(TOP)
    assert B.main(["check", "--top", str(top), "--contracts", str(p), "--die", "HEAD"]) == 3
    assert "NOT a pass" in capsys.readouterr().err


# 12-26: the check never looked at an instance with a parameterised header, so it passed with the port unpadded (DIE-HEAD-QC)
def _top(header, expr="d"):
    return f"module top;\n    wire d;\n    {header} (\n        .p({expr})\n    );\nendmodule\n"


@pytest.mark.parametrize("header", ["rx u", "rx #(.W(1), .D($clog2(8))) u", "rx #(\n        .W(1)\n    ) u", "rx #(.W(1))\n    \\u.0 "])
def test_every_instance_form_is_checked_and_padded(header):
    c = {"rx": {"p": 40.0}}
    text = _top(header)
    assert [b for b in B.check(text, c) if "not buffered" in b]
    out, rec = B.apply(text, c)
    assert len(rec["chains"]) == 1 and B.check(out, c) == []


@pytest.mark.parametrize("text", [_top("rx u [1:0]"), "module top;\n    rx #(.W(1) u (.p(d));\nendmodule\n", "module top;\n    rx u (d);\nendmodule\n"])
def test_a_use_that_cannot_be_read_fails_the_check_and_stops_apply(text):
    c = {"rx": {"p": 40.0}}
    assert any("cannot be read" in b for b in B.check(text, c))
    with pytest.raises(ValueError, match="cannot be read"):
        B.apply(text, c)


def test_a_netlist_with_nothing_to_check_is_not_a_pass():
    assert any("nothing checked" in b for b in B.check("module top;\n    other u (\n        .p(d)\n    );\nendmodule\n", {"rx": {"p": 40.0}}))


def test_a_concatenation_on_a_contracted_port_is_not_passed_over():
    assert B.check(_top("rx u", "{a, b}"), {"rx": {"p": 40.0}}) == ["u.p not buffered"]
