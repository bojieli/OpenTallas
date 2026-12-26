"""OT_BKSEL_FLTSTOP (dsdv_bk_selids / dsdv_bk_sel_vmtx, bk_sel t2): the selector's fault word stops the position sender and marks the scores
that go to the parent die.  Off by default, no pin, no cycle.

  off               the file with the option's code cut out, and the netlist of dsdv_bk_selids with every other option
  on                after a fault word nothing is armed and fault is set, in every state (induction), with and without OT_BKSEL_IDSP
  red controls      a wrong word type, a missing half of the stop and a lost sticky bit must fail that proof
The whole block (3 dies, real selector and transmitter) runs in tools/s81_dv/layer_prog/bk/run_fault_stop.sh."""
import subprocess

import pytest

from test_bksel_idsp import L20S, SEL, TOP, module
from test_s81_asbuilt_options import ROOT, YOSYS, equal, needs_yosys, netlist

OPT = "OT_BKSEL_FLTSTOP"
OTHERS = [[], ["OT_BKSEL_RB1"], ["OT_BKSEL_IDSP", "OT_BKSEL_RB1", "OT_BKSEL_HCNT"]]
INV = """
    reg was = 0;                                                            // a whole fault word stood in vr at least one cycle ago
    always @(posedge ck or negedge rst) if (!rst) was <= 0; else was <= was | (vr[0] && vr[3:1] == 3'(EK) && vr[6] && e_h && w[511:508] == 4'd5);
    always @* if (rst) begin
        assert (!was || up_flt);
        if (up_flt) begin assert (!armed); assert (fault); assert (stop); end
    end
"""


def without_opt(text):
    out, skip = [], None                                                    # [this branch dropped, depth of inner ifs]
    for l in text.splitlines(keepends=True):
        k = l.strip()
        if skip is None and k == "`ifdef " + OPT:
            skip = [True, 0]
        elif skip is not None and skip[1] == 0 and k == "`else":
            skip[0] = not skip[0]
        elif skip is not None and skip[1] == 0 and k == "`endif":
            skip = None
        else:
            if skip is not None:
                skip[1] += k.startswith("`if") - (k == "`endif")
            if skip is None or not skip[0]:
                out.append(l)
    return "".join(out)


def prove(tmp_path, d, sub=None):
    ids = module(TOP)
    if sub:
        assert ids.count(sub[0]) == 1, sub[0]
        ids = ids.replace(*sub)
    f = tmp_path / "inv.sv"
    f.write_text(ids.replace("endmodule", INV + "endmodule") + module("dsdv_bk_rrd", SEL))
    r = subprocess.run([YOSYS, "-p", f"read_verilog -formal -sv -D{OPT} {' '.join('-D' + x for x in d)} {f}; prep -flatten -top {TOP}; async2sync; "
                        f"dffunmap; opt_clean; select -assert-min 4 t:$assert t:$check; sat -tempinduct -prove-asserts -set-init-zero -maxsteps 6 -verify {TOP}"],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def test_off_leaves_no_trace():
    cut = without_opt((ROOT / L20S).read_text())
    for name in (OPT, "up_flt", "lo_c", "fw_h", ".stop("):
        assert name not in cut, name


@needs_yosys
@pytest.mark.parametrize("d", OTHERS)
def test_off_is_the_netlist_without_it(tmp_path, d):
    f = tmp_path / "cut.sv"
    f.write_text(without_opt((ROOT / L20S).read_text()))
    a = netlist(tmp_path, "a", "new", [f, SEL], TOP, ["SYNTHESIS", *d])
    assert equal(a, netlist(tmp_path, "b", "new", [L20S, SEL], TOP, ["SYNTHESIS", *d]))
    assert not equal(a, netlist(tmp_path, "r", "new", [L20S, SEL], TOP, ["SYNTHESIS", *d, OPT]))   # red control: the switch does something


@needs_yosys
@pytest.mark.parametrize("d", OTHERS)
def test_a_fault_word_stops_the_sender(tmp_path, d):
    rc, log = prove(tmp_path, d)
    assert rc == 0 and "Induction step proven: SUCCESS!" in log, log[-800:]


@needs_yosys
@pytest.mark.parametrize("d,sub", [
    ([], ("eg_h && w[511:508] == 4'd5", "eg_h && w[511:508] == 4'd4")),
    (OTHERS[2], ("vo[275:272] == 4'd5", "vo[275:272] == 4'd4")),
    (OTHERS[2], ("if (fw_h || up_flt) begin armed", "if (fw_h) begin armed")),
    (OTHERS[2], ("if (fw_h || up_flt) begin armed", "if (up_flt) begin armed")),
    (OTHERS[2], ("else if (fw_h) up_flt <= 1'b1;", "else up_flt <= fw_h;")),
])
def test_wrong_stop_fails_the_proof(tmp_path, d, sub):
    rc, log = prove(tmp_path, d, sub)
    assert rc != 0 and "Induction step proven" not in log and "ERROR: Called with -verify" in log, log[-800:]
