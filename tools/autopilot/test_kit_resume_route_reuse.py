"""FLOW-RESUME 12-06: an in-place restart of a routed kit reuses the detail route (no second route), --resume-from caps the start step, and a
database rewritten under a reused route is reported"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_resume as KR  # noqa: E402
from test_kit_resume import BASE, LOGS, make_kit  # noqa: E402


def routed_kit(root, name="a", log="route ok\n", dt=700):
    W, K = make_kit(root, name)
    t = max(p.stat().st_mtime for p in (K / BASE).iterdir()) + dt
    (K / BASE / "5_2_route.odb").write_bytes(b"routed\n" * 4096)
    (K / LOGS / "5_2_route.log").write_text(log)
    for p in (K / BASE / "5_2_route.odb", K / LOGS / "5_2_route.log"):
        os.utime(p, (t, t))
    return K


def done_file(K):
    ck = subprocess.run("cksum < resume.json", shell=True, cwd=K, capture_output=True, text=True).stdout.split()[0]
    return K / (".kwrs_done.r" + ck)


def test_routed_kit_restart_reuses_the_route():
    d = tempfile.mkdtemp()
    try:
        K = routed_kit(d)
        rec = KR.auto_write(str(K), "route")
        assert rec["start"] == "route" and rec["route_reuse"] and "detail route reused" in rec["why"]
        assert done_file(K).read_text().split() == ["do-5_2_route"]          # the runner's own done list for THIS resume.json
        assert json.loads((K / "resume.json").read_text())["route_reuse"]["id"][0] == (K / BASE / "5_2_route.odb").stat().st_size
        assert KR.route_verify(str(K)) == []
        # a second restart recomputes the plan and seeds the new key
        time.sleep(0.01)
        rec2 = KR.auto_write(str(K), "finish")
        assert rec2["route_reuse"] and "do-5_2_route" in done_file(K).read_text()
    finally:
        shutil.rmtree(d)


def test_no_reuse_when_the_route_did_not_finish_or_is_stale():
    d = tempfile.mkdtemp()
    try:
        K = routed_kit(d, "err", log="[ERROR DRT-0255] Maze Route cannot find path\n")
        assert KR.auto_write(str(K), "route")["route_reuse"] is None
        K = routed_kit(d, "old", dt=-50)                                      # routed before the GRT database it sits on
        assert KR.auto_write(str(K), "route")["route_reuse"] is None
        K = routed_kit(d, "later")
        t = (K / BASE / "5_2_route.odb").stat().st_mtime + 3600               # a later route attempt appended the log and died
        os.utime(K / LOGS / "5_2_route.log", (t, t))
        assert KR.auto_write(str(K), "route")["route_reuse"] is None
        K = routed_kit(d, "grtgoal")
        assert KR.auto_write(str(K), "grt")["route_reuse"] is None            # a diagnostic goal never touches the route
        K = routed_kit(d, "optout")
        (K / ".no_route_reuse").write_text("")
        assert KR.auto_write(str(K), "route")["route_reuse"] is None
        assert not list(K.glob(".kwrs_done.*"))
    finally:
        shutil.rmtree(d)


def test_resume_from_caps_the_start_step():
    d = tempfile.mkdtemp()
    try:
        K = routed_kit(d)
        (K / ".resume_from").write_text("cts\n")
        rec = KR.auto_write(str(K), "route")
        assert rec["start"] == "cts" and rec["reused_steps"] == ["synth", "floorplan", "place"] and rec["route_reuse"] is None
        assert rec["resume_from"] == "cts"
        (K / ".resume_from").write_text("route\n")                             # route = route again from the GRT database
        rec = KR.auto_write(str(K), "route")
        assert rec["start"] == "route" and rec["route_reuse"] is None
        (K / ".resume_from").write_text("signoff\n")                           # not a build step: the newest valid step, route reused
        rec = KR.auto_write(str(K), "route")
        assert rec["start"] == "route" and rec["route_reuse"]
        (K / ".resume_from").unlink()
        assert KR.resume_cap(str(K), {"OT_RESUME_FROM": "grt"}) == "grt" and KR.resume_cap(str(K), {}) is None
        assert KR.resume_cap(str(K), {"OT_RESUME_FROM": "synth"}) is None
    finally:
        shutil.rmtree(d)


def test_route_verify_reports_a_rewritten_database():
    d = tempfile.mkdtemp()
    try:
        K = routed_kit(d)
        KR.auto_write(str(K), "route")
        g = K / BASE / "5_1_grt.odb"
        g.write_bytes(g.read_bytes() + b"hook\n")
        bad = KR.route_verify(str(K))
        assert bad and "5_1_grt.odb was rewritten" in bad[0]
        r = subprocess.run([sys.executable, str(HERE / "kit_resume.py"), "route-verify", str(K)], capture_output=True, text=True)
        assert r.returncode == 4 and '"ok": false' in r.stdout
        K2 = routed_kit(d, "b")
        KR.auto_write(str(K2), "route")
        (K2 / BASE / "5_2_route.odb").write_bytes(b"routed again\n" * 100)
        assert "not the reused database" in KR.route_verify(str(K2))[0]
        _, K3 = make_kit(d, "c")
        KR.auto_write(str(K3), "route")
        assert KR.route_verify(str(K3)) == []                                 # nothing reused: nothing to verify
    finally:
        shutil.rmtree(d)


def test_runner_toolcheck_line_is_outside_the_runner_fingerprint():
    sys.path.insert(0, str(HERE.parent / "die_plan"))
    import gen_phys
    assert "kit_resume.py\" toolcheck" in gen_phys.RUN_KIT and "KIT_TOOLS_MISSING" in gen_phys.RUN_KIT
    assert "toolcheck" not in KR.runner_norm(gen_phys.RUN_KIT)        # a KWRS block: kits built by the earlier runner keep their fingerprints
