"""KV-HR-DEEPCLK 11-24: kv_hubwi_parent_stations (hub_Wi parent boundary stations + input lockup latches)."""
import json
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kv_hubwi_parent_stations as ps  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
HUB = REPO / "physical/die_plan/qwen_kvsys/bind/kv_host_wi"

WRAP_A = """module qkd_hr_a (ck, q_v, q_tag, q_rdy, i_d);
    input  wire ck;
    output wire [0:0] q_v;
    output wire [3:0] q_tag;
    output wire [0:0] q_rdy;
    input  wire [7:0] i_d;
endmodule
"""
PARENT = """module top (ck_a, x, y);
  qkd_hr_a host__qkd_hr_a (
    .ck(ck_a),
    .i_d({ \\g.p [3:0], y [3:0]}),
    .q_rdy(r),
    .q_tag(\\g.tag ),
    .q_v(\\g.v )
  );
  assign x = \\g.v ;
endmodule
"""


def _dir(tmp_path):
    (tmp_path / "wrappers_s/qkd_hr_a").mkdir(parents=True)
    (tmp_path / "wrappers_s/qkd_hr_a/qkd_hr_a.sv").write_text(WRAP_A)
    (tmp_path / "parent_src.sv").write_text(PARENT)
    return tmp_path


def test_station_and_latch(tmp_path):
    d = _dir(tmp_path)
    spec = {"stations": [{"inst": "host__qkd_hr_a", "prefixes": ["q_v", "q_tag"], "stages": 1}],
            "latches": [{"inst": "host__qkd_hr_a", "ports": ["i_d"]}]}
    (d / "parent_stations_spec.json").write_text(json.dumps(spec))
    assert ps.main(["--dir", str(d)]) == 0
    out = (d / "parent.sv").read_text()
    # the core pin drives the station input; the station drives the original net (all its loads move together)
    assert ".q_v(kvhw_st_qkd_hr_a__q_v)" in out
    assert "kvhw_dly #(.W(1), .D(1)) u_kvhw_st_qkd_hr_a__q_v (.clk(ck_a), .d(kvhw_st_qkd_hr_a__q_v), .q(\\g.v ));" in out
    assert "kvhw_dly #(.W(4), .D(1))" in out
    assert ".i_d(kvhw_lk_qkd_hr_a__i_d)" in out
    assert "kvhw_lk #(.W(8)) u_kvhw_lk_qkd_hr_a__i_d (.clk(ck_a), .d({ \\g.p [3:0], y [3:0]} ), .q(kvhw_lk_qkd_hr_a__i_d));" in out
    assert ".q_rdy(r)" in out and "assign x = \\g.v ;" in out
    rec = json.loads((d / "parent_stations.json").read_text())
    assert rec["declared_cycles"] == {"host__qkd_hr_a.q_tag": 1, "host__qkd_hr_a.q_v": 1}
    assert ps.main(["--dir", str(d), "--check"]) == 0
    (d / "parent.sv").write_text(out + "\n")
    assert ps.main(["--dir", str(d), "--check"]) == 1


@pytest.mark.parametrize("spec,why", [
    ({"stations": [{"inst": "host__nope", "prefixes": ["q_v"]}]}, "no such core instance"),
    ({"stations": [{"inst": "host__qkd_hr_a", "prefixes": ["zz_"]}]}, "match no output port"),
    ({"stations": [{"inst": "host__qkd_hr_a", "prefixes": ["q_rdy"]}]}, "ready / reset"),
    ({"latches": [{"inst": "host__qkd_hr_a", "ports": ["q_v"]}]}, "is an output"),
    ({"latches": [{"inst": "host__qkd_hr_a", "ports": ["nope"]}]}, "not a port"),
    ({}, "empty spec"),
])
def test_fail_closed(spec, why):
    ports = {"qkd_hr_a": WRAP_A}
    with pytest.raises(ps.GenError, match=why):
        ps.generate_text(PARENT, ports, spec)


def test_refuses_own_output(tmp_path):
    d = _dir(tmp_path)
    spec = {"stations": [{"inst": "host__qkd_hr_a", "prefixes": ["q_v"]}]}
    out, _ = ps.generate_text(PARENT, {"qkd_hr_a": WRAP_A}, spec)
    with pytest.raises(ps.GenError, match="already carries"):
        ps.generate_text(out, {"qkd_hr_a": WRAP_A}, spec)


@pytest.mark.skipif(not (HUB / "parent_src.sv").exists(), reason="hub_Wi parent not in this checkout's cone")
def test_hubwi_parent_current():
    """the checked-in kv3_hub_Wi parent is the generator's output for the checked-in spec and source"""
    assert ps.main(["--dir", str(HUB), "--check"]) == 0
    rec = json.loads((HUB / "parent_stations.json").read_text())
    kinds = [r["kind"] for r in rec["rows"]]
    # KVT-HUBWI 12-01: the lockup latches make the ingest / order inputs half-cycle paths (-163 ps with zero wire): removed
    assert kinds.count("latch") == 0 and kinds.count("station") >= 30 and kinds.count("input_station") == 2
    assert not any(ps.NEVER.search(r["port"]) for r in rec["rows"] if r["kind"] in ("station", "latch"))
    # 12-02 2a121efcd42 added the u_rx__ read stage: a 4th fifo_pipe
    assert kinds.count("fifo_pipe") == 4 and kinds.count("reset_relay") == 4 and kinds.count("follow") == 1


FPWRAP = """module qkd_hr_f (ck, f_rd, f_rdata, f_rempty, f_rrst_n, o_rst_n);
    input  wire ck;
    input  wire [0:0] f_rd;
    output wire [3:0] f_rdata;
    output wire [0:0] f_rempty;
    input  wire [0:0] f_rrst_n;
    output wire [0:0] o_rst_n;
endmodule
"""
FPPARENT = """module top (ck_a, rn);
  output rn;
  wire rn;
  wire _1_;
  wire _2_;
  wire pop;
  wire empty;
  wire bad;
  wire q;
  wire [3:0] \\g.w ;
  assign _1_ = empty  && _2_;
  assign bad = \\g.w [3] && \\g.w [0];
  always @(posedge ck_a, negedge rn)
    if (!rn) \\g_mu.u_qm.r  <= 1'h0;
    else \\g_mu.u_qm.r  <= bad;
  qkd_hr_f host__qkd_hr_f (
    .ck(ck_a),
    .f_rd(pop),
    .f_rdata(\\g.w ),
    .f_rempty(empty),
    .f_rrst_n(rn),
    .o_rst_n(rn)
  );
endmodule
"""


def test_fifo_pipe_and_reset_relay():
    spec = {"fifo_pipes": [{"inst": "host__qkd_hr_f", "prefix": "f_", "side": "read",
                            "precompute": {"net": "bad"}, "quiet": ["_1_"]}],
            "reset_relays": [{"inst": "host__qkd_hr_f", "port": "o_rst_n", "stages": 3}]}
    out, rec = ps.generate_text(FPPARENT, {"qkd_hr_f": FPWRAP}, spec)
    assert ".f_rd(kvhw_fpr_f_rd)" in out and ".f_rempty(kvhw_fpr_f_rempty)" in out
    assert "assign bad = kvhw_fpr_f_pre_q;" in out and "module kvhw_pre_f (" in out
    assert "assign _1_ = kvhw_fpr_f_all_empty  && _2_;" in out
    assert ".o_rst_n(kvhw_rr_rn_raw)" in out
    assert "negedge kvhw_rr_rn_s_u_qm" in out and "negedge rn)" not in out
    assert [r["kind"] for r in rec["rows"]] == ["fifo_pipe", "reset_relay"]


def test_fifo_pipe_fail_closed():
    spec = {"fifo_pipes": [{"inst": "host__qkd_hr_f", "prefix": "f_", "side": "read", "quiet": ["_9_"]}]}
    with pytest.raises(ps.GenError, match="quiet _9_"):
        ps.generate_text(FPPARENT, {"qkd_hr_f": FPWRAP}, spec)


CDC = """module qkd_hr_c (ck, u_rx__rd, u_rx__rdata, u_rx__rempty, u_rx__wdata, u_rx__wr);
    input  wire ck;
    input  wire [0:0] u_rx__rd;
    output wire [7:0] u_rx__rdata;
    output wire [0:0] u_rx__rempty;
    input  wire [7:0] u_rx__wdata;
    input  wire [0:0] u_rx__wr;
endmodule
"""
CDC_PARENT = """module top (ck_a, i);
  wire e, pop, wrq;
  wire [7:0] head;
  reg irv;
  always @(posedge ck_a) irv <= 1'h0;
  qkd_hr_c host__qkd_hr_c (
    .ck(ck_a),
    .u_rx__rd(pop),
    .u_rx__rdata(head),
    .u_rx__rempty(e),
    .u_rx__wdata(8'd0),
    .u_rx__wr(irv)
  );
  assign pop = !e;
endmodule
"""


def test_core_bypass_dead():
    out, rows = ps.core_bypass(CDC_PARENT, {"qkd_hr_c": CDC}.__getitem__, [{"inst": "host__qkd_hr_c", "dead": ["u_rx__"]}])
    assert "assign e = 1'b1;" in out and "assign head = {8{1'b0}};" in out
    assert "`ifdef KVHW_WIRE\n      pop\n`else\n      1'b0\n`endif" in out
    assert rows[0]["cycles"] == 0


def test_core_bypass_refuses_a_live_write_enable():
    live = CDC_PARENT.replace("irv <= 1'h0;", "irv <= i;")
    with pytest.raises(ps.GenError, match="not constant 0"):
        ps.core_bypass(live, {"qkd_hr_c": CDC}.__getitem__, [{"inst": "host__qkd_hr_c", "dead": ["u_rx__"]}])


def test_net_reset_relay_moves_every_load_and_fails_closed():
    net = "\\u_x.reset_pipe [1]"
    src = ("module m (input wire clk);\n  reg [1:0] \\u_x.reset_pipe ;\n  wire y;\n"
           "  always @(posedge clk, negedge \\u_x.reset_pipe [1])\n    if (!\\u_x.reset_pipe [1]) \\g_mu.u_rank.g_mu.u_qm.q  <= 1'h0;\n"
           "    else \\g_mu.u_rank.g_mu.u_qm.q  <= 1'h1;\n  assign y = \\u_x.reset_pipe [1];\nendmodule\n")
    out, rows = ps.net_reset_relays(src, [dict(net=net, clk="clk", stages=3)])
    assert rows[0]["loads"] == 3 and rows[0]["leaves"] == ["comb", "s_u_qm"]
    # only the tree root still reads the synchroniser net
    assert [l for l in out.splitlines() if "u_x.reset_pipe [1]" in l and "u_kvhw_nr0_m0" not in l and "reset tree" not in l] == []
    with pytest.raises(ps.GenError):
        ps.net_reset_relays(src, [dict(net="\\nope.reset_pipe [1]", clk="clk", stages=3)])
    with pytest.raises(ps.GenError):
        ps.net_reset_relays(src, [dict(net=net, clk="clk", stages=1)])


# ---- KV-RTL 12-08: channels and longer FIFO chains --------------------------------------------------------------------
CHWRAP = """module qkd_hr_c (ck, rn, o_v, o_d, o_cr);
    input  wire ck;
    input  wire [0:0] rn;
    output wire [0:0] o_v;
    output wire [7:0] o_d;
    input  wire [0:0] o_cr;
endmodule
"""
CHPARENT = """module top (ck_a, rn, x);
  wire _1_;
  wire v;
  wire [7:0] d;
  wire cr;
  assign _1_ = ! v;
  qkd_hr_c host__qkd_hr_c (
    .ck(ck_a),
    .o_cr(cr),
    .o_d(d),
    .o_v(v),
    .rn(rn)
  );
endmodule
"""


def _ch(**kw):
    c = dict(name="a", inst="host__qkd_hr_c", side="out", v="o_v", d=["o_d"], cr="o_cr", rst="rn", stages=2,
             quiet=[dict(assign="_1_", net="v")])
    c.update(kw)
    return {"channels": [c]}


def test_channel_out():
    out, rec = ps.generate_text(CHPARENT, {"qkd_hr_c": CHWRAP}, _ch())
    assert ".o_v(kvhw_ch_a__o_v)" in out and ".o_cr(kvhw_ch_a__o_cr)" in out
    assert (".v(kvhw_ch_a__o_v), .d({kvhw_ch_a__o_d}), .qv(v), .q({d})" in out)
    assert "u_kvhw_ch_a_c (.clk(ck_a), .rst_n(rn ), .p(cr), .q(kvhw_ch_a__o_cr)" in out
    assert "assign _1_ = ! (v|| kvhw_ch_a_busy);" in out and "module kvhw_vp" in out
    assert rec["declared_cycles"] == {"host__qkd_hr_c.o_v": 2}


@pytest.mark.parametrize("kw,why", [
    (dict(side="in"), "not an input"),
    (dict(stages=0), "stages >= 1"),
    (dict(v="o_d"), "one bit"),
    (dict(rst="o_v"), "no reset"),
    (dict(cr="nope"), "missing"),
])
def test_channel_fail_closed(kw, why):
    with pytest.raises(ps.GenError, match=why):
        ps.generate_text(CHPARENT, {"qkd_hr_c": CHWRAP}, _ch(**kw))


@pytest.mark.skipif(not (HUB / "parent_stations_spec_kvrtl.json").exists(), reason="hub_Wi parent not in this checkout's cone")
def test_hubwi_kvrtl_spec_generates_and_default_unchanged():
    load = lambda m: (HUB / "wrappers_s" / m / f"{m}.sv").read_text()
    src = (HUB / "parent_src.sv").read_text()
    base = json.loads((HUB / "parent_stations_spec.json").read_text())
    assert ps.generate_text(src, load, base)[0] == (HUB / "parent.sv").read_text()
    opt = json.loads((HUB / "parent_stations_spec_kvrtl.json").read_text())
    out, rec = ps.generate_text(src, load, opt)
    kinds = [r["kind"] for r in rec["rows"]]
    assert kinds.count("channel") == 13 and kinds.count("fifo_pipe") == 4
    assert "u_kvhw_fpr_hx_a3" in out and "u_kvhw_fpw_ox_s1" in out


def test_reset_relay_chain_is_private_per_leaf_and_aligns_every_branch():
    """chain N: each leaf gets N flops of its own after the shared mid flops; every root-to-leaf path has stages + N flops."""
    if not (HUB / "parent_src.sv").exists():
        pytest.skip("hub_Wi parent not in this checkout's cone")
    D, spec = HUB, json.loads((HUB / "parent_stations_spec.json").read_text())
    out, rec = ps.generate((D / "parent_src.sv").read_text(), D / "wrappers_s", spec)
    cells = dict(re.findall(r"kvhw_rflop u_\S+ \(\.clk\(\w+\), \.arst_n\((\w+)\), \.d\(\1\), \.q\((\w+)\)\);", out))
    parent = {q: d for d, q in re.findall(r"kvhw_rflop u_\S+ \(\.clk\(\w+\), \.arst_n\(\w+\), \.d\((\w+)\), \.q\((\w+)\)\);", out)}
    relays = [r for r in rec["rows"] if r["kind"] == "reset_relay"]
    assert len(relays) == 4 and cells
    for r in relays:
        t = f"kvhw_rr_{r['net']}"
        ends = [r["net"] if g == "port" else f"{t}_{g}" for g in r["leaves"]]
        mids = []
        for q in ends:
            n, path = q, []
            while n != f"{t}_raw":
                path.append(n)
                n = parent[n]
            assert len(path) == r["release_cycles"] == r["stages"] + r.get("chain", 0)
            mids += path[1:1 + r.get("chain", 0)]
        assert len(mids) == len(set(mids))
    follow = [r for r in rec["rows"] if r["kind"] == "follow"]
    assert follow and follow[0]["cycles"] == relays[0]["release_cycles"]
    n, q = 0, follow[0]["net"]
    while q in parent:
        n, q = n + 1, parent[q]
    assert q.endswith("_raw") and n == relays[0]["release_cycles"]
