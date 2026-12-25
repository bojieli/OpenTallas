"""OT_BKSEL_IDSP (dsdv_bk_selids, bk_sel t2): the beat decode is registered from vo beside vr instead of decoded from vr.  Same cycle, off by default.

  off               the netlist is the one of the file before the option, with and without OT_BKSEL_RB1
  on                every new register equals the old decode of vr in every state: proven by induction (yosys sat -tempinduct)
  red controls      a wrong decode bit, and ot instead of its next value, must fail that proof; on must differ from off as a netlist
"""
import subprocess

import pytest

from test_s81_asbuilt_options import P, ROOT, YOSYS, equal, needs_yosys, netlist

L20S, SEL, TOP = P + "dsdv_idx_l20s.sv", "rtl/dsrom_sys/s81_dv/unit/bk/dsdv_bk_sel.sv", "dsdv_bk_selids"
# the registers of the option against the decode it replaces.  nz / jnz / gt have no reset: they hold from the first clock edge on.
INV = """
    reg st1 = 0; always @(posedge ck) st1 <= 1;
    always @* begin
        assert (jctl == (vr[0] && vr[3:1] == 3'd0 && cp[7:0] == 8'(UID) && cp[10:8] == 3'd3));
        assert (eg_l == (vr[0] && vr[3:1] == 3'(EK) && !vr[6]));
        assert (eg_h == (vr[0] && vr[3:1] == 3'(EK) && vr[6]));
        assert (hit == (vr[0] && vr[3:1] == 3'(EK) && vr[6] && w[511:508] == 4'd3 && w[507:500] == ot));
        if (st1) begin
            assert (nz == (cnt != 5'd0)); assert (jnz == (cp[40:31] != 10'd0));
            for (int k = 0; k < 16; k++) assert (gt[k] == (5'(k) < cnt));
        end
    end
"""


def module(name, f=L20S):
    s = (ROOT / f).read_text()
    a = s.index(f"module {name}")
    return s[a:s.index("endmodule", a) + len("endmodule")] + "\n"


def prove(tmp_path, sub=None):
    ids = module(TOP)
    if sub:
        assert ids.count(sub[0]) == 1, sub[0]
        ids = ids.replace(*sub)
    ids = ids.replace("endmodule", INV + "endmodule")
    f = tmp_path / "inv.sv"
    f.write_text(ids + module("dsdv_bk_rrd", SEL))
    r = subprocess.run([YOSYS, "-p", f"read_verilog -formal -sv -DOT_BKSEL_IDSP -DOT_BKSEL_RB1 {f}; prep -flatten -top {TOP}; async2sync; dffunmap; "
                        f"opt_clean; select -assert-min 22 t:$assert t:$check; sat -tempinduct -prove-asserts -set-init-zero -maxsteps 6 -verify {TOP}"],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


@needs_yosys
@pytest.mark.parametrize("d", [[], ["OT_BKSEL_RB1"]])
def test_off_is_the_netlist_before(tmp_path, d):
    d = ["SYNTHESIS", *d]
    a = netlist(tmp_path, "a", "asbuilt" if len(d) > 1 else "before", [L20S], TOP, d)
    assert equal(a, netlist(tmp_path, "b", "new", [L20S], TOP, d))
    assert not equal(a, netlist(tmp_path, "r", "new", [L20S], TOP, d + ["OT_BKSEL_IDSP"]))     # red control: the switch does something


@needs_yosys
def test_on_decodes_the_same_cycle(tmp_path):
    rc, log = prove(tmp_path)
    assert rc == 0 and "Induction step proven: SUCCESS!" in log, log[-800:]


@needs_yosys
@pytest.mark.parametrize("sub", [
    ("vo[31:29] == 3'd3", "vo[31:29] == 3'd2"),
    ("vo[271:264] == ot_n", "vo[271:264] == ot"),
    ("cnt_d > 5'(ig)", "cnt_d >= 5'(ig)"),
])
def test_wrong_decode_fails_the_proof(tmp_path, sub):
    rc, log = prove(tmp_path, sub)
    assert rc != 0 and "Induction step proven" not in log and "ERROR: Called with -verify" in log, log[-800:]
