"""EOL-RIPSET 12-16: the two-net Lef58EolKeepOut rip-set wrapper reproduces the hand picks of the HEAD-DRC-REPAIR runs from REAL marker records
(fixtures/eol_ripset_marks.json: hd_turn_b, hd_st_n3_turn, ot_s81hd_he_epc), skips what is not its class, freezes clocks, and falls back on DRT-0155.
Local, no OpenROAD.   python3 -m pytest -q tools/die_plan/test_eol_ripset.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import eol_ripset as E  # noqa: E402

FIX = json.load(open(HERE / "fixtures/eol_ripset_marks.json"))

# the nets the hand picks ripped (nets_*.txt of the runs); every one of them was accepted by the gate
HAND = {
    "hd_turn_b": {"u_ft_t_s1/net5236", "u_ft_t_s1/net8366"},
    "hd_st_n3_turn": {"u_cland_u1_i/u_ring.dch\\[5\\].sd_c\\[184\\]", "u_cland_u1_i/u_ring.dch\\[5\\].u_dsel/g_srep.dr\\[7\\]\\[2\\]",
                      "u_cland_u1_i/u_ring.dch\\[5\\].u_dsel/_015_", "u_cland_u1_i/u_ring.dch\\[7\\].u_dsel/_111_",
                      "u_cland_u1_i/u_ring.dch\\[7\\].u_dsel/g_srep.dr\\[6\\]\\[2\\]", "d1_o[415]", "d1_o[399]"},
    "ot_s81hd_he_epc": {"u_ep.g_rb_safe.u_m.raw\\[0\\]\\[344\\]", "u_ep.g_rb_safe.u_m.raw\\[0\\]\\[345\\]", "u_ep.g_rb_safe.u_m.g_address\\[4\\].address_r\\[0\\]",
                        "u_ep.g_rb_safe.u_m.g_address\\[4\\].address_r\\[1\\]", "u_ep.g_fifo_safe.u_m.raw\\[0\\]\\[153\\]", "u_ep.g_fifo_safe.u_m.raw\\[0\\]\\[156\\]"},
}
HAND_FT = {"hd_turn_b": "M7", "hd_st_n3_turn": "M7", "ot_s81hd_he_epc": "M7"}   # st_n3 ran with no force (kit ceiling M7 + guide M8); M7 is the same wires' own top


def info(marks, top="M6", clock=()):
    out = {}
    for m in marks:
        for n in E.net_srcs(m):
            out[n] = dict(clock=n in clock, top_wire=top, top_guide=top)
    return dict(nets=out, max_guide="M8")


def test_rip_sets_equal_the_hand_picks():
    for u, marks in FIX.items():
        p = E.plan(marks, info(marks))
        assert set(p["ripped_nets"]) == HAND[u], u
        assert len(p["ripped_nets"]) == len(HAND[u]), u               # no net twice
        assert p["ft"] == HAND_FT[u], u


def test_class_e_artifact_and_same_net_marker_are_not_ripped():
    marks = FIX["ot_s81hd_he_epc"]
    p = E.plan(marks, info(marks))
    e_art = [m for m in marks if m["layer"] == "M3" and len(m["srcs"]) == 2][0]          # a drawn-from-the-side class-E artifact
    assert not set(E.net_srcs(e_art)) & set(p["ripped_nets"])
    same = [m for m in marks if m["layer"] == "M3" and len(m["srcs"]) == 1][0]
    assert not set(E.net_srcs(same)) & set(p["ripped_nets"])
    real_same = [r for r in p["markers"] if r["box"] == [70038, 432882, 70056, 432891]]      # a REAL own-metal-cover marker: reported, never ripped
    assert len(real_same) == 1 and real_same[0]["action"] == "not_this_class"
    assert sorted(r["action"] for r in p["markers"]) == ["not_this_class", "rip", "rip", "rip"]


def test_clock_net_marker_is_skipped_with_reason_unless_allowed():
    marks = FIX["hd_turn_b"][1:]                                      # the M6 pair
    clk = "u_ft_t_s1/net5236"
    p = E.plan(marks, info(marks, clock=(clk,)))
    assert p["ripped_nets"] == [] and p["ft"] == ""
    assert "clock net %s is frozen" % clk in p["skipped"][0]["why"] and "ECO_ALLOW_CLOCK" in p["skipped"][0]["why"]
    p = E.plan(marks, info(marks, clock=(clk,)), allow_clock=True)
    assert set(p["ripped_nets"]) == HAND["hd_turn_b"] and p["fz_skip"] == [clk]


def test_clock_pattern_name_counts_without_the_sigtype():
    marks = json.loads(json.dumps(FIX["hd_turn_b"][1:]))
    marks[0]["srcs"][0] = "net:clknet_leaf_1_clk"
    p = E.plan(marks, info(marks))
    assert p["ripped_nets"] == [] and "clknet_leaf_1_clk" in p["skipped"][0]["why"]


def test_net_missing_from_the_odb_is_skipped_not_ripped_alone():
    marks = FIX["hd_turn_b"][1:]
    ni = info(marks)
    del ni["nets"]["u_ft_t_s1/net8366"]
    p = E.plan(marks, ni)
    assert p["ripped_nets"] == [] and "not found" in p["skipped"][0]["why"]


def test_ceiling_from_the_nets_own_wires_and_default_m7():
    marks = FIX["hd_turn_b"][1:]
    assert E.plan(marks, info(marks, top="M3"))["ft"] == "M7"      # default floor
    assert E.plan(marks, info(marks, top="M8"))["ft"] == "M8"      # the nets' own top layer
    assert E.plan(marks, info(marks, top="M8"), margin=1)["ft"] == "M9"


def test_drt0155_fallback_drops_the_forced_ceiling_and_says_so():
    marks = FIX["hd_turn_b"][1:]
    log = "[ERROR DRT-0155] Guide in net _01749_ uses layer M8 (16) that is outside the allowed routing range [M2 (4), M7 (14)] with via access on [M1 (2)]."
    p = E.plan(marks, info(marks), drt_text=log)
    assert p["ft"] == "" and p["drt0155_fallback"]["guide_layer"] == "M8" and p["drt0155_fallback"]["dropped_force"] == "M7"
    assert any("DRT-0155" in n for n in p["notes"])
    assert E.plan(marks, info(marks), drt_text="[INFO DRT-0199] Number of violations = 0.")["ft"] == "M7"
    below = log.replace("layer M8 (16)", "layer M1 (2)")                 # a guide BELOW the range is not the ceiling's problem
    assert E.plan(marks, info(marks), drt_text=below)["ft"] == "M7"


def test_outputs_are_what_fixfz_reads(tmp_path):
    marks = FIX["hd_st_n3_turn"]
    p = E.plan(marks, info(marks), block=True)
    E.write_outputs(p, tmp_path)
    words = (tmp_path / "nets.txt").read_text().split()
    assert len(words) == 7 and all(w.startswith("{") and w.endswith("}") for w in words)
    assert (tmp_path / "ft.txt").read_text().strip() == "M7"
    rows = [r.split() for f in ("block_M2.tsv", "block_M6.tsv") for r in (tmp_path / f).read_text().splitlines()]
    assert len(rows) == 5 and all(len(r) == 4 and float(r[0]) < float(r[2]) and float(r[1]) < float(r[3]) for r in rows)
    assert not (tmp_path / "block.tsv").exists() and not (tmp_path / "block_layers.txt").exists()   # two layers: no combined list
    assert len((tmp_path / "block_M2.tsv").read_text().split("\n")) == 4 and len((tmp_path / "block_M6.tsv").read_text().split("\n")) == 3
    assert any("span several layers" in n for n in p["notes"])
    m1 = FIX["hd_turn_b"][1:]
    E.write_outputs(E.plan(m1, info(m1), block=True), tmp_path / "one")
    assert (tmp_path / "one/block_layers.txt").read_text().split() == ["M6"] and (tmp_path / "one/block.tsv").exists()
    E.write_outputs(E.plan(m1, info(m1)), tmp_path / "one")
    assert not (tmp_path / "one/block.tsv").exists()                    # the stale obstructions of the previous run are gone
    plan_json = json.loads((tmp_path / "plan.json").read_text())
    assert plan_json["schema"] == "opentallas.eol_ripset.v1" and all("why" in r for r in plan_json["markers"])
    E.write_outputs(E.plan(marks, info(marks)), tmp_path / "noblock")
    assert not (tmp_path / "noblock/block.tsv").exists()


def test_cli_exit_codes_and_env_flag(tmp_path, monkeypatch):
    import pytest
    marks = FIX["hd_turn_b"][1:]
    (tmp_path / "m.json").write_text(json.dumps(FIX["hd_turn_b"]))
    (tmp_path / "n.json").write_text(json.dumps(info(marks, clock=("u_ft_t_s1/net5236",))))
    args = ["plan", str(tmp_path / "m.json"), str(tmp_path / "n.json"), str(tmp_path / "o")]
    for disabled in ("0", "false", "off", "yes", "2", ""):
        monkeypatch.setenv("ECO_ALLOW_CLOCK", disabled)
        assert E.main(args) == 3
    assert E.main(args + ["--allow-clock"]) == 0
    monkeypatch.setenv("ECO_ALLOW_CLOCK", "1")
    assert E.main(args) == 0
    with pytest.raises(FileNotFoundError):
        E.main(args + ["--drt-log", str(tmp_path / "missing.log")])


def test_hierarchical_clock_name_is_a_clock():
    assert E.is_clock("u_x/clknet_leaf_3_clk", {}) and not E.is_clock("u_x/net_clkish", {})


def test_empty_plan_cleans_only_generated_block_lists(tmp_path):
    keep = ["block_floorplan.tsv", "block_M2_notes.tsv", "block_M.tsv"]
    stale = ["block_M2.tsv", "block_M11.tsv", "block.tsv", "block_layers.txt"]
    for name in keep + stale:
        (tmp_path / name).write_text("previous")
    E.write_outputs(E.plan([], {}), tmp_path)
    assert all((tmp_path / name).read_text() == "previous" for name in keep)
    assert all(not (tmp_path / name).exists() for name in stale)
