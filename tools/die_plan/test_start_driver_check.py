"""start_driver_check.py: every part START input must have exactly one stage driver in the route netlist."""
import json

import start_driver_check as C

DOC = dict(stages=[dict(id="s0", region="st:h", parent=None, root=True),
                   dict(id="s0_y1", region="st:h@y1_s0", parent="st:h", root=False,
                        reset_relays=[dict(id="s0_y1_rr1")])],
           die_outputs=[dict(dst_part="pa", stage="s0_y1", net="pst_pa"), dict(dst_part="pb", stage="s0", net="pst_pb")])

GOOD = """module s81_route (rst_n);
  input rst_n;
  wire landing_pst_pa;
  s81p_a pa (.arst_n(rst_n), .rst_o_0(rstw_pa_rst_o_0), .cland_tstart_in(landing_pst_pa), .bus_i(w_x));
  s81p_b pb (.arst_n(rstw_pa_rst_o_0), .cland_tstart_in(landing_pst_pb), .bus_o(w_x));
  ot_reset_relay_route u_rstw_rl_pb_1 (.d(rstw_pa_rst_o_0), .q(rstw_rl_pb_1));
  ot_landing_start_route_80s u_st_s0 (.rst_i(rstw_pa_rst_o_0), .start_o(landing_pst_pb));
  ot_landing_start_route_80s u_st_s0_y1 (.rst_i(landing_rst_u_st_s0_y1), .start_i(landing_pst_pb), .start_o(landing_pst_pa));
  ot_landing_start_route_20s u_st_s0_y1_rr1 (.rst_i(rstw_rl_pb_1), .rst_o(landing_rst_u_st_s0_y1));
endmodule
"""
GUIDE = "landing_pst_pa\n(\n0 0 1 1 M7\n)\nlanding_pst_pb\n(\n0 0 1 1 M7\n0 0 1 1 M8\n)\nrstw_pa_rst_o_0\n(\n0 0 1 1 M12\n)\n" \
        "landing_rst_u_st_s0_y1\n(\n0 0 1 1 M7\n)\nrstw_rl_pb_1\n(\n0 0 1 1 M7\n)\n"


def guides(tmp_path, text=GUIDE):
    p = tmp_path / "g.guide"
    p.write_text(text)
    return C.guide_nets(p)


def test_all_inputs_driven(tmp_path):
    r = C.check(GOOD, DOC, guides=guides(tmp_path), want=["pa", "pb"])
    assert r["verdict"] == "PASS", r["errors"]
    assert r["start_inputs"] == r["start_inputs_with_stage_driver"] == 2 and r["wanted_with_stage_driver"] == 2
    assert r["stage_anchors"] == 3 and r["nets_without_guides"] == 0 and r["provisional_ports_left"] == 0


def test_provisional_port_is_not_a_driver():
    """the kit before the provider: the START pin sits on a die input port"""
    old = GOOD.replace("module s81_route (rst_n);", "module s81_route (rst_n, pst_pa);\n  input pst_pa;") \
              .replace(".cland_tstart_in(landing_pst_pa)", ".cland_tstart_in(pst_pa)")
    r = C.check(old, DOC, want=["pa"])
    assert r["verdict"] == "FAIL" and r["provisional_ports_left"] == 1 and r["wanted_with_stage_driver"] == 0
    assert [x["part"] for x in r["rows"] if not x["ok"]] == ["pa"]


def test_wrong_stage_two_drivers_and_broken_chain():
    swap = GOOD.replace(".start_o(landing_pst_pb));", ".start_o(landing_pst_pa));", 1) \
               .replace(".start_i(landing_pst_pb), .start_o(landing_pst_pa));", ".start_i(landing_pst_pa), .start_o(landing_pst_pb));")
    r = C.check(swap, DOC)                       # each part driven, but by the other part's stage
    assert r["verdict"] == "FAIL" and r["start_inputs_with_stage_driver"] == 0
    two = GOOD.replace(".start_o(landing_pst_pa));", ".start_o(landing_pst_pb));")
    r = C.check(two, DOC)
    assert r["verdict"] == "FAIL" and any("without their one stage driver" in e for e in r["errors"])
    cut = GOOD.replace(".start_i(landing_pst_pb), ", ".start_i(floating), ")
    r = C.check(cut, DOC)
    assert r["verdict"] == "FAIL" and r["chain_errors"] == 1


def test_reset_must_be_driven_and_anchors_must_match_manifest():
    dry = GOOD.replace(".rst_i(rstw_rl_pb_1), ", ".rst_i(nothing_drives_this), ")
    r = C.check(dry, DOC)
    assert r["verdict"] == "FAIL" and r["reset_errors"] == 1
    gone = "\n".join(l for l in GOOD.splitlines() if "u_st_s0_y1_rr1" not in l)
    r = C.check(gone, DOC)
    assert r["verdict"] == "FAIL" and any("no anchor in the netlist" in e for e in r["errors"])
    extra = GOOD.replace("endmodule", "  ot_landing_start_route_80s u_st_ghost (.rst_i(rst_n), .start_i(landing_pst_pb));\nendmodule")
    assert any("not in the manifest" in e for e in C.check(extra, DOC)["errors"])


def test_guides_and_empty_netlist(tmp_path):
    g = guides(tmp_path, GUIDE.replace("landing_pst_pa\n(\n0 0 1 1 M7\n)\n", "landing_pst_pa\n(\n)\n"))
    r = C.check(GOOD, DOC, guides=g)
    assert r["verdict"] == "FAIL" and r["first_without_guides"] == ["landing_pst_pa"]
    none = C.check("module s81_route (rst_n);\nendmodule\n", dict(stages=[], die_outputs=[]))
    assert none["verdict"] == "FAIL"             # nothing checked is never a pass


def test_want_file_forms(tmp_path):
    a = tmp_path / "m.json"
    a.write_text(json.dumps({"pst_pa": ["pa", "t", "cland_tstart_in"]}))
    b = tmp_path / "m.txt"
    b.write_text("pst_pa\npb\n")
    assert C.wanted(a) == ["pa"] and C.wanted(b) == ["pa", "pb"]
