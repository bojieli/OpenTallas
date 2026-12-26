"""RELEASE-ONLY 12-24: hold_eco_internal_run.py --release-only / --release-end-iter, and the route-env refactor the normal path shares with it."""
import json
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hold_eco_internal_run as H  # noqa: E402

CFG = "export MAX_ROUTING_LAYER = M9\nexport DETAILED_ROUTE_ARGS = -via_in_pin_bottom_layer M1 -droute_end_iter 5\n"
RPT = "violation type: Short\n\tsrcs: net:da net:sel1\n\tbbox = (1, 1) - (2, 2) on Layer M2\n" * 3


def old_inline_env(threads, kit, allow_flag, drt, freeze_env, spots_layers, environ):
    """the env construction exactly as main() had it inline before the refactor (copied from origin/main 12-24)"""
    env = ["-e", "OT_HEI_IN=/out/ins.odb", "-e", "OT_HEI_CELLS=/out/hold_eco_internal_cells.tsv", "-e", "OT_HEI_OUT=/out/route",
           "-e", "OT_HEI_LIBS=/out/libs.txt", "-e", "OT_HEI_PG_DIR=/work", "-e", "OT_HEI_THREADS=%d" % threads]
    cfg = kit / "config.mk"
    top = H.max_routing_layer(cfg.read_text(errors="replace") if cfg.is_file() else "")
    if top:
        env += ["-e", "OT_HEI_MAX_LAYER=" + top]
    ropts = H.route_options_env(cfg)
    if ropts:
        env += ["-e", "OT_HEI_ROUTE_OPTS=" + ropts]
    allow_cong = allow_flag or int(environ.get("OT_HEI_ALLOW_CONGESTION") or 0)
    if allow_cong > 0:
        env += ["-e", "OT_HEI_ALLOW_CONGESTION=%d" % allow_cong]
    env += H.drt_end_iter_env(drt)
    env += freeze_env
    if spots_layers:
        env += ["-e", "OT_HEI_BLOCK_TSV=/out/spots.tsv", "-e", "OT_HEI_BLOCK_LAYERS=" + spots_layers]
    return env


@pytest.mark.parametrize("threads,allow,drt,envv,frozen,spots", [
    (8, 0, 0, {}, True, None), (16, 3, 16, {}, True, "M1 M2"), (8, 0, 22, {"OT_HEI_ALLOW_CONGESTION": "5"}, False, None), (4, 7, 0, {"OT_HEI_ALLOW_CONGESTION": "5"}, True, "M1-M9")])
def test_route_env_is_the_old_inline_construction(tmp_path, threads, allow, drt, envv, frozen, spots):
    (tmp_path / "config.mk").write_text(CFG)
    fz = H.freeze_env_args(Path("/rt")) if frozen else []
    assert H.route_env(threads, tmp_path, allow, drt, fz, spots, environ=envv) == old_inline_env(threads, tmp_path, allow, drt, fz, spots, envv)
    # no config: neither max layer nor route options
    empty = tmp_path / "e"
    empty.mkdir()
    assert H.route_env(8, empty, 0, 0, [], None, environ={}) == old_inline_env(8, empty, 0, 0, [], None, {})
    assert "OT_HEI_MAX_LAYER=M9" in H.route_env(8, tmp_path, 0, 0, [], None, environ={})


def test_route_freeze_env_is_unchanged():
    assert H.route_freeze_env(Path("/rt"), True, False, None, environ={}) == (True, H.freeze_env_args(Path("/rt")))
    assert H.route_freeze_env(Path("/rt"), False, True, None, environ={}) == (False, [])
    assert H.freeze_env_args(Path("/rt"))[-1] == "/rt/tools/die_plan/clk_freeze.tcl:/clk_freeze.tcl:ro"


def test_release_env_takes_the_end_iteration():
    env = ["-e", "OT_ECO_DRT_MAX_ITER=3", "-e", "OT_HEI_IN=/out/ins.odb"]
    got = H.release_env(env, ["a"], 16)
    assert got.count("OT_ECO_DRT_MAX_ITER=16") == 1 and "OT_ECO_DRT_MAX_ITER=3" not in got
    assert "OT_ECO_DRT_MAX_ITER=12" in H.release_env(env, ["a"])


# ---- main() in --release-only mode ------------------------------------------------------------------------------------------------
def _world(tmp_path, result="default", frozen=True, spots=False):
    rt = tmp_path / "rt"
    ro = rt / "tools/die_plan/post_route_drv"
    ro.mkdir(parents=True)
    for f in ("hold_eco_internal_insert.tcl", "hold_eco_internal_route.tcl"):
        (ro / f).write_text("#")
    (rt / "tools/die_plan/hold_eco_internal.py").write_text("#")
    base, kit, out = tmp_path / "base", tmp_path / "kit", tmp_path / "out"
    base.mkdir(); kit.mkdir()
    (base / "6_final.odb").write_text("odb")
    (kit / "config.mk").write_text(CFG)
    so1 = tmp_path / "so1"
    (so1 / "tt").mkdir(parents=True)
    (so1 / "tt" / "cmd.sh").write_text("docker run -v /nomcap_src:/nomcap:ro x\n")
    route = out / "ins" / "route"
    route.mkdir(parents=True)
    (out / "in").mkdir()
    (route / "hei_routed.odb").write_text("pass1")
    (route / "hei_drc.rpt").write_text(RPT)
    (route / "selected_nets.txt").write_text("sel1\n")
    (route / "fz_state.tsv").write_text("x\n")
    (out / "ins" / "ins.odb").write_text("i")
    (out / "ins" / "libs.txt").write_text("/l\n")
    (out / "ins" / "drv.log").write_text("DRV done\n")
    (out / "ins" / "route.log").write_text("OT_HEI_ROUTE obstructions base 5 written 5 temporary 2\nOT_HEI_ROUTE_DONE nets 9\n")
    if spots:
        (out / "ins" / "spots.tsv").write_text("0 0 1 1\n")
    if result == "default":
        result = {"base": str(base), "kit": str(kit), "name": "u", "exit": 1, "why": "NOT SIGNED", "limits": {"freeze_unrelated": frozen, "freeze_reason": "on", "allow_congestion": 3, "drt_end_iter": 0}}
        if spots:
            result["die_spots"] = {"file": "/f", "rows": 1, "layers": "M1 M2"}
    if result is not None:
        (out / "RESULT.json").write_text(json.dumps(result))
    argv = ["--base", str(base), "--kit", str(kit), "--name", "u", "--out", str(out), "--rt", str(rt), "--first-signoff", str(so1), "--threads", "16",
            "--release-only", "--release-end-iter", "16"]
    return argv, out, rt, kit


def _stub(monkeypatch, out, pass2_markers=0, obs=(5,)):
    calls = []

    def run(cmd, log=None, dry=False, **kw):
        calls.append(list(cmd))
        if "/ro/release_check.tcl" in cmd:
            Path(log).write_text("RELCHK da OK \n")
        else:
            r2 = out / "ins" / "pass2" / "route"
            r2.mkdir(parents=True, exist_ok=True)
            (r2 / "hei_routed.odb").write_text("pass2")
            (r2 / "hei_drc.rpt").write_text("violation type: Short\n\tsrcs: net:a net:b\n\tbbox = (1, 1) - (2, 2) on Layer M2\n" * pass2_markers)
            Path(log).write_text("OT_HEI_ROUTE_DONE nets 3\n")
        return 0
    seq = iter(obs)
    monkeypatch.setattr(H, "run", run)
    monkeypatch.setattr(H, "count_obstructions", lambda *a, **k: next(seq))
    monkeypatch.setattr(H, "own_memory_limit_gb", lambda *a, **k: 200.0)
    monkeypatch.delenv("OT_HEI_ALLOW_CONGESTION", raising=False)
    return calls


def _e(cmd):
    return [cmd[i + 1] for i in range(len(cmd) - 1) if cmd[i] == "-e"]


def test_release_only_runs_just_the_release_pass_with_16_threads_and_end_iter_16(tmp_path, monkeypatch):
    argv, out, rt, kit = _world(tmp_path, spots=True)
    calls = _stub(monkeypatch, out)
    assert H.main(argv) == 5
    assert len(calls) == 2 and "/ro/release_check.tcl" in calls[0]            # release check + one route, nothing else (no insert, no first route, no sign-off)
    route = calls[1]
    ev = _e(route)
    assert ev.count("OT_HEI_THREADS=16") == 1 and ev.count("OT_ECO_DRT_MAX_ITER=16") == 1 and not [x for x in ev if x.startswith("OT_ECO_DRT_MAX_ITER=") and x != "OT_ECO_DRT_MAX_ITER=16"]
    assert "OT_HEI_OUT=/out/pass2/route" in ev and "OT_HEI_EXTRA_NETS={da}" in ev
    # the same -e entries as the normal path builds for these settings (allow_congestion 3 and the spot layers come from the original run)
    normal = H.route_env(16, kit, 3, 0, H.freeze_env_args(rt), "M1 M2", environ={})
    moved = ("OT_HEI_IN=", "OT_HEI_CELLS=", "OT_HEI_OUT=", "OT_ECO_DRT_MAX_ITER=", "OT_HEI_EXTRA_NETS=")
    assert [x for x in ev if not x.startswith(moved)] == [x for x in _e(normal) if not x.startswith(moved)]
    assert "OT_HEI_ALLOW_CONGESTION=3" in ev and "OT_HEI_FREEZE_UNRELATED=1" in ev and "OT_HEI_BLOCK_LAYERS=M1 M2" in ev
    assert "/nomcap_src:/nomcap:ro" in " ".join(route)
    # the record
    info = json.loads((out / "RELEASE-ONLY.json").read_text())
    assert info["release_pass"]["adopted"] and info["release_end_iter"] == 16 and info["threads"] == 16 and info["obstructions_ok"]
    res = json.loads((out / "RESULT.json").read_text())
    assert res["limits"]["release_pass"]["adopted"] and res["exit"] == 1 and res["why"] == "NOT SIGNED"
    assert json.loads((out / "RESULT.json.pre-release").read_text())["limits"].get("release_pass") is None
    assert (out / "ins/route_pass1/hei_routed.odb").read_text() == "pass1" and (out / "ins/route/hei_routed.odb").read_text() == "pass2"
    assert not (out / "so_run").exists()


def test_release_only_marks_a_signoff_measured_on_the_first_pass_stale(tmp_path, monkeypatch):
    argv, out, _rt, _k = _world(tmp_path)
    (out / "so_out").mkdir()
    _stub(monkeypatch, out)
    assert H.main(argv + ["--release-only-force-tail-exists"]) == 5
    assert json.loads((out / "RESULT.json").read_text())["release_only"]["signoff_stale"] is True
    info = json.loads((out / "RELEASE-ONLY.json").read_text())
    assert info["tail_artifacts_present"] == ["so_out"] and info["force_tail_exists"] is True


def test_release_only_keeps_the_first_result_when_pass2_is_not_better_and_fails_on_an_obstruction_mismatch(tmp_path, monkeypatch):
    argv, out, _rt, _k = _world(tmp_path)
    _stub(monkeypatch, out, pass2_markers=3, obs=(6,))
    assert H.main(argv) == 4
    assert (out / "ins/route/hei_routed.odb").read_text() == "pass1"
    info = json.loads((out / "RELEASE-ONLY.json").read_text())
    assert not info["release_pass"].get("adopted") and info["obstructions_ok"] is False


def _refuse(argv, monkeypatch, out, text):
    calls = _stub(monkeypatch, out)
    with pytest.raises(SystemExit) as e:
        H.main(argv)
    assert text in str(e.value) and not calls
    assert not (out / "RELEASE-ONLY.json").exists() and not (out / "RESULT.json.pre-release").exists()


@pytest.mark.parametrize("name", ["hei_routed.odb", "hei_drc.rpt", "selected_nets.txt"])
def test_release_only_refuses_without_the_first_route_files(tmp_path, monkeypatch, name):
    argv, out, _rt, _k = _world(tmp_path)
    (out / "ins/route" / name).unlink()
    _refuse(argv, monkeypatch, out, name)


def test_release_only_refuses_without_a_finished_first_route(tmp_path, monkeypatch):
    argv, out, _rt, _k = _world(tmp_path)
    (out / "ins/route.log").write_text("DRT-0206\n")
    _refuse(argv, monkeypatch, out, "OT_HEI_ROUTE_DONE")


def test_release_only_refuses_an_unfrozen_original_run(tmp_path, monkeypatch):
    argv, out, _rt, _k = _world(tmp_path, frozen=False)
    _refuse(argv, monkeypatch, out, "not frozen")
    argv, out2, _rt, _k = _world(tmp_path / "b", result=None)
    (out2 / "ins/route/fz_state.tsv").unlink()
    (out2 / "INSERTED.json").write_text(json.dumps({"limits": {}}))
    _refuse(argv, monkeypatch, out2, "not frozen")  # no record and no fz_state.tsv: not frozen


def test_release_only_refuses_without_the_original_settings_or_for_another_unit_or_a_second_time(tmp_path, monkeypatch):
    argv, out, _rt, _k = _world(tmp_path, result=None)
    _refuse(argv, monkeypatch, out, "neither RESULT.json nor INSERTED.json")
    argv, out, _rt, _k = _world(tmp_path / "b")
    argv[argv.index("--name") + 1] = "other"
    _refuse(argv, monkeypatch, out, "original run's name")
    argv, out, _rt, _k = _world(tmp_path / "c")
    (out / "ins/route_pass1").mkdir()
    _refuse(argv, monkeypatch, out, "already ran")
    argv, out, _rt, _k = _world(tmp_path / "d")
    argv[argv.index("--first-signoff") + 1] = str(tmp_path / "nowhere")
    _refuse(argv, monkeypatch, out, "cmd.sh")


def test_release_only_refuses_insert_resume_and_unfreeze_options_and_a_bad_end_iteration(tmp_path, monkeypatch):
    argv, out, _rt, _k = _world(tmp_path)
    _refuse(argv + ["--no-freeze-unrelated"], monkeypatch, out, "--no-freeze-unrelated")
    _refuse(argv + ["--dry-run"], monkeypatch, out, "--dry-run")
    bad = argv[:argv.index("--release-end-iter") + 1] + ["23"] + argv[argv.index("--release-end-iter") + 2:]
    _refuse(bad, monkeypatch, out, "1..22")


def test_release_end_iter_reaches_the_release_pass_of_the_normal_path_too():
    src = (HERE / "hold_eco_internal_run.py").read_text()
    assert "end_iter=a.release_end_iter" in src and "def release_pass(" in src and "end_iter=RELEASE_END_ITER" in src
    ap_default = H.RELEASE_END_ITER
    assert ap_default == 12


def test_normal_path_records_what_release_only_needs_later():
    src = (HERE / "hold_eco_internal_run.py").read_text()
    assert 'res["limits"]["allow_congestion"] = allow_cong' in src and 'res["limits"]["drt_end_iter"] = a.drt_end_iter' in src


def test_release_only_takes_the_original_runs_allow_congestion_over_the_flag(tmp_path, monkeypatch, capsys):
    argv, out, _rt, _k = _world(tmp_path)
    calls = _stub(monkeypatch, out)
    assert H.main(argv + ["--allow-congestion", "9"]) == 5
    ev = _e(calls[1])
    assert "OT_HEI_ALLOW_CONGESTION=3" in ev and "OT_HEI_ALLOW_CONGESTION=9" not in ev
    assert "--allow-congestion 9 ignored: the original run used 3" in capsys.readouterr().out


def test_release_only_uses_the_flag_when_the_original_run_did_not_record_allow_congestion(tmp_path, monkeypatch):
    argv, out, _rt, _k = _world(tmp_path)
    res = json.loads((out / "RESULT.json").read_text())
    del res["limits"]["allow_congestion"]
    (out / "RESULT.json").write_text(json.dumps(res))
    calls = _stub(monkeypatch, out)
    assert H.main(argv + ["--allow-congestion", "9"]) == 5
    assert "OT_HEI_ALLOW_CONGESTION=9" in _e(calls[1])


# ---- review round 2 (PR-REVIEW-2 / COORD): identity of the first pass, tail already run, provenance, exit code --------------------
import hashlib  # noqa: E402


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def _record(out, rt_sha="aaa", image="openroad/orfs:asap7lock", **kw):
    res = json.loads((out / "RESULT.json").read_text())
    fr = {"hei_routed_sha256": _sha(b"pass1"), "base_db": "x", "base_sha256": _sha(b"odb"), "image": image, "rt": "x", "rt_sha": rt_sha}
    fr.update(kw)
    res["limits"]["first_route"] = fr
    (out / "RESULT.json").write_text(json.dumps(res))


def test_exit_code_is_5_never_0_and_says_the_gates_did_not_run(tmp_path, monkeypatch, capsys):
    argv, out, _rt, _k = _world(tmp_path)
    _stub(monkeypatch, out)
    rc = H.main(argv)
    txt = capsys.readouterr().out
    assert rc == 5 == H.RC_GATES_NOT_RUN
    assert any(ln.startswith("GATES NOT RUN: refill/sign-off still to be run on the new hei_routed.odb") for ln in txt.splitlines())
    assert json.loads((out / "RELEASE-ONLY.json").read_text())["next"].startswith("GATES NOT RUN")
    assert json.loads((out / "RESULT.json").read_text())["release_only"]["gates_run"] is False


def test_help_documents_the_exit_codes(capsys):
    with pytest.raises(SystemExit):
        H.main(["--help"])
    h = " ".join(capsys.readouterr().out.split())
    assert "5 = release pass done but the final gates" in h and "0 is never returned" in h


def test_the_recorded_sha_of_the_first_pass_is_verified_and_recorded(tmp_path, monkeypatch):
    argv, out, _rt, _k = _world(tmp_path)
    _record(out)
    _stub(monkeypatch, out)
    assert H.main(argv) == 5
    info = json.loads((out / "RELEASE-ONLY.json").read_text())
    assert info["hei_routed_sha256_before"] == _sha(b"pass1") and info["hei_routed_sha256_verified"] and info["base_sha256"] == _sha(b"odb")


def test_a_changed_first_pass_database_is_refused(tmp_path, monkeypatch):
    argv, out, _rt, _k = _world(tmp_path)
    _record(out)
    (out / "ins/route/hei_routed.odb").write_text("refilled")
    _refuse(argv, monkeypatch, out, "sha256 of ins/route/hei_routed.odb")


def test_a_changed_base_database_is_refused(tmp_path, monkeypatch):
    argv, out, _rt, _k = _world(tmp_path)
    _record(out, base_sha256=_sha(b"other"))
    _refuse(argv, monkeypatch, out, "sha256 of the base database")


def test_first_pass_sha_flag_covers_a_run_without_a_record(tmp_path, monkeypatch, capsys):
    argv, out, _rt, _k = _world(tmp_path)
    _refuse(argv + ["--first-pass-sha", _sha(b"wrong")], monkeypatch, out, "--first-pass-sha")
    calls = _stub(monkeypatch, out)
    assert H.main(argv + ["--first-pass-sha", _sha(b"pass1")]) == 5 and len(calls) == 2
    assert json.loads((out / "RELEASE-ONLY.json").read_text())["hei_routed_sha256_verified"] is True


def test_no_record_and_no_flag_warns_that_identity_is_unverified(tmp_path, monkeypatch, capsys):
    argv, out, _rt, _k = _world(tmp_path)
    _stub(monkeypatch, out)
    assert H.main(argv) == 5
    assert "identity NOT verified" in capsys.readouterr().out
    info = json.loads((out / "RELEASE-ONLY.json").read_text())
    assert info["hei_routed_sha256_verified"] is False and info["warnings"]


@pytest.mark.parametrize("name", ["so_run", "so_out", "fill.log"])
def test_a_tail_that_already_ran_is_refused_without_the_named_override(tmp_path, monkeypatch, name):
    argv, out, _rt, _k = _world(tmp_path)
    (out / name).mkdir() if name != "fill.log" else (out / name).write_text("x")
    _refuse(argv, monkeypatch, out, "--release-only-force-tail-exists")
    calls = _stub(monkeypatch, out)
    assert H.main(argv + ["--release-only-force-tail-exists"]) == 5 and len(calls) == 2
    assert json.loads((out / "RELEASE-ONLY.json").read_text())["force_tail_exists"] is True


def test_image_and_rt_sha_are_recorded_and_a_difference_is_loud(tmp_path, monkeypatch, capsys):
    argv, out, _rt, _k = _world(tmp_path)
    _record(out, rt_sha="aaa", image="other/image")
    _stub(monkeypatch, out)
    monkeypatch.setattr(H, "rt_sha", lambda rt: "bbb")
    assert H.main(argv) == 5
    txt = capsys.readouterr().out
    assert "OT_RELEASE_ONLY WARNING image differs" in txt and "OT_RELEASE_ONLY WARNING rt sha differs: original aaa, now bbb" in txt
    info = json.loads((out / "RELEASE-ONLY.json").read_text())
    assert info["image"] == "openroad/orfs:asap7lock" and info["rt_sha"] == "bbb" and len(info["warnings"]) == 2


def test_nomcap_mount_follows_the_libs_of_a_resumed_first_run(tmp_path, monkeypatch):
    argv, out, _rt, _k = _world(tmp_path)
    res = json.loads((out / "RESULT.json").read_text())
    res["resumed_from"] = "/prev"
    (out / "RESULT.json").write_text(json.dumps(res))
    calls = _stub(monkeypatch, out)
    assert H.main(argv) == 5
    assert "/nomcap_src:/nomcap:ro" not in " ".join(calls[1])          # libs.txt names no /nomcap file: not mounted, as in the first run


def test_file_sha256_and_rt_sha(tmp_path):
    f = tmp_path / "f"
    f.write_bytes(b"x" * 100)
    assert H.file_sha256(f, chunk=7) == _sha(b"x" * 100)
    assert H.rt_sha(tmp_path / "nowhere") == "unknown"


def test_normal_path_records_the_first_route_identity_before_the_release_pass():
    src = (HERE / "hold_eco_internal_run.py").read_text()
    i = src.index('res["limits"]["first_route"] = {"hei_routed_sha256": file_sha256(routed2)')
    assert i < src.index("if a.release_pass and freeze:") and '"base_sha256": file_sha256(routed)' in src and '"rt_sha": rt_sha(rt)' in src and '"image": a.image' in src


def test_release_only_without_the_input_count_in_the_route_log_is_refused(tmp_path, monkeypatch):
    argv, out, _rt, _kit = _world(tmp_path)
    _stub(monkeypatch, out)
    (out / "ins" / "route.log").write_text("OT_HEI_ROUTE_DONE nets 9\n")
    assert H.main(argv) == 4
    info = json.loads((out / "RELEASE-ONLY.json").read_text())
    assert info["obstructions_in"] is None and info["obstructions_ok"] is False
