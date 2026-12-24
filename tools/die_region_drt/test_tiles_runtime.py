"""tile runtime: one OpenROAD image id per die route (mixed ids refused), the flat-count stop (off by default, never clean), the checkpoint resume (off by default)"""
import json
import types
import pytest
import tiles as T

ID1, ID2 = "0ccf995aeaef" + "1" * 52, "bb6f6068fa3b" + "2" * 52
CONTENT = dict(binary_sha256="578970804b7b" + "a" * 52, patch_set_sha256="8da89794ecd3" + "b" * 52, env_sh_sha256="e" * 64, label="OpenROAD 6cb3f2b7 + patches 00..30")


def ns(**k):
    d = dict(image="openroad/orfs:latest", threads=4, mem=8, retries=0, timeout_min=1, dir=None, master="", only="", jobs=1, attempts=1, reclaim=False)
    d.update(k)
    return types.SimpleNamespace(**d)


def test_the_stall_rule():
    assert not T.stalled([100, 90, 80]) and not T.stalled([100, 99, 98])                      # fewer than 3 iterations after the first
    assert T.stalled([1000, 500, 495, 491, 488])                                              # 3 in a row under 2 %
    assert not T.stalled([1000, 500, 495, 400, 396])                                          # a good iteration in between resets it
    assert T.stalled([1000, 500, 500, 510, 520])                                              # no change / worse counts as not improving
    assert not T.stalled([1000, 500, 495, 491, 0])                                            # 0 violations = done
    assert not T.stalled([5, 3, 2, 1]) and T.drt_iteration_counts("x\n[INFO DRT-0199]   Number of violations = 90.\n... Number of violations = 12.\n") == [90, 12]


def here(**over):
    return lambda image: dict(CONTENT, docker_id=ID2, **over)


def test_two_docker_ids_with_the_same_content_pass_and_another_binary_refuses():
    a = ns()
    assert T.pin_image(a, dict(CONTENT, docker_id=ID1), here()).image == "openroad/orfs:latest"          # ids differ (host-built top layers), content equal: fine
    for key in ("binary_sha256", "patch_set_sha256", "env_sh_sha256", "label"):
        with pytest.raises(ValueError, match=f"content mismatch.*{key}: planned"):
            T.pin_image(ns(), dict(CONTENT, docker_id=ID1), here(**{key: "other"}))
    with pytest.raises(ValueError, match="binary_sha256.*UNREADABLE"):
        T.pin_image(ns(), CONTENT, here(binary_sha256=""))
    assert T.pin_image(ns(), None, here(binary_sha256="x")) and T.pin_image(ns(), {}, here(binary_sha256="x"))      # planned without a record: unpinned, as before


def test_the_content_is_read_once_per_docker_id(tmp_path):
    calls = []
    probe = lambda image: calls.append(image) or dict(CONTENT)
    one = T.image_content("img", probe, lambda i: ID1, tmp_path)
    two = T.image_content("img", probe, lambda i: ID1, tmp_path)
    assert one == two and one["docker_id"] == ID1 and len(calls) == 1
    T.image_content("img", probe, lambda i: ID2, tmp_path)                                    # another id on this host: read again
    assert len(calls) == 2
    T.image_content("img", lambda i: dict(CONTENT, binary_sha256=""), lambda i: "i3", tmp_path)       # an unreadable probe is not cached
    T.image_content("img", probe, lambda i: "i3", tmp_path)
    assert len(calls) == 3


def test_the_probe_reads_the_binary_patch_set_env_and_label(monkeypatch):
    out = "binary_sha256 aa\nenv_sh_sha256 bb\npatch_set_sha256 cc\nnoise x\n"
    monkeypatch.setattr(T.subprocess, "run", lambda cmd, *a, **k: types.SimpleNamespace(returncode=0, stdout="LBL\n" if "inspect" in cmd else out))
    assert T.docker_probe("img") == dict(binary_sha256="aa", env_sh_sha256="bb", patch_set_sha256="cc", label="LBL")
    assert "install/OpenROAD/ot_patches" in T.IMAGE_PROBE and "bin/openroad" in T.IMAGE_PROBE and any("drt.tcl" in x for x in T.FROM_RUN_DIR)


def tree(tmp_path, planned):
    (tmp_path / "t0").mkdir()
    (tmp_path / "tiles.json").write_text(json.dumps(dict(tiles=["t0"])))
    (tmp_path / "run.json").write_text(json.dumps(dict(ckpt="/x/ck.odb", image_content=planned) if planned else dict(ckpt="/x/ck.odb")))
    return tmp_path


def test_route_work_and_merge_refuse_a_host_with_another_binary(tmp_path, monkeypatch):
    monkeypatch.setattr(T, "image_content", here(binary_sha256="f" * 64))
    t = tree(tmp_path, dict(CONTENT, docker_id=ID1))
    monkeypatch.setattr(T, "route_tile", lambda *a: pytest.fail("a tile was routed with the wrong image"))
    monkeypatch.setattr(T.subprocess, "run", lambda cmd, *a, **k: types.SimpleNamespace(returncode=0, stdout=(t / "run.json").read_text() if "run.json" in str(cmd) else (t / "tiles.json").read_text(), stderr=""))
    for fn in (T.host_route, T.host_work, T.host_merge):
        with pytest.raises(ValueError, match="content mismatch.*binary_sha256"):
            fn(ns(dir=t, shard="0/1"))


def test_the_plan_records_the_content_and_where_the_rest_comes_from(tmp_path, monkeypatch):
    (tmp_path / "ck").mkdir()
    (tmp_path / "ck" / "ckpt.odb").write_bytes(b"x")
    monkeypatch.setattr(T, "image_content", lambda image: dict(CONTENT, docker_id=ID1))
    monkeypatch.setattr(T.subprocess, "run", lambda *a, **k: types.SimpleNamespace(returncode=0))
    a = ns(out=tmp_path / "o", ckpt=tmp_path / "ck" / "ckpt.odb", reuse_plan=None, gcell=1.35, tile_um=600, offset_um=5.4, jobs=1, drt_iters=12, clock_ndr="footprint", region="",
           check_only=False, legacy_seams=False, thin_um=3.0)
    with pytest.raises(SystemExit):
        T.host_plan(a)
    run = json.loads((tmp_path / "o" / "run.json").read_text())
    assert run["image_content"] == dict(CONTENT, docker_id=ID1) and run["executed_from_run_dir"] == list(T.FROM_RUN_DIR)


def tile(tmp_path):
    d = tmp_path / "t0"
    d.mkdir()
    (d / "drt.tcl").write_text("set_thread_count 8\nread_db /work/region.odb\nset_routing_layers -signal M2-M13 -clock M2-M13\ndetailed_route -output_drc x -droute_end_iter 12\n")
    return d


def test_defaults_run_the_old_single_command(tmp_path, monkeypatch):
    d = tile(tmp_path)
    seen = []
    monkeypatch.setattr(T.subprocess, "run", lambda cmd, *a, **k: seen.append((cmd, k.get("timeout"))) or types.SimpleNamespace(returncode=0))
    monkeypatch.setattr(T, "run_watched", lambda *a, **k: pytest.fail("watcher used without --stall-stop"))
    T.route_tile(ns(), tmp_path, "t0")
    assert any("-exit /work/drt.tcl" in c and t == 60 for c, t in seen) and not (d / "drt_run.tcl").exists() and not (d / "stalled.json").exists()


def test_a_stalled_tile_is_marked_with_its_remaining_count_and_is_never_clean(tmp_path, monkeypatch):
    d = tile(tmp_path)
    monkeypatch.setattr(T.subprocess, "run", lambda *a, **k: types.SimpleNamespace(returncode=0))
    monkeypatch.setattr(T, "run_watched", lambda *a, **k: ("stalled", [900, 500, 495, 491, 488]))
    assert T.route_tile(ns(stall_stop=True, stall_iters=3, stall_pct=2.0, retries=2), tmp_path, "t0") is False
    assert json.loads((d / "stalled.json").read_text())["remaining"] == 488
    assert T.tile_result(d)["stalled"] == 488 and not T.tile_result(d)["done"]
    (d / "routed.odb").write_text("x")
    (d / "drt.log").write_text("OT_FLOW_DONE\n")
    assert T.tile_result(d)["stalled"] is None                                                # a finished tile is not marked
    (d / "routed.odb").unlink()
    (tmp_path / "tiles.json").write_text(json.dumps(dict(tiles=["t0"], stats={})))
    (d / "drt.log").write_text("")
    T.report(types.SimpleNamespace(dir=tmp_path))
    rep = json.loads((tmp_path / "report.json").read_text())
    assert rep["stalled"] == {"t0": 488} and rep["clean"] is False


def test_the_watcher_stops_the_container_on_a_stall(tmp_path, monkeypatch):
    log = tmp_path / "drt.log"
    log.write_text("".join(f"Number of violations = {v}.\n" for v in (900, 500, 495, 491, 488)))
    stopped = []

    class P:
        def wait(self, timeout=None):
            if timeout:
                raise T.subprocess.TimeoutExpired("x", timeout)
            return 0
    monkeypatch.setattr(T.subprocess, "Popen", lambda *a, **k: P())
    monkeypatch.setattr(T.subprocess, "run", lambda cmd, *a, **k: stopped.append(cmd))
    assert T.run_watched("x", "tilename", log, 3600, 3, 2.0, poll=0.01)[0] == "stalled" and any("docker stop tilename" in c for c in stopped)
    log.write_text("Number of violations = 900.\nNumber of violations = 500.\n")
    assert T.run_watched("x", "tilename", log, -1, 3, 2.0, poll=0.01) == ("timeout", None)


def test_a_retry_after_the_time_limit_resumes_from_the_checkpoint(tmp_path, monkeypatch):
    d = tile(tmp_path)
    monkeypatch.setattr(T.subprocess, "run", lambda *a, **k: types.SimpleNamespace(returncode=0))
    T.route_tile(ns(ckpt_iters=4), tmp_path, "t0")
    first = (d / "drt_run.tcl").read_text()
    assert "read_db /work/region.odb" in first and first.count("detailed_route") == 3 and "-droute_end_iter 4" in first and "-droute_end_iter 12" in first
    assert "write_db /work/ckpt.odb.part" in first and first.rstrip().endswith("OT_FLOW_DONE")
    (d / "ckpt.odb").write_text("c")
    (d / "ckpt.iter").write_text("8")
    T.route_tile(ns(ckpt_iters=4), tmp_path, "t0")
    again = (d / "drt_run.tcl").read_text()
    assert "read_db /work/ckpt.odb" in again and "region.odb" not in again and again.count("detailed_route") == 1 and "-droute_end_iter 12" in again


def test_jobs_sets_the_container_cpus_and_cut_jobs_only_the_pool(tmp_path, monkeypatch):
    (tmp_path / "ck").mkdir()
    (tmp_path / "ck" / "ckpt.odb").write_bytes(b"x")
    monkeypatch.setattr(T, "image_content", lambda image: dict(CONTENT, docker_id=ID1))
    seen = []
    monkeypatch.setattr(T.subprocess, "run", lambda cmd, *a, **k: seen.append(cmd) or types.SimpleNamespace(returncode=0))
    base = dict(ckpt=tmp_path / "ck" / "ckpt.odb", reuse_plan=None, gcell=1.35, tile_um=600, offset_um=5.4, drt_iters=12, clock_ndr="footprint", region="",
                check_only=False, legacy_seams=False, thin_um=3.0, mem=100)
    for n, extra in (("a", dict(jobs=12, cut_jobs=1, only_tiles="t3_4,t5_6")), ("b", dict(jobs=4))):
        with pytest.raises(SystemExit):
            T.host_plan(ns(out=tmp_path / n, **base, **extra))
    pa, pb = (json.loads((tmp_path / n / "plan.json").read_text()) for n in "ab")
    assert pa["jobs"] == 12 and pa["cut_jobs"] == 1 and pa["only_tiles"] == ["t3_4", "t5_6"]          # the pool size and the selection reach the plan
    assert "--cpus=12" in seen[0] and "--cpus=1 " not in seen[0]                                      # the container still gets all 12 CPUs
    assert pb["jobs"] == 4 and not pb["cut_jobs"] and pb["only_tiles"] is None and "--cpus=4" in seen[1]  # default: the pool follows --jobs
    assert T.plan_pool_size(pa) == 1 and T.plan_pool_size(pb) == 4
