"""OT_SVC_SMQX, OT_SVC_GWX, OT_SVC_SMRX (register stages on three paths of the service slices, off by default).

Each block of this tree with a switch at N must give exactly what the same source gives without it, N cycles later: random and
job-like stimuli, resets in between, three seeds.  Every switch has planted errors that must be found.  Without a switch the
preprocessed text of the four files must not depend on it.  This checks the blocks, not a whole slice and not the timing.
"""
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "rtl/dsrom_sys/s81_dv"
SMQ, GW, ATT, RS = D / "su_sm/ot_s81_su_smq.sv", D / "sm_target/dsdv_sm_wire.sv", D / "svc_rs/dsdv_svc_att.sv", D / "svc_rs/dsdv_svc_rs.sv"
TB, KREG = D / "svc_rs/test/tb_svc_path_regs.sv", ROOT / "rtl/hdc/v41x/ot_hdc_v41x_kreg.sv"
VL = os.environ.get("OT_VERILATOR") or next((str(p) for p in [Path.home() / ".local/opentallas-tools/verilator-5.050/bin/verilator"] if p.exists()),
                                            shutil.which("verilator"))
pytestmark = pytest.mark.skipif(not VL, reason="no verilator")

# the frame reader in front of the softmax rows, as in dsdv_svc_att.sv
FRAME = """module %s (input wire clk, rn_a, q_v, input wire [511:0] q_d, input wire hb_h, input wire [3:0] tile, output wire [529:0] o);
    localparam bit P2 = 1;
    reg sm_st, sm_rv, sm_rp; reg [3:0] sm_kind; reg [7:0] sm_jid; reg [2:0] sm_rj; reg [511:0] sm_rd;
    assign o = {sm_rd, sm_rj, sm_rp, sm_rv, sm_jid, sm_kind, sm_st};
    reg in_frame; reg [11:0] left; reg [3:0] f_type; reg f_mine; reg [511:0] f_hdr; reg [11:0] f_idx;
    wire [3:0] h_type = q_d[511:508]; wire [3:0] h_mask = q_d[506:503]; wire [11:0] h_len = q_d[491:480];
    wire is_hdr = q_v && !in_frame; wire is_pay = q_v && in_frame; wire hdr_mine = is_hdr && h_mask[0]; wire pay_mine = is_pay && f_mine;
    always @(posedge clk or negedge rn_a)
        if (!rn_a) begin in_frame <= 0; left <= 0; f_type <= 0; f_mine <= 0; f_idx <= 0; end
        else if (is_hdr) begin f_type <= h_type; f_mine <= h_mask[0]; f_idx <= 0; left <= h_len; in_frame <= h_len != 0; end
        else if (is_pay) begin f_idx <= f_idx + 1'b1; left <= left - 1'b1; if (left == 12'd1) in_frame <= 1'b0; end
    always @(posedge clk) if (is_hdr) f_hdr <= q_d;
%s
endmodule
"""


def cut(t, a, b, n=1):
    assert t.count(a) == n, a
    i = t.index(a) + len(a)
    return t[i:t.index(b, i)]


def smr(att):
    """the softmax row registers of dsdv_svc_att.sv without and with the switch, behind the same frame reader"""
    assert att.count("`ifndef OT_SVC_SMRX\n") == 2 and att.count("`ifdef OT_SVC_SMRX\n") == 1
    rst = cut(att, "`ifndef OT_SVC_SMRX\n            sm_st <= 0;", "`endif")
    job = cut(att, "`ifndef OT_SVC_SMRX\n            sm_st <= 1'b0; sm_rv <= 1'b0;", "`endif")
    old = f"    always @(posedge clk or negedge rn_a) if (!rn_a) begin sm_st <= 0;{rst}    end else begin sm_st <= 1'b0; sm_rv <= 1'b0;{job}    end\n"
    return FRAME % ("smr_old", old) + FRAME % ("smr_new", cut(att, "`ifdef OT_SVC_SMRX\n", "`endif")) + (
        "module smr_h #(parameter X = 0) (input wire clk, rn_a, q_v, input wire [511:0] q_d, input wire hb_h, input wire [3:0] tile, output wire [529:0] o);\n"
        " generate if (X) smr_new u (.*); else smr_old u (.*); endgenerate\nendmodule\n")


def pre(tmp, text, name, *defs):
    p = tmp / name
    p.write_text(text)
    r = subprocess.run([VL, "-E", "-P", *["-D" + d for d in defs], str(p)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-800:]
    return r.stdout


def gw(t):
    return "module dsdv_sm_gw (" + cut(t, "module dsdv_sm_gw (", "endmodule") + "endmodule\n"


B = {   # block: bench define, switch, text of the reference, text with the switch
    "smq": ("T_SMQ", "OT_SVC_SMQX", lambda t, s: re.sub(r"\bot_s81_su_smq\b", "ot_s81_su_smq_b", pre(t, SMQ.read_text(), "a.sv")), lambda s: s, SMQ),
    "gw": ("T_GW", "OT_SVC_GWX", lambda t, s: re.sub(r"\bdsdv_sm_gw\b", "dsdv_sm_gw_b", gw(pre(t, GW.read_text(), "a.sv"))), gw, GW),
    "smr": ("T_SMR", "OT_SVC_SMRX", lambda t, s: "", smr, ATT),
}


def run(tmp, b, n, edit=None):
    tdef, sw, ref, new, f = B[b]
    s = f.read_text()
    if edit:
        assert s.count(edit[0]) == 1, edit[0]
        s = s.replace(*edit)
    (tmp / "ref.sv").write_text(ref(tmp, s))
    (tmp / "new.sv").write_text("`timescale 1ns/1ps\n" + pre(tmp, new(s) if b == "smr" else s, "n.sv", f"{sw}={n}") if b != "gw" else
                                "`timescale 1ns/1ps\n" + gw(pre(tmp, s, "n.sv", f"{sw}={n}")))
    r = subprocess.run([VL, "--binary", "--timing", "-Wno-fatal", "-Wno-WIDTH", "-Wno-lint", "--top-module", "tb", "-Mdir", str(tmp / "o"), "-j", "2", "-D" + tdef,
                        f"-DN={n}", str(tmp / "ref.sv"), str(tmp / "new.sv"), str(TB), str(KREG)], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr)[-1200:]
    out = [subprocess.run([str(tmp / "o/Vtb"), f"+seed={k}"], capture_output=True, text=True).stdout for k in (1, 2, 3)]
    v = [re.search(r"^(PASS|FAIL) N \d+ seed \d+ compared (\d+) active (\d+) differences (\d+)", o, re.M) for o in out]
    assert all(v), out
    print(*[m[0] for m in v], sep="\n")
    assert all(int(m[2]) > 39000 and int(m[3]) > 2000 for m in v)
    return [int(m[4]) for m in v]


@pytest.mark.parametrize("n", [1, 2, 3, 4])
@pytest.mark.parametrize("b", B)
def test_same_outputs_n_cycles_later(tmp_path, b, n):
    assert run(tmp_path, b, n) == [0, 0, 0]


RED = {
    "smq_one_select_wrong": ("smq", 2, ("w_d[32*k +: 32] <= !ov_c[k] ?", "w_d[32*k +: 32] <= !(ov_c[k] ^ (k == 5 && oc[3:0] == 9)) ?")),
    "smq_count_start_early": ("smq", 2, ("if (st_r) oc <= 0", "if (st_q) oc <= 0")),
    "smq_base_not_delayed": ("smq", 1, ("obase_r + oc[13:0] * 14'd8", "obase + oc[13:0] * 14'd8")),
    "gw_one_valid_late": ("gw", 1, (".d(v0[k]), .q(v1[k])", ".d(k == 9 ? v1[8] : v0[k]), .q(v1[k])")),
    "smr_one_enable_early": ("smr", 2, (".d(smx_pl), .q(smx_pc[k])", ".d(k == 7 ? smx_p : smx_pl), .q(smx_pc[k])")),
}


@pytest.mark.parametrize("n", RED)
def test_planted_errors_are_found(tmp_path, n):
    b, k, e = RED[n]
    assert min(run(tmp_path, b, k, e)) > 0


def test_default_text_is_free_of_the_switches(tmp_path):
    """without the switch nothing of it is left after the preprocessor (SMQX: a parameter of 0 and plain wires stay)"""
    for f in (GW, ATT, RS):
        t = pre(tmp_path, "\n".join(l for l in f.read_text().split("\n") if not l.startswith("`include")), "d.sv")
        assert not re.search(r"SMRX|smx_|GWX|gw_vc|gx_d", t), f
    assert re.search(r"SMQX = 0", pre(tmp_path, SMQ.read_text(), "q.sv"))
