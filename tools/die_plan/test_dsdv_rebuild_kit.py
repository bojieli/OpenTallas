"""dsdv_rebuild_kit: old kit -> stack13 + exact pads + narrow defines, manifest, check.  No OpenROAD.
    python3 -m pytest -q tools/die_plan/test_dsdv_rebuild_kit.py"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dsdv_rebuild_kit as D  # noqa: E402
import gen_phys as G  # noqa: E402
import stack13 as S  # noqa: E402
import test_stack13 as T  # noqa: E402

sys.path.insert(0, str(HERE.parent / "autopilot"))
import stage1_resume as R  # noqa: E402


def old_kit(tmp_path, pins):
    tmp_path.mkdir(parents=True, exist_ok=True)
    k = T.make_kit(tmp_path)
    (k / "stack14_kit.json").unlink()
    (k / "config.mk").write_text("export MAX_ROUTING_LAYER = M9\nexport DIE_AREA = 0 0 100 100\nexport VERILOG_DEFINES = -DSYNTHESIS -DDSFD_PQ_STATIC_X2\n")
    (k / "plan_pins.json").write_text(json.dumps({"pins": pins}))
    b = k / "run/results/asap7/dp_x/base"
    b.mkdir(parents=True)
    for n in ("1_2_yosys.v", "1_synth.odb", "2_floorplan.odb", "1_2_yosys.sdc"):
        (b / n).write_text(n)
    return k


PINS = [dict(name="clk_t1", layer="M7", x=10.0, y=20.0), dict(name="clk_t2", layer="M7", x=30.0, y=40.0), dict(name="arst_n", layer="M7", x=50.0, y=60.0)]


def test_rebuild_adds_stack13_exact_pads_and_manifest(tmp_path, monkeypatch):
    src = old_kit(tmp_path / "a", PINS)
    monkeypatch.setattr(S, "plan_taps", lambda plan, tn: [(10.05, 20.0), (99.0, 99.0)])      # a plan tap 0.05 um off the first clock pin
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    out = tmp_path / "out" / "kit"
    out.parent.mkdir()
    ok, man = D.rebuild(src, out, plan, "dp_x", narrow=True)
    assert ok, man["check"]
    c = man["check"]
    assert c["config_has_stack13_block"] and c["stack13_lef"] and c["pins_without_hook"] == 0 and c["pad_hooks"] >= c["clock_pins"] == 3
    assert (30.0, 40.0) in [tuple(t) for t in json.loads((out / "stack13_kit.json").read_text())["taps"]]
    assert "config.mk" in man["changed"] and "stack13.lef" in man["added"] and (out / "dsdv_rebuild_manifest.json").is_file()
    assert man["narrow_defines_added"] and "-DOT_S81SL_XS4_NARROW" in (out / "config.mk").read_text()
    b = out / "run/results/asap7/dp_x/base"
    assert not (b / "1_2_yosys.v").exists() and not (b / "1_synth.odb").exists() and not (b / "2_floorplan.odb").exists()   # re-synthesise; no old-LEF odb
    assert (src / "run/results/asap7/dp_x/base/1_synth.odb").is_file() and "STACK13" not in (src / "config.mk").read_text()      # the source kit is untouched


def test_check_fails_on_a_missing_pad_hook_and_a_missing_block(tmp_path, monkeypatch):
    src = old_kit(tmp_path / "a", PINS)
    monkeypatch.setattr(S, "plan_taps", lambda plan, tn: [(10.0, 20.0)])
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    out = tmp_path / "o" / "kit"
    out.parent.mkdir()
    D.rebuild(src, out, plan, "dp_x")
    ok, c = D.check(out)
    assert ok
    rec = json.loads((out / "stack13_kit.json").read_text())
    rec["taps"] = [t for t in rec["taps"] if tuple(t) != (30.0, 40.0)]                 # one clock pin loses its pad hook
    (out / "stack13_kit.json").write_text(json.dumps(rec))
    ok, c = D.check(out)
    assert not ok and c["pins_without_hook"] == 1
    (out / "config.mk").write_text((out / "config.mk").read_text().replace("# STACK13 BEGIN", "# X"))
    assert not D.check(out)[0]
    assert not D.check(src)[0]                                                       # an old kit fails


def test_refuses_an_existing_output_and_narrow_is_idempotent(tmp_path, monkeypatch):
    src = old_kit(tmp_path / "a", PINS)
    k = tmp_path / "x"
    k.mkdir()
    try:
        D.copy_kit(src, k)
        assert False
    except SystemExit:
        pass
    (src / "config.mk").write_text((src / "config.mk").read_text().replace("-DSYNTHESIS", "-DSYNTHESIS " + " ".join(D.NARROW_DEFINES)))
    assert D.set_narrow(src)[0] is False


STALE = ["resume.json", ".resume_from", ".kit_resume_inputs.json", ".kwrs_done.synth", ".ot-job-1.json", "FAIL_route", "lec_async.on", "lec_async.identity",
         "lec_async.rc", "lec_run.log"]
TAPS = [(10.0, 20.0), (30.0, 40.0), (50.0, 60.0)]


def test_rebuild_strips_stale_state_and_logs_each_item(tmp_path, monkeypatch, capsys):
    src = old_kit(tmp_path / "a", PINS)
    for n in STALE:
        (src / n).write_text("x")
    (src / "lec").mkdir()
    (src / "lec" / "lec.json").write_text("{}")
    (src / "lec_async.sh").write_text("#!/bin/bash\n")        # the generator script stays
    monkeypatch.setattr(S, "plan_taps", lambda plan, tn: TAPS)
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    out = tmp_path / "o" / "kit"
    out.parent.mkdir()
    ok, man = D.rebuild(src, out, plan, "dp_x", narrow=True)
    err = capsys.readouterr().err
    assert ok, man["check"]
    for n in STALE + ["lec"]:
        assert not (out / n).exists(), n
        assert "DSDV_REBUILD STRIP stale state %s\n" % n in err, n
    assert sorted(man["stripped_stale"]) == sorted(STALE + ["lec"])
    assert (out / "lec_async.sh").is_file() and (src / "resume.json").is_file()             # generator script kept; the source is untouched
    assert man["check"]["stale_state"] == []


def test_check_refuses_a_kit_still_carrying_stale_state(tmp_path, monkeypatch):
    src = old_kit(tmp_path / "a", PINS)
    monkeypatch.setattr(S, "plan_taps", lambda plan, tn: TAPS)
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    out = tmp_path / "o" / "kit"
    out.parent.mkdir()
    ok, man = D.rebuild(src, out, plan, "dp_x")
    assert ok and D.stale_state(out) == []
    (out / "resume.json").write_text("{}")
    (out / "lec_async.on").write_text("")
    ok, r = D.check(out)
    assert not ok and r["stale_state"] == ["lec_async.on", "resume.json"]
    assert D.main(["check", str(out)]) == 1
    (out / "resume.json").unlink()
    (out / "lec_async.on").unlink()
    (out / "run/results/asap7/dp_x/base/3_place.odb").write_text("old")                    # an old-LEF odb under run/ is stale too
    assert D.check(out)[1]["stale_state"] == ["run/results/asap7/dp_x/base/3_place.odb"]
    assert D.check(out, keep_run=True)[0]


# pre-12-06 shape (md5 4122a5438ba0cfe261a04b8116387162): runs hold_gate.tcl, no OT_S1 token anywhere.  NEW_DRV is a real emitted template (contract, not a hand-spelled guard).
OLD_DRV = "#!/bin/bash\n# pre-12-06 driver\nbash -lc 'openroad -exit /work/hold_gate.tcl; touch lec_async.on'\n"
NEW_DRV = G.RUN_KIT


def drv_setup(tmp_path, monkeypatch, sibling=None):
    src = old_kit(tmp_path / "a", PINS)
    monkeypatch.setattr(S, "plan_taps", lambda plan, tn: TAPS)
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    gen = tmp_path / "gen"
    gen.mkdir()
    if sibling is not None:
        (gen / "run_kit.sh").write_text(sibling)
    return src, plan, gen / "kit", gen


def test_driver_reason_contract_against_real_emitted_templates():
    """TEST THE CONTRACT, NOT A SNAPSHOT: every driver template gen_phys emits passes, whatever its escaping.  RUN_DIE emits a docker line matching
    neither stage1_resume anchor and is never retrofitted: a check over docker lines instead of kit runners would trip on it."""
    for name in ("RUN_KIT", "RUN_DIE"):
        assert D.driver_reason(getattr(G, name)) is None, name
    assert "hold_gate.tcl" in G.RUN_KIT and "hold_gate.tcl" not in G.RUN_DIE
    retro, missed, fatal = R.stage1_runner(G.RUN_KIT)                  # the retrofitted form
    assert not fatal and D.driver_reason(retro) is None


def test_driver_reason_refuses_only_hold_gate_without_ot_s1():
    assert D.driver_reason(OLD_DRV)
    assert D.driver_reason("#!/bin/bash\necho no gate\n") is None
    for spelled in ('-e OT_S1="$S1"', '[ -z \\"\\$OT_S1\\" ]', "[ -z \"$OT_S1\" ]", "# anything OT_S1"):
        assert D.driver_reason("openroad hold_gate.tcl " + spelled) is None, spelled


def test_stale_sibling_driver_is_refused_by_rebuild_and_check(tmp_path, monkeypatch, capsys):
    src, plan, out, gen = drv_setup(tmp_path, monkeypatch, OLD_DRV)
    try:
        D.rebuild(src, out, plan, "dp_x")
        assert False
    except SystemExit as e:
        assert e.code not in (0, None)
    err = capsys.readouterr().err
    assert "DSDV_REBUILD REFUSE driver %s" % (gen / "run_kit.sh") in err and "missing OT_S1 token" in err and not out.exists()
    (gen / "run_kit.sh").write_text(NEW_DRV)
    ok, man = D.rebuild(src, out, plan, "dp_x")
    assert ok and man["check"]["driver_stage1_ok"] is True
    (gen / "run_kit.sh").write_text(OLD_DRV)
    ok, r = D.check(out)
    assert not ok and r["driver_stage1_ok"] is False and D.main(["check", str(out)]) == 1


def test_no_sibling_driver_is_not_an_error(tmp_path, monkeypatch):
    src, plan, out, gen = drv_setup(tmp_path, monkeypatch)
    ok, man = D.rebuild(src, out, plan, "dp_x")
    assert ok and man["check"]["driver_stage1_ok"] is None and man["driver"]["installed"] is None


def test_driver_option_installs_beside_kit_and_manifest_has_both_md5s(tmp_path, monkeypatch, capsys):
    src, plan, out, gen = drv_setup(tmp_path, monkeypatch)
    (src.parent / "run_kit.sh").write_text(OLD_DRV)                # the source kit's own (stale) driver
    good = tmp_path / "good_run_kit.sh"
    good.write_text(NEW_DRV)
    ok, man = D.rebuild(src, out, plan, "dp_x", driver=good)
    err = capsys.readouterr().err
    assert ok and (gen / "run_kit.sh").read_text() == NEW_DRV and (gen / "run_kit.sh").stat().st_mode & 0o111
    d = man["driver"]
    assert d["installed"]["md5"] == hashlib.md5(NEW_DRV.encode()).hexdigest() and d["installed"]["stage1_ok"] and d["installed"]["sha256"]
    assert d["source"]["md5"] == hashlib.md5(OLD_DRV.encode()).hexdigest() and d["source"]["stage1_ok"] is False
    assert "DSDV_REBUILD DRIVER stale source %s" % d["source"]["md5"] in err
    bad = tmp_path / "bad.sh"
    bad.write_text(OLD_DRV)
    try:
        D.rebuild(src, tmp_path / "gen2" / "kit", plan, "dp_x", driver=bad)
        assert False
    except SystemExit as e:
        assert e.code not in (0, None)


def test_rt_driver_is_used_when_present_and_missing_is_not_an_error(tmp_path, monkeypatch):
    src, plan, out, gen = drv_setup(tmp_path, monkeypatch)
    rt = tmp_path / "rt"
    (rt / "tools/die_plan").mkdir(parents=True)
    monkeypatch.setenv("OT_TOOLSTALE_RT", str(rt))
    ok, man = D.rebuild(src, out, plan, "dp_x")                       # rt ships no run_kit.sh
    assert ok and man["driver"]["installed"] is None and not (gen / "run_kit.sh").exists()
    (rt / "tools/die_plan/run_kit.sh").write_text(NEW_DRV)
    ok, man = D.rebuild(src, gen / "kit2", plan, "dp_x")
    assert ok and (gen / "run_kit.sh").read_text() == NEW_DRV and man["driver"]["installed"]["stage1_ok"]


# ---- macro views from the plan (COORD 12-18; S81-DSDV-PREFLOOR: vl3s kits carried xrt1.lef 88d1ce73, the plan names view_eol_views_1130 c1f0a4ab) ----
# The plan is a real partition type run through the real resolver (gen_phys.type_macros + cores.resolve); only the plan loader is replaced.
import types as _types  # noqa: E402


OBS_M1 = "    LAYER M1 ;\n      RECT 0 0 1 1 ;\n"


def lef_text(pins, size=(20.0, 10.0), master="ot_m", y1=1.2, uses=None, dirs=None, obs=OBS_M1):
    uses, dirs = uses or {}, dirs or {}
    body = "".join("  PIN %s\n%s%s    PORT\n      LAYER M5 ;\n        RECT %.3f 1.0 %.3f %.3f ;\n    END\n  END %s\n" % (
                   p, "    DIRECTION %s ;\n" % dirs[p] if p in dirs else "", "    USE %s ;\n" % uses[p] if p in uses else "", i * 1.0, i * 1.0 + 0.1, y1, p)
                   for i, p in enumerate(pins))
    return "VERSION 5.8 ;\nMACRO %s\n  CLASS BLOCK ;\n  ORIGIN 0 0 ;\n  SIZE %g BY %g ;\n%s  OBS\n%s  END\nEND %s\nEND LIBRARY\n" % (
        master, size[0], size[1], body, obs, master)


MPINS = ["a", "b", "clk"]
OLD_LEF = lef_text(MPINS)                       # the stale view the source kit carries
NEW_LEF = lef_text(MPINS, y1=1.4)               # the plan view: same SIZE, same pins, pin rects changed (the line-end fix shape)
MACRO_CFG = "export ADDITIONAL_LEFS = /work/macros/ot_m.lef\nexport ADDITIONAL_LIBS = /work/macros/ot_m_tt.lib\nexport BC_LIB_FILES = /work/macros/ot_m_ff.lib\n"


def view_setup(tmp_path, monkeypatch, plan_lef=NEW_LEF, plan_lef_rel="views/eol_1130/ot_m.lef", extra_type=None, ff_regen=True, cfg=MACRO_CFG,
               src_files=None, root_files=None):
    src = old_kit(tmp_path / "a", PINS)
    (src / "config.mk").write_text((src / "config.mk").read_text() + cfg)
    (src / "macros").mkdir()
    (src / "macros/ot_m.lef").write_text(OLD_LEF)
    (src / "macros/ot_m_tt.lib").write_text("library(old_tt) {}\n")
    (src / "macros/ot_m_ff.lib").write_text("library(old_ff) {}\n")
    root = tmp_path / "repo"
    (root / "views/signed_1104").mkdir(parents=True)
    (root / "views/signed_1104/ot_m_tt.lib").write_text("library(old_tt) {}\n")          # TT unchanged
    (root / "views/signed_1104/ot_m_ff.lib").write_text("library(regen_ff) {}\n" if ff_regen else "library(old_ff) {}\n")   # FF regenerated (FF-LIB-REGEN 11-24)
    if plan_lef is not None:
        (root / plan_lef_rel).parent.mkdir(parents=True, exist_ok=True)
        (root / plan_lef_rel).write_text(plan_lef)
    for n, b in (src_files or {}).items():
        (src / "macros" / n).write_bytes(b)
    for n, b in (root_files or {}).items():
        (root / n).parent.mkdir(parents=True, exist_ok=True)
        (root / n).write_bytes(b)
    t = dict(hard_cores=[dict(inst="u_m", module="ot_m", lef=plan_lef_rel, lib="views/signed_1104/ot_m_tt.lib", origin_um=[1.0, 1.0])], **(extra_type or {}))
    monkeypatch.setattr(D, "load_plan", lambda plan: _types.SimpleNamespace(types={"dp_x": t}))
    monkeypatch.setattr(S, "plan_taps", lambda plan, tn: TAPS)
    monkeypatch.delenv("OT_SIGNED_VIEW_SHA", raising=False)
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    out = tmp_path / "o" / "kit"
    out.parent.mkdir()
    return src, plan, out, root


def sha_t(t):
    return hashlib.sha256(t.encode()).hexdigest()


def refused(capsys, fn):
    try:
        fn()
    except SystemExit as e:
        assert e.code not in (0, None)
        return capsys.readouterr().err
    assert False, "not refused"


def test_stale_source_view_is_replaced_by_the_plan_view_and_recorded(tmp_path, monkeypatch, capsys):
    src, plan, out, root = view_setup(tmp_path, monkeypatch)
    ok, man = D.rebuild(src, out, plan, "dp_x", view_root=root, accept_lib_change="FF-LIB-REGEN 11-24 exact FF")
    err = capsys.readouterr().err
    assert ok, man["check"]
    assert (out / "macros/ot_m.lef").read_text() == NEW_LEF and (src / "macros/ot_m.lef").read_text() == OLD_LEF      # source untouched
    assert (out / "macros/ot_m_ff.lib").read_text() == "library(regen_ff) {}\n"
    assert man["macro_views"]["lib_changes"] == [dict(name="ot_m_ff.lib", kit_current_sha256=sha_t("library(old_ff) {}\n"),
                                                      resolved_sha256=sha_t("library(regen_ff) {}\n"), resolved_path=str(root / "views/signed_1104/ot_m_ff.lib"),
                                                      accepted=True, reason="FF-LIB-REGEN 11-24 exact FF")]
    assert "DSDV_REBUILD LIB-CHANGE re-stage ot_m_ff.lib kit %s -> plan %s" % (sha_t("library(old_ff) {}\n"), sha_t("library(regen_ff) {}\n")) in err
    v = {r["name"]: r for r in man["macro_views"]["files"]}
    assert man["macro_views"]["mode"] == "plan" and sorted(v) == ["ot_m.lef", "ot_m_ff.lib", "ot_m_tt.lib"]
    lef = v["ot_m.lef"]
    assert lef["source_sha256"] == sha_t(OLD_LEF) and lef["resolved_sha256"] == sha_t(NEW_LEF) and lef["changed"] is True
    assert lef["resolved_path"] == str(root / "views/eol_1130/ot_m.lef") and lef["master"] == "ot_m"
    assert lef["lef_compare"]["design_change"] is False and lef["lef_compare"]["pins_rects_changed"] == 3
    assert v["ot_m_tt.lib"]["changed"] is False and v["ot_m_ff.lib"]["changed"] is True
    assert "macros/ot_m.lef" in man["changed"] and "macros/ot_m_ff.lib" in man["changed"] and "macros/ot_m_tt.lib" not in man["changed"]
    assert "DSDV_REBUILD VIEW ot_m.lef %s -> %s" % (sha_t(OLD_LEF)[:12], sha_t(NEW_LEF)[:12]) in err and "3 of 3 pins differ in rects" in err


def test_a_kit_macro_the_plan_does_not_resolve_is_refused(tmp_path, monkeypatch, capsys):
    src, plan, out, root = view_setup(tmp_path, monkeypatch)
    (src / "config.mk").write_text((src / "config.mk").read_text() + "export ADDITIONAL_LEFS += /work/macros/ot_orphan.lef\n")
    (src / "macros/ot_orphan.lef").write_text(lef_text(["x"], master="ot_orphan"))
    err = refused(capsys, lambda: D.rebuild(src, out, plan, "dp_x", view_root=root))
    assert "DSDV_REBUILD REFUSE view ot_orphan.lef: listed by the kit config, not resolved by plan type dp_x" in err and not out.exists()


def test_a_missing_resolved_view_is_refused_never_the_stale_copy_kept(tmp_path, monkeypatch, capsys):
    src, plan, out, root = view_setup(tmp_path, monkeypatch, plan_lef=None)            # the plan names a LEF the view root does not carry
    err = refused(capsys, lambda: D.rebuild(src, out, plan, "dp_x", view_root=root))
    assert "DSDV_REBUILD REFUSE view ot_m.lef: plan view %s missing or unreadable" % (root / "views/eol_1130/ot_m.lef") in err and not out.exists()


def test_size_or_pin_set_change_is_refused_without_the_flag(tmp_path, monkeypatch, capsys):
    cases = ((lef_text(MPINS, size=(21.6, 10.0)), "SIZE (20.0, 10.0) -> (21.6, 10.0)"), (lef_text(MPINS + ["d"]), "pin set: 0 removed [], 1 added ['d']"),
             (lef_text(MPINS[:2]), "pin set: 1 removed ['clk'], 0 added []"))
    for i, (plan_lef, why) in enumerate(cases):
        sub = tmp_path / ("c%d" % i)
        src, plan, out, root = view_setup(sub, monkeypatch, plan_lef=plan_lef, ff_regen=False)
        err = refused(capsys, lambda: D.rebuild(src, out, plan, "dp_x", view_root=root))
        assert "DSDV_REBUILD REFUSE view ot_m.lef: plan view" in err and why in err and "--allow-view-design-change" in err and not out.exists(), why
        ok, man = D.rebuild(src, out, plan, "dp_x", view_root=root, allow_view_change=True)
        row = {r["name"]: r for r in man["macro_views"]["files"]}["ot_m.lef"]
        assert ok and (out / "macros/ot_m.lef").read_text() == plan_lef and row["lef_compare"]["design_change"] and man["macro_views"]["allow_view_design_change"]


def test_power_only_pin_additions_are_allowed_and_recorded_other_additions_are_not(tmp_path, monkeypatch, capsys):
    """COORD 12-18 ruling 1: pins ADDED with USE POWER / GROUND are not a design change; the same names without a power USE are"""
    pwr = lef_text(MPINS + ["VDD", "VSS"], uses=dict(VDD="POWER", VSS="GROUND"))
    src, plan, out, root = view_setup(tmp_path / "p", monkeypatch, plan_lef=pwr, ff_regen=False)
    ok, man = D.rebuild(src, out, plan, "dp_x", view_root=root)
    err = capsys.readouterr().err
    c = {r["name"]: r for r in man["macro_views"]["files"]}["ot_m.lef"]["lef_compare"]
    assert ok and (out / "macros/ot_m.lef").read_text() == pwr and c["design_change"] is False and c["power_pins_added"] == ["VDD", "VSS"]
    assert "DSDV_REBUILD VIEW ot_m.lef power pins added (allowed): ['VDD', 'VSS']" in err
    sig = lef_text(MPINS + ["VDD", "VSS"], uses=dict(VDD="SIGNAL"))
    src, plan, out, root = view_setup(tmp_path / "s", monkeypatch, plan_lef=sig, ff_regen=False)
    err = refused(capsys, lambda: D.rebuild(src, out, plan, "dp_x", view_root=root))
    assert "pin set: 0 removed [], 2 added ['VDD', 'VSS']" in err and not out.exists()


def test_a_lib_change_is_refused_without_a_reason_and_listed(tmp_path, monkeypatch, capsys):
    """COORD 12-18 rulings 2-3: a TT/FF .lib that differs from the kit's current bytes is a timing change; refused without --accept-lib-change
    REASON (non-empty), and every such lib is printed with both shas either way"""
    src, plan, out, root = view_setup(tmp_path, monkeypatch, plan_lef=OLD_LEF)            # only the FF lib differs
    err = refused(capsys, lambda: D.rebuild(src, out, plan, "dp_x", view_root=root))
    old, new = sha_t("library(old_ff) {}\n"), sha_t("library(regen_ff) {}\n")
    assert "DSDV_REBUILD LIB-CHANGE WOULD re-stage ot_m_ff.lib kit %s -> plan %s" % (old, new) in err
    assert "DSDV_REBUILD REFUSE view ot_m_ff.lib: plan lib" in err and "a timing change; --accept-lib-change REASON" in err and not out.exists()
    for blank in ("", "   "):
        err = refused(capsys, lambda: D.rebuild(src, out, plan, "dp_x", view_root=root, accept_lib_change=blank))
        assert "--accept-lib-change needs a non-empty reason" in err and not out.exists()
    assert D.main([str(src), str(out), "--plan", str(plan), "--type", "dp_x", "--view-root", str(root), "--accept-lib-change", "ffexact regen"]) == 0
    m = json.loads((out / "dsdv_rebuild_manifest.json").read_text())["macro_views"]
    assert m["accept_lib_change"] == "ffexact regen" and [(x["name"], x["kit_current_sha256"], x["resolved_sha256"], x["reason"]) for x in m["lib_changes"]] == [
        ("ot_m_ff.lib", old, new, "ffexact regen")]


REAL_T6 = HERE / "fixtures/dsdv_c1x_C__t6_hard_cores.json"
REPO = HERE.parent.parent
OLD_NF = "physical/die_plan/s81/cores/views/xfin_signed_1104/ot_s81dv_norm_finish/"      # the vl3s kit's norm_finish bytes (3c20c9ef / 9e1f1f4d / 4d02cc6b)
OLD_XR = "physical/die_plan/s81/cores/views/xrt_rfj_1104/ot_s81sl_xrt1/"                  # the vl3s kit's xrt1 LEF (88d1ce73) and TT lib


def test_real_t6_type_stays_refused_on_norm_finish_until_the_lib_flag(tmp_path, monkeypatch, capsys):
    """COORD 12-18 ruling 4, real data: the real dsdv_slice_c1x_C__t6 hard_cores (fixture, verbatim from the 12-08 plan) and the committed view
    files.  The source kit carries the vl3s bytes; the plan names xfin_signed_1126sgn for norm_finish (VDD/VSS added, new TT and FF libs) and
    view_eol_views_1130 for xrt1.  No flag: refused, naming the lib change.  With the flag: taken, the record carries flag, reason, both shas."""
    src = old_kit(tmp_path / "a", PINS)
    (src / "macros").mkdir()
    files = {"ot_s81dv_norm_finish.lef": OLD_NF, "ot_s81dv_norm_finish_tt.lib": OLD_NF, "ot_s81dv_norm_finish_ff.lib": OLD_NF,
             "ot_s81sl_xrt1.lef": OLD_XR, "ot_s81sl_xrt1_tt.lib": OLD_XR, "ot_s81sl_xrt1_ff.lib": OLD_XR}
    for n, d in files.items():
        shutil.copyfile(REPO / d / n, src / "macros" / n)
    # the norm_finish FF lib is NOT named by config.mk (review 12-18 item 4): it must still be listed and held to the lib rule
    (src / "config.mk").write_text((src / "config.mk").read_text() + "".join("export ADDITIONAL_LEFS += /work/macros/%s\n" % n for n in files
                                                                             if n != "ot_s81dv_norm_finish_ff.lib"))
    t = json.loads(REAL_T6.read_text())
    monkeypatch.setattr(D, "load_plan", lambda plan: _types.SimpleNamespace(types={t["type"]: dict(hard_cores=t["hard_cores"])}))
    monkeypatch.setattr(S, "plan_taps", lambda plan, tn: TAPS)
    monkeypatch.delenv("OT_SIGNED_VIEW_SHA", raising=False)
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    out = tmp_path / "o" / "kit"
    out.parent.mkdir()
    err = refused(capsys, lambda: D.rebuild(src, out, plan, t["type"], view_root=REPO))
    assert "DSDV_REBUILD REFUSE view ot_s81dv_norm_finish_tt.lib: plan lib" in err and "DSDV_REBUILD REFUSE view ot_s81dv_norm_finish_ff.lib: plan lib" in err
    assert "DSDV_REBUILD LIB-CHANGE WOULD re-stage ot_s81dv_norm_finish_ff.lib kit 4d02cc6bf3ed" in err
    # OBS changes are design changes (review 12-18 item 3): the 1126sgn norm_finish LEF adds full-cover OBS on M1-M5/RVTN/RVTP (the 1104 view had
    # none there); the 1130 xrt1 line-end fix adds OBS rects on M5 (+1598) and M6 (+1075).  Same SIZE, same pins, same USE/DIRECTION for both.
    assert "DSDV_REBUILD REFUSE view ot_s81dv_norm_finish.lef: plan view" in err and "OBS summary" in err
    assert "DSDV_REBUILD REFUSE view ot_s81sl_xrt1.lef: plan view" in err and "(layers ['M5', 'M6'])" in err and not out.exists()
    err = refused(capsys, lambda: D.rebuild(src, out, plan, t["type"], view_root=REPO, accept_lib_change="take xfin_signed_1126sgn norm_finish"))
    assert "REFUSE view ot_s81dv_norm_finish.lef" in err and "_tt.lib: plan lib" not in err and not out.exists()       # one flag is not both
    ok, man = D.rebuild(src, out, plan, t["type"], view_root=REPO, accept_lib_change="take xfin_signed_1126sgn norm_finish", allow_view_change=True)
    v = {r["name"]: r for r in man["macro_views"]["files"]}
    assert ok and v["ot_s81sl_xrt1.lef"]["resolved_sha256"].startswith("c1f0a4ab6350") and v["ot_s81sl_xrt1.lef"]["lef_compare"]["pins_rects_changed"] == 37
    xo = v["ot_s81sl_xrt1.lef"]["lef_compare"]["obs"]
    assert xo["changed"] and xo["source"]["layers"]["M5"][0] == 35353 and xo["plan"]["layers"]["M5"][0] == 36951 and xo["plan"]["layers"]["M6"][0] == 12333
    assert v["ot_s81sl_xrt1.lef"]["lef_compare"]["pin_attr_changed"] == 0 and man["macro_views"]["allow_view_design_change"] is True
    nf = v["ot_s81dv_norm_finish.lef"]["lef_compare"]
    assert nf["power_pins_added"] == ["VDD", "VSS"] and nf["design_change"] and nf["obs"]["changed"] and nf["pin_attr_changed"] == 0
    assert v["ot_s81dv_norm_finish_ff.lib"]["listed"] is False and man["macro_views"]["unlisted"] == ["ot_s81dv_norm_finish_ff.lib"]
    assert (out / "macros/ot_s81dv_norm_finish_ff.lib").read_bytes() == (REPO / "physical/die_plan/s81/cores/views/xfin_signed_1126sgn/ot_s81dv_norm_finish/ot_s81dv_norm_finish_ff.lib").read_bytes()
    lc = {x["name"]: x for x in man["macro_views"]["lib_changes"]}
    assert sorted(lc) == ["ot_s81dv_norm_finish_ff.lib", "ot_s81dv_norm_finish_tt.lib"]
    assert lc["ot_s81dv_norm_finish_tt.lib"]["kit_current_sha256"].startswith("9e1f1f4d544d") and lc["ot_s81dv_norm_finish_tt.lib"]["resolved_sha256"].startswith("322d149e80d3")
    assert all(x["accepted"] and x["reason"] == "take xfin_signed_1126sgn norm_finish" for x in lc.values())
    assert json.loads((out / "dsdv_rebuild_manifest.json").read_text())["macro_views"]["accept_lib_change"] == "take xfin_signed_1126sgn norm_finish"


def test_keep_source_views_keeps_the_old_view_and_says_so(tmp_path, monkeypatch, capsys):
    src, plan, out, root = view_setup(tmp_path, monkeypatch, plan_lef=None)            # even an unresolvable plan: nothing is resolved
    ok, man = D.rebuild(src, out, plan, "dp_x", view_root=root, keep_source_views=True)
    err = capsys.readouterr().err
    assert ok and (out / "macros/ot_m.lef").read_text() == OLD_LEF and (out / "macros/ot_m_ff.lib").read_text() == "library(old_ff) {}\n"
    mv = man["macro_views"]
    assert mv["mode"] == "keep_source_views" and all(r["changed"] is False for r in mv["files"]) and len(mv["files"]) == 3
    assert {r["name"]: r["source_sha256"] for r in mv["files"]}["ot_m.lef"] == sha_t(OLD_LEF)
    assert "--keep-source-views" in err and not any(k.startswith("macros/") for k in man["changed"])
    assert json.loads((out / "dsdv_rebuild_manifest.json").read_text())["macro_views"]["mode"] == "keep_source_views"


def test_a_master_gen_phys_rewrites_in_place_is_refused(tmp_path, monkeypatch, capsys):
    src, plan, out, root = view_setup(tmp_path, monkeypatch, extra_type=dict(core_cut_keepout=True))
    err = refused(capsys, lambda: D.rebuild(src, out, plan, "dp_x", view_root=root))
    assert "DSDV_REBUILD REFUSE view ot_m.lef: gen_phys rewrites the staged LEF of ot_m in place (core_cut_keepout)" in err and not out.exists()


def test_kit_macro_files_reads_every_config_list(tmp_path):
    k = tmp_path / "k"
    (k / "macros").mkdir(parents=True)
    (k / "config.mk").write_text(MACRO_CFG + "export ADDITIONAL_GDS = /work/macros/ot_m.gds \\\n  /work/macros/ot_n.gds\n")
    (k / "macros/ot_m.gds.json").write_text("{}")
    assert D.kit_macro_files(k) == ["ot_m.gds", "ot_m.gds.json", "ot_m.lef", "ot_m_ff.lib", "ot_m_tt.lib", "ot_n.gds"]


# ---- FF-lib daemon (COORD 12-18): --no-ff-swap is explicit, default off prints the risk and the probed daemon state; the probe is stubbed ----
def probe(monkeypatch, sc, pr):
    monkeypatch.setattr(D, "_ff_systemctl", lambda: sc)
    monkeypatch.setattr(D, "_ff_process", lambda: pr)


def test_ff_daemon_state_combines_the_two_probes_and_never_raises(monkeypatch):
    for sc, pr, want in (("active", None, "active"), (None, True, "active"), ("inactive", True, "active"), ("inactive", False, "inactive"),
                         (None, False, "inactive"), ("inactive", None, "unknown"), (None, None, "unknown")):
        probe(monkeypatch, sc, pr)
        assert D.ff_daemon_state()["state"] == want, (sc, pr)

    def boom():
        raise RuntimeError("no proc")
    monkeypatch.setattr(D, "_ff_process", boom)
    assert D.ff_daemon_state() == dict(state="unknown", systemctl="unknown", process="unknown")


def test_without_no_ff_swap_no_marker_and_the_risk_is_printed_and_recorded(tmp_path, monkeypatch, capsys):
    for i, (sc, pr, want) in enumerate((("active", True, "active"), ("inactive", False, "inactive"), (None, None, "unknown"))):
        src = old_kit(tmp_path / ("a%d" % i), PINS)
        (src / D.FF_OPTOUT).write_text("an old lane's opt-out\n")                       # an inherited marker is not an opt-out of this rebuild
        monkeypatch.setattr(S, "plan_taps", lambda plan, tn: TAPS)
        probe(monkeypatch, sc, pr)
        plan = tmp_path / "plan.json"
        plan.write_text("{}")
        out = tmp_path / ("o%d" % i) / "kit"
        out.parent.mkdir()
        ok, man = D.rebuild(src, out, plan, "dp_x", narrow=True)
        err = capsys.readouterr().err
        f = man["ff_swap"]
        assert ok and not (out / D.FF_OPTOUT).exists() and (src / D.FF_OPTOUT).is_file()
        assert f["no_ff_swap"] is False and f["daemon"]["state"] == want and f["inherited_marker_dropped"] is True and f["markers_effective"] == []
        assert f["started"] is False                                                     # --narrow dropped the netlist: nothing under base/
        assert "DSDV_REBUILD FF-SWAP RISK: an unstarted kit's *_ff.lib may be replaced by the funcdefects-ffexact daemon" in err
        assert "daemon on this host: %s" % want in err
        written = json.loads((out / "dsdv_rebuild_manifest.json").read_text())["ff_swap"]       # COORD 12-18: the drop is in the written receipt
        assert written["daemon"]["state"] == want and written["inherited_marker_dropped"] is True and written["no_ff_swap"] is False
        assert "DSDV_REBUILD FF-SWAP dropped %s copied from the source kit (no --no-ff-swap)" % (out / D.FF_OPTOUT) in err


def test_no_ff_swap_writes_the_marker_with_a_reason_and_records_it(tmp_path, monkeypatch, capsys):
    src = old_kit(tmp_path / "a", PINS)
    monkeypatch.setattr(S, "plan_taps", lambda plan, tn: TAPS)
    probe(monkeypatch, "active", True)
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    out = tmp_path / "o" / "kit"
    out.parent.mkdir()
    assert D.main([str(src), str(out), "--plan", str(plan), "--type", "dp_x", "--no-ff-swap"]) == 0
    err = capsys.readouterr().err
    m = (out / D.FF_OPTOUT).read_text()
    assert m.startswith("DSDV_REBUILD --no-ff-swap: dsdv_rebuild_kit rebuild of %s from %s at " % (out, src.resolve())) and "funcdefects-ffexact opt-out" in m
    f = json.loads((out / "dsdv_rebuild_manifest.json").read_text())["ff_swap"]
    assert f["no_ff_swap"] is True and f["marker"] == str(out / D.FF_OPTOUT) and f["markers_effective"] == [str(out / D.FF_OPTOUT)]
    assert f["inherited_marker_dropped"] is False
    assert f["daemon"]["state"] == "active" and "FF-SWAP RISK" not in err and "DSDV_REBUILD FF-SWAP opt-out marker written" in err


# ---- independent review 12-18 (items 2-4) ----
def test_keep_source_views_refuses_the_accept_and_allow_flags(tmp_path, monkeypatch, capsys):
    """item 2: --keep-source-views re-stages nothing, so an accept / allow flag given with it would be recorded as applied: mutually exclusive"""
    src, plan, out, root = view_setup(tmp_path, monkeypatch)
    for kw in (dict(accept_lib_change="ffexact"), dict(allow_view_change=True)):
        err = refused(capsys, lambda: D.rebuild(src, out, plan, "dp_x", view_root=root, keep_source_views=True, **kw))
        assert "DSDV_REBUILD REFUSE view --keep-source-views re-stages nothing; it cannot be combined with" in err and not out.exists(), kw


def test_pin_use_or_direction_change_is_a_design_change(tmp_path, monkeypatch, capsys):
    """item 3: same SIZE and pin names, but a pin's USE or DIRECTION differs"""
    old = lef_text(MPINS, dirs=dict(a="INPUT", b="OUTPUT", clk="INPUT"), uses=dict(clk="CLOCK"))
    cases = ((lef_text(MPINS, dirs=dict(a="INPUT", b="OUTPUT", clk="INPUT"), uses=dict(clk="SIGNAL")), dict(pin="clk", use=["CLOCK", "SIGNAL"], direction=["INPUT", "INPUT"])),
             (lef_text(MPINS, dirs=dict(a="OUTPUT", b="OUTPUT", clk="INPUT"), uses=dict(clk="CLOCK")), dict(pin="a", use=["SIGNAL", "SIGNAL"], direction=["INPUT", "OUTPUT"])))
    for i, (new, want) in enumerate(cases):
        src, plan, out, root = view_setup(tmp_path / ("u%d" % i), monkeypatch, plan_lef=new, ff_regen=False, src_files={"ot_m.lef": old.encode()})
        err = refused(capsys, lambda: D.rebuild(src, out, plan, "dp_x", view_root=root))
        assert "pin USE/DIRECTION: 1 pins changed ['%s']" % want["pin"] in err and not out.exists()
        ok, man = D.rebuild(src, out, plan, "dp_x", view_root=root, allow_view_change=True)
        assert ok and {r["name"]: r for r in man["macro_views"]["files"]}["ot_m.lef"]["lef_compare"]["pin_attr_changes"] == [want]


def test_obs_change_is_a_design_change_and_is_summarised(tmp_path, monkeypatch, capsys):
    """item 3: OBS per-layer rect / polygon count + area, hashed; a POLYGON (which view_sources.parse_lef cannot read) is counted too"""
    new = lef_text(MPINS, obs=OBS_M1 + "    LAYER M6 ;\n      RECT 0 0 2 3 ;\n      POLYGON 0 0 4 0 4 4 0 4 ;\n")
    src, plan, out, root = view_setup(tmp_path, monkeypatch, plan_lef=new, ff_regen=False)
    err = refused(capsys, lambda: D.rebuild(src, out, plan, "dp_x", view_root=root))
    assert "OBS summary" in err and "(layers ['M6'])" in err and not out.exists()
    ok, man = D.rebuild(src, out, plan, "dp_x", view_root=root, allow_view_change=True)
    o = {r["name"]: r for r in man["macro_views"]["files"]}["ot_m.lef"]["lef_compare"]["obs"]
    assert ok and o["changed"] and o["source"]["layers"] == {"M1": [1, 0, 1.0]} and o["plan"]["layers"] == {"M1": [1, 0, 1.0], "M6": [1, 1, 22.0]}
    assert D.lef_obs_summary(OLD_LEF)["sha"] == D.lef_obs_summary(NEW_LEF)["sha"]                  # pin rects alone leave OBS untouched


def test_power_use_with_a_signal_name_is_not_a_power_only_addition(tmp_path, monkeypatch, capsys):
    """item 3: USE POWER / GROUND counts as power-only only with a supply name (SUPPLY_NAME)"""
    for i, (name, ok_) in enumerate((("dout", False), ("pwr_en", False), ("VDDA", True), ("vgnd", True), ("VCC1", True))):
        new = lef_text(MPINS + [name], uses={name: "POWER"})
        src, plan, out, root = view_setup(tmp_path / ("n%d" % i), monkeypatch, plan_lef=new, ff_regen=False)
        if ok_:
            ok, man = D.rebuild(src, out, plan, "dp_x", view_root=root)
            assert ok and {r["name"]: r for r in man["macro_views"]["files"]}["ot_m.lef"]["lef_compare"]["power_pins_added"] == [name], name
        else:
            err = refused(capsys, lambda: D.rebuild(src, out, plan, "dp_x", view_root=root))
            assert "1 added ['%s']" % name in err and not out.exists(), name


def test_a_changed_gds_is_listed_and_refused_without_the_flag(tmp_path, monkeypatch, capsys):
    """item 3: the kit lists ot_m.gds; the plan view ships a GDS beside its LEF with other bytes"""
    cfg = MACRO_CFG + "export ADDITIONAL_GDS = /work/macros/ot_m.gds\n"
    src, plan, out, root = view_setup(tmp_path, monkeypatch, plan_lef=OLD_LEF, ff_regen=False, cfg=cfg, src_files={"ot_m.gds": b"old gds"},
                                      root_files={"views/eol_1130/ot_m.gds": b"new gds"})
    err = refused(capsys, lambda: D.rebuild(src, out, plan, "dp_x", view_root=root))
    k, p = hashlib.sha256(b"old gds").hexdigest(), hashlib.sha256(b"new gds").hexdigest()
    assert "DSDV_REBUILD GDS-CHANGE WOULD re-stage ot_m.gds kit %s -> plan %s" % (k, p) in err
    assert "DSDV_REBUILD REFUSE view ot_m.gds: plan GDS" in err and "--allow-view-design-change" in err and not out.exists()
    ok, man = D.rebuild(src, out, plan, "dp_x", view_root=root, allow_view_change=True)
    g = man["macro_views"]["gds_changes"]
    assert ok and (out / "macros/ot_m.gds").read_bytes() == b"new gds" and [(x["kit_current_sha256"], x["resolved_sha256"], x["allowed"]) for x in g] == [(k, p, True)]


def test_a_plan_gds_the_kit_does_not_carry_is_warned_not_staged(tmp_path, monkeypatch, capsys):
    src, plan, out, root = view_setup(tmp_path, monkeypatch, plan_lef=OLD_LEF, ff_regen=False, root_files={"views/eol_1130/ot_m.gds": b"gds"})
    ok, man = D.rebuild(src, out, plan, "dp_x", view_root=root)
    err = capsys.readouterr().err
    assert ok and man["macro_views"]["plan_only_gds"] == ["ot_m.gds"] and not (out / "macros/ot_m.gds").exists()
    assert "DSDV_REBUILD WARN ot_m.gds: the plan view ships it, the source kit has none" in err


def test_a_stale_lib_config_does_not_name_is_listed_and_held_to_the_lib_rule(tmp_path, monkeypatch, capsys):
    """item 4: the kit's ot_m_ff.lib is not named by config.mk but differs from the plan's: listed, refused without the flag, re-staged with it;
    an unlisted timing lib the plan does not resolve is a WARN, kept"""
    cfg = "export ADDITIONAL_LEFS = /work/macros/ot_m.lef\nexport ADDITIONAL_LIBS = /work/macros/ot_m_tt.lib\n"
    src, plan, out, root = view_setup(tmp_path, monkeypatch, plan_lef=OLD_LEF, cfg=cfg, src_files={"ot_x_ff.lib": b"library(x) {}\n"})
    err = refused(capsys, lambda: D.rebuild(src, out, plan, "dp_x", view_root=root))
    assert "DSDV_REBUILD LIB-CHANGE WOULD re-stage ot_m_ff.lib kit %s" % sha_t("library(old_ff) {}\n") in err
    assert "DSDV_REBUILD REFUSE view ot_m_ff.lib: plan lib" in err and not out.exists()
    assert "DSDV_REBUILD WARN ot_x_ff.lib: in the source kit's macros/, not named by config.mk, not resolved by plan type dp_x" in err
    ok, man = D.rebuild(src, out, plan, "dp_x", view_root=root, accept_lib_change="ffexact")
    mv = man["macro_views"]
    assert ok and mv["unlisted"] == ["ot_m_ff.lib"] and mv["unresolved_unlisted"] == ["ot_x_ff.lib"]
    assert {r["name"]: r for r in mv["files"]}["ot_m_ff.lib"]["listed"] is False and (out / "macros/ot_m_ff.lib").read_text() == "library(regen_ff) {}\n"
    assert (out / "macros/ot_x_ff.lib").read_bytes() == b"library(x) {}\n" and [x["name"] for x in mv["lib_changes"]] == ["ot_m_ff.lib"]


def _plan_in_tree(root):
    """move the fixture plan inside root/physical/die_plan/<die>/ the way a die tree holds it"""
    p = root / "physical" / "die_plan" / "s81" / "plan.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("{}")
    return p


def test_default_view_root_is_the_plans_own_tree_not_the_tool_checkout(tmp_path, monkeypatch, capsys):
    """S81-OVFSTOP-10 12-19: rt carries only physical/common_flow, so plan-relative views resolved against the tool checkout were missing and
    every rebuild needed --view-root by hand.  With no --view-root and no $OT_REPO_ROOT the plan's own tree is the view source."""
    src, _plan, out, root = view_setup(tmp_path, monkeypatch)
    plan = _plan_in_tree(root)
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    ok, man = D.rebuild(src, out, plan, "dp_x", accept_lib_change="FF-LIB-REGEN 11-24 exact FF")
    capsys.readouterr()
    assert ok, man["check"]
    assert (out / "macros/ot_m.lef").read_text() == NEW_LEF                      # the plan view, found in the plan's tree
    assert man["macro_views"]["view_root"] == str(root.resolve())
    assert man["macro_views"]["view_root_from"] == "plan tree"


def test_explicit_view_root_and_repo_root_still_win_over_the_plan_tree(tmp_path, monkeypatch, capsys):
    src, _plan, out, root = view_setup(tmp_path, monkeypatch)
    plan = _plan_in_tree(tmp_path / "other_tree")                              # a plan whose tree does NOT hold the views
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    ok, man = D.rebuild(src, out, plan, "dp_x", view_root=root, accept_lib_change="FF-LIB-REGEN 11-24 exact FF")
    capsys.readouterr()
    assert ok and man["macro_views"]["view_root_from"] == "--view-root"
    assert D.plan_tree_root(plan) == (tmp_path / "other_tree").resolve()
    monkeypatch.setenv("OT_REPO_ROOT", str(root))
    assert D.plan_tree_root(plan) is None                                       # $OT_REPO_ROOT defers to gen_phys.view_root


def test_plan_outside_a_die_tree_keeps_the_old_default(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    p = tmp_path / "loose" / "plan.json"
    p.parent.mkdir(parents=True)
    p.write_text("{}")
    assert D.plan_tree_root(p) is None



def test_view_rows_record_their_source_working_tree(tmp_path, monkeypatch, capsys):
    """PR-REVIEW-333 F1: every resolved view row says where its bytes came from; a view found in the plan tree's working copy says so"""
    src, _plan, out, root = view_setup(tmp_path, monkeypatch)
    plan = _plan_in_tree(root)
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    ok, man = D.rebuild(src, out, plan, "dp_x", accept_lib_change="FF-LIB-REGEN 11-24 exact FF")
    capsys.readouterr()
    assert ok
    rows = [r for r in man["macro_views"]["files"] if r.get("resolved_path")]
    assert rows and all(r["resolved_from"] == "view-root working tree" for r in rows)


def test_view_source_labels_a_git_head_fallback_and_an_outside_path(tmp_path, monkeypatch):
    """F1: a path under the _git_view cache is labelled as git HEAD (not silently as the working tree); an absolute path elsewhere too"""
    cache = tmp_path / "cache"
    monkeypatch.setenv("OT_VIEW_CACHE", str(cache))
    root = tmp_path / "tree"
    assert D.view_source(cache / "abc.l1" / "v" / "ot_m.lef", root) == "git HEAD of the view root (cores._git_view cache)"
    assert D.view_source(root / "views" / "ot_m.lef", root) == "view-root working tree"
    assert D.view_source(tmp_path / "elsewhere" / "ot_m.lef", root) == "outside the view root"


def test_nested_trees_pick_the_nearest_tree(tmp_path, monkeypatch):
    """F2: a plan inside an inner die tree nested in an outer one resolves to the inner (nearest) tree"""
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    outer = tmp_path / "outer"
    (outer / "physical" / "die_plan").mkdir(parents=True)
    inner = outer / "work" / "inner"
    plan = _plan_in_tree(inner)
    assert D.plan_tree_root(plan) == inner.resolve()


def test_symlinked_plan_resolves_to_the_target_tree(tmp_path, monkeypatch):
    """F2: a symlink to a plan inside a die tree resolves to the TARGET's tree, not the link's directory"""
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    tree = tmp_path / "tree"
    plan = _plan_in_tree(tree)
    link = tmp_path / "links" / "plan.json"
    link.parent.mkdir()
    link.symlink_to(plan)
    assert D.plan_tree_root(link) == tree.resolve()


def test_fallback_label_when_the_plan_is_outside_a_tree(tmp_path, monkeypatch, capsys):
    """F2: with no --view-root, no $OT_REPO_ROOT and a plan outside any die tree, the old default (gen_phys.view_root) is used and labelled"""
    src, plan, out, root = view_setup(tmp_path, monkeypatch)          # the fixture plan sits outside any physical/die_plan tree
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    monkeypatch.setattr(G, "view_root", lambda: root)                  # stand-in for the tool checkout
    ok, man = D.rebuild(src, out, plan, "dp_x", accept_lib_change="FF-LIB-REGEN 11-24 exact FF")
    capsys.readouterr()
    assert ok
    assert man["macro_views"]["view_root_from"] == "gen_phys.view_root ($OT_REPO_ROOT or the tool checkout)"


def test_design_change_still_refused_under_the_default_root(tmp_path, monkeypatch, capsys):
    """F2: the default root changes WHERE views come from, never the design-change rule: a SIZE change is refused without the flag"""
    big = lef_text(MPINS, size=(30.0, 10.0))
    src, _plan, out, root = view_setup(tmp_path, monkeypatch, plan_lef=big)
    plan = _plan_in_tree(root)
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    err = refused(capsys, lambda: D.rebuild(src, out, plan, "dp_x", accept_lib_change="FF-LIB-REGEN 11-24 exact FF"))
    assert "design" in err.lower() or "SIZE" in err



def test_symlink_out_of_the_tree_is_not_labelled_working_tree(tmp_path, monkeypatch):
    """PR-REVIEW-335 F1: a symlink inside the view root pointing OUTSIDE it is 'outside the view root' (realpath), not 'working tree'"""
    monkeypatch.setenv("OT_VIEW_CACHE", str(tmp_path / "cache"))
    root = tmp_path / "tree"
    (root / "views").mkdir(parents=True)
    ext = tmp_path / "elsewhere" / "ot_m.lef"
    ext.parent.mkdir()
    ext.write_text(NEW_LEF)
    (root / "views" / "ot_m.lef").symlink_to(ext)
    assert D.view_source(root / "views" / "ot_m.lef", root) == "outside the view root"


def test_view_absent_from_working_tree_but_at_head_is_recorded_with_the_commit(tmp_path, monkeypatch, capsys):
    """PR-REVIEW-335 F2 end to end: the plan view is committed in the view root's git checkout but missing from its working tree;
    cores.resolve reads it from HEAD (the _git_view cache) and the manifest row + stderr say so, with the HEAD commit."""
    import subprocess
    src, _plan, out, root = view_setup(tmp_path, monkeypatch)
    monkeypatch.setenv("OT_VIEW_CACHE", str(tmp_path / "viewcache"))
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    git = lambda *a: subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True, text=True).stdout.strip()
    git("init", "-q")
    git("add", "-A")
    git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "views")
    head = git("rev-parse", "HEAD")
    (root / "views/eol_1130/ot_m.lef").unlink()                       # gone from the working tree, still at HEAD
    ok, man = D.rebuild(src, out, _plan, "dp_x", view_root=root, accept_lib_change="FF-LIB-REGEN 11-24 exact FF")
    err = capsys.readouterr().err
    assert ok, man["check"]
    row = next(r for r in man["macro_views"]["files"] if r["name"] == "ot_m.lef")
    assert row["resolved_from"] == "git HEAD of the view root (cores._git_view cache)"
    assert row["git_head"] == head
    assert row["resolved_sha256"] == hashlib.sha256(NEW_LEF.encode()).hexdigest()
    assert "DSDV_REBUILD VIEW-SOURCE ot_m.lef: resolved from git HEAD" in err and head in err



def _commit_then_drop_view(root):
    import subprocess
    git = lambda *a: subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True, text=True).stdout.strip()
    git("init", "-q")
    git("add", "-A")
    git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "views")
    (root / "views/eol_1130/ot_m.lef").unlink()
    return git("rev-parse", "HEAD")


def test_git_head_fallback_refused_under_the_default_plan_tree_root(tmp_path, monkeypatch, capsys):
    """PR-REVIEW-335 F3: with the IMPLICIT plan-tree root, a view only at HEAD is refused unless --allow-git-head-views REASON"""
    src, _plan, out, root = view_setup(tmp_path, monkeypatch)
    plan = _plan_in_tree(root)
    monkeypatch.setenv("OT_VIEW_CACHE", str(tmp_path / "viewcache"))
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    head = _commit_then_drop_view(root)
    err = refused(capsys, lambda: D.rebuild(src, out, plan, "dp_x", accept_lib_change="FF-LIB-REGEN 11-24 exact FF"))
    assert "--allow-git-head-views" in err and head in err
    ok, man = D.rebuild(src, out, plan, "dp_x", accept_lib_change="FF-LIB-REGEN 11-24 exact FF", allow_git_head_views="sparse tree, HEAD view ok")
    capsys.readouterr()
    assert ok and man["macro_views"]["allow_git_head_views"] == "sparse tree, HEAD view ok"
    row = next(r for r in man["macro_views"]["files"] if r["name"] == "ot_m.lef")
    assert row["git_head"] == head


def test_git_head_fallback_only_recorded_under_an_explicit_view_root(tmp_path, monkeypatch, capsys):
    """F3 scope: an explicit --view-root keeps the recorded fallback (no refusal)"""
    src, _plan, out, root = view_setup(tmp_path, monkeypatch)
    monkeypatch.setenv("OT_VIEW_CACHE", str(tmp_path / "viewcache"))
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    _commit_then_drop_view(root)
    ok, man = D.rebuild(src, out, _plan, "dp_x", view_root=root, accept_lib_change="FF-LIB-REGEN 11-24 exact FF")
    capsys.readouterr()
    assert ok


def test_allow_git_head_views_needs_a_reason(tmp_path, monkeypatch, capsys):
    src, _plan, out, root = view_setup(tmp_path, monkeypatch)
    err = refused(capsys, lambda: D.rebuild(src, out, _plan, "dp_x", view_root=root, accept_lib_change="x", allow_git_head_views="  "))
    assert "non-empty reason" in err



def test_empty_string_reason_never_admits_a_git_head_view(tmp_path, monkeypatch, capsys):
    """review 339: an empty --allow-git-head-views '' is not a given reason: refused up front, never admitting a HEAD view"""
    src, _plan, out, root = view_setup(tmp_path, monkeypatch)
    plan = _plan_in_tree(root)
    monkeypatch.setenv("OT_VIEW_CACHE", str(tmp_path / "viewcache"))
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    _commit_then_drop_view(root)
    err = refused(capsys, lambda: D.rebuild(src, out, plan, "dp_x", accept_lib_change="x", allow_git_head_views=""))
    assert "non-empty reason" in err
    assert not out.exists()


def test_cli_passes_allow_git_head_views_to_rebuild(tmp_path, monkeypatch):
    """review 339: the CLI flag reaches rebuild() (main -> rebuild keyword wiring)"""
    seen = {}

    def fake(*a, **k):
        seen["args"], seen["kw"] = a, k
        raise SystemExit(0)
    monkeypatch.setattr(D, "rebuild", fake)
    try:
        D.main(["src", "out", "--plan", "p.json", "--allow-git-head-views", "sparse tree reason"])
    except SystemExit:
        pass
    passed = list(seen.get("args", ())) + list(seen.get("kw", {}).values())
    assert "sparse tree reason" in passed


def test_symlinked_view_root_and_cache_are_compared_by_real_path(tmp_path, monkeypatch):
    """review 339: a view root reached through a symlink, and a symlinked _git_view cache, label correctly (both realpath calls)"""
    real_root = tmp_path / "real_tree"
    (real_root / "views").mkdir(parents=True)
    (real_root / "views" / "ot_m.lef").write_text(NEW_LEF)
    link_root = tmp_path / "link_tree"
    link_root.symlink_to(real_root)
    real_cache = tmp_path / "real_cache"
    (real_cache / "abc.l1" / "v").mkdir(parents=True)
    link_cache = tmp_path / "link_cache"
    link_cache.symlink_to(real_cache)
    monkeypatch.setenv("OT_VIEW_CACHE", str(link_cache))
    assert D.view_source(link_root / "views" / "ot_m.lef", real_root) == "view-root working tree"
    assert D.view_source(real_root / "views" / "ot_m.lef", link_root) == "view-root working tree"
    assert D.view_source(real_cache / "abc.l1" / "v" / "ot_m.lef", link_root) == "git HEAD of the view root (cores._git_view cache)"


def test_keep_source_views_refuses_allow_git_head_views(tmp_path, monkeypatch, capsys):
    """review 339: --keep-source-views re-stages nothing, so --allow-git-head-views is refused, not silently ignored"""
    src, _plan, out, root = view_setup(tmp_path, monkeypatch)
    err = refused(capsys, lambda: D.rebuild(src, out, _plan, "dp_x", keep_source_views=True, allow_git_head_views="reason"))
    assert "--allow-git-head-views" in err
