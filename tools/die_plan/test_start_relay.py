"""START-RELAY-1: clock.landing_start_relay = N falling-edge flops on the forwarded START only.  The bind emits the chain, strap_ties and
clock_landing_verify count K + N, and the netlist must agree.  The data is not delayed; the RTL equivalence is test_start_relay_rtl_*."""
import re
import shutil
import subprocess
from pathlib import Path
from types import SimpleNamespace as N

import pytest

import clock_landings as CL
import count_align_bind as CAB
from clock_landing_verify import Verification
from clock_landings import Landings, LandingError
from test_clock_landings import B_BODY, ca_vehicle
from test_count_straps import strap_vehicle

SITES = [[10.0, 1.0], [20.0, 1.0]]
ROOT = Path(__file__).resolve().parents[2]


def _plan(sites=SITES, wreg=True, fall=True, **w):
    p, t = strap_vehicle()
    c = p["partition_types"]["B"].setdefault("clock", {})
    if wreg:
        c["landing_ring_wreg"] = dict(buses=["y"], dsrep=4, **w)
    if sites is not None:
        c["landing_start_relay"] = {"y": sites}
    if fall:
        p.setdefault("clock", {})["ring_hold"] = dict(write_edge="fall")
    return p, t


def _k(p, t):
    return {i: v["values"]["strap_ca_k_y"] for i, v in CAB.strap_ties(t["count_aligned"], p)["instances"].items()
            if "strap_ca_k_y" in v["values"]}


def test_strap_counts_every_flop():
    base = _k(*_plan(sites=None))
    for n in (1, 2, 3):
        got = _k(*_plan(sites=[[1.0, 1.0]] * n))
        assert base and all(got[i] == (base[i] + n) % 64 for i in base)


def test_bind_emits_the_chain_on_the_start_only():
    a, b = Landings(*_plan(sites=None)).type_rtl("B", B_BODY), Landings(*_plan()).type_rtl("B", B_BODY)
    f0 = ('    wire cland_fsr0_y_q;\n    (* keep = "true" *) ot_meso_wen_ff #(.NEG(1)) u_cland_fsr0_y (.clk(fclk_in_y), '
          '.d(cland_fstart_in_y), .q(cland_fsr0_y_q));\n')
    f1 = ('    wire cland_fsr1_y_q;\n    (* keep = "true" *) ot_meso_wen_ff #(.NEG(1)) u_cland_fsr1_y (.clk(fclk_in_y), '
          '.d(cland_fsr0_y_q), .q(cland_fsr1_y_q));\n')
    assert f0 + f1 in b and ".t_rst_n(cland_fsr1_y_q)" in b
    assert b.replace(f0 + f1, "").replace(".t_rst_n(cland_fsr1_y_q)", ".t_rst_n(cland_fstart_in_y)") == a


@pytest.mark.parametrize("sites", [[], [[1.0]], [1.0, 2.0], [[0.0, 0.0]] * 9])
def test_bad_sites_stop(sites):
    with pytest.raises(ValueError, match="landing_start_relay"):
        CL.start_relay(_plan(sites=sites)[0], "B", "y")


def test_rising_ring_and_double_delay_stop():
    with pytest.raises(LandingError, match="WFALL"):
        Landings(*_plan(fall=False, wreg=False)).type_rtl("B", B_BODY)
    with pytest.raises(ValueError, match="both delay"):
        CL.start_relay(_plan(start_reg_buses=["y"])[0], "B", "y")


def test_parameter_k_ring_stops():
    """PR-REVIEW planted case: a count-aligned ring without straps would get the flops while its .K stays unchanged."""
    p, t = ca_vehicle(k=-2)
    p.setdefault("clock", {})["ring_hold"] = dict(write_edge="fall")
    assert ".K(-2)" in Landings(p, t).type_rtl("B", B_BODY)
    p["partition_types"]["B"].setdefault("clock", {})["landing_start_relay"] = {"y": SITES}
    with pytest.raises(LandingError, match="strap form"):
        Landings(p, t).type_rtl("B", B_BODY)


def _verify(planned, built, neg=1, bad_d=False, ring_on=None):
    v = object.__new__(Verification)
    d = dict(clock=dict(landing_start_relay={"i": [[1.0, 1.0]] * planned} if planned else {}))
    v.raw = dict(partition_types=dict(S={}, D=d if planned else {}))
    v.parts, v.region = dict(s=dict(type="S"), d=dict(type="D")), dict(s="s", d="d")
    v.errors, v.expected, v.checks = [], set(), 0
    cells, net = [], "start"
    for k in range(built):
        cells.append(N(path=f"d.u_cland_fsr{k}_i", module="ot_meso_wen_ff", params=dict(NEG=neg),
                       ports=dict(clk=["clk_region_s"], d=["x" if bad_d else net], q=[f"q{k}"])))
        net = f"q{k}"
    ring = N(path="d.u_cland_i", module="ot_dp_clk_landing_cas", params={}, ports=dict(t_rst_n=[ring_on or net]))
    v.byname = {c.path: c for c in cells + [ring]}
    v.term = lambda b: ("top", b, 0) if str(b).startswith("clk_") else ("net", b)
    v.output = lambda path, port, bit=0: ("net", v.byname[path].ports[port][bit])
    v.ring_start(ring, "s", "d", "i", ("net", "start"))
    return v.errors


def test_verifier_accepts_only_agreement():
    assert _verify(2, 2) == [] and _verify(0, 0) == []
    assert any("missing infrastructure" in e for e in _verify(2, 1))
    assert any("does not list" in e for e in _verify(1, 2))
    assert any("falling edge" in e for e in _verify(2, 2, neg=0))
    assert any("u_cland_fsr0_i.d" in e for e in _verify(2, 2, bad_d=True))
    assert any("u_cland_i.t_rst_n" in e for e in _verify(2, 2, ring_on="start"))


TB = r"""`timescale 1ns/1ps
module tb;
  localparam W=64, KW=6;
  reg clk=0, fclk=0, rst_n=0, t=0; reg [W-1:0] d=0; integer PH, NS, DK, KA;
  always #5 clk=~clk;
  initial begin if(!$value$plusargs("PH=%d",PH)) PH=2; #(PH) forever #5 fclk=~fclk; end
  reg [2:0] s=0; always @(negedge fclk) s<={s[1:0],t};
  wire ts = NS==0 ? t : s[NS-1];
  wire [W-1:0] qa, qb; wire ra, rb, fa, fb; reg [KW-1:0] ka, kb;
  `define RING(n,tt,kk,qq,rr,ff) ot_dp_clk_landing_cas #(.W(W),.DEPTH(4),.CONTROL_STATUS_COPY(1),.STATUS_REG(1),.GUARD_REG(1),.WFALL(1),.WREG(1),.DSREP(8)) n (.fclk(fclk),.t_rst_n(tt),.clk(clk),.rst_n(rst_n),.rst_xn(1'b1),.strap_k(kk),.d(d),.q(qq),.ready(rr),.fault(ff));
  `RING(A, t, ka, qa, ra, fa)
  `RING(B, ts, kb, qb, rb, fb)
  integer n=0; always @(posedge fclk) if(t) begin n<=n+1; d<=n+1; end
  reg [W-1:0] prev; integer cyc=0, bad=0, seq=0;
  always @(negedge clk) begin cyc++; if(cyc>60) begin if(qb!==qa) bad++; if(qa!==prev+1) seq++; end prev=qa; end
  initial begin
    if(!$value$plusargs("KA=%d",KA)) KA=0; if(!$value$plusargs("NS=%d",NS)) NS=2; if(!$value$plusargs("DK=%d",DK)) DK=2;
    ka=KA; kb=KA+DK;
    repeat(4) @(posedge clk); @(posedge fclk) t<=1; @(negedge clk) rst_n<=1;
    repeat(200) @(posedge clk);
    $display("RES a_ok=%0d a_fault=%b b_fault=%b mismatch=%0d", seq==0, fa, fb, bad); $finish;
  end
endmodule
"""


def _iverilog12():   # ot_dp_clk_landing_ca.sv uses elaboration-time $error, which Icarus 11 does not parse
    if not shutil.which("iverilog"):
        return False
    m = re.search(r"version (\d+)", subprocess.run(["iverilog", "-V"], capture_output=True, text=True).stdout)
    return bool(m) and int(m[1]) >= 12


@pytest.mark.skipif(not _iverilog12(), reason="needs Icarus Verilog 12")
def test_start_relay_rtl_equivalence_and_red_controls(tmp_path):
    (tmp_path / "tb.sv").write_text(TB)
    rtl = ROOT / "rtl/common"
    deps = []   # the ring's leaf modules do not all sit in a file of their own name
    for m in ("ot_dp_landing_fault_port", "ot_meso_ohor", "ot_meso_dsel", "ot_meso_face_ff", "ot_meso_q_ff", "ot_meso_wen_ff",
              "ot_meso_ring_ca"):
        deps.append(next(str(p) for p in sorted((ROOT / "rtl").rglob("*.sv")) if re.search(rf"^module {m}\b", p.read_text(), re.M)))
    deps = sorted(set(deps) - {str(rtl / "ot_dp_clk_landing_ca.sv")})
    subprocess.run(["iverilog", "-g2012", "-o", str(tmp_path / "tb.vvp"), "-y", str(rtl), "-Y", ".sv", "-I", str(rtl),
                    str(tmp_path / "tb.sv"), str(rtl / "ot_dp_clk_landing_ca.sv"), *deps],
                   check=True, capture_output=True)

    def run(ph, ka, ns, dk):
        out = subprocess.run(["vvp", str(tmp_path / "tb.vvp"), f"+PH={ph}", f"+KA={ka}", f"+NS={ns}", f"+DK={dk}"],
                             check=True, capture_output=True, text=True).stdout
        return dict(x.split("=") for x in out[out.index("RES"):].splitlines()[0].split()[1:])

    for ph in (1, 3, 7):
        ka = next(k for k in range(16) if (r := run(ph, k, 0, 0))["a_ok"] == "1" and r["a_fault"] == "0")
        for ns in (1, 2):
            good = run(ph, ka, ns, ns)
            assert good["mismatch"] == "0" and good["b_fault"] == "0", (ph, ns, good)
            for dk in (ns - 1, ns + 1):          # red control: strap one short / one long
                assert run(ph, ka, ns, dk)["mismatch"] != "0" or run(ph, ka, ns, dk)["b_fault"] == "1", (ph, ns, dk)
