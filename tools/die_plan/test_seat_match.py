import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import seat_match as SM  # noqa: E402
import strap_bank_seats as SB  # noqa: E402
from type_relay_seat_io import style_of  # noqa: E402

TEXT = """module t_part (input wire clk);
  wire [7:0] x_fw_i_q;
  ot_dp_dly #(.W(8), .D(3)) u_lpad_x_fw_i (.clk(clk), .d(x_fw_i), .q(x_fw_i_q));
  ot_dp_dly #(.W(8), .D(4)) u_r8b_strap_a_f (.clk(clk), .d(x_fw_i_q[7:0]), .q(aq));
  ot_dp_dly_cnt #(.W(8), .DMAX(3)) u_r8b_strap_a (.clk(clk), .strap_cnt(s), .d(aq), .q(ao));
  other_leaf u_leaf (.clk(clk));
endmodule
"""


def _v(keys, **kw):
    return SM.judge(keys if isinstance(keys, dict) else {k: [1.0, 2.0] for k in keys}, TEXT, **kw)


def test_verdicts():
    v = _v(["u_lpad_x_fw_i.r[1][7]", "u_lpad_x_fw_i.q[0]", "u_lpad_x_fw_i.r[2][0]", "u_lpad_x_fw_i.q[8]", "u_pd5_x_fw_i_3.q",
            "u_leaf/u.q[0]", "u_r8b_strap_a.q[1]", "u_r8b_strap_a/r[2][1]", "u_r8b_strap_a/r[3][1]"])
    assert [v[k] for k in v] == ["OK", "OK", "DEAD-REG", "DEAD-REG", "DEAD-INST", "UNKNOWN", "OK-CNT", "OK", "DEAD-REG"]


def test_station_buses_and_conflict():
    v = _v(["u_ist_b_0/q[1]", "u_ist_b_2/q[1]"], ist_buses={"b": 2})
    assert list(v.values()) == ["UNKNOWN", "DEAD-INST"]
    v = _v({"u_lpad_x_fw_i.q[1]": [1, 2], "u_lpad_x_fw_i/q[1]": [1, 2], "u_lpad_x_fw_i.q[2]": [1, 2], "u_lpad_x_fw_i/q[2]": [9, 2]})
    assert list(v.values()) == ["OK", "OK", "CONFLICT", "CONFLICT"]


def test_hint_names_the_bank():
    assert SM.hint(["u_pd5_x_fw_i_3.q"], TEXT) == {"x_fw_i": ["u_r8b_strap_a_f"]}


def test_prune_drops_dead_only_and_keeps_byte_style(tmp_path):
    plan = {"partition_types": {"t": {"relay_sites": {"u_lpad_x_fw_i.q[0]": [1, 2], "u_pd5_x_fw_i_3.q": [3, 4], "u_leaf/u.q": [5, 6]}}}}
    p, out, led = tmp_path / "p.json", tmp_path / "o.json", tmp_path / "l.json"
    p.write_text(json.dumps(plan, indent=1) + "\n")
    (tmp_path / "rtl").mkdir()
    (tmp_path / "rtl" / "t_part.sv").write_text(TEXT)
    assert SM.main(["prune", str(p), str(tmp_path / "rtl"), str(out), str(led)]) == 0
    assert sorted(json.loads(out.read_text())["partition_types"]["t"]["relay_sites"]) == ["u_leaf/u.q", "u_lpad_x_fw_i.q[0]"]
    assert out.read_text() == json.dumps(json.loads(out.read_text()), indent=1) + "\n"
    assert json.loads(led.read_text())["dropped"]["t"]["u_pd5_x_fw_i_3.q"] == {"verdict": "DEAD-INST", "site": [3, 4]}


def test_prune_runs_as_an_isolated_script(tmp_path):
    """`python3 -I tools/die_plan/seat_match.py prune ...` (the fleet's form) from another cwd: -I implies -P, so the script dir is not on
    sys.path; prune's lazy type_relay_seat_io import must still resolve (KV-HUBC 12-16: ModuleNotFoundError on the hub_C prune)"""
    plan = {"partition_types": {"t": {"relay_sites": {"u_lpad_x_fw_i.q[0]": [1, 2], "u_pd5_x_fw_i_3.q": [3, 4]}}}}
    p, out, led = tmp_path / "p.json", tmp_path / "o.json", tmp_path / "l.json"
    p.write_text(json.dumps(plan, indent=1) + "\n")
    (tmp_path / "rtl").mkdir()
    (tmp_path / "rtl" / "t_part.sv").write_text(TEXT)
    r = subprocess.run([sys.executable, "-I", str(HERE / "seat_match.py"), "prune", str(p), str(tmp_path / "rtl"), str(out), str(led)],
                       cwd=str(tmp_path), capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert sorted(json.loads(out.read_text())["partition_types"]["t"]["relay_sites"]) == ["u_lpad_x_fw_i.q[0]"]


def test_kit_lines(tmp_path):
    (tmp_path / "rtl").mkdir()
    (tmp_path / "rtl" / "t_bound.sv").write_text(TEXT)
    (tmp_path / "istations.tcl").write_text("rs_place_all {{u_lpad_x_fw_i.q[0]} {1.0 2.0} {u_pd5_x_fw_i_3.q} {3.0 4.0}}\n")
    ln = SM.kit_lines(tmp_path)
    assert len(ln) == 1 and "SEAT-MISS WARN 1 of 2" in ln[0] and "u_r8b_strap_a_f" in ln[0]
    (tmp_path / "istations.tcl").write_text("rs_place_all {{u_lpad_x_fw_i.q[0]} {1.0 2.0}}\n")
    assert SM.kit_lines(tmp_path) == []


def test_bank_keys_and_path():
    assert SB.split_key("u_r8b_strap_a_f.r[2][5]") == ("u_r8b_strap_a", True, "r", 2, 5)
    assert SB.split_key("u_r8b_strap_a_f.q[5]") == ("u_r8b_strap_a", True, "q", None, 5)
    assert SB.split_key("u_r8b_strap_a/r[2][5]") == ("u_r8b_strap_a", False, "r", 2, 5)
    assert SB.split_key("u_lpad_x.q[5]") is None
    p = SB.lay([(0.0, 0.0), (400.0, 0.0)], 3, 2, 40.0)
    assert [a[0] for a in p] == [120.0, 240.0, 360.0, 380.0, 400.0]
    assert SB.lay([(5.0, 5.0)], 2, 2) == [(5.0, 5.0)] * 4
    assert SB.lay([(0.0, 0.0), (100.0, 0.0), (100.0, 100.0)], 3, 0) == [(50.0, 0.0), (100.0, 0.0), (100.0, 50.0)]


def test_route_goes_around_a_macro():
    die, m = (0.0, 0.0, 100.0, 100.0), (30.0, 10.0, 60.0, 90.0)
    pts = SB.route((10.0, 50.0), (80.0, 40.0), [m], die)
    assert pts[0] == (10.0, 50.0) and pts[-1] == (80.0, 40.0) and any(p[1] == 10.0 for p in pts)
    assert sum(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in zip(pts, pts[1:])) == 140.0
    assert SB.route((10.0, 50.0), (80.0, 40.0), [(30.0, -1.0, 60.0, 101.0)], die) is None
    assert SB.outside((31.0, 50.0), [m], die) == (30.0, 50.0)


def test_style_round_trip():
    for txt in ('{"a":1}\n', '{"a": 1}', '{\n "a": 1\n}\n'):
        assert style_of(txt.encode())(json.loads(txt)) == txt


def test_emitter_on_small_dump(tmp_path):
    """launch flop -> f chain (3) -> count bank (2) -> sink flop; seats run launch -> sink and the dead u_pd rows are dropped with their reach"""
    cells = [("1", "S", "u_lpad_x_fw_i.q[0]$_DFF_P_", 10), ("2", "S", "u_bound.u_r8b_strap_a_f.r[0][0]$_DFF_P_", 50), ("3", "S", "u_bound.u_r8b_strap_a_f.q[0]$_DFF_P_", 60),
             ("4", "S", "u_bound.u_r8b_strap_a/r[0][0]$_DFF_P_", 70), ("5", "S", "u_bound.u_r8b_strap_a/r[1][0]$_DFF_P_", 80), ("6", "S", "snk$_DFF_P_", 310)]

    class D:
        die = (0.0, 0.0, 400.0, 400.0)
        pin_by_k = {}
        def __init__(self, path):
            self.cells = {c: (k, "DFF", x - 0.1, 99.9, x + 0.1, 100.1, nm) for c, k, nm, x in cells}
            chain = [c[0] for c in cells]
            self.nets = [("s", ("i", a, False), [("i", b, False)]) for a, b in zip(chain, chain[1:])]
            self.drives = {a: [i] for i, a in enumerate(chain[:-1])}
            self.cell_in = {b: [(i, False)] for i, b in enumerate(chain[1:])}
            self.nets[3] = ("s", ("i", "4", False), [("i", "5", False), ("i", "6", False)])      # the mux may take r[0]
    (tmp_path / "tools" / "autopilot").mkdir(parents=True)
    import types
    G = types.ModuleType("geom_rules")
    G.Design, G.ctr = D, lambda c: ((c[2] + c[4]) / 2, (c[3] + c[5]) / 2)
    old = sys.modules.get("geom_rules")
    sys.modules["geom_rules"] = G
    try:
        base = tmp_path / "p.json"
        base.write_text(json.dumps({"partition_types": {"t": {"relay_sites": {"u_pd5_x_fw_i_0.q": [1, 2], "u_lpad_x_fw_i.q[0]": [10, 100]}}}}))
        (tmp_path / "rtl").mkdir()
        (tmp_path / "rtl" / "t_part.sv").write_text(TEXT)
        assert SB.main([str(tmp_path), "x", str(base), "t", str(tmp_path / "o.json"), str(tmp_path / "r.json"),
                        "--bound-rtl", str(tmp_path / "rtl"), "--drop"]) == 0
    finally:
        if old is None:
            sys.modules.pop("geom_rules", None)
        else:
            sys.modules["geom_rules"] = old
    rs = json.loads((tmp_path / "o.json").read_text())["partition_types"]["t"]["relay_sites"]
    rep = json.loads((tmp_path / "r.json").read_text())
    assert "u_pd5_x_fw_i_0.q" not in rs and rs["u_lpad_x_fw_i.q[0]"] == [10, 100]
    assert rs["u_r8b_strap_a/r[1][0]"][0] == 310.0 and rs["u_r8b_strap_a/r[0][0]"][0] >= 270.0
    assert rep["banks"]["u_r8b_strap_a"]["hop_um"] <= 130.5 and rep["banks"]["u_r8b_strap_a"]["placed_hop_um"] == 240.0
    assert rep["dropped"]["x_fw_i"]["rows"] == 1 and rep["dropped"]["x_fw_i"]["new_hop_um"] <= 130.5


def test_findings_warn_only(tmp_path):
    (tmp_path / "t_part.sv").write_text(TEXT)
    plan = {"partition_types": {"t": {"relay_sites": {"u_pd5_x_fw_i_3.q": [3, 4], "u_lpad_x_fw_i.q[0]": [1, 2]}}}}
    ln = SM.findings(plan, tmp_path, {"partition_types": {"t": {"relay_sites": {}}}})
    assert len(ln) == 1 and ln[0].startswith("WARN SEATMATCH t: 1 of 2") and "1 NEW" in ln[0] and "u_r8b_strap_a_f" in ln[0]
    plan["partition_types"]["t"]["relay_sites"].pop("u_pd5_x_fw_i_3.q")
    assert SM.findings(plan, tmp_path) == []


def test_kit_lines_unknown_is_failing(tmp_path):
    (tmp_path / "rtl").mkdir()
    (tmp_path / "rtl" / "t_bound.sv").write_text(TEXT)
    (tmp_path / "istations.tcl").write_text("rs_place_all {{u_leaf/u.q[0]} {1.0 2.0}}\n")
    assert SM.judge({"u_leaf/u.q[0]": [1, 2]}, TEXT) == {"u_leaf/u.q[0]": "UNKNOWN"}
    assert "UNKNOWN" in SM.FAILING and "UNKNOWN" not in SM.DEAD          # prune keeps DEAD only
    out = SM.kit_lines(tmp_path)
    assert out and "1 UNKNOWN key(s) not judged" in out[0]
    (tmp_path / "istations.tcl").write_text("rs_place_all {{u_lpad_x_fw_i.q[0]} {1.0 2.0}}\n")
    assert SM.kit_lines(tmp_path) == []                                 # clean control


def test_child_module_resolves_unknown():
    mods = {"child": "module child (input clk);\n  reg [3:0] b;\n  gc u_in (.clk(clk));\nendmodule\n", "gc": "module gc (input clk);\n  reg q;\nendmodule\n"}
    t = "module top (input clk);\n  child u_c (.clk(clk));\n  hardmac u_h (.clk(clk));\nendmodule\n"
    v = SM.judge({"u_c.b[0]": [1, 2], "u_c/u_in.q": [1, 2], "u_c.nope[0]": [1, 2], "u_h.x[0]": [1, 2]}, t, modules=mods)
    assert v == {"u_c.b[0]": "OK", "u_c/u_in.q": "OK", "u_c.nope[0]": "UNKNOWN", "u_h.x[0]": "UNKNOWN"}      # unresolved / black box stays UNKNOWN (fails)


def _bind_tree(tmp_path):
    """a bind OUT whose rtl/ holds only the emitted wrapper (as bind.py writes it) and whose children live in the source tree"""
    base, out = tmp_path / "tree", tmp_path / "tree" / "_postbind" / "out"
    (base / "rtl" / "lib").mkdir(parents=True)
    (base / "rtl" / "alt").mkdir()
    (base / "physical" / "die").mkdir(parents=True)
    (out / "rtl").mkdir(parents=True)
    (base / "rtl" / "lib" / "child.sv").write_text("module child (input clk);\n  reg [3:0] b;\n  gc u_in (.clk(clk));\n  hm u_hm (.clk(clk));\nendmodule\n")
    (base / "rtl" / "lib" / "gc.sv").write_text("module gc (input clk);\n  reg q;\nendmodule\n")          # not in bind.f: rtl_roots index
    (base / "rtl" / "lib" / "hm.sv").write_text("module hm (input clk);\n  reg z;\nendmodule\n")          # a plan hard core of type t
    for d in ("lib", "alt"):                                                                              # two definitions, none preferred
        (base / "rtl" / d / f"amb_{d}.sv").write_text("module amb (input clk);\n  reg a;\nendmodule\n")
    (base / "physical" / "die" / "asbuilt.json").write_text(json.dumps({"rtl_roots": ["rtl"], "files": []}))
    (out / "bind.f").write_text(f"{base}/rtl/lib/child.sv\n")
    (out / "provenance_bind.json").write_text(json.dumps({"provenance": {"manifest": "physical/die/asbuilt.json"}}))
    top = "module t_part (input clk);\n  child u_c (.clk(clk));\n  amb u_a (.clk(clk));\n  hm u_h (.clk(clk));\nendmodule\n"
    (out / "rtl" / "t_part.sv").write_text(top)
    (out / "rtl" / "s_part.sv").write_text(top.replace("t_part", "s_part"))
    keys = {"u_c.b[0]": [1, 2], "u_c/u_in.q": [1, 2], "u_c.nope[0]": [1, 2], "u_a.a": [1, 2], "u_h.z": [1, 2], "u_c.u_hm.z": [1, 2],
            "u_gone.q[0]": [1, 2]}
    plan = {"partition_types": {"t": {"relay_sites": dict(keys), "hard_cores": [{"module": "hm", "inst": "h", "lef": "v/hm/hm.lef"}]},
                                "s": {"relay_sites": dict(keys)}}}
    return out, plan


def test_bind_out_children_come_from_the_kit_closure(tmp_path):
    """C-SEATMATCH-SRC (SEATUNK 11-28): KV D 5bee 104,398 UNKNOWN keys were keys into child modules the bind never emits into OUT/rtl"""
    out, plan = _bind_tree(tmp_path)
    old = SM.scan(plan, out / "rtl", modules=SM.module_index(out / "rtl"))      # the pre-fix read: OUT/rtl only
    assert old["t"]["keys"]["u_c.b[0]"] == "UNKNOWN" and old["t"]["keys"]["u_c/u_in.q"] == "UNKNOWN"
    r = SM.scan(plan, out / "rtl")                                               # default: source_modules(OUT)
    assert r["t"]["keys"] == {"u_c.b[0]": "OK", "u_c/u_in.q": "OK",          # bind.f child, rtl_roots grandchild
                              "u_c.nope[0]": "UNKNOWN",                      # a name the child does not hold: never a pass, never DEAD
                              "u_a.a": "UNKNOWN",                            # two definitions, none preferred: not judged
                              "u_h.z": "UNKNOWN", "u_c.u_hm.z": "UNKNOWN",   # hm is a hard core of t: a black box in its kit
                              "u_gone.q[0]": "DEAD-INST"}                    # DEAD verdicts unchanged
    assert r["s"]["keys"]["u_c.u_hm.z"] == r["s"]["keys"]["u_h.z"] == "OK"                                # hm is soft in type s: its kit carries the RTL
    for tn in ("t", "s"):                                                      # only UNKNOWN can turn into OK; DEAD / CONFLICT never move
        assert all(old[tn]["keys"][k] == v for k, v in r[tn]["keys"].items() if v != "OK")
    ln = SM.findings(plan, out / "rtl")
    assert any(l.startswith("WARN SEATMATCH-UNKNOWN t: 4 of 7") for l in ln) and any(l.startswith("WARN SEATMATCH-UNKNOWN s: 2 of 7") for l in ln)


def test_bind_out_preferred_definition_wins(tmp_path):
    out, plan = _bind_tree(tmp_path)
    (out / "bind.f").write_text((out / "bind.f").read_text() + f"{tmp_path}/tree/rtl/alt/amb_alt.sv\n")
    assert SM.scan(plan, out / "rtl")["t"]["keys"]["u_a.a"] == "OK"
    m = SM.source_modules(out)
    m.get("amb")
    assert m.picked["amb"].endswith("rtl/alt/amb_alt.sv")


def test_bare_rtl_dir_keeps_own_modules_only(tmp_path):
    out, plan = _bind_tree(tmp_path)
    (out / "bind.f").unlink()
    assert SM.source_modules(out) is None
    assert SM.scan(plan, out / "rtl")["t"]["keys"]["u_c.b[0]"] == "UNKNOWN"     # nothing to resolve the child with: stays UNKNOWN


def test_relay_split_clone_names_drop_the_bound_prefix(tmp_path):
    """C-SEATMATCH-CLONE-UBOUND: relay_split clones are named u_bound.<flop>__rs<n> (kit flop names); relay_sites keys are not"""
    text = "module t_part (input clk);\n  ot_rst_pipe u_rr (.clk(clk));\nendmodule\nmodule ot_rst_pipe (input clk);\n  reg [5:0] rst_n;\nendmodule\n"
    row = {"flop": "u_bound.u_rr.rst_n[4]", "clones": [{"name": "u_bound.u_rr.rst_n[4]__rs0", "sinks": ["a"]}, {"name": "u_bound.u_rr.rst_n[4]__rs1", "sinks": ["b"]}]}
    t = {"relay_sites": {"u_rr.rst_n[4]__rs0": [1, 2], "u_rr.rst_n[4]__rs1": [3, 4], "u_rr.rst_n[4]__rs2": [5, 6]}, "relay_split": [row]}
    assert SM.plan_clones(t) == {"u_rr.rst_n[4]__rs0", "u_rr.rst_n[4]__rs1"}
    v = SM.judge(t["relay_sites"], text, modules={m.group(1): m.group(2) for m in SM.MODULE.finditer(text)}, clones=SM.plan_clones(t))
    assert v == {"u_rr.rst_n[4]__rs0": "OK-CLONE", "u_rr.rst_n[4]__rs1": "OK-CLONE", "u_rr.rst_n[4]__rs2": "UNKNOWN"}     # no row makes __rs2: never a pass
    assert SM.clone_key("u_bound/x.q__rs0") == "x.q__rs0" and SM.clone_key("u_boundx.q__rs0") == "u_boundx.q__rs0"
    (tmp_path / "rtl").mkdir()
    (tmp_path / "rtl" / "t_bound.sv").write_text(text)
    (tmp_path / "istations.tcl").write_text("rs_split_all [list {{u_bound.u_rr.rst_n[4]} {{{u_bound.u_rr.rst_n[4]__rs0} {{a}}} {{u_bound.u_rr.rst_n[4]__rs1} {{b}}}}}]\n"
                                            "rs_place_all [dict create {u_rr.rst_n[4]__rs0} {1 2} {u_rr.rst_n[4]__rs1} {3 4}]\n")
    assert SM.kit_clones(tmp_path) == {"u_rr.rst_n[4]__rs0", "u_rr.rst_n[4]__rs1"}
    assert SM.kit_lines(tmp_path) == []                                       # the kit seat_miss read passes


# C-RELAY-SEAT-KEYMISS lint false positive (S81 serdes t3 / t15, 11-29): a key that ends at the output port of an ot_pl_pad instance
# (u_core.u_dec.u_face_q_d.q, rs_rank_line seat) is a register of the kit RTL, not an unjudgeable key.
def test_pad_primitive_port_key_is_ok():
    top = "module top (input wire ck);\n  ot_s81_kp4_dec_x u_dec (.ck(ck));\nendmodule\n"
    dec = ("module ot_s81_kp4_dec_x (input wire ck);\n"
           "    ot_pl_pad #(.W(((511) - (0) + 1)), .N(1)) u_face_q_d (.ck(ck_out), .d(face_q_d), .q(q_d));   // region out, t = 6\n"
           "    ot_pl_pad #(.W(1), .N(1)) u_face_q_v (.ck(ck_out), .d(face_q_v), .q(q_v));\nendmodule\n")
    mods = {"ot_s81_kp4_dec_x": dec, "top": top}
    keys = {"u_dec.u_face_q_d.q": [1.0, 2.0], "u_dec.u_face_q_d.q[7]": [1.0, 2.0], "u_dec.u_face_q_v.q": [1.0, 2.0],
            "u_dec.u_face_q_d.nonport": [1.0, 2.0], "u_dec.u_no_such_pad.q": [1.0, 2.0]}
    got = SM.judge(keys, top, modules=mods)
    assert got["u_dec.u_face_q_d.q"] == "OK" and got["u_dec.u_face_q_d.q[7]"] == "OK" and got["u_dec.u_face_q_v.q"] == "OK", got
    assert got["u_dec.u_face_q_d.nonport"] == "UNKNOWN", got        # a name that is not a pad port still fails (not judged)
    assert got["u_dec.u_no_such_pad.q"] == "UNKNOWN", got           # a missing instance is never OK


def test_instance_with_a_ternary_parameter_is_found():
    # ot_s81_rck_dec #(.MUT((MUT >= 1 && MUT <= 4) ? MUT : 0)) u_dec: parentheses nested two deep in the parameter list
    text = ("module m (input wire clk);\n"
            "  ot_s81_rck_dec #(.MUT((MUT >= 1 && MUT <= 4) ? MUT : 0)) u_dec (.clk(clk));\n"
            "endmodule\n")
    assert SM.bound_instances(text).get("u_dec") == ("ot_s81_rck_dec", {"MUT": None}) or "u_dec" in SM.bound_instances(text)


CHILD_ATTR = """module t_part (input wire clk);
  ot_coll_lcal_rx u_rx (.clk(clk));
endmodule
(* keep_hierarchy = 1 *) module ot_coll_rep_reg #(parameter integer W = 1) (input wire clk, input wire [W-1:0] d, output reg [W-1:0] q);
  always @(posedge clk) q <= d;
endmodule
module ot_coll_dly1 (input wire clk, input wire d, output wire q);
  generate if (1) begin : g_sr
    reg [3:0] sr;
    always @(posedge clk) sr <= {sr, d};
  end endgenerate
endmodule
module ot_coll_lcal_rx (input wire clk);
  ot_coll_rep_reg #(.W(2)) u_gs (.clk(clk), .d(a), .q(b));
`ifdef MUT
  ot_coll_dly1 u_e
`else
  ot_coll_dly1 u_e
`endif (.clk(clk), .d(a), .q(c));
endmodule
"""


def test_attribute_module_ifdef_split_instance_and_genblk_are_judged():
    # C-SEATMATCH-ATTR / -IFDEF / -GENBLK: QC coll_core 1,925 UNKNOWN keys (kit seat_miss FAIL on rt/current)
    mods = {m.group(1): m.group(2) for m in SM.MODULE.finditer(CHILD_ATTR)}
    assert "ot_coll_rep_reg" in mods and "ot_coll_lcal_rx" in mods
    top = SM.bound_instances(CHILD_ATTR.split("endmodule")[0] + "endmodule")
    assert top["u_rx"][0] == "ot_coll_lcal_rx"
    assert SM.bound_instances(mods["ot_coll_lcal_rx"])["u_e"][0] == "ot_coll_dly1"
    assert SM.child_ok("ot_coll_lcal_rx", "u_gs.q[0]", mods) is True
    assert SM.child_ok("ot_coll_lcal_rx", "u_e.genblk1.g_sr.sr[3]", mods) is True
    assert SM.child_ok("ot_coll_lcal_rx", "u_e.g_sr.nothere[3]", mods) is None


def test_seat_in_branch_the_kit_does_not_take_is_not_ok():
    """C-SEATMATCH-DEAD-BRANCH: s_r exists only without the define; a comment naming it does not make it live"""
    body = """ (input wire ck, input wire s);
`ifdef SELREP
    // copies replace s_r
    reg [8:0] s_rc;
`else
    reg s_r;
`endif
"""
    mods = {"leaf": body}
    assert SM.child_ok("leaf", "s_r", mods) is True and SM.child_ok("leaf", "s_rc[0]", mods) == SM.BRANCH
    assert SM.child_ok("leaf", "s_r", mods, macros={"SELREP"}) == SM.BRANCH
    assert SM.child_ok("leaf", "s_rc[0]", mods, macros={"SELREP"}) is True
    top = "module t(input wire clk);\n  leaf u_a (.ck(clk));\nendmodule\n"
    v = SM.judge({"u_a.s_r": [1, 1], "u_a.s_rc[0]": [1, 1]}, top, modules=mods, macros={"SELREP"})
    assert v == {"u_a.s_r": "DEAD-BRANCH", "u_a.s_rc[0]": "OK"} and "DEAD-BRANCH" not in SM.FAILING


def test_register_of_the_bound_module_itself_is_ok():
    text = """module p(input wire clk, input wire [1:0] d);
  reg [1:0] g_src_ab_q;
  reg g_comb;
  always @(posedge clk) g_src_ab_q <= d;
  always @* g_comb = d[0];
endmodule
"""
    v = SM.judge({"g_src_ab_q[0]": [1, 1], "g_src_ab_q[1]": [1, 1], "g_src_ab_q[2]": [1, 1], "g_comb": [1, 1]}, text)
    assert v == {"g_src_ab_q[0]": "OK", "g_src_ab_q[1]": "OK", "g_src_ab_q[2]": "UNKNOWN", "g_comb": "UNKNOWN"}
