"""the chain-db tap check detects a planted disconnected tap, a swapped net and a tap that overlaps nothing (needs docker + the orfs image; skipped otherwise)"""
import json, pathlib, shutil, subprocess, sys
import pytest
HERE = pathlib.Path(__file__).parent
IMG = "openroad/orfs:asap7lock"
pytestmark = pytest.mark.skipif(shutil.which("docker") is None or subprocess.run(["docker", "image", "inspect", IMG], capture_output=True).returncode != 0, reason="no docker / image")


def run(tmp, script, env):
    e = " ".join(f"-e {k}={v}" for k, v in env.items())
    cmd = (f"docker run --rm --network none --user $(id -u):$(id -g) -v {tmp}:/out -v {HERE}/{script}:/w/s.py:ro {e} {IMG} "
           "bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -no_init -python -exit /w/s.py'")
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)


def test_planted_defects_are_caught(tmp_path):
    assert "FIXTURE_DONE" in run(tmp_path, "tapcheck_fixture.py", {}).stdout
    verdict = {}
    for case in ("ok", "open", "swap", "far"):
        run(tmp_path, "tapcheck_odb.py", {"IN": f"/out/{case}.odb", "OUT": f"/out/{case}.json"})
        r = subprocess.run([sys.executable, str(HERE / "tapgate.py"), str(tmp_path / f"{case}.json")], capture_output=True, text=True)
        verdict[case] = r.stdout.strip().splitlines()[-1]
    assert verdict["ok"] == "TAPGATE PASS", verdict
    assert verdict["open"] == "TAPGATE FAIL" and verdict["swap"] == "TAPGATE FAIL" and verdict["far"] == "TAPGATE FAIL", verdict
