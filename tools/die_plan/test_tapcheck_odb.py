"""the chain-db tap check + gate: planted defects (needs docker + the orfs image; skipped otherwise)"""
import json, pathlib, shutil, subprocess, sys
import pytest
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
import tapgate
IMG = "openroad/orfs:asap7lock"
docker = shutil.which("docker") is not None and subprocess.run(["docker", "image", "inspect", IMG], capture_output=True).returncode == 0
CASES = ("ok", "open", "swap", "far", "wrongnet", "noinst", "noterm", "two", "two_swapped", "mx", "my", "r180")


def run(tmp, script, env):
    e = " ".join(f"-e {k}={v}" for k, v in env.items())
    cmd = (f"docker run --rm --network none --user $(id -u):$(id -g) -v {tmp}:/out -v {HERE}/{script}:/w/s.py:ro {e} {IMG} "
           "bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -no_init -python -exit /w/s.py'")
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)


@pytest.fixture(scope="module")
def checked(tmp_path_factory):
    if not docker:
        pytest.skip("no docker / image")
    tmp = tmp_path_factory.mktemp("tapdb")
    assert "FIXTURE_DONE" in run(tmp, "tapcheck_fixture.py", {}).stdout
    out = {}
    for case in CASES:
        run(tmp, "tapcheck_odb.py", {"IN": f"/out/{case}.odb", "OUT": f"/out/{case}.json"})
        out[case] = json.load(open(tmp / f"{case}.json"))
    return out


EXPECT = {"ok": 1, "open": 1, "swap": 1, "far": 1, "wrongnet": 1, "noinst": 1, "noterm": 1, "two": 2, "two_swapped": 2, "mx": 1, "my": 1, "r180": 1}


def gate(d, case):
    return not tapgate.verdict(d, EXPECT[case])[0]


def test_good_cases_pass_including_mirrored_instances_and_two_taps(checked):
    for c in ("ok", "two", "mx", "my", "r180"):
        assert gate(checked[c], c), (c, tapgate.verdict(checked[c], EXPECT[c])[0])


def test_every_planted_defect_fails(checked):
    for c in ("open", "swap", "far", "wrongnet", "noinst", "noterm", "two_swapped"):
        assert not gate(checked[c], c), c


def test_missing_instance_or_terminal_is_counted_not_silent(checked):
    assert sum(v.get("no_instance", 0) for v in checked["noinst"]["taps"].values()) == 1
    assert sum(v.get("no_such_terminal", 0) for v in checked["noterm"]["taps"].values()) == 1


def test_denominator_is_the_plan_list():
    d = {"taps": {"MX": {"taps": 1, "connected_same_net": 1, "geom_overlap": 1}}, "unconnected": {}}
    assert tapgate.verdict(d, 1)[0] == [] and tapgate.verdict(d, 2)[0] and tapgate.verdict(d, None)[0]       # a tap missing from the check is a failure
