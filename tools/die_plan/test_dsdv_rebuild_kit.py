"""dsdv_rebuild_kit: old kit -> stack13 + exact pads + narrow defines, manifest, check.  No OpenROAD.
    python3 -m pytest -q tools/die_plan/test_dsdv_rebuild_kit.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dsdv_rebuild_kit as D  # noqa: E402
import stack13 as S  # noqa: E402
import test_stack13 as T  # noqa: E402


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
