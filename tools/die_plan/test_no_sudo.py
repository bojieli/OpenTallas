"""NO-SUDO 12-09 (COORD): the sign-off and check group never calls sudo; docker comes from $SIGNOFF_DOCKER or plain `docker`"""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GROUP = ["tools/die_plan/signoff.py", "physical/die_plan/hbm/tkm_noid_kits/shared/signoff.py", "tools/die_plan/die_sta.py",
         "tools/autopilot/path_census_s81_geom.py", "tools/autopilot/path_census_s81_sta.py", "tools/autopilot/geom_check.sh",
         "tools/autopilot/post_place_review.py", "tools/autopilot/render_review.sh", "tools/autopilot/stage1_core_runner_fixture.sh.txt",
         "tools/die_trial/fabric.py", "tools/die_trial/htree_clock.py", "tools/die_trial/ir_run.sh", "tools/die_trial/s81_ir_domains.py",
         "tools/geom/hotspot_census.py", "tools/autopilot/derive_gen_hosts.py", "tools/qwen_rom_fulldie_b3_run.py",
         "tools/s81_suhc/svc_hardening_run.sh", "tools/run_w17_manifest_bound_native_relink.py", "tools/run_w17_rlimit_bound_native_relink.py"]
# comments that only SAY sudo (history) are allowed
SUDO = re.compile(r"""(['"\s(\[,]|^)sudo(['"\s,\]]|$)""")


def test_no_sudo_call_in_the_signoff_and_check_group():
    bad = []
    for f in GROUP:
        p = ROOT / f
        if not p.is_file():
            continue
        for n, line in enumerate(p.read_text(errors="replace").splitlines(), 1):
            code = line.split("#", 1)[0] if not line.lstrip().startswith("#") else ""
            if SUDO.search(code):
                bad.append("%s:%d: %s" % (f, n, line.strip()[:100]))
    assert not bad, bad


def test_shell_fallbacks_fail_clearly_naming_ot_run_instead_of_sudo():
    for f in ("tools/autopilot/render_review.sh", "tools/die_trial/ir_run.sh", "tools/autopilot/geom_check.sh"):
        t = (ROOT / f).read_text()
        assert "ot-run" in t and "exit 3" in t and "SIGNOFF_DOCKER" in t, f
    fake = "DK=${SIGNOFF_DOCKER:-docker}; $DK info >/dev/null 2>&1 || { echo 'docker is not reachable: run under ot-run' >&2; exit 3; }"
    r = subprocess.run(["bash", "-c", fake], env={"SIGNOFF_DOCKER": "false", "PATH": "/usr/bin:/bin"}, capture_output=True, text=True)
    assert r.returncode == 3 and "ot-run" in r.stderr and "sudo" not in r.stderr


def test_die_sta_docker_words_are_env_driven_and_error_names_ot_run(monkeypatch):
    import sys
    sys.path.insert(0, str(ROOT / "tools" / "die_plan"))
    import die_sta
    monkeypatch.setenv("SIGNOFF_DOCKER", "true")
    assert die_sta._docker_words() == ["true"]
    monkeypatch.setenv("SIGNOFF_DOCKER", "false")
    try:
        die_sta._docker_words()
    except SystemExit as e:
        assert "ot-run" in str(e) and "sudo" not in str(e).replace("no sudo", "")
    else:
        raise AssertionError("an unreachable docker must stop with a clear error")
