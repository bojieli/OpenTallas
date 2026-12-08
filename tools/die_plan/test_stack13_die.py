import die_pg_stack13 as PG
import die_stack13_grt as G

COMBO = """read_lef /x/asap7_tech_1x_201209.lef
source /work/grt/tracks.tcl
set_routing_layers -signal M4-M7 -clock M8-M9
set_global_routing_layer_adjustment M8 0.4
set_global_routing_layer_adjustment M9 0.4
if {[catch {global_route -congestion_iterations 50} e]} { puts $e }
"""


def test_grt_is_thirteen_layers_with_clock_and_reset_on_m12_m13():
    tracks = "".join(f"make_tracks M{i} -x_offset 0.04 -x_pitch 0.08 -y_offset 0.04 -y_pitch 0.08\n" for i in range(1, 10))
    s = G.convert(COMBO, tracks)
    assert "read_lef /s13/stack13.lef" in s and "set_routing_layers -signal M4-M11 -clock M12-M13" in s
    assert "M13" in s and "M14" not in s
    assert "set_global_routing_layer_adjustment M8 0\n" in s and "setSigType CLOCK" in s
    assert s.index("setSigType CLOCK") < s.index("global_route -congestion")
    assert "M14" not in G.AFTER_PG and "-clock M12-M13" in G.AFTER_PG


def test_pg_contacts_sit_on_the_m12_rows_of_the_net():
    rows = PG.m14_rows(100000, PG.DEFAULTS["w12"])
    pin = (1000, 0, 1288, 50000)
    got, why = PG.contacts13(pin, "VDD", 0, 50000, rows)
    assert got and all(x == 1144 and (y - 2160) % 8640 == 0 and 4411 <= y <= 50000 - 4411 for x, y in got)
    blocked, why = PG.contacts13(pin, "VDD", 0, 50000, rows, metal=[(0, 0, 5000, 100000)])
    assert not blocked and why["block_metal"] == len(got)
    assert PG.PAD_LAYERS[-1] == "M11" and PG.ONE_VIAS[-1] == "VIAM11_M12"


def test_name_map_is_accepted_in_either_direction():
    blk = {"cbf_q00_s2": {}, "glue": {}}
    right = {"qfd_qc_cb_f_q00": "cbf_q00_s2", "qfd_qc_glue_part": "glue"}
    assert PG.master_names(right, blk) == right
    assert PG.master_names({v: k for k, v in right.items()}, blk) == right
