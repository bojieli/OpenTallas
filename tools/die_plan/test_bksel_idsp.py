"""OT_BKSEL_IDSP (dsdv_bk_selids, bk_sel t2): the beat decode is registered from vo beside vr instead of decoded from vr.  Same cycle, off by default.

  off               the netlist is the one of the file before the option, with and without OT_BKSEL_RB1
  on                every new register equals the old decode of vr in every state: proven by induction (yosys sat -tempinduct)
  red controls      a wrong decode bit, and ot instead of its next value, must fail that proof; on must differ from off as a netlist

OT_BKSEL_HCNT (on top of it): the 16 bits are counted in two halves before the register and joined after it.  Without it the netlist is the
one of the file with that code cut out; with it every register, cnt, gt and both outputs equal the IDSP form (yosys equiv_induct); a wrong
half, a wrong join and a wrong flag must fail."""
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


def without_hcnt(text):
    out, skip = [], None
    for l in text.splitlines(keepends=True):
        k = l.strip()
        if skip is None and k in ("`ifdef OT_BKSEL_HCNT", "`ifndef OT_BKSEL_HCNT"):
            skip = [k == "`ifdef OT_BKSEL_HCNT", 0]
        elif skip is not None and skip[1] == 0 and k == "`else":
            skip[0] = not skip[0]
        elif skip is not None and skip[1] == 0 and k == "`endif":
            skip = None
        else:
            if skip is not None:
                skip[1] += k.startswith("`if") - (k == "`endif")
            if skip is None or not skip[0]:
                out.append(l)
    assert "OT_BKSEL_HCNT" not in "".join(out)
    return "".join(out)


def equiv(tmp_path, sub=None):
    ids = module(TOP)
    if sub:
        assert ids.count(sub[0]) == 1, sub[0]
        ids = ids.replace(*sub)
    (tmp_path / "gold.sv").write_text(without_hcnt(module(TOP)) + module("dsdv_bk_rrd", SEL))
    (tmp_path / "gate.sv").write_text(ids + module("dsdv_bk_rrd", SEL))
    side = "".join(f"read_verilog -sv -DOT_BKSEL_IDSP -DOT_BKSEL_RB1{o} {tmp_path / n}.sv; prep -flatten -top {TOP}; async2sync; opt_clean; "
                   f"rename {TOP} {n}; design -stash {n}; " for n, o in (("gold", ""), ("gate", " -DOT_BKSEL_HCNT")))
    r = subprocess.run([YOSYS, "-p", side + "design -copy-from gold -as gold gold; design -copy-from gate -as gate gate; equiv_make gold gate eq; "
                        "hierarchy -top eq; opt_clean; select -assert-min 1000 t:$equiv; equiv_simple -seq 2; equiv_induct -seq 2; equiv_status -assert"],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


@needs_yosys
@pytest.mark.parametrize("d", [[], ["OT_BKSEL_RB1"], ["OT_BKSEL_IDSP", "OT_BKSEL_RB1"]])
def test_half_counts_off_changes_nothing(tmp_path, d):
    d = ["SYNTHESIS", *d]
    f = tmp_path / "cut.sv"
    f.write_text(without_hcnt((ROOT / L20S).read_text()))
    a = netlist(tmp_path, "a", "new", [f], TOP, d)
    assert equal(a, netlist(tmp_path, "b", "new", [L20S], TOP, d))
    if "OT_BKSEL_IDSP" in d:
        assert not equal(a, netlist(tmp_path, "r", "new", [L20S], TOP, d + ["OT_BKSEL_HCNT"]))


@needs_yosys
def test_half_counts_are_the_same_block(tmp_path):
    rc, log = equiv(tmp_path)
    assert rc == 0 and "Equivalence successfully proven!" in log, log[-800:]


@needs_yosys
@pytest.mark.parametrize("sub", [
    ("4'(lv_d[8 + i])", "4'(lv_d[7 + i])"),
    ("wire [4:0] cnt = 5'(ca) + 5'(cb);", "wire [4:0] cnt = {1'b0, ca} | {1'b0, cb};"),
    ("tb[i] <= cb_d > 4'(i)", "tb[i] <= cb_d >= 4'(i)"),
    ("hb[i + 1 - j]", "hb[i - j]"),
])
def test_wrong_half_fails_the_proof(tmp_path, sub):
    rc, log = equiv(tmp_path, sub)
    assert rc != 0 and "unproven $equiv cells" in log and "ERROR: Found" in log, log[-800:]
