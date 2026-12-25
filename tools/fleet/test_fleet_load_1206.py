"""FLEET-LOAD 12-06: pre-route thread cap, detail-route CPU weight, stage-1 scan retry, export bulk retry and lost-source stop."""
import os, subprocess, sys, types
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
for p in (HERE, TOOLS / "autopilot", TOOLS / "die_plan"):
    sys.path.insert(0, str(p))
import ot_stage_shares as S
import auto_export as A
import kit_resume
import gen_phys


def test_route_weight_only_default_and_restored():
    drt = ["/x/openroad -exit -threads 8 /f/detail_route.tcl -metrics /l/5_2_route.json"]
    gp = ["/x/openroad -exit -threads 4 /f/global_place.tcl"]
    rows = [("a", "a", 0, drt), ("b", "b", 17600, drt), ("c", "c", 128, drt), ("d", "d", 0, gp), ("e", "e", 4096, gp)]
    assert [(x[0], x[1]) for x in S.route_plan(rows, {"e": 0})] == [("raise", "a"), ("unraise", "e")]


def test_prethreads_block_patches_flow_sh_and_is_outside_fingerprint(tmp_path):
    run = gen_phys.RUN_KIT
    assert "NUM_CORES=$CPUS'; ${KWRS_PT}${KWRS_F}" in run
    block = run[run.index("# PRETHREADS"):run.index("# KWRS-END", run.index("# PRETHREADS"))]
    assert "KWRS_PT" not in kit_resume.runner_norm(run) and "PRETHREADS" not in kit_resume.runner_norm(run)
    code = block[block.index("\nPT="):]
    flow = tmp_path / "flow.sh"
    flow.write_text('#!/usr/bin/env bash\nset -euo pipefail\necho "$OPENROAD_CMD"\n')
    snippet = subprocess.run(["bash", "-c", "CPUS=8\n" + code + '\nprintf %s "$KWRS_PT"'], capture_output=True, text=True, check=True).stdout
    snippet = snippet.split("\n", 1)[1].replace("/OpenROAD-flow-scripts/flow/scripts/flow.sh", str(flow))
    subprocess.run(["bash", "-c", snippet], check=True)
    env = dict(os.environ, OPENROAD_CMD="openroad -exit -threads 8")
    for step, want in (("global_place", "4"), ("cts", "4"), ("global_route", "8"), ("detail_route", "8")):
        out = subprocess.run(["bash", str(flow), "x", step], capture_output=True, text=True, env=env, check=True).stdout
        assert out.strip() == "openroad -exit -threads " + want, (step, out)


def test_stage1_retry_only_for_a_dead_scan():
    import signoff
    rec = lambda a, b: dict(checks=dict(short_scan=dict(verdict=a), pg_connectivity=dict(verdict=b)))
    assert signoff.stage1_scan_died(rec("ERROR", "PASS")) and signoff.stage1_scan_died(rec("PASS", None))
    assert not signoff.stage1_scan_died(rec("FAIL", "PASS"))


def test_bulk_retried_and_lost_source(tmp_path, monkeypatch):
    (tmp_path / "src").mkdir()
    (tmp_path / "dst").mkdir()
    (tmp_path / "src" / "6_final.odb").write_text("db")
    fake = tmp_path / "ssh"
    fake.write_text('#!/bin/bash\nshift\nif [ ! -e %s ]; then touch %s; exit 2; fi\nexec bash -c "$*"\n' % ((tmp_path / "once",) * 2))
    fake.chmod(0o755)
    monkeypatch.setattr(A, "SSH", [str(fake)])
    assert A.copy_bulk("h", str(tmp_path / "src"), ["6_final.odb"], str(tmp_path / "dst"), wait=0) == ""
    assert (tmp_path / "dst" / "6_final.odb").read_text() == "db"
    files = [(str(tmp_path / "src"), "6_final.odb"), (str(tmp_path / "gone"), "signoff.json")]
    assert A.source_missing("h", files) == [str(tmp_path / "gone" / "signoff.json")]
    A.mark_lost("die/u", "source gone", str(tmp_path / "lost"))
    assert "die/u" in A.pending_lost(str(tmp_path / "lost"))
    monkeypatch.setattr(A, "SSH", ["false"])
    assert A.source_missing("h", files) == []
