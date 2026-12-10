"""TOOL-ECO 2026-11-29: tools/die_plan/eco2/eco2.py (eco_loop engine 'eco2') with a fake runner (no OpenROAD):
staging (no big DBs copied, earlier ECO roots excluded, clock-check tools staged), the session -> finish -> clock check ->
sign-off order, VT-only / no-change / error paths, loop stop rules shared with eco_loop, and the record."""
import json
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import eco2 as X  # noqa: E402
import eco_loop as EL  # noqa: E402

NICK = "dp_x"


def so_rec(tt, ff, drc=0):
    fails = [k for k, bad in (("setup_tt", tt < -42), ("hold_ff", ff < 0), ("drc", drc > 0)) if bad]
    return {"schema": "opentallas.signoff.v1", "name": NICK, "verdict": "NOT SIGNED" if fails else "SIGNED",
            "profile": "minimal", "fails": fails,
            "checks": {"setup_tt": {"wns_ps": tt, "tns_ps": min(tt, 0), "n_viol": int(tt < -42), "pass": tt >= -42},
                       "hold_ff": {"wns_ps": ff, "n_viol": int(ff < 0), "pass": ff >= 0},
                       "drc": {"count": drc, "pass": drc == 0}}}


def mk_kit(root):
    k = root / "kit"
    b = k / "run" / "results" / "asap7" / NICK / "base"
    b.mkdir(parents=True)
    (b / "6_final.odb").write_bytes(b"x" * 64)
    (b / "6_final.spef").write_text("*SPEF\n")
    (b / "5_1_grt.sdc").write_text("sdc\n")
    (b / "6_final.v").write_text("module x; endmodule\n")
    (k / "run" / "logs" / "asap7" / NICK / "base").mkdir(parents=True)
    (k / "config.mk").write_text("export DESIGN_NAME = x\n")
    (k / "signoff.py").write_text("# bundle\n")
    (k / "signoff" / "tt" / "sdcdir").mkdir(parents=True)
    (k / "signoff" / "tt" / "sdcdir" / "golden.sdc").write_text("create_clock\n")
    (k / "eco_20261120_1" / "i1").mkdir(parents=True)
    (k / "eco_20261120_1" / "i1" / "big.odb").write_bytes(b"old")
    return k


@pytest.fixture
def so_tools(tmp_path):
    so = tmp_path / "so"
    (so / "tools" / "die_plan").mkdir(parents=True)
    for f in X.CLK_FILES:
        (so / "tools" / "die_plan" / f).write_text(f"# {f}\n")
    return so


class Fake:
    """records commands; the eco2 session writes eco2_result.json + 5_2_route.odb, finish writes 6_final, sign-off a record"""
    def __init__(self, results, eco=None, session_rc=0, finish_rc=0, clk_rc=0, shorts=0):
        self.results, self.calls = list(results), []
        self.shorts = shorts          # what the database short scan finds; None = the scan does not run
        self.eco = eco or {"changes": {"resize": 3, "net_dirty": 9}, "routed": 1, "drvs": 0, "antenna_nets": 0}
        self.session_rc, self.finish_rc, self.clk_rc = session_rc, finish_rc, clk_rc

    def __call__(self, cmd, **kw):
        self.calls.append((cmd, kw))
        if cmd[0] == "rsync":
            import subprocess
            return subprocess.call(cmd)
        if cmd[0] == "bash" and cmd[1].endswith("eco2_run.sh"):
            out = Path(cmd[3])
            (out / "eco2_result.json").write_text(json.dumps(dict(self.eco, schema="opentallas.eco2.v1")))
            (out / "5_2_route.odb").write_bytes(b"eco")
            (out / "eco_changes.jsonl").write_text('{"kind":"header"}\n{"kind":"resize","inst":"u1","from":"A","to":"B"}\n')
            return self.session_rc
        if cmd[0] == "bash" and cmd[1] == "-c" and "odb_short_scan.py" in cmd[2]:
            if self.shorts is not None:
                b = Path(cmd[2].split("-v ")[1].split(":/b")[0].strip("'"))
                sites = [{"layer": "M2", "a": "clknet_leaf_16_clk_t127", "b": "net107931", "bbox_um": [138.667, 11.376, 138.731, 11.394]}] * self.shorts
                (b / "eco2_short_scan.json").write_text(json.dumps({"shorts": self.shorts, "short_pairs": self.shorts, "macro_overlaps": 0,
                                                                    "stats": {"fixed_wired": 5}, "sites": sites}))
            return 0 if self.shorts is not None else 1
        if cmd[0] == "bash" and cmd[1] == "-c" and "do-finish" in cmd[2]:
            d = Path(cmd[2].split("-v ")[1].split(":/work")[0].strip("'"))
            b = d / "run" / "results" / "asap7" / NICK / "base"
            (b / "6_final.odb").write_bytes(b"fin")
            (b / "6_final.spef").write_text("*SPEF eco\n")
            return self.finish_rc
        if cmd[0] == "bash" and cmd[1].endswith("clk_freeze_check.sh"):
            return self.clk_rc
        if cmd[0] == "bash" and cmd[1] == "-c":      # abstract
            return 0
        if "signoff.py" in str(cmd[2]) if len(cmd) > 2 else False:
            d = Path(cmd[cmd.index("--out") + 1])
            d.mkdir(parents=True, exist_ok=True)
            (d / "signoff.json").write_text(json.dumps(self.results.pop(0)))
            (d / "tt" / "sdcdir").mkdir(parents=True, exist_ok=True)
            (d / "tt" / "sdcdir" / "golden.sdc").write_text("create_clock\n")
            return 0
        return 0


def names(fake):
    out = []
    for cmd, _ in fake.calls:
        c = [str(x) for x in cmd]
        if c[0] == "rsync":
            out.append("stage")
        elif c[0] == "bash" and c[1].endswith("eco2_run.sh"):
            out.append("session")
        elif c[0] == "bash" and c[1] == "-c" and "odb_short_scan.py" in c[2]:
            out.append("scan")
        elif c[0] == "bash" and c[1] == "-c" and "do-finish" in c[2]:
            out.append("finish")
        elif c[0] == "bash" and c[1].endswith("clk_freeze_check.sh"):
            out.append("clk")
        elif c[0] == "bash" and c[1] == "-c" and "merged_gds_drc.py kit" in c[2]:
            out.append("mgd")
        elif c[0] == "bash" and c[1] == "-c":
            out.append("abstract")
        elif any("signoff.py" in x for x in c):
            out.append("signoff")
    return out


@pytest.fixture(autouse=True)
def _no_docker(monkeypatch):
    monkeypatch.setattr(EL, "docker", lambda: "docker")
    monkeypatch.setattr(EL, "hold_mm", lambda kit: False)


def test_stage_skips_big_dbs_and_old_eco_roots_and_stages_clock_tools(tmp_path, so_tools):
    k = mk_kit(tmp_path)
    d = tmp_path / "x1"
    X.stage(k, d, so_tools)
    b = d / "run" / "results" / "asap7" / NICK / "base"
    assert (b / "5_1_grt.sdc").is_file() and (d / "config.mk").is_file()
    assert not (b / "6_final.odb").exists() and not (b / "6_final.spef").exists()   # the seed is read in place
    assert not (b / "6_final.v").exists()                                           # no stale final views
    assert not (d / "eco_20261120_1").exists()
    for f in X.CLK_FILES:
        assert (d / f).read_text() == f"# {f}\n"
    with pytest.raises(ValueError):
        X.stage(k, d, so_tools)                                                       # never relaunch into a dir


def test_iteration_order_and_signed_record(tmp_path, so_tools):
    k = mk_kit(tmp_path)
    fake = Fake([so_rec(-20, 2)])
    it = X.iterate(1, k, tmp_path / "root", k, None, so_tools, 48, 8, run=fake)
    assert names(fake) == ["session", "scan", "finish", "clk", "abstract", "mgd", "signoff"]
    assert it["short_scan"]["status"] == "SCANNED" and it["short_scan"]["shorts"] == 0
    assert it["status"] == "SIGNED" and it["metrics"]["signed"]
    assert it["eco2"]["changes"]["resize"] == 3
    assert it["eco_changes"].endswith("eco_changes.jsonl")
    sess = [kw for cmd, kw in fake.calls if str(cmd[1]).endswith("eco2_run.sh")][0]
    assert sess["env"]["OT_ECO2_PHASES"] == "vt vtpath size hold buf" and "OT_ECO2_VT" not in sess["env"]


def test_vt_flag_reaches_the_session(tmp_path, so_tools):
    k = mk_kit(tmp_path)
    fake = Fake([so_rec(-20, 2)], eco={"changes": {"vt_swap": 40}, "routed": 0})
    it = X.iterate(1, k, tmp_path / "root", k, None, so_tools, 48, 8, run=fake, vt="lvt")
    sess = [kw for cmd, kw in fake.calls if str(cmd[1]).endswith("eco2_run.sh")][0]
    assert sess["env"]["OT_ECO2_VT"] == "lvt"
    assert it["eco2"]["routed"] == 0 and it["status"] == "SIGNED"


def test_no_change_stops_before_finish(tmp_path, so_tools):
    k = mk_kit(tmp_path)
    fake = Fake([], eco={"changes": {}, "routed": 0})
    it = X.iterate(1, k, tmp_path / "root", k, None, so_tools, 48, 8, run=fake)
    assert it["status"] == "NO_CHANGE" and names(fake) == ["session"]


@pytest.mark.parametrize("where,status", [("session", "ERROR"), ("finish", "ERROR"), ("clk", "ERROR")])
def test_failures_end_the_iteration_without_signoff(tmp_path, so_tools, where, status):
    k = mk_kit(tmp_path)
    fake = Fake([], **{f"{where}_rc": 1})
    it = X.iterate(1, k, tmp_path / "root", k, None, so_tools, 48, 8, run=fake)
    assert it["status"] == status and "signoff" not in names(fake)
    if where == "clk":
        assert "clock network" in it["reason"]


def test_oom_session_is_ecooom(tmp_path, so_tools):
    k = mk_kit(tmp_path)
    fake = Fake([], session_rc=137)
    (tmp_path / "root" / "x1").mkdir(parents=True)
    it = X.iterate(2, k, tmp_path / "root", k, None, so_tools, 48, 8, run=fake)
    assert it["status"] in ("ECO_OOM", "ABORTED")


def test_missing_golden_sdc_is_refused(tmp_path, so_tools):
    k = mk_kit(tmp_path)
    (k / "signoff" / "tt" / "sdcdir" / "golden.sdc").unlink()
    it = X.iterate(1, k, tmp_path / "root", k, None, so_tools, 48, 8, run=Fake([]))
    assert it["status"] == "ERROR" and "golden.sdc" in it["reason"]


def _loop(tmp_path, monkeypatch, so_tools, results, base=(-60, -5), **kw):
    k = mk_kit(tmp_path)
    (k / "signoff" / "signoff.json").write_text(json.dumps(so_rec(*base)))
    monkeypatch.setattr(EL, "stage_so", lambda kit, root, tools: so_tools)
    monkeypatch.setattr(EL, "eligible", lambda rec, p=None: (True, "fixture"))
    monkeypatch.setattr(EL, "near_miss", lambda rec, p=None: (True, [], []))
    fake = Fake(results)
    res = X.run_loop(k, k / "signoff" / "signoff.json", root=tmp_path / "root", run=fake, **kw)
    return res, fake


def test_loop_pass_after_second_iteration_seeds_from_first(tmp_path, monkeypatch, so_tools):
    res, fake = _loop(tmp_path, monkeypatch, so_tools, [so_rec(-50, -2), so_rec(-30, 1)], max_iter=3)
    assert res["verdict"] == "PASS" and len(res["iterations"]) == 2, res["reason"]
    sess = [kw["env"] for cmd, kw in fake.calls if str(cmd[1]).endswith("eco2_run.sh")]
    assert [e["OT_ECO2_REF_TT"] for e in sess] == ["-60", "-50"]          # correlation reference = the seed's sign-off
    assert res["iterations"][1]["source"] == res["iterations"][0]["dir"]
    assert res["best"]["n"] == 2 and res["engine"] == "eco2"
    assert json.loads((Path(res["root"]) / "eco_loop.json").read_text())["verdict"] == "PASS"


def test_loop_stops_on_no_improvement(tmp_path, monkeypatch, so_tools):
    res, fake = _loop(tmp_path, monkeypatch, so_tools, [so_rec(-60, -5), so_rec(-60, -5)], max_iter=3)
    assert res["verdict"] == "EXHAUSTED" and len(res["iterations"]) == 1


def test_loop_refuses_more_than_live_max_iter(tmp_path, monkeypatch, so_tools):
    with pytest.raises(ValueError):
        _loop(tmp_path, monkeypatch, so_tools, [], max_iter=EL.MAX_ITER + 1)


def test_not_near_miss_runs_nothing(tmp_path, monkeypatch, so_tools):
    k = mk_kit(tmp_path)
    (k / "signoff" / "signoff.json").write_text(json.dumps(so_rec(-900, -300)))
    monkeypatch.setattr(EL, "eligible", lambda rec, p=None: (True, "fixture"))
    monkeypatch.setattr(EL, "near_miss", lambda rec, p=None: (False, ["setup -900"], []))
    fake = Fake([])
    res = X.run_loop(k, k / "signoff" / "signoff.json", root=tmp_path / "root", run=fake)
    assert res["verdict"] == "NOT_NEAR_MISS" and not fake.calls and not (tmp_path / "root").exists()


def test_session_script_contract():
    """the session keeps the clock frozen, measures both corners, records changes, and never reroutes a VT swap"""
    t = (HERE / "eco2_session.tcl").read_text()
    assert "ot_clk_freeze $out" in t and "ot_clk_freeze_assert eco2_drt" in t
    # one mode + scene per sign-off corner, each with the sign-off's own constraint block, routed SPEF in both
    assert "define_scene $c -mode $c" in t and "read_spef -corner $sc" in t and "ot_eco2_so_block" in t
    assert "set_clock_uncertainty 0 -setup" in t and "OT_ECO2_HOLD_UNC 25" in t     # fallback form only
    assert "OT_ECO2 CORRELATION" in t                                                # refuses uncorrelated timing
    assert "ot_eco_write_changes" in t and "ot_eco_lec_safe" in t
    assert "-allow_setup_violations" not in t.split("# Env")[1]          # hold repair stays setup-guarded
    c = (HERE / "eco_changes.tcl").read_text()
    assert "kind vt_swap" in c


def test_reroute_refreshes_route_record_and_dirty_route_stops(tmp_path, so_tools):
    k = mk_kit(tmp_path)
    lg = k / "run" / "logs" / "asap7" / NICK / "base" / "5_2_route.json"
    lg.write_text(json.dumps({"detailedroute__route__drc_errors": 7, "other": 1}))
    fake = Fake([so_rec(-20, 2)], eco={"changes": {"insert_buffer": 2, "net_dirty": 4}, "routed": 1, "drvs": 0, "antenna_nets": 0, "rerouted_nets": 4})
    it = X.iterate(1, k, tmp_path / "root", k, None, so_tools, 48, 8, run=fake)
    m = json.loads(Path(it["route_record"]["json"]).read_text())
    assert m["detailedroute__route__drc_errors"] == 0 and m["other"] == 1 and m["eco2__rerouted_nets"] == 4
    assert Path(it["route_record"]["json"] + ".seed").is_file()
    fake = Fake([], eco={"changes": {"insert_buffer": 2}, "routed": 1, "drvs": 3, "antenna_nets": 0})
    it = X.iterate(2, k, tmp_path / "root", k, None, so_tools, 48, 8, run=fake)
    assert it["status"] == "NOT_ROUTED_CLEAN" and "finish" not in names(fake)


def test_drc_seed_passes_marker_report(tmp_path, so_tools):
    k = mk_kit(tmp_path)
    rp = k / "run" / "reports" / "asap7" / NICK / "base"
    rp.mkdir(parents=True)
    (rp / "5_route_drc.rpt").write_text("violation type: Short\n\tsrcs: net:a net:VDD\n")
    fake = Fake([so_rec(-20, 2)])
    X.iterate(1, k, tmp_path / "root", k, None, so_tools, 48, 8, run=fake, prev={"tt": -20, "ff": 2, "drc": 7})
    env = [kw["env"] for cmd, kw in fake.calls if str(cmd[1]).endswith("eco2_run.sh")][0]
    assert env["OT_ECO2_DRC_RPT"] == f"/work/run/reports/asap7/{NICK}/base/5_route_drc.rpt"


def test_gates_follow_the_seed_signoff_fails(tmp_path, so_tools):
    k = mk_kit(tmp_path)
    fake = Fake([so_rec(-20, 2)])
    X.iterate(1, k, tmp_path / "root", k, None, so_tools, 48, 8, run=fake, prev={"tt": -60, "ff": -90, "drc": 0, "fails": ["setup_tt"]})
    env = [kw["env"] for cmd, kw in fake.calls if str(cmd[1]).endswith("eco2_run.sh")][0]
    assert env["OT_ECO2_GATES"] == "setup"
    t = (HERE / "eco2_session.tcl").read_text()
    assert '"hold" ni $::gates' in t


def test_repairs_use_steiner_trees_not_partial_global_routes():
    t = (HERE / "eco2_session.tcl").read_text()
    assert t.index("est::set_parasitics_src placement") < t.index("repair_timing -setup -setup_margin $sm -sequence vt_swap")


def test_finish_skips_kit_ir_like_the_kit_flow(monkeypatch, tmp_path):
    monkeypatch.delenv("OT_ECO2_KIT_IR", raising=False)
    assert "PWR_NETS_VOLTAGES= GND_NETS_VOLTAGES= " in X.finish_sh(tmp_path, 8, 40, "img", "docker")[2]
    monkeypatch.setenv("OT_ECO2_KIT_IR", "1")
    assert "PWR_NETS_VOLTAGES" not in X.finish_sh(tmp_path, 8, 40, "img", "docker")[2]


def test_reuse_session_finishes_a_copy_without_rerunning_the_session(tmp_path, so_tools, monkeypatch):
    k = mk_kit(tmp_path)
    first = Fake([so_rec(-20, 2)], finish_rc=2)
    it = X.iterate(1, k, tmp_path / "r1", k, None, so_tools, 48, 8, run=first)
    assert it["status"] == "ERROR" and "finish" in it["reason"]
    import subprocess

    class F2(Fake):
        def __call__(self, cmd, **kw):
            if cmd[0] == "cp":
                self.calls.append((cmd, kw))
                return subprocess.call(cmd)
            return super().__call__(cmd, **kw)
    second = F2([so_rec(-20, 2)])
    monkeypatch.setenv("OT_ECO2_REUSE_SESSION", str(tmp_path / "r1" / "x1"))
    it2 = X.iterate(1, k, tmp_path / "r2", k, None, so_tools, 48, 8, run=second)
    assert not any(str(c[1]).endswith("eco2_run.sh") for c, _ in second.calls if len(c) > 1)
    assert it2.get("reused_session", "").endswith("x1") and it2["status"] == "SIGNED", (it2.get("status"), it2.get("reason"))


def test_rcx_rounds_and_rejection_are_in_the_session_contract():
    t = (HERE / "eco2_session.tcl").read_text()
    assert "extract_parasitics -ext_model_file $rcx" in t and "read_spef -corner $sc $out/eco2_rcx.spef" in t
    assert t.index("extract_parasitics") > t.index("detailed_route -droute_end_iter")
    assert "OT_ECO2 REJECTED" in t and "OT_ECO2_ROUNDS" in t
    assert 'OT_ECO2_RCX_RULES="$(pv RCX_RULES)"' in (HERE / "eco2_run.sh").read_text()


def test_rejected_session_is_a_measured_no_gain_not_an_error(tmp_path, so_tools):
    k = mk_kit(tmp_path)

    class Rej(Fake):
        def __call__(self, cmd, **kw):
            if cmd[0] == "bash" and str(cmd[1]).endswith("eco2_run.sh"):
                self.calls.append((cmd, kw))
                Path(kw["env"]["OT_ECO2_LOG"]).write_text("OT_ECO2 REJECTED: re-extracted timing (TT -116.96 / FF 2.19) worse\n")
                return 1
            return super().__call__(cmd, **kw)
    it = X.iterate(1, k, tmp_path / "root", k, None, so_tools, 48, 8, run=Rej([so_rec(-20, 2)]))
    assert it["status"] == "REJECTED" and "-116.96" in it["reason"]


def test_session_runs_from_the_iteration_copy_of_the_runner(tmp_path, so_tools):
    k = mk_kit(tmp_path)
    fake = Fake([so_rec(-20, 2)])
    X.iterate(1, k, tmp_path / "root", k, None, so_tools, 48, 8, run=fake)
    cmd = [c for c, _ in fake.calls if str(c[1]).endswith("eco2_run.sh")][0]
    assert str(cmd[1]) == str(tmp_path / "root" / "x1" / "eco2_tools" / "eco2_run.sh")
    assert (tmp_path / "root" / "x1" / "eco2_tools" / "eco2_session.tcl").is_file()


def test_grt_noguide_nets_get_gcell_guides_before_drt():
    t = (HERE / "eco2_session.tcl").read_text()
    i = t.index("odb::dbGuide_create")
    assert t.index("global_route -allow_congestion") < i < t.index("detailed_route -droute_end_iter")


def test_routed_db_written_before_the_in_session_rcx():
    # extract_parasitics re-orders every dbWire (OpenRCX orderWires): the DB the finish and clk_freeze_check see must be
    # the one written before it (KV kv3_sys_SD_v1 rcx4: all 1497 clock wires changed after RCX, 0 kept nets re-routed)
    s = (HERE / "eco2_session.tcl").read_text()
    loop = s[s.index("for {set ::round 1}"):]
    assert loop.index("write_db $out/5_2_route.odb") < loop.index("extract_parasitics -ext_model_file")
    assert "$::db_written != $::last_routed_round" in s


def test_eco2_runs_in_the_kit_image_and_signs_off_in_stock(tmp_path, so_tools, monkeypatch):
    """P-ECO-IMAGE-NOT-KIT-IMAGE 11-29: a TOOL-ORPATCH kit (K/orfs_image) keeps its image for every OpenROAD step"""
    for v in ("OT_KIT_ORFS_IMAGE", "OT_GRT_TRANSITION_MODE", "OT_GRT_IMAGE", "OT_ECO_IMAGE"):
        monkeypatch.delenv(v, raising=False)
    orp = "openroad/orfs:asap7lock-ot5"
    k = mk_kit(tmp_path)
    (k / "orfs_image").write_text(orp + "\n")
    fake = Fake([so_rec(-20, 2)])
    it = X.iterate(1, k, tmp_path / "root", k, None, so_tools, 48, 8, run=fake)
    assert it["status"] == "SIGNED" and it["image"] == orp
    by = dict(zip(names(fake), [c for c, _ in fake.calls if c[0] != "rsync"]))
    sess = [kw for cmd, kw in fake.calls if str(cmd[1]).endswith("eco2_run.sh")][0]
    assert sess["env"]["OT_ECO_IMAGE"] == orp
    for n in ("finish", "mgd"):
        assert f" {orp} bash -lc" in str(by[n][2]), n
    assert str(by["clk"][3]) == orp and str(by["abstract"][7]) == orp
    so = [str(x) for x in by["signoff"]]
    assert so[so.index("--image") + 1] == EL.IMAGE


def test_vt_kit_appends_fillers_and_flop_libraries_once(tmp_path):
    cfg = tmp_path / "config.mk"
    cfg.write_text("export TC_NLDM_LIB_FILES = /work/nomcap/x\n")
    assert X.vt_kit(tmp_path, "") is False
    assert X.vt_kit(tmp_path, "lvt+slvt") is True
    t = cfg.read_text()
    assert "FILLER_ASAP7_75t_SL" in t and "SEQ_SLVT_TT" in t and "SEQ_LVT_FF" in t
    assert X.vt_kit(tmp_path, "lvt+slvt") is False


@pytest.mark.parametrize("opt", [None, "1"])
def test_drt_top_wrongway_opt_in_reaches_the_session_container(tmp_path, opt):
    """TOOL-DRT0255: eco2_run.sh with OT_ECO2_DRT_TOP_WRONGWAY=1 runs image ot6, passes the setting into the container and the container
    script exports OT_DRT_TOP_WRONGWAY for openroad; unset keeps the caller's image (fake docker records the command)."""
    import os
    import subprocess
    kit = tmp_path / "kit"
    base = kit / "run" / "results" / "asap7" / "n" / "base"
    base.mkdir(parents=True)
    for f in ("6_final.odb", "6_final.spef"):
        (base / f).write_text("x")
    (tmp_path / "clk_freeze.tcl").write_text("#\n")
    bindir = tmp_path / "bin"
    bindir.mkdir()
    (bindir / "docker").write_text('#!/bin/sh\n[ "$1" = run ] && printf "%s\\n" "$@" > "$FAKE_ARGS"\nexit 0\n')
    (bindir / "docker").chmod(0o755)
    env = {k: v for k, v in os.environ.items() if not k.startswith(("OT_ECO", "OT_KIT", "OT_DRT"))}
    # The fleet's noninteractive Bash startup would put its Docker shim ahead of this fixture.
    env.pop("BASH_ENV", None)
    env.update(PATH=f"{bindir}:{env['PATH']}", FAKE_ARGS=str(tmp_path / "args"), OT_ECO2_CLK_FREEZE=str(tmp_path / "clk_freeze.tcl"),
               OT_ECO_IMAGE="openroad/orfs:asap7lock-ot5")
    if opt:
        env["OT_ECO2_DRT_TOP_WRONGWAY"] = opt
    run = Path(__file__).resolve().parent / "eco2_run.sh"
    subprocess.run(["bash", str(run), str(kit), str(tmp_path / "out")], env=env, check=True, capture_output=True)
    args = (tmp_path / "args").read_text()
    assert ("openroad/orfs:asap7lock-ot6" in args.splitlines()) == bool(opt)
    assert ("openroad/orfs:asap7lock-ot5" in args.splitlines()) == (not opt)
    assert ("OT_ECO2_DRT_TOP_WRONGWAY=1" in args.splitlines()) == bool(opt)
    assert "ww=${OT_ECO2_DRT_TOP_WRONGWAY:-$(pv OT_DRT_TOP_WRONGWAY)}" in args and "export OT_DRT_TOP_WRONGWAY=1" in args


def test_router_zero_with_shorts_in_the_database_is_a_dirty_route(tmp_path, so_tools):
    """ECO-SHORT 12-05 (sle_hc0 pvcaa93304 c72dabec9742): the session's router reports 0 violations, the database it wrote
    holds clock-leaf / data shorts -> no finish, no sign-off, no route record with a zero"""
    k = mk_kit(tmp_path)
    fake = Fake([so_rec(-20, 2)], eco={"changes": {"insert_buffer": 4772, "net_dirty": 15430}, "routed": 1, "drvs": 0, "antenna_nets": 0}, shorts=6)
    it = X.iterate(1, k, tmp_path / "root", k, None, so_tools, 48, 8, run=fake)
    assert it["status"] == "NOT_ROUTED_CLEAN" and names(fake) == ["session", "scan"] and "route_record" not in it
    assert "6 net-to-net metal overlaps" in it["reason"] and "clknet_leaf_16_clk_t127 | net107931" in it["reason"]
    assert (tmp_path / "root" / "x1" / "eco2_tools" / "odb_short_scan.py").is_file()


def test_short_scan_that_does_not_run_is_reported_never_a_zero_and_never_an_eco_error(tmp_path, so_tools, monkeypatch):
    k = mk_kit(tmp_path)
    fake = Fake([so_rec(-20, 2)], shorts=None)
    it = X.iterate(1, k, tmp_path / "root", k, None, so_tools, 48, 8, run=fake)
    assert it["status"] == "SIGNED" and it["short_scan"]["status"] == "NOT_RUN" and "shorts" not in it["short_scan"]
    monkeypatch.setenv("OT_ECO2_SHORT_SCAN", "0")
    fake = Fake([so_rec(-20, 2)])
    it = X.iterate(2, k, tmp_path / "root", k, None, so_tools, 48, 8, run=fake)
    assert "scan" not in names(fake) and it["short_scan"]["status"] == "NOT_RUN"


def test_route_ends_before_drt_rewrites_frozen_nets():
    t = (HERE / "eco2_session.tcl").read_text()
    assert "set ::drt_end_iter [ot_drt_fixed_end_iter [env_or OT_ECO2_DRT_END_ITER 64]]" in t


def test_nonport_hold_scope_is_opt_in_and_applied_after_the_correlation():
    t = (Path(__file__).resolve().parent / "eco2_session.tcl").read_text()
    a, b = t.index('say "CORRELATION'), t.index("OT_ECO2_HOLD_NONPORT 0] eq")
    assert a < b and "set_false_path -hold -from [all_inputs -no_clocks]" in t[b:b + 600]
