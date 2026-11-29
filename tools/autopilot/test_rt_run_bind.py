"""RUN-BIND (TOOL-RELEASE 11-29, COORD / REVIEW-NOW-QC): one run of a kit uses ONE rt snapshot for every stage, including resumes and the sealed
signoff_chain stages; a new run (gen, a non-resume place launch) takes the rt it is launched with (rt/current)."""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_flow_refresh as K   # noqa: E402
import signoff_chain as SC     # noqa: E402

A, B = "a" * 12, "b" * 12
F = "tt_setup_repair.tcl"


def snap(root, s12, body):
    d = root / s12
    (d / "tools/die_plan").mkdir(parents=True)
    (d / "tools/die_plan" / F).write_text(body)
    (d / "tools/die_plan/signoff.py").write_text(f"# signoff {s12}\n")
    (d / "tools/.flow_blobs.json").write_text(json.dumps({"sha": s12 * 3 + "abcd", "blobs": {}}))
    return d


def setup(tmp_path, monkeypatch):
    root = tmp_path / "rt"
    a, b = snap(root, A, "set v A\n"), snap(root, B, "set v B\n")
    os.symlink(B, root / "current")                     # rt/current already moved on to B
    monkeypatch.setattr(K, "RT_ROOT", str(root))
    monkeypatch.setattr(SC, "RT_ROOT", str(root))
    monkeypatch.delenv("OT_RT_RUN_BIND", raising=False)
    kit = tmp_path / "w" / "gen" / "kit"
    kit.mkdir(parents=True)
    (kit / F).write_text("set v old\n")
    return root, a, b, kit


def bind(kit):
    return json.loads((kit / K.RUN_BIND).read_text())


def test_one_run_keeps_its_snapshot_through_later_stages_and_resumes(tmp_path, monkeypatch, capsys):
    root, a, b, kit = setup(tmp_path, monkeypatch)
    assert K.main(["--kit", str(kit), "--stage", "gen", "--rt", str(a)]) == 0           # the run starts on A
    assert (kit / F).read_text() == "set v A\n" and bind(kit)["sha12"] == A and bind(kit)["rt"] == f"rt/{A}"
    for stage in ("place", "cts", "route"):                                              # rt/current is B by now: the run stays on A
        assert K.main(["--kit", str(kit), "--stage", stage, "--rt", str(b)]) == 0
        assert (kit / F).read_text() == "set v A\n"
    assert "run bound to rt " + A in capsys.readouterr().out
    assert bind(kit)["bound_at_stage"] == "gen" and bind(kit)["last_stage"] == "route"
    recs = [json.loads(l) for l in (kit / "flow_refresh.jsonl").read_text().splitlines()]
    assert {r["sha"][:12] for r in recs} == {A}


def test_sealed_stage_with_another_bundle_changes_nothing(tmp_path, monkeypatch, capsys):
    root, a, b, kit = setup(tmp_path, monkeypatch)
    assert K.main(["--kit", str(kit), "--stage", "place", "--rt", str(a), "--run-bind", "new"]) == 0
    bundle = tmp_path / "bundle"                                                          # an admission bundle of B; rt/A not visible
    (bundle / "die_plan").mkdir(parents=True)
    (bundle / "die_plan" / F).write_text("set v B\n")
    (bundle / "die_plan/__flow__").mkdir()
    (bundle / "die_plan/__flow__/flow_blobs.json").write_text(json.dumps({"sha": B * 3 + "abcd", "blobs": {}}))
    (bundle / "die_plan/signoff.py").write_text("# signoff B\n")
    monkeypatch.setattr(K, "RT_ROOT", str(tmp_path / "not-visible"))
    assert K.main(["--kit", str(kit), "--stage", "cts", "--rt", str(bundle), "--index", str(bundle / "die_plan/__flow__/flow_blobs.json"),
                   "--src", f"tools/die_plan={bundle / 'die_plan'}"]) == 0
    assert (kit / F).read_text() == "set v A\n"
    assert "not visible here (sealed job)" in capsys.readouterr().out
    monkeypatch.setattr(SC, "RT_ROOT", str(tmp_path / "not-visible"))                   # the sign-off family stays the run's too
    src, label = SC.signoff_tool_source(bundle, kit)
    assert src is None and "run bound to rt " + A in label


def test_signoff_family_comes_from_the_bound_snapshot(tmp_path, monkeypatch):
    root, a, b, kit = setup(tmp_path, monkeypatch)
    K.main(["--kit", str(kit), "--stage", "gen", "--rt", str(a)])
    src, label = SC.signoff_tool_source(None, kit)
    assert src == a / "tools/die_plan" and "run bound" in label
    assert SC.signoff_tool_source(None, None)[0] == (root / "current" / "tools/die_plan").resolve()   # no kit: rt/current as before


def test_a_new_launch_takes_the_current_rt(tmp_path, monkeypatch):
    root, a, b, kit = setup(tmp_path, monkeypatch)
    K.main(["--kit", str(kit), "--stage", "gen", "--rt", str(a)])
    assert K.main(["--kit", str(kit), "--stage", "place", "--rt", str(b), "--run-bind", "new"]) == 0   # a relaunch of the restored kit
    assert (kit / F).read_text() == "set v B\n" and bind(kit)["sha12"] == B and bind(kit)["bound_at_stage"] == "place"
    K.main(["--kit", str(kit), "--stage", "gen", "--rt", str(a)])                         # gen always starts a run
    assert bind(kit)["sha12"] == A


def test_lost_snapshot_rebinds_loudly_and_opt_out(tmp_path, monkeypatch, capsys):
    root, a, b, kit = setup(tmp_path, monkeypatch)
    K.main(["--kit", str(kit), "--stage", "gen", "--rt", str(a)])
    os.rename(a, tmp_path / "pruned")
    assert K.main(["--kit", str(kit), "--stage", "cts", "--rt", str(b)]) == 0
    assert "KIT_RT_BIND LOST" in capsys.readouterr().out and bind(kit)["sha12"] == B and (kit / F).read_text() == "set v B\n"
    os.rename(tmp_path / "pruned", a)
    K.main(["--kit", str(kit), "--stage", "gen", "--rt", str(a)])
    monkeypatch.setenv("OT_RT_RUN_BIND", "0")                                             # the old per-stage refresh
    K.main(["--kit", str(kit), "--stage", "cts", "--rt", str(b)])
    assert (kit / F).read_text() == "set v B\n"


def test_a_kit_in_flight_before_the_bind_existed_keeps_its_last_rt(tmp_path, monkeypatch):
    """REVIEWED-RESUME-RT-MOVE (TOOL-TAPASSIGN 11-29): a kit placed and held at WAIT-VISUAL before RUN-BIND shipped has no stamp; its resume
    must not take the moved rt/current (ot_keep_regs.tcl changed -> kit_resume refused the reviewed 3_place.odb)"""
    root, a, b, kit = setup(tmp_path, monkeypatch)
    (kit / F).write_text("set v A\n")
    (kit / "flow_refresh.jsonl").write_text(json.dumps({"stage": "place", "sha": A * 3 + "abcd", "replaced": []}) + "\n"
                                            + json.dumps({"stage": "cts", "error": "x", "partial": True}) + "\n")
    assert K.main(["--kit", str(kit), "--stage", "route", "--rt", str(b)]) == 0
    assert (kit / F).read_text() == "set v A\n" and bind(kit)["sha12"] == A and bind(kit)["bound_at_stage"] == "place"
    fresh = tmp_path / "w2" / "kit"                                                       # a kit with no history binds to what it is given
    fresh.mkdir(parents=True)
    (fresh / F).write_text("set v old\n")
    K.main(["--kit", str(fresh), "--stage", "place", "--rt", str(b)])
    assert bind(fresh)["sha12"] == B and (fresh / F).read_text() == "set v B\n"


def test_the_bind_stamp_is_a_prune_reference():
    import importlib.machinery
    import importlib.util
    p = str(Path(__file__).resolve().parents[1] / "fleet" / "ot-tools-sync")
    ld = importlib.machinery.SourceFileLoader("ots_rb", p)
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ots_rb", ld))
    ld.exec_module(m)
    assert m.KIT_STAMP_RE.match(K.RUN_BIND)


def test_wave_passes_new_only_for_a_non_resume_launch():
    src = (Path(__file__).resolve().parent / "kit_wave.py").read_text()
    assert '_rb = "keep" if (resume or sp.get("resume_from")) else "new"' in src
    assert 'flow_refresh("place", resume=explicit_resume)' in src
