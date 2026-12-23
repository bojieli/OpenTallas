"""tap_landing_odb.py on planted routed dbs (needs docker + the orfs image; skipped otherwise).  The jog lands; the controls (no wire, a wire ending 4 nm beside the pin
without a via, a tap moved 1 um away) must be OPEN."""
import json, pathlib, shutil, subprocess
import pytest
HERE = pathlib.Path(__file__).parent
IMG = "openroad/orfs:asap7lock"
docker = shutil.which("docker") is not None and subprocess.run(["docker", "image", "inspect", IMG], capture_output=True).returncode == 0


def run(tmp, script, env):
    e = " ".join(f"-e {k}={v}" for k, v in env.items())
    cmd = (f"docker run --rm --network none --user $(id -u):$(id -g) -v {tmp}:/out -v {HERE}:/w:ro {e} {IMG} "
           f"bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -no_init -python -exit /w/{script}'")
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)


@pytest.fixture(scope="module")
def landed(tmp_path_factory):
    if not docker:
        pytest.skip("no docker / image")
    tmp = tmp_path_factory.mktemp("landdb"); tmp.chmod(0o777)
    assert "FIXTURE_DONE" in run(tmp, "tap_landing_fixture.py", {}).stdout
    out = {}
    for c in ("jog", "nowire", "wire_beside", "far"):
        r = run(tmp, "tap_landing_odb.py", {"IN": f"/out/{c}.odb", "OUT": f"/out/{c}.json"})
        out[c] = (("TAP_LANDING_PASS" in r.stdout), json.load(open(tmp / f"{c}.json"))["taps"]["MX"])
    return out


def test_jog_lands(landed): assert landed["jog"][0] and landed["jog"][1]["via_on_pin"] == 1
def test_no_wire_is_open(landed): assert not landed["nowire"][0] and landed["nowire"][1]["no_path"] == 1
def test_wire_beside_pin_without_via_is_open(landed): assert not landed["wire_beside"][0] and landed["wire_beside"][1]["path_misses_pin"] == 1
def test_tap_far_away_is_open(landed): assert not landed["far"][0] and landed["far"][1]["no_path"] == 1
