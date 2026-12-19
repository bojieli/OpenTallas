"""KV-LANDREACH 11-29 (C-PVCUT-SEAM-ORDER): cut_seam_reorder.py.

Unit (synthetic two-piece seam): the o_/i_ pair moves as one window (one shared port, both pieces' bus targets at the same die
y), the window length is kept, an occupied edge pushes the window to the nearest free gap, margins hold, a full edge refuses,
stale KV-LANDREACH station rows on a moved bus are dropped with their stations taken off fixed_cycles.  Replay (skipped
unless OT_CUTROUTE_CORE8N / OT_CUTROUTE_RT): core8n kv3_pv / kv3_pve astk_E + ctl_cmd move to the Row B preference, nothing
else moves, and cutroute_stage on the result needs fewer forward stations than before (2 -> 0, 3 -> 1)."""
import copy
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cut_seam_reorder as CSR  # noqa: E402


def plan(extra_ports=()):
    ports = [dict(id="L1_0", src=dict(part="A", bus="o_s_p"), dst=dict(part="B", bus="i_s_p"), face="E", window_um=[10.0, 20.0],
                  width=64, kind="data", layers=["M4", "M6"], order="lsb_low")]
    ports += [dict(id=f"X{i}_0", src=dict(part="A", bus=f"o_x{i}"), dst=dict(part="B", bus=f"i_x{i}"), face="E", window_um=list(w),
                   width=8, kind="data", layers=["M4"], order="lsb_low") for i, w in enumerate(extra_ports)]
    return dict(
        partitions=[dict(name="A", type="T", origin_um=[0.0, 0.0], orient="R0"), dict(name="B", type="Te", origin_um=[100.0, 0.0], orient="R0")],
        partition_types=dict(
            T=dict(outline_um=[100.0, 200.0], buses=[dict(name="o_s_p", dir="out", width=64)],
                   internal_stations=[dict(conn="bus:o_s_p", bits=64, regs_um=[[50.0, 15.0]], note="KV-LANDREACH cutroute_stage old"),
                                      dict(conn="bus:o_other", bits=1, regs_um=[[1.0, 1.0]], note="someone else")]),
            Te=dict(outline_um=[100.0, 200.0], buses=[dict(name="i_s_p", dir="in", width=64)])),
        ports=ports,
        lanes=[dict(id="L1", ports=["L1_0"], fixed_cycles=3, note="t: cut route sink i_s piece 0 -> 1")],
        latency=dict(lanes={}))


def test_pair_moves_as_one_window_and_keeps_length():
    new, rep = CSR.reorder(plan(), {"cut_window_pref": {"T": [["0>1:s", 150.0]]}})
    p = new["ports"][0]
    assert p["window_um"] == [144.976, 154.976]            # length 10 kept, centred at 150 (die y = type y for R0) on the 0.192 um M4/M6 grid
    assert p["src"]["bus"] == "o_s_p" and p["dst"]["bus"] == "i_s_p"   # one port: both pieces read this window
    assert rep["moved"] == 1


def test_mirrored_piece_maps_along_to_die():
    raw = plan()
    for r in raw["partitions"]:
        r["orient"] = "MX"
    new, _ = CSR.reorder(raw, {"cut_window_pref": {"T": [["0>1:s", 150.0]]}})
    assert new["ports"][0]["window_um"] == [44.944, 54.944]    # MX: die y = H - y (shift on the 0.192 um grid)


def test_occupied_edge_slides_to_nearest_gap():
    new, rep = CSR.reorder(plan([(90.0, 110.0)]), {"cut_window_pref": {"T": [["0>1:s", 100.0]]}})
    a, b = new["ports"][0]["window_um"]
    assert b <= 90.0 - 0.064 + 1e-6 or a >= 110.0 + 0.064 - 1e-6      # one M6 pitch clear of the tenant (closed spans)
    assert abs(0.5 * (a + b) - 100.0) == pytest.approx(15.0, abs=0.3)
    assert rep["moves"][0]["displaced_um"] == pytest.approx(15.0, abs=0.3)


def test_segmented_port_moves_rigidly_round_gap_tenant():
    raw = plan([(14.0, 16.0)])                 # a tenant inside the gap of the two segments
    raw["ports"][0]["segments"] = [dict(pins=32, window_um=[10.0, 13.0]), dict(pins=32, window_um=[17.0, 20.0])]
    new, _ = CSR.reorder(raw, {"cut_window_pref": {"T": [["0>1:s", 100.0]]}})
    p = new["ports"][0]
    d = p["window_um"][0] - 10.0
    assert [g["window_um"] for g in p["segments"]] == [[10.0 + d, 13.0 + d], [17.0 + d, 20.0 + d]]
    assert 0.5 * (p["window_um"][0] + p["window_um"][1]) == pytest.approx(100.0, abs=0.1)


def test_core_touching_face_blocks_edge():
    raw = plan()
    raw["partition_types"]["Te"]["hard_cores"] = [dict(inst="c", origin_um=[2.0, 80.0], outline_um=[50.0, 60.0])]  # piece b, at its W face
    new, _ = CSR.reorder(raw, {"cut_window_pref": {"T": [["0>1:s", 110.0]]}})
    a, b = new["ports"][0]["window_um"]
    assert b <= 80.0 - 12.96 + 1e-3 or a >= 140.0 + 12.96 - 1e-3


def test_probe_skips_a_closed_pocket():
    """a core wall on piece b closes a pocket against its W face around the wanted spot: the face-touch rule does not see it
    (the wall is 20 um inside), the probe moves the window out of the pocket"""
    raw = plan()
    T = raw["partition_types"]["Te"]
    W, H = T["outline_um"]
    T["hard_cores"] = [dict(inst="top", origin_um=[0.0, 140.0], outline_um=[60.0, 10.0]),
                       dict(inst="bot", origin_um=[0.0, 70.0], outline_um=[60.0, 10.0]),
                       dict(inst="wall", origin_um=[40.0, 80.0], outline_um=[20.0, 60.0])]
    new, rep = CSR.reorder(raw, {"cut_window_pref": {"T": [["0>1:s", 110.0]]}}, core_reach=0.0)
    a, b = new["ports"][0]["window_um"]
    assert b <= 70.0 or a >= 150.0, (a, b)
    assert rep["moves"][0]["probes_refused"] >= 1
    new2, _ = CSR.reorder(raw, {"cut_window_pref": {"T": [["0>1:s", 110.0]]}}, core_reach=0.0, probe=False)
    a2, b2 = new2["ports"][0]["window_um"]
    assert 80.0 <= a2 and b2 <= 140.0                     # rev 2 would have put it in the pocket


def test_margin_holds():
    new, _ = CSR.reorder(plan(), {"cut_window_pref": {"T": [["0>1:s", 199.0]]}}, margin=8.64)
    assert new["ports"][0]["window_um"][1] <= 200.0 - 8.64 + 1e-6


def test_full_edge_refuses():
    with pytest.raises(CSR.Refuse):
        CSR.reorder(plan([(0.0, 95.0), (96.0, 200.0)]), {"cut_window_pref": {"T": [["0>1:s", 100.0]]}})


def test_unknown_route_refuses():
    with pytest.raises(CSR.Refuse):
        CSR.reorder(plan(), {"cut_window_pref": {"T": [["0>1:nosuch", 100.0]]}})


def test_stale_landreach_rows_dropped_with_cycles():
    raw = plan()
    new, rep = CSR.reorder(raw, {"cut_window_pref": {"T": [["0>1:s", 150.0]]}})
    conns = [e["conn"] for e in new["partition_types"]["T"]["internal_stations"]]
    assert conns == ["bus:o_other"]                        # only the LANDREACH row of the moved bus goes
    assert new["lanes"][0]["fixed_cycles"] == 2            # 3 - its 1 station
    assert raw["lanes"][0]["fixed_cycles"] == 3            # input untouched


@pytest.mark.skipif(not (os.environ.get("OT_CUTROUTE_CORE8N") and os.environ.get("OT_CUTROUTE_RT")),
                    reason="core8n replay needs OT_CUTROUTE_CORE8N=<pub tree> OT_CUTROUTE_RT=<rt>")
def test_core8n_pv_pair_replay(tmp_path):
    pub = Path(os.environ["OT_CUTROUTE_CORE8N"])
    rt = os.environ["OT_CUTROUTE_RT"]
    q = pub / "physical/die_plan/qwen_kvsys/plan_of_record"
    base = q / "plan_a5t9_g6v6r3_c2100f_core8n_1127.json"
    pref = {"cut_window_pref": {"kv3_pv": [["0>1:astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data", 1382.4],
                                           ["0>1:pvw__u_ctl_cmd", 1019.52]]}}
    (tmp_path / "pref.json").write_text(json.dumps(pref))
    env = dict(os.environ, OT_REPO_ROOT=str(pub))
    out = tmp_path / "plan_r.json"
    r = subprocess.run([sys.executable, str(HERE / "cut_seam_reorder.py"), str(base), str(tmp_path / "pref.json"), str(out), "--rt", rt],
                       cwd=pub, env=env, capture_output=True, text=True, timeout=1200)
    assert r.returncode == 0, r.stdout + r.stderr
    assert Path(str(out) + ".drop_list").is_file()
    raw, new = json.loads(base.read_text()), json.loads(out.read_text())
    diff = [p["id"] for p, n in zip(raw["ports"], new["ports"]) if p != n]
    assert sorted(diff) == ["L2607_0", "L2609_0"]          # pv_S_0 only (kv3_pv has one partition pair on S row 0)
    rtl = Path(str(pub) + "_postbind_1128200824") / "_postbind/out/rtl"
    r = subprocess.run([sys.executable, str(HERE / "cutroute_stage.py"), str(out), "--rt", rt, "--bound-dir", str(rtl), "--types", "^kv3_pv$",
                        "--out-dir", str(tmp_path), "--tag", "r"], cwd=pub, env=env, capture_output=True, text=True, timeout=3000)
    assert r.returncode == 0, r.stdout + r.stderr
    rows = {x["bus"]: x["stations"] for x in json.loads((tmp_path / "rep_r.json").read_text())["types"]["kv3_pv"]["rows"]}
    assert rows["o_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data_p"] < 2
    assert rows["o_pvw__u_ctl_cmd_p"] < 3


def test_track_rule_asap7():
    assert CSR.track_rule(["M4", "M6"]) == (0.064, 0.192)
    assert CSR.track_rule(["M4"]) == (0.048, 0.048)


def test_moved_window_never_shares_a_track_and_stays_on_grid():
    """SEAM-TRACK 11-29 (ACE5B G0 ERROR abutment pv_N_7e.W M6: L2483_0 / L2649_0 share track 13992.480): a segmented port slid
    against a tenant keeps one pitch clear (spans are closed pin tracks) and shifts by a multiple of the layers' common pitch"""
    raw = plan([(13992.48 - 13900.0, 14015.808 - 13900.0)])          # tenant [92.48, 115.808] like L2483_0 on the edge
    raw["partition_types"]["T"]["outline_um"] = [100.0, 400.0]
    raw["partition_types"]["Te"]["outline_um"] = [100.0, 400.0]
    raw["ports"][0]["window_um"] = [245.488, 314.176]
    raw["ports"][0]["segments"] = [dict(pins=48, window_um=[245.488, 274.864]), dict(pins=16, window_um=[302.08, 314.176])]
    new, _ = CSR.reorder(raw, {"cut_window_pref": {"T": [["0>1:s", 97.0]]}})
    p = new["ports"][0]
    d = p["window_um"][0] - 245.488
    assert abs(d / 0.192 - round(d / 0.192)) < 1e-6
    for a, b in (g["window_um"] for g in p["segments"]):
        assert b <= 92.48 - 0.064 + 1e-6 or a >= 115.808 + 0.064 - 1e-6
    v1 = CSR.place(0.5, [(0.0, 1.0)], 0.0, 100.0, [(1.0, 2.0)])                  # old rule: touching ends were accepted
    v2 = CSR.place(0.5, [(0.0, 1.0)], 0.0, 100.0, [(1.0, 2.0)], 0.064, 0.192)
    assert v1 == 0.0 and v2 is not None and (v2 >= 1.064 - 1e-6 or v2 <= -0.064 + 1e-6)


def svc_plan():
    """SVC-SEAM 12-19: the same seam with pieces named as the S81 svc J8 private pieces (no S | S+'e' relation)"""
    raw = plan()
    raw["partition_types"] = {"rs__t4": raw["partition_types"]["T"], "rs__t4_att": raw["partition_types"]["Te"]}
    raw["partitions"][0]["type"], raw["partitions"][1]["type"] = "rs__t4", "rs__t4_att"
    return raw


def test_named_pair_moves_like_the_suffix_form():
    new, rep = CSR.reorder(svc_plan(), {"cut_window_pref": {"t4": [["0>1:s", 150.0]]}, "pairs": {"t4": ["rs__t4", "rs__t4_att"]}})
    assert new["ports"][0]["window_um"] == [144.976, 154.976] and rep["moved"] == 1
    assert rep["moves"][0]["ta"] == "rs__t4" and rep["moves"][0]["tb"] == "rs__t4_att"


def test_named_pair_is_needed_and_order_matters():
    with pytest.raises(CSR.Refuse, match="not in the plan"):
        CSR.reorder(svc_plan(), {"cut_window_pref": {"rs__t4": [["0>1:s", 150.0]]}})          # rs__t4e does not exist
    with pytest.raises(CSR.Refuse, match="no cut-route port"):
        CSR.reorder(svc_plan(), {"cut_window_pref": {"t4": [["0>1:s", 150.0]]}, "pairs": {"t4": ["rs__t4_att", "rs__t4"]}})   # pieces swapped
    with pytest.raises(CSR.Refuse, match="pairs entry"):
        CSR.reorder(svc_plan(), {"cut_window_pref": {"t4": [["0>1:s", 150.0]]}, "pairs": {"t4": ["rs__t4", "rs__t4"]}})


def test_second_cut_route_stem_p_n():
    """o_s_p_2 / i_s_p_2 (S81 svc: o_u_rsv_13_Q_p_2): the stem carries its own _p_<n>; the plain stem must not match it"""
    raw = svc_plan()
    raw["ports"][0]["src"]["bus"], raw["ports"][0]["dst"]["bus"] = "o_s_p_2", "i_s_p_2"
    pref = {"pairs": {"t4": ["rs__t4", "rs__t4_att"]}}
    new, rep = CSR.reorder(raw, dict(pref, cut_window_pref={"t4": [["0>1:s_p_2", 150.0]]}))
    assert new["ports"][0]["window_um"] == [144.976, 154.976] and rep["moved"] == 1
    with pytest.raises(CSR.Refuse, match="no cut-route port"):
        CSR.reorder(raw, dict(pref, cut_window_pref={"t4": [["0>1:s", 150.0]]}))


def test_stem_p_n_boundary_plain_trailing_number():
    """a stem that merely ends _<n> (bus o_s_2_p) keeps the o_<stem>_p form; only _p_<n> is the bus name itself"""
    raw = svc_plan()
    raw["ports"][0]["src"]["bus"], raw["ports"][0]["dst"]["bus"] = "o_s_2_p", "i_s_2_p"
    pref = {"pairs": {"t4": ["rs__t4", "rs__t4_att"]}}
    new, rep = CSR.reorder(raw, dict(pref, cut_window_pref={"t4": [["0>1:s_2", 150.0]]}))
    assert rep["moved"] == 1 and new["ports"][0]["window_um"] == [144.976, 154.976]
    raw["ports"][0]["src"]["bus"], raw["ports"][0]["dst"]["bus"] = "o_s_2", "i_s_2"         # no _p at all: not a cut-route bus
    with pytest.raises(CSR.Refuse, match="no cut-route port"):
        CSR.reorder(raw, dict(pref, cut_window_pref={"t4": [["0>1:s_2", 150.0]]}))
    raw["ports"][0]["src"]["bus"], raw["ports"][0]["dst"]["bus"] = "o_sp_2", "i_sp_2"       # "p_2" without the underscore before p
    with pytest.raises(CSR.Refuse, match="no cut-route port"):
        CSR.reorder(raw, dict(pref, cut_window_pref={"t4": [["0>1:sp_2", 150.0]]}))


def test_unused_or_seamless_named_pair_is_refused():
    with pytest.raises(CSR.Refuse, match="no cut_window_pref entry"):
        CSR.reorder(svc_plan(), {"cut_window_pref": {}, "pairs": {"t4": ["rs__t4", "rs__t4_att"]}})
    raw = svc_plan()
    raw["partition_types"]["lonely"] = dict(outline_um=[100.0, 200.0])
    with pytest.raises(CSR.Refuse, match="no seam found"):
        CSR.reorder(raw, {"cut_window_pref": {"t4": [["0>1:s", 150.0]]}, "pairs": {"t4": ["rs__t4", "lonely"]}})


def test_pair_args():
    assert CSR.pair_args(["t4=rs__t4,rs__t4_att", "t5=a,b"]) == {"t4": ["rs__t4", "rs__t4_att"], "t5": ["a", "b"]}
    for bad in ("t4", "t4=a", "t4=a,b,c", "=a,b", "t4=a,"):
        with pytest.raises(ValueError):
            CSR.pair_args([bad])


def _fake_schema(monkeypatch):
    import types

    class Plan:
        def __init__(self, raw):
            self.lanes = {l["id"]: l for l in raw["lanes"]}

        def lane_latency(self, lid):
            return dict(cycles=int(self.lanes[lid].get("fixed_cycles", 0)))
    monkeypatch.setitem(sys.modules, "schema", types.SimpleNamespace(Plan=Plan))


def test_cli_pair_option(tmp_path, monkeypatch):
    """--pair on the command line reaches reorder, overrides PREF pairs, and a bad pair exits non-zero without a plan"""
    _fake_schema(monkeypatch)
    pl = tmp_path / "plan.json"; pl.write_text(json.dumps(svc_plan()))
    pf = tmp_path / "pref.json"; pf.write_text(json.dumps({"cut_window_pref": {"t4": [["0>1:s", 150.0]]}}))
    out = tmp_path / "out.json"
    assert CSR.main([str(pl), str(pf), str(out), "--rt", str(tmp_path)]) == 2                       # no pair: t4 / t4e are not in the plan
    assert not out.exists()
    assert CSR.main([str(pl), str(pf), str(out), "--rt", str(tmp_path), "--pair", "t4=rs__t4,rs__t4_att"]) == 0
    assert json.loads(out.read_text())["ports"][0]["window_um"] == [144.976, 154.976]
    out.unlink()
    pf.write_text(json.dumps({"cut_window_pref": {"t4": [["0>1:s", 150.0]]}, "pairs": {"t4": ["rs__t4_att", "rs__t4"]}}))   # PREF has them swapped
    assert CSR.main([str(pl), str(pf), str(out), "--rt", str(tmp_path)]) == 2
    assert CSR.main([str(pl), str(pf), str(out), "--rt", str(tmp_path), "--pair", "t4=rs__t4,rs__t4_att"]) == 0   # the option wins
    out.unlink()
    with pytest.raises(SystemExit):
        CSR.main([str(pl), str(pf), str(out), "--rt", str(tmp_path), "--pair", "t4=rs__t4"])
    assert not out.exists()


def _named(src, dst):
    raw = svc_plan()
    raw["ports"][0]["src"]["bus"], raw["ports"][0]["dst"]["bus"] = src, dst
    return raw


PAIRS = {"pairs": {"t4": ["rs__t4", "rs__t4_att"]}}


def test_stem_p_n_only_at_the_end():
    """_p_<n> inside a stem (bus o_s_p_2_x_p) is not the bus name: the o_<stem>_p form stands"""
    new, rep = CSR.reorder(_named("o_s_p_2_x_p", "i_s_p_2_x_p"), dict(PAIRS, cut_window_pref={"t4": [["0>1:s_p_2_x", 150.0]]}))
    assert rep["moved"] == 1 and new["ports"][0]["window_um"] == [144.976, 154.976]
    with pytest.raises(CSR.Refuse, match="no cut-route port"):
        CSR.reorder(_named("o_s_p_2_x", "i_s_p_2_x"), dict(PAIRS, cut_window_pref={"t4": [["0>1:s_p_2_x", 150.0]]}))


def test_stem_ending_p_keeps_the_suffix_form():
    """a stem that ends _p with no number (bus o_s_p_p) is an ordinary stem"""
    new, rep = CSR.reorder(_named("o_s_p_p", "i_s_p_p"), dict(PAIRS, cut_window_pref={"t4": [["0>1:s_p", 150.0]]}))
    assert rep["moved"] == 1 and new["ports"][0]["window_um"] == [144.976, 154.976]
    with pytest.raises(CSR.Refuse, match="no cut-route port"):
        CSR.reorder(svc_plan(), dict(PAIRS, cut_window_pref={"t4": [["0>1:s_p", 150.0]]}))      # the bus is o_s_p: stem s, not s_p


def test_named_pair_has_pieces_0_and_1_only():
    for key in ("0>2:s", "2>1:s", "3>4:s"):
        with pytest.raises(CSR.Refuse, match="pieces 0 and 1 only"):
            CSR.reorder(svc_plan(), dict(PAIRS, cut_window_pref={"t4": [[key, 150.0]]}))
