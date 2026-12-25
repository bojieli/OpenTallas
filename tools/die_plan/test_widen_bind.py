"""WIDEN-BIND 12-06 (REVIEW-R13 problem 1): the stale-derived-row list, the sidecar sync, the stage-1 G0 reach split and the one command."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate_policy as GP  # noqa: E402
import row_gate as RG  # noqa: E402
import stage_profile as SP  # noqa: E402
import widen_bind as WB  # noqa: E402


def tree(*qs):
    return dict(root=[0, 0], relays=[dict(q=q, d="rst_root_n", xy=[i, i]) for i, q in enumerate(qs)])


def plan(nodes=("rst_n_t1", "rst_n_t2"), src_tap=1, child="rst_n_t2", slots=None):
    lc = dict(collector_tree=tree(*nodes), collector_local_sources=[dict(name="attn_i0", tap=src_tap)],
              collector_children=[dict(index=0, node=child, tap=int(child[7:]))])
    t = dict(outline_um=[100, 100], hard_cores=[], clock=dict(landing_contract=lc), ft_slots=slots or [])
    return dict(die=dict(grid_um=8.64), partitions=[dict(name="p", type="t", origin_um=[8.64, 17.28])], partition_types=dict(t=t))


def side(src_tap, child):
    return dict(collector=dict(types=dict(t=dict(local_sources=[dict(name="attn_i0", tap=src_tap)], children=[dict(node=child, tap=int(child[7:]))]))))


def cls(fs):
    return sorted((f["cls"], f["level"]) for f in fs)


def test_clean_plan_has_no_lines():
    assert WB.check(plan(), frame=False) == []


def test_every_stale_row_is_listed_at_once_not_the_first(tmp_path):
    # the SVC x4 form: the tree was re-solved (taps 7, 8), the plan rows followed, the sidecar rows did not; plus a bad bit-site stage
    raw = plan(nodes=("rst_n_t7", "rst_n_t8"), src_tap=7, child="rst_n_t8",
               slots=[dict(name="ft0", width=2, stations=2, bit_site_cell_um=[1, 1], bit_sites_um=[[[0, 0], [1, 1]]])])
    raw["partitions"][0]["origin_um"] = [8.64, 5.0]
    sc = tmp_path / "side.json"
    sc.write_text(json.dumps(side(249, "rst_n_t246")))
    fs = WB.check(raw, sidecar=str(sc), frame=False)
    assert cls(fs) == [("BITSITES", "BLOCK"), ("OFFGRID", "ADVISORY"), ("SIDEREF", "ADVISORY"), ("SIDEREF", "ADVISORY")]
    assert any("attn_i0" in f["msg"] and "rst_n_t249" in f["msg"] for f in fs)
    assert WB.summary(fs)["block"] == 1 and len(WB.lines(fs)) == 4


def test_plan_row_on_a_missing_node_is_collref():
    fs = WB.check(plan(src_tap=9), frame=False)
    assert [(f["cls"], f["node"], f["basis"]) for f in fs] == [("COLLREF", "rst_n_t9", "snapshot")]


def test_solver_makes_the_line_exact_and_clears_a_stale_snapshot():
    class S:
        errors = {}

        def __init__(self, nodes):
            self.n = nodes

        def nodes(self, tn):
            return self.n
    raw = plan(src_tap=9)
    assert WB.check(raw, solver=S({"rst_root_n", "rst_n_t9", "rst_n_t2"}), frame=False) == []          # the bind's tree has it
    fs = WB.check(raw, solver=S({"rst_root_n", "rst_n_t2"}), frame=False)
    assert [(f["cls"], f["level"], f["basis"]) for f in fs] == [("COLLREF", "BLOCK", "solved")]


def test_sync_copies_only_valid_plan_rows_into_stale_sidecar_rows():
    raw = plan(nodes=("rst_n_t7", "rst_n_t8"), src_tap=7, child="rst_n_t8")
    sc = side(249, "rst_n_t246")
    done = WB.sync_sidecar(raw, sc)
    assert done == {"t": [["source", "attn_i0", "rst_n_t249", "rst_n_t7"], ["child", 0, "rst_n_t246", "rst_n_t8"]]}
    e = sc["collector"]["types"]["t"]
    assert e["local_sources"][0]["tap"] == 7 and e["children"][0] == dict(node="rst_n_t8", tap=8)
    assert WB.sync_sidecar(raw, sc) == {}                                    # idempotent
    bad = plan(nodes=("rst_n_t7",), src_tap=3, child="rst_n_t7")             # the plan row itself is stale: nothing to copy from
    sc2 = side(249, "rst_n_t7")
    assert WB.sync_sidecar(bad, sc2) == {} and sc2["collector"]["types"]["t"]["local_sources"][0]["tap"] == 249


def test_missing_sidecar_and_asbuilt_file_references(tmp_path):
    ab = tmp_path / "ab.json"
    (tmp_path / "there.json").write_text("{}")
    ab.write_text(json.dumps(dict(clock_landing_table="native_bind/gone.json", note="x/y.json is prose", ok="./there.json",
                                  events=dict(reset="native_bind/collector_reset_event_1206.json"))))
    fs = WB.check(plan(), asbuilt=str(ab), tree=str(tmp_path), frame=False)
    got = sorted((f["cls"], f["level"], f.get("path")) for f in fs)
    assert ("SIDEFILE", "BLOCK", "native_bind/gone.json") in got
    assert ("SIDEFILE", "ADVISORY", "native_bind/collector_reset_event_1206.json") in got
    assert not any("there.json" in str(f.get("path")) or "y.json" in str(f.get("path")) for f in fs)


def test_treesnap_needs_a_moved_geometry_and_an_unmoved_tree():
    base, raw = plan(), plan()
    assert WB.check(raw, base, frame=False) == []
    raw["partition_types"]["t"]["outline_um"] = [400, 100]
    assert cls(WB.check(raw, base, frame=False)) == [("TREESNAP", "ADVISORY")]


G0 = [dict(level="ERROR", check="stations", msg="type a slot ft4: 1927um route / 4 stations = 482 um > ft_station_max_um 405"),
      dict(level="ERROR", check="hops", msg="lane dn_s_0N_L2: hop 4 via mandatory slot pins is 596 um > reach 405 (add stations)"),
      dict(level="ERROR", check="clock_landings", msg="kv3_hub_Wo.fclk_out_ft21_o: export relay leg 1282.200um exceeds 405"),
      dict(level="ERROR", check="clock_landings", msg="cland_clk__unit__seqhost__s_0N_C__11: actual endpoint hop 436.288um exceeds405"),
      dict(level="ERROR", check="ft_s0_window", msg="type slice_station__t44 ft slot ft3: regs_um[0] [449.189, 786.322] is 449 um (worst bit 479 um) from "
           "its W in window [756.288, 816.356] > reach 405; the kit puts station 0 at the window pin"),
      dict(level="ERROR", check="reset", msg="reset wavefront: 48 partitions have no neighbour rst_o within 300 um of their reset IN pin (attached ...)")]
HARD = [dict(level="ERROR", check="kit_fit", msg="KITFIT-OVERLAP type serdes__t13: a / b overlap 276.5 x 33.53 um"),
        dict(level="ERROR", check="geometry", msg="type serdes__t13 slot ft2: 20 actual-bit station cells/sites intersect physical macros"),
        dict(level="ERROR", check="reset", msg="reset wavefront: partition x has no reset IN pin"),
        dict(level="ERROR", check="clock", msg="type x: duplicate clock tap clk_t33"),
        dict(level="ERROR", check="clock_landings", msg="x: landing relay outside the partition")]


def test_g0_reach_split_keeps_every_other_error_blocking():
    blk, reach = GP.g0_stage1_split(G0 + HARD)
    assert reach == G0 and blk == HARD
    assert "G0_REACH" in SP.PAPERWORK


def g0(tmp_path, monkeypatch, findings, env=None):
    L = tmp_path / "L"
    (L / "tools/die_plan").mkdir(parents=True, exist_ok=True)
    out = tmp_path / "out"

    def runner(cmd, cwd, e, log):
        (out / "g0").mkdir(parents=True, exist_ok=True)
        (out / "g0/g0_report.json").write_text(json.dumps(dict(findings=findings, errors=len(findings))))
        return (1 if findings else 0), 0.0
    for k in ("OT_STAGE", "OT_STAGE1_STRICT"):
        monkeypatch.delenv(k, raising=False)
    for k, v in (env or {}).items():
        monkeypatch.setenv(k, v)
    p = tmp_path / "plan.json"
    p.write_text("{}")
    return RG.g0_stage(L, tmp_path, p, None, out, env={}, runner=runner)


def test_gate_g0_passes_on_reach_only_errors_in_stage_1(tmp_path, monkeypatch):
    r = g0(tmp_path, monkeypatch, G0)
    assert r["verdict"] == "PASS" and r["blocking"] == 0 and r["stage1_reach"] == dict(
        reach=6, advisory=True, by_check={"clock_landings": 2, "ft_s0_window": 1, "hops": 1, "reset": 1, "stations": 1})


def test_gate_g0_still_fails_on_a_real_error_and_lists_it_first(tmp_path, monkeypatch):
    r = g0(tmp_path, monkeypatch, G0 + HARD)
    assert r["verdict"] == "FAIL" and r["blocking"] == 5 and r["blocking_by_check"] == {"kit_fit": 1, "geometry": 1, "reset": 1, "clock": 1, "clock_landings": 1}
    assert r["findings"][0].startswith("kit_fit: KITFIT-OVERLAP")


def test_stage_2_and_strict_restore_the_reach_stop(tmp_path, monkeypatch):
    assert g0(tmp_path, monkeypatch, G0, {"OT_STAGE": "2"})["verdict"] == "FAIL"
    assert g0(tmp_path, monkeypatch, G0, {"OT_STAGE1_STRICT": "G0_REACH"})["verdict"] == "FAIL"
    assert g0(tmp_path, monkeypatch, [])["verdict"] == "PASS"


def test_widen_stage_modes(tmp_path, monkeypatch):
    t = tmp_path / "tree"
    t.mkdir()
    raw = plan(nodes=("rst_n_t7", "rst_n_t8"), src_tap=7, child="rst_n_t8",
               slots=[dict(name="ft0", width=2, stations=2, bit_site_cell_um=[1, 1], bit_sites_um=[[[0, 0], [1, 1]]])])
    (t / "plan.json").write_text(json.dumps(raw))
    (t / "side.json").write_text(json.dumps(side(249, "rst_n_t246")))
    (t / "ab.json").write_text(json.dumps(dict(clock_landing_table="side.json")))
    monkeypatch.delenv("OT_WIDEN_CHECK", raising=False)
    rec, why = RG.widen_stage(None, t / "plan.json", t, t / "ab.json", tmp_path)
    assert why is None and rec["mode"] == "report" and rec["by_class"] == {"BITSITES/BLOCK": 1, "SIDEREF/ADVISORY": 2}
    assert json.loads((t / "side.json").read_text()) == side(249, "rst_n_t246")          # report writes nothing
    rec, why = RG.widen_stage(None, t / "plan.json", t, t / "ab.json", tmp_path, mode="block")
    assert rec["sidecar_synced"] == dict(types=1, rows=2) and "BITSITES" in why and rec["by_class"] == {"BITSITES/BLOCK": 1}
    assert RG.widen_stage(None, t / "plan.json", t, t / "ab.json", tmp_path, mode="off") == (dict(mode="off"), None)
    # repair: the types whose recorded tree moved against the base go through collector_reattach (plan and sidecar), failure is named
    calls = []

    def fake(base, plan_, types, tree_, ab, report):
        calls.append((str(base), types))
        return 3
    base = plan()
    rec, why = RG.widen_stage(base, t / "plan.json", t, t / "ab.json", tmp_path, mode="block", base_path=t / "base.json", reattach=fake)
    assert calls == [(str(t / "base.json"), ["t"])] and rec["reattach"]["rc"] == 3 and why.startswith("WIDEN-CHECK collector_reattach rc 3 on 1 type")
    rec, why = RG.widen_stage(base, t / "plan.json", t, t / "ab.json", tmp_path, mode="report", base_path=t / "base.json", reattach=fake)
    assert len(calls) == 1 and rec["reattach"] is None                                    # report never repairs
    assert WB.tree_moved_types(base, base) == []
    rec, why = RG.widen_stage(None, t / "missing.json", t, t / "ab.json", tmp_path)
    assert why is None and "error" in rec                                                # never stops a gate


def test_run_builds_one_gate_command():
    a = ["run", "--die", "s81", "--src", "/s", "--base", "p/plan.json", "--asbuilt", "p/ab.json", "--out", "/o", "--gap-um", "300",
         "--types", "^svc_", "--stretch-arg=--split-multi", "--rt", "/rt", "--resume", "/old", "--dry"]
    ns = WB.main.__globals__["argparse"]
    assert WB.main(a) == 0
    import argparse
    args = argparse.Namespace(die="s81", src="/s", base="p/plan.json", asbuilt="p/ab.json", out="/o", gap_um=300.0, types="^svc_", stretch_arg=["--split-multi"],
                              row=["script:/x/rows.py"], bind_types="auto", rt="/rt", lane=None, resume="/old", gate_arg=["--cow"], widen_check="repair", no_start_settle=False)
    cmd = WB.run_cmd(args)
    rows = [cmd[i + 1] for i, x in enumerate(cmd) if x == "--row"]
    assert rows[0].startswith("script:/rt/tools/die_plan/die_frame_stretch.py::'{in}' '{out}' --types '^svc_' --gap-um 300 --reset-post --repo-root . --report '{report}' --split-multi")
    import shlex
    assert shlex.split(rows[0].split("::", 1)[1])[:2] == ["{in}", "{out}"]          # row_gate formats the split words
    assert rows[2] == "script:/rt/tools/die_plan/rows_start_settle.py::{in} {out} {report} --asbuilt p/ab.json" and len(rows) == 3
    assert rows[1] == "script:/x/rows.py" and cmd[-1] == "--cow" and "--latency-last" in cmd and "OT_WIDEN_CHECK=repair" in cmd
    assert cmd[cmd.index("--resume-fork") + 1] == "/old" and ns is argparse
    args.hosts, args.bind_types, args.gate_arg = "epyc8", "all", ["--cow", "--mem", "120"]
    pin = WB.run_cmd(args)
    i = pin.index("--")
    assert pin[2].endswith("tools/fleet/ot-run") and pin[3:i] == ["--die", "--mem", "120", "--threads", "48", "--hosts", "epyc8", "--dir", "/"]
    assert pin[i + 1:i + 4] == cmd[:3] and pin[-1] == "--local" and "row_gate.py" in pin[i + 4]


def test_cland_copy_chain_reanchors_in_stage_1_instead_of_killing_normalize(monkeypatch, capsys):
    """z4k (KV x+y growth): 24 of 30 refused types were 'cland_copy ...: the nearest depth-N relay is 907.8 um from the chain head' /
    'no tap relay of depth 9'.  Stage 1: the chain hangs on the nearest same-kind relay and moves by the depth delta; stage 2 refuses."""
    import pytest
    import street_rule as SR

    def old():
        return dict(relays=[dict(name="u_p", q="rst_n_t84", d="root", depth=9, kind="tap", xy=[100.0, 100.0]),
                            dict(name="u_cx0", q="rst_cx_0", d="rst_n_t84", depth=10, kind="cland_copy", base_node="rst_n_t84", xy=[300.0, 100.0]),
                            dict(name="u_cx1", q="rst_cx_1", d="rst_cx_0", depth=11, kind="cland_copy", base_node="rst_n_t84", xy=[600.0, 100.0])])

    def new():      # the grown type: no depth-9 tap at all; a depth-11 tap 50 um away, a depth-10 tap 900 um away
        return dict(relays=[dict(name="u_a", q="rst_n_t7", d="root", depth=11, kind="tap", xy=[350.0, 100.0]),
                            dict(name="u_b", q="rst_n_t8", d="root", depth=10, kind="tap", xy=[1200.0, 100.0])])
    for k in ("OT_STAGE", "OT_STAGE1_STRICT"):
        monkeypatch.delenv(k, raising=False)
    nt, info = new(), []
    SR._carry_cland_copies(old(), nt, info=info)
    cx = {r["q"]: r for r in nt["relays"] if r["kind"] == "cland_copy"}
    assert cx["rst_cx_0"]["d"] == "rst_n_t7" and cx["rst_cx_0"]["depth"] == 12 and cx["rst_cx_1"]["depth"] == 13 and cx["rst_cx_1"]["d"] == "rst_cx_0"
    assert cx["rst_cx_0"]["base_node"] == "rst_n_t7" and info[0]["depth_delta"] == 2 and info[0]["over_reach"] is False
    assert "STAGE1-ADVISORY CX_REANCHOR" in capsys.readouterr().err
    far = dict(relays=[dict(name="u_b", q="rst_n_t8", d="root", depth=9, kind="tap", xy=[1200.0, 100.0])])     # same depth, 900 um: over the reach
    info = []
    SR._carry_cland_copies(old(), far, info=info)
    assert info[0]["over_reach"] is True and info[0]["depth_delta"] == 0 and info[0]["new_pred"] == "rst_n_t8"
    monkeypatch.setenv("OT_STAGE1_STRICT", "CX_REANCHOR")
    with pytest.raises(ValueError, match="no tap relay of depth 9"):
        SR._carry_cland_copies(old(), new(), info=[])


def test_frame_shift_follow_also_reanchors_over_the_reach_in_stage_1(monkeypatch):
    """KV hgi_v8 (z4k): 'predecessor rst_n_t97 moved and the re-solved tree has no tap relay within 405 um of the chain head'"""
    import pytest
    import street_rule as SR
    old = dict(relays=[dict(q="rst_n_t97", d="root", depth=9, kind="tap", xy=[100.0, 100.0]),
                       dict(q="rst_cx_0", d="rst_n_t97", depth=10, kind="cland_copy", base_node="rst_n_t97", xy=[300.0, 100.0])])
    new = lambda: dict(relays=[dict(q="rst_n_t97", d="root", depth=10, kind="tap", xy=[1300.0, 100.0]),      # noqa: E731
                               dict(q="rst_n_t5", d="root", depth=11, kind="tap", xy=[900.0, 100.0])])
    for k in ("OT_STAGE", "OT_STAGE1_STRICT"):
        monkeypatch.delenv(k, raising=False)
    nt = new()
    SR._carry_cland_copies(old, nt, info=[], follow_depth=True)
    cx = next(r for r in nt["relays"] if r["q"] == "rst_cx_0")
    assert cx["d"] == "rst_n_t5" and cx["depth"] == 12
    monkeypatch.setenv("OT_STAGE", "2")
    with pytest.raises(ValueError, match="no tap relay within 405 um"):
        SR._carry_cland_copies(old, new(), info=[], follow_depth=True)


# ---- KV-AREA 12-08: a settle row listed before the stretch does not settle the stretched plan (gates C1 / C2: PRE START-SETTLE) --
def _run_rows(rows, no_settle=False):
    import argparse
    args = argparse.Namespace(die="qwen_kvsys", src="/s", base="p/plan.json", asbuilt="p/ab.json", out="/o", gap_um=None, types=None,
                              stretch_arg=[], row=rows, rt=None, lane=None, resume=None, gate_arg=[], hosts=None, bind_types="all",
                              widen_check="report", no_start_settle=no_settle)
    cmd = WB.run_cmd(args)
    return [cmd[i + 1] for i, c in enumerate(cmd) if c == "--row"]


def test_settle_before_a_stretch_is_appended_again():
    settle, stretch = "script:/t/rows_start_settle.py::{in} {out} {report}", "script:/t/rows_kv_hgxy.py::{in} {out} {report}"
    got = _run_rows([settle, stretch])
    assert got[:2] == [settle, stretch] and len(got) == 3 and "rows_start_settle.py" in got[2]
    assert _run_rows([stretch, settle]) == [stretch, settle]                       # already after the stretch: unchanged
    assert _run_rows([settle, "script:/t/rows_x.py"]) == [settle, "script:/t/rows_x.py"]   # no stretch row behind it: unchanged
    assert _run_rows([settle, stretch], no_settle=True) == [settle, stretch]
