from datetime import datetime
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import canary as C
import placement_review as R
import trigger as T


def viewed(doc, delay=0, verdict="OK", reviewer="Human placement viewed", path=None, attempt=1):
    stamp = datetime.fromtimestamp(time.time() - delay, R.HUB_TZ).strftime("%Y-%m-%d %H:%M")
    return (f"- {stamp} PST GEOM VERDICT [{reviewer}] {doc['die']}/{doc['item']} attempt_{attempt} "
            f"(note: with (nested) review): {verdict} kit={path or doc['kit_location']} .")


@pytest.fixture
def placement(tmp_path, monkeypatch):
    run = tmp_path / "runs/reference"
    kit = run / "gen/t1"
    odb = kit / "run/results/asap7/leaf/base/3_place.odb"
    odb.parent.mkdir(parents=True)
    odb.write_bytes(b"placed bytes")
    runner = kit.parent / "run_kit.sh"
    runner.write_text("# OT_STAGE_RESUME_V1\n")
    (kit / "kit_resume.py").write_text(
        "def auto_write(kit, goal):\n    return {'start': 'cts', 'reused_steps': ['place']}\n"
    )
    receipt = R.receipt_path(run)
    receipt.parent.mkdir()
    for name in R.IMAGES:
        (receipt.parent / name).write_bytes(name.encode())
    doc = dict(die="s81", item="t1", attempt=1, src_commit="123456789012", kit=str(kit),
               kit_location=f"intel2:{kit}", odb=str(odb), odb_sha256=R.digest(odb),
               runner_sha256=R.digest(runner), ready_at=time.time() - 5,
               images={name: R.digest(receipt.parent / name) for name in R.IMAGES})
    R.write_json(receipt, doc)
    approval = run / "approval.json"
    line = viewed(doc)
    monkeypatch.setattr(R, "worker_review_log", lambda _: line)
    verdict, sha = R.latest_decision(doc, line)
    R.write_json(approval, {"placement_sha256": R.digest(receipt), "verdict": verdict,
                            "review_line_sha256": sha, "requested_at": time.time()})
    args = SimpleNamespace(kit=str(kit), runner=str(runner), receipt=str(receipt), approval=str(approval))
    return run, args, doc


def test_explicit_view_is_current_and_scope_exact(placement):
    _, _, doc = placement
    records = [
        viewed(doc, delay=120), viewed(doc, reviewer="AUTO-VISUAL-REVIEW viewed"),
        viewed(doc, reviewer="Human submitted"), viewed(doc, path="epyc7:/another/kit"),
        viewed(doc, attempt=2),
    ]
    assert R.latest_viewed(doc, "\n".join(records)) is None
    assert R.latest_viewed(doc, "\n".join(records + [viewed(doc)])) == "OK"
    assert R.latest_viewed(doc, "\n".join(records + [viewed(doc), viewed(doc, verdict="BAD")])) == "BAD"


def test_prepare_fails_closed_when_resume_would_build_another_placement(placement):
    _, a, _ = placement
    R.prepare_route(a)
    module = Path(a.kit) / "kit_resume.py"
    module.write_text("def auto_write(kit, goal):\n    return {'start': 'place', 'reused_steps': ['floorplan']}\n")
    with pytest.raises(ValueError, match="cannot resume directly"):
        R.prepare_route(a)


@pytest.mark.parametrize("mutation", ["odb", "image", "runner"])
def test_guard_rejects_changed_placement_evidence(placement, mutation):
    _, a, doc = placement
    path = {"odb": doc["odb"], "image": Path(a.receipt).parent / "floorplan.png", "runner": a.runner}[mutation]
    Path(path).write_bytes(b"changed")
    with pytest.raises(ValueError, match="changed"):
        R.prepare_route(a)


def test_has_no_release_without_matching_receipt(placement):
    _, a, _ = placement
    R.write_json(Path(a.approval), {"placement_sha256": "wrong", "verdict": "OK"})
    with pytest.raises(ValueError, match="exact placement receipt"):
        R.prepare_route(a)


def test_unattended_submit_defers_route_and_holds_core(tmp_path, monkeypatch):
    guard = tmp_path / "tools/die_plan/face_guard.py"
    guard.parent.mkdir(parents=True)
    guard.write_text("# fixture\n")
    specs = {
        "s81": dict(die="s81", item="t1", flow="type", top="top", kit="{gen}/{item}",
                    mem_gb=20, gen="true", run=R.TYPE_ROUTE),
        "core": dict(die="core", item="core", flow="kv_core", mem_gb=99, run="finish"),
    }
    monkeypatch.setenv("OT_CANARY_ANY_SOURCE", "1")
    monkeypatch.setattr(C, "load_spec", lambda _: (specs, {}))
    monkeypatch.setattr(C, "git_head", lambda _: "123456789012")
    monkeypatch.setattr(C, "pre_submit_review",
                        lambda: SimpleNamespace(ledger=lambda: "reviewed", hold=lambda *args, **kwargs: ""))
    runtime_sha = "123456789012" + "a" * 28
    locality = SimpleNamespace(source_head=lambda _: runtime_sha, hub_runtime_ready=lambda _: True,
                               pick_ready_worker=lambda *_: "epyc8")
    monkeypatch.setattr(C, "reviewed_locality", lambda: locality)
    calls = []
    monkeypatch.setattr(C, "launch_client", lambda *args: calls.append(args) or SimpleNamespace(returncode=0))
    a = SimpleNamespace(spec=None, die=list(specs), src=str(tmp_path), root=str(tmp_path / "runs"),
                        image="orfs", dry=False, require_plan_review=True)
    assert C.cmd_submit(a) == 0
    (run,) = list((tmp_path / "runs").iterdir())
    assert len(calls) == 1 and "reviewed_locality.py place" in calls[0][1] and "route_canary.sh" not in calls[0][1]
    meta = json.loads((run / "canary_meta.json").read_text())
    assert ["--hosts", R.ADMISSION_HOSTS, "--strict-host"] == meta["ot_run_args"][-3:]
    assert meta["placement_host"] == "epyc8" and meta["worker_runtime_sha"] == runtime_sha
    assert all(host not in R.ADMISSION_HOSTS.split(",") for host in ("intel2", "localhost", "epyc9", "epyc2", "epyc12"))
    place = (run / "harness/place.sh").read_text()
    route = (run / "harness/route_canary.sh").read_text()
    assert place.index(" before-place ") < place.index(" place 20 8") < place.index(" render ")
    assert '--before-place "$before"' in place
    assert place.index(" render ") < place.index(" geom ") and "CANARY_AUTO_GEOM_UNAVAILABLE" in place
    assert (run / "harness/geom_tools/geom_check.sh").is_file() and (run / "harness/geom_tools/geom_rules.py").is_file()
    assert route.index("prepare-route") < route.index(" route 20 8")
    assert "export OT_RESUME=0" in route
    for script in (place, route):
        subprocess.run(["bash", "-n"], input=script, text=True, check=True)


def test_rejected_exact_attempt_stays_visible_without_blocking_new_source(placement, monkeypatch):
    run, _, doc = placement
    R.write_json(run / "canary_meta.json", {"spec": {"die": doc["die"]},
                    "review_before_route": True, "client_unit": "ref-place", "src_commit": doc["src_commit"]})
    monkeypatch.setattr(T, "unit_active", lambda _: False)
    monkeypatch.setattr(T._canary_module, "placement_review", lambda: R)
    monkeypatch.setattr(R, "canonical_review_log", lambda: viewed(doc, verdict="BAD"))
    assert T.live_dies(run.parent, target_sha=doc["src_commit"]) == {"s81"}
    assert T.live_dies(run.parent, target_sha="987654321098") == set()
    assert run.is_dir() and R.receipt_path(run).is_file()
    monkeypatch.setattr(R, "canonical_review_log", lambda: "")
    assert T.live_dies(run.parent, target_sha="987654321098") == {"s81"}


def test_resume_uses_current_human_approval_once_and_rejects_superseded(placement, monkeypatch):
    run, a, doc = placement
    (run / "harness").mkdir()
    meta = dict(spec={"die": doc["die"], "item": doc["item"], "flow": "type", "run": R.TYPE_ROUTE, "mem_gb": 20},
                kit=a.kit, src_commit=doc["src_commit"], review_before_route=True, submitted_at=time.time(),
                client_unit="canary-place-unit", ot_run_args=["--no-spill"])
    R.write_json(run / "canary_meta.json", meta)
    monkeypatch.setattr(C, "placement_review", lambda: R)
    monkeypatch.setattr(C.subprocess, "run", lambda *args, **kwargs: SimpleNamespace(returncode=3))
    launches = []
    monkeypatch.setattr(C, "launch_client", lambda *args: launches.append(args) or SimpleNamespace(returncode=0))
    monkeypatch.setattr(R, "canonical_review_log", lambda: viewed(doc, verdict="ISSUES"))
    assert C.cmd_resume(SimpleNamespace(run=run)) == 3
    assert not launches

    monkeypatch.setattr(R, "canonical_review_log", lambda: viewed(doc, verdict="ISSUES-ACCEPT"))
    sibling = run.parent / "new-reference"
    sibling.mkdir()
    R.write_json(sibling / "canary_meta.json", dict(meta, submitted_at=meta["submitted_at"] + 1))
    assert C.cmd_resume(SimpleNamespace(run=run)) == 3
    assert not launches
    (sibling / "canary_meta.json").unlink()

    assert C.cmd_resume(SimpleNamespace(run=run)) == 0
    assert C.cmd_resume(SimpleNamespace(run=run)) == 3
    assert len(launches) == 1 and launches[0][0] == "canary-place-unit-route"
    assert "--no-spill" in launches[0][1] and "harness/route_canary.sh" in launches[0][1]
    approval = json.loads((run / "harness/route_approval.json").read_text())
    assert approval["placement_sha256"] == R.digest(a.receipt)


def test_worker_rechecks_revoked_changed_expired_decisions(placement, monkeypatch):
    _, a, doc = placement
    monkeypatch.setattr(R, "worker_review_log", lambda _: viewed(doc, verdict="BAD"))
    with pytest.raises(ValueError, match="changed or revoked"):
        R.prepare_route(a)
    monkeypatch.setattr(R, "worker_review_log", lambda _: viewed(doc, reviewer="Another person viewed"))
    with pytest.raises(ValueError, match="changed or revoked"):
        R.prepare_route(a)
    approval = json.loads(Path(a.approval).read_text())
    approval["requested_at"] -= R.MAX_ROUTE_WAIT_S + 1
    R.write_json(Path(a.approval), approval)
    with pytest.raises(ValueError, match="expired while waiting"):
        R.prepare_route(a)


def test_route_claim_retries_only_when_no_start_is_proven(placement, monkeypatch):
    run, _, _ = placement
    (run / "harness").mkdir()
    claim = run / "harness/route_approval.json"
    log = run / "route.otrun.log"
    monkeypatch.setattr(C, "placement_review", lambda: R)
    for body, cleared in (
        ("ot-run: NOT RUN: no host qualifies", True),
        ("CANARY PREPARE-ROUTE REFUSED [request expired]\not-run: RAN on a host: exit 3", True),
        ("ot-heavy: admitted on an unknown host\not-run: NOT RUN", False),
        ("CANARY_ROUTE_STARTED\not-run: NOT COMPLETED: transport", False),
        ("ssh transport dropped", False),
    ):
        claim.write_text("{}")
        log.write_text(body)
        assert C.cmd_finish_route(SimpleNamespace(run=run, rc=3)) == 3
        assert claim.exists() is not cleared


def test_release_lease_preserves_age_and_ownership(placement):
    run, _, _ = placement
    lease = run / ".keep"
    receipt = R.receipt_path(run)
    lease.write_text(R.keep_text(run))
    R.release_owned_keep(run, receipt)
    assert lease.exists() and receipt.is_file()
    old = time.time() - R.REVIEW_KEEP_S - 30
    os.utime(receipt, (old, old))
    lease.write_text("operator placed lease\n")
    R.release_owned_keep(run, receipt)
    assert lease.exists()
    lease.write_text(R.keep_text(run))
    R.release_owned_keep(run, receipt)
    assert not lease.exists() and receipt.is_file()


def test_review_stamp_uses_los_angeles_even_on_utc_workers(placement, monkeypatch):
    from datetime import timezone

    _, _, doc = placement
    now = datetime(2026, 7, 10, 19, 30, 40, tzinfo=timezone.utc).timestamp()
    doc["ready_at"] = now - 10
    monkeypatch.setattr(R.time, "time", lambda: now)
    monkeypatch.setattr(R.time, "mktime", lambda _: pytest.fail("host local clock would misread the hub stamp"))
    assert R.latest_viewed(doc, viewed(doc)) == "OK"
    assert R.latest_viewed(doc, viewed(doc).replace("12:30", "19:30")) is None


def test_trigger_releases_only_superseded_rejected_aged_canary_lease(placement, monkeypatch):
    run, _, doc = placement
    lease = run / ".keep"
    lease.write_text(R.keep_text(run))
    old = time.time() - R.REVIEW_KEEP_S - 30
    os.utime(R.receipt_path(run), (old, old))
    meta = dict(spec={"die": doc["die"]}, client_unit="old-unit", review_before_route=True,
                submitted_at=old, src_commit=doc["src_commit"])
    R.write_json(run / "canary_meta.json", meta)
    monkeypatch.setattr(T._canary_module, "placement_review", lambda: R)
    monkeypatch.setattr(T, "unit_active", lambda _: False)
    monkeypatch.setattr(R, "canonical_review_log", lambda: viewed(doc, verdict="BAD"))
    T.release_review_leases(run.parent)
    assert lease.is_file()

    newer = run.parent / "new-reference"
    R.receipt_path(newer).parent.mkdir(parents=True)
    R.write_json(newer / "canary_meta.json", dict(meta, client_unit="new-unit",
                src_commit="abcdef123456", submitted_at=time.time()))
    R.write_json(R.receipt_path(newer), dict(doc, src_commit="abcdef123456"))
    T.release_review_leases(run.parent)
    assert not lease.exists() and R.receipt_path(run).is_file()


def fake_tools(tmp_path):
    tools = tmp_path / "gt"
    tools.mkdir()
    (tools / "geom_check.sh").write_text(
        "#!/bin/bash\ncp \"$1/check.json\" \"$1/seen.json\"\n"
        "echo '{\"verdict\": \"PASS\", \"line\": \"AUTO-GEOM PASS cells_on_macros=ok(0)\", \"rules\": []}' > \"$1/auto_geom.json\"\n"
        "echo '{\"groups\": []}' > \"$1/placed_scan.json\"\n")
    return tools


def test_geom_writes_auto_geom_for_exact_kit_and_publishes_to_run_geom(placement, tmp_path):
    run, _, doc = placement
    kit = Path(doc["kit"])
    (kit / "budget.json").write_text('{"outline_um": [300, 200]}')
    before = R.digest(doc["odb"])
    out = R.receipt_path(run).parent / "geom"
    a = SimpleNamespace(kit=str(kit), out=str(out), tools=str(fake_tools(tmp_path)), die="s81", item="t1", image="orfs", mem="16")
    assert R.geom(a) == 0
    check = json.loads((out / "check.json").read_text())
    assert check["odb"] == doc["odb"] and check["grt"] is False and check["mem_gb"] == 16
    assert check["rules_args"][:3] == ["--all-kits", "--outline", "300x200"] and "--grt-deferred" in check["rules_args"]
    assert R.digest(doc["odb"]) == before
    R.publish_geom(SimpleNamespace(run=str(run)))
    published = json.loads((run / "geom/auto_geom.json").read_text())
    assert published["line"].startswith("AUTO-GEOM PASS") and (run / "geom/placed_scan.json").is_file()
    assert not (run / "geom/seen.json").exists()


def test_geom_without_result_or_after_checkpoint_change_refuses(placement, tmp_path):
    run, _, doc = placement
    tools = fake_tools(tmp_path)
    (tools / "geom_check.sh").write_text("#!/bin/bash\nexit 1\n")
    out = R.receipt_path(run).parent / "geom"
    a = SimpleNamespace(kit=doc["kit"], out=str(out), tools=str(tools), die="s81", item="t1", image="orfs", mem="8")
    with pytest.raises(ValueError, match="no auto_geom.json"):
        R.geom(a)
    with pytest.raises(ValueError, match="no returned"):
        R.publish_geom(SimpleNamespace(run=str(run)))
    assert not (run / "geom").exists()


def test_fresh_placement_refuses_preexisting_reports(tmp_path):
    kit = tmp_path / "leaf"
    kit.mkdir()
    (kit / "kit_resume.py").write_bytes((Path(R.__file__).parents[1] / "autopilot/kit_resume.py").read_bytes())
    (kit / "native_cell_count.json").write_text("{}")
    with pytest.raises(ValueError, match="fresh GEN"):
        R.before_place(SimpleNamespace(kit=kit))


@pytest.fixture
def reported_placement(placement):
    _, args, doc = placement
    kit = Path(args.kit)
    model = (Path(R.__file__).parents[1] / "autopilot/kit_resume.py").read_bytes()
    (kit / "kit_resume.py").write_bytes(model)
    (kit / "config.mk").write_text("export DESIGN_NAME = leaf\nexport PLATFORM = asap7\n")
    (kit / "rtl.v").write_text("module leaf; endmodule\n")
    now = time.time()
    for name in ("config.mk", "rtl.v", "kit_resume.py"):
        os.utime(kit / name, (now - 500, now - 500))
    resume = R.resume_module(kit)
    logs = kit / "run/logs/asap7/leaf/base"
    logs.mkdir(parents=True)
    for i, step in enumerate(("synth", "floorplan", "place")):
        t = now - 400 + 100*i
        for folder, names in ((Path(doc["odb"]).parent, resume.STEP_OUT[step]), (logs, resume.STEP_LOGS[step])):
            for name in names:
                p = folder / name
                if not p.exists():
                    p.write_text("complete\n")
                os.utime(p, (t, t))
    (kit / "netpipe").mkdir()
    for stem in ("native_cell_count", "cap_projection", "pg_rail_check"):
        R.write_json(kit / (stem + ".json"), {"schema": f"opentallas.{stem}.v1"})
    for name in ("preflight.json", "kit_preflight_20261220_195559_3295860.json"):
        R.write_json(kit / name, {"schema": "opentallas.kit_preflight.v2", "kit": str(kit), "verdict": "PASS"})
    R.write_json(kit / "place_setup_stop.json", {"stopped": False, "wns": 302.59})
    (kit / "grt_layer_check.err.A2cdEf").touch()
    R.write_json(kit / "netpipe/last_measure.json", {"db": "3_place.odb", "stage": "place"})
    (kit / "netpipe/meas_place.tsv").write_text("#tt_path_dump v1 endpoints 1 n 1\n")
    (kit / "netpipe_iters.tsv").write_text("time\titer\tstage\twns_ps\ttns_ps\tnfail\taction\tdb\n")
    doc["placement_producers"] = R.report_producers(kit)
    doc["placement_reports"] = R.placed_reports(kit, doc["placement_producers"])
    R.write_json(Path(args.receipt), doc)
    approval = json.loads(Path(args.approval).read_text())
    approval["placement_sha256"] = R.digest(args.receipt)
    R.write_json(Path(args.approval), approval)
    return kit, args, doc


def test_verified_reports_resume_through_real_stock_model(reported_placement):
    kit, args, doc = reported_placement
    assert len(doc["placement_reports"]) == 10
    assert R.resume_module(kit).auto_plan(str(kit)) is None
    R.prepare_route(args)
    plan = json.loads((kit / "resume.json").read_text())
    assert plan["start"] == "cts" and plan["reused_steps"] == ["synth", "floorplan", "place"]


@pytest.mark.parametrize("case", ["modified", "missing", "symlink", "new", "malformed", "classifier", "input", "hook"])
def test_reviewed_reports_cannot_cover_drift(reported_placement, case):
    kit, args, doc = reported_placement
    report = kit / "place_setup_stop.json"
    if case == "modified":
        report.write_text(report.read_text() + " ")
    if case == "missing":
        report.unlink()
    if case == "symlink":
        target = report.rename(kit.parent / "copy")
        report.symlink_to(target)
    if case == "new":
        (kit / "grt_layer_check.err.kL7890").touch()
    if case == "malformed":
        (kit / "grt_layer_check.err.A2cdEf").write_text("error")
    if case == "classifier":
        (kit / "kit_resume.py").write_text("raise AssertionError")
    if case == "hook":
        (kit / "config.mk").write_text("export PRE_CTS_TCL = /work/place_setup_stop.json\n")
    if case == "input":
        (kit / "config.mk").write_text("export DESIGN_NAME = changed\n")
    with pytest.raises(ValueError):
        R.prepare_route(args)
    assert not (kit / "resume.json").exists()


def test_before_place_allows_generated_netpipe_inputs(tmp_path, capsys):
    kit = tmp_path / "leaf"
    (kit / "np_tools/netpipe").mkdir(parents=True)
    (kit / "netpipe.conf").write_text('{"mode":"post"}')
    (kit / ".keep_stage_odbs").touch()
    (kit / "kit_resume.py").write_bytes((Path(R.__file__).parents[1] / "autopilot/kit_resume.py").read_bytes())
    (tmp_path / "run_kit.sh").write_text("# stock fixture\n")
    R.before_place(SimpleNamespace(kit=kit))
    assert json.loads(capsys.readouterr().out) == R.report_producers(kit)


@pytest.mark.parametrize("variable", ["PRE_FLOORPLAN_TCL", "PRE_SYNTH_TCL", "PRE_GLOBAL_ROUTE_TCL"])
def test_hook_read_stays_an_input_even_when_report_bytes_match(reported_placement, variable):
    kit, args, _ = reported_placement
    cfg = kit / "config.mk"
    hook = kit / "from_report.tcl"
    cfg.write_text(cfg.read_text() + f"export {variable} = /work/from_report.tcl\n")
    hook.write_text("if {[file exists /work/place_setup_stop.json]} {set opt [read [open /work/place_setup_stop.json r]]}\n")
    for path in (cfg, hook):
        os.utime(path, (time.time()-500,)*2)
    with pytest.raises(ValueError, match="is read by"):
        R.prepare_route(args)


def test_stock_write_does_not_hide_an_additional_reader(reported_placement):
    kit, args, _ = reported_placement
    cfg = kit / "config.mk"
    writer = kit / "native_cell_cap.tcl"
    cfg.write_text(cfg.read_text() + "export PRE_FLOORPLAN_TCL = /work/native_cell_cap.tcl\n")
    writer.write_text("set out [open /work/native_cell_count.json w]\n")
    for path in (cfg, writer):
        os.utime(path, (time.time()-500,)*2)
    R.prepare_route(args)
    writer.write_text(writer.read_text() + "set opts [read [open /work/native_cell_count.json r]]\n")
    with pytest.raises(ValueError, match="is read by"):
        R.prepare_route(args)
