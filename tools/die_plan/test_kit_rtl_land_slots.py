"""DIE-KV-31: gen phys --kit-rtl + --clock-landing emits only the face_guard land_slots.json of the bound RTL's
count-aligned rings, fail-closed against the bound u_cland_* instances.
python3 -m pytest -q tools/die_plan/test_kit_rtl_land_slots.py"""
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402
import gen_rtl  # noqa: E402

RTL = """module t_bound (input clk);
    ot_dp_clk_landing_cas #(.W(524), .DEPTH(4)) u_cland_ft0_i (
        .clk(clk), .d(ft0_i), .q(cland_ft0_i));
    ot_dp_clk_landing_ca #(.W(8), .DEPTH(4)) u_cland_ft1_i (.clk(clk), .d(ft1_i), .q(cland_ft1_i));
    ot_dp_landing_origin_s #(.PADW(1)) u_cland_origin (.clk(clk));
    ot_dp_clk_landing #(.W(3)) u_cland_old (.clk(clk));
endmodule
// GENERATED kit RTL = bound module t_bound
// inside a port-only plan wrapper
module t_part (input clk);
    t_bound u_bound (.clk(clk));
endmodule
"""


class Lands:
    def __init__(self, ls):
        self.ls = ls

    def land_slots(self, tn):
        return self.ls


def spec(d0=4, rings=("ft0_i", "ft1_i"), origin="u_cland_origin"):
    b = {}
    for r in rings:
        b[r] = {"D": d0, "form": "hold_mux"}
        b[f"cland_fstart_in_{r}"] = {"form": "ring_start", "ring": r}
    b["cland_start_in"] = {"form": "origin_start", "origin": origin}
    return {"schema": "land_slots/3", "buses": b}


def run(ls, text=RTL):
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "t_bound.sv"
        f.write_text(text)
        return gen_phys.kit_rtl_land_slots(Lands(ls), "t", [str(f)])


def refused(ls, text=RTL):
    try:
        run(ls, text)
    except gen_rtl.GenError:
        return True
    return False


def test_declared_rings_match_the_bound_rtl():
    got = run(spec())                                  # the default ring form u_cland_old is not a ca ring
    want = spec()
    want["buses"]["cland_start_in"]["origin"] = "u_bound.u_cland_origin"   # synthesized path from the kit top
    assert got == want


def test_depth_mismatch_missing_ring_and_bad_origin_fail_closed():
    assert refused(spec(d0=8))                         # D != bound DEPTH
    assert refused(spec(rings=("ft0_i", "ft1_i", "ft9_i")))   # declared ring the binder did not build
    assert refused(spec(rings=("ft0_i",)))             # bound ring ft1_i not declared
    assert refused(spec(origin="u_nope"))              # origin_start names no origin instance


def test_no_sidecar_entry_with_bound_rings_fails_and_none_without_rings():
    assert refused(None)
    assert run(None, "module t_bound (input clk); endmodule\n") is None


def test_explicit_relay_start_path_and_wrong_type_fail_closed():
    text = RTL.replace("ot_dp_landing_origin_s #(.PADW(1))", "ot_dp_landing_relay")
    got = run(spec(), text)
    assert got["buses"]["cland_start_in"]["origin"] == "u_bound.u_cland_origin"
    assert refused(spec(), text.replace("ot_dp_landing_relay", "ot_dp_landing_relay_fake"))
    assert refused(spec(), text.replace("ot_dp_landing_relay", "ot_dp_landing_origin_wrong"))


def test_relay_copy_instance_paths_are_declared_and_qualified():
    text = RTL.replace("ot_dp_landing_origin_s #(.PADW(1))", "ot_dp_landing_relay")
    text = text.replace("ot_dp_clk_landing #(.W(3))", "ot_dp_landing_relay u_copy (.clk(clk));\n    ot_dp_clk_landing #(.W(3))")
    ls = spec(); ls["buses"]["cland_start_in"]["copies"] = ["u_copy"]
    got = run(ls, text)
    assert got["buses"]["cland_start_in"]["copies"] == ["u_bound.u_copy"]
    assert refused(ls, text.replace("ot_dp_landing_relay u_copy", "unrelated_relay u_copy"))


def test_relay_stage_instance_paths_are_declared_and_qualified():
    text = RTL.replace("ot_dp_landing_origin_s #(.PADW(1))", "ot_dp_landing_relay")
    text = text.replace("ot_dp_clk_landing #(.W(3))", "ot_dp_landing_relay u_stage (.clk(clk));\n    ot_dp_clk_landing #(.W(3))")
    ls = spec(); ls["buses"]["cland_start_in"]["stages"] = ["u_stage"]
    got = run(ls, text)
    assert got["buses"]["cland_start_in"]["stages"] == ["u_bound.u_stage"]
    assert refused(ls, text.replace("ot_dp_landing_relay u_stage", "unrelated_relay u_stage"))


def test_named_hard_ring_keeps_land_slots_and_rejects_missing_master():
    text = RTL.replace("ot_dp_clk_landing_cas #(.W(524), .DEPTH(4))", "sle_cland_w524_s")
    lands = Lands(spec())
    lands.plan = {"partition_types": {"t": {"hard_cores": [{
        "inst": "cl_ft0_i", "physical_inst": "u_bound.u_cland_ft0_i", "module": "sle_cland_w524_s",
        "param_wrap": {"base": "ot_dp_clk_landing_cas", "params": {"W": 524, "DEPTH": 4}}}]}}}
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "bound.sv"; f.write_text(text)
        got = gen_phys.kit_rtl_land_slots(lands, "t", [str(f)])
        assert got["buses"]["ft0_i"]["D"] == 4
        f.write_text(text.replace("sle_cland_w524_s", "wrong_master"))
        try:
            gen_phys.kit_rtl_land_slots(lands, "t", [str(f)])
        except gen_rtl.GenError:
            pass
        else:
            assert False, "a planned hard ring without its actual instance must be refused"


def test_rx_pin_plain_rrelay_origin_accepted_only_without_copies():
    """FACEDECL-GEN (W8b hd_lep0N_w): landing_relay_rx_pin_plain makes the typed origin u_cland_rstart_rx_p0 a bare ot_dp_rrelay;
    gen accepts it as an origin_start origin (as face_guard does), but never with copies/stages (those need typed relays)."""
    text = RTL.replace("ot_dp_landing_origin_s #(.PADW(1)) u_cland_origin (.clk(clk));",
                       "ot_dp_rrelay u_cland_rstart_rx_p0 (.clk(clk), .d(cland_rstart_in), .q(cland_rstart_rx_p0));")
    got = run(spec(origin="u_cland_rstart_rx_p0"), text)
    assert got["buses"]["cland_start_in"]["origin"] == "u_bound.u_cland_rstart_rx_p0"
    ls = spec(origin="u_cland_rstart_rx_p0")
    ls["buses"]["cland_start_in"]["copies"] = ["u_cland_rstart_rx_p0"]
    assert refused(ls, text)
    assert refused(spec(origin="u_cland_rstart_rx_p0"), text.replace("ot_dp_rrelay u_cland", "ot_dp_rrelay_wrong u_cland"))


def test_shared_writer_stage_targets_have_exact_kit_paths():
    text = RTL.replace("ot_dp_landing_origin_s #(.PADW(1))", "ot_dp_landing_relay")
    marker = "ot_dp_clk_landing #(.W(3))"
    text = text.replace(marker, "".join(f"ot_dp_landing_relay {n} (.clk(clk));\n    "
                                        for n in ("stage", "east", "west")) + marker)
    ls = spec()
    ls["buses"]["cland_start_in"].update(stages=["stage"], stage_fanout={"stage": ["east", "west"]})
    got = run(ls, text)
    assert got["buses"]["cland_start_in"]["stage_fanout"] == {"u_bound.stage": ["u_bound.east", "u_bound.west"]}
    assert refused(ls, text.replace("ot_dp_landing_relay west", "unrelated_relay west"))
