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


# ---- exact open-pin exception (S81 START route anchors): no docker needed, the json is the contract
BASE = {"taps": {"MX": {"taps": 1, "connected_same_net": 1, "geom_overlap": 1}},
        "unconnected": {"ANCH": {"start_pins": 3, "start_on_no_net": 3}}, "open_pins": {"ANCH": {"start_i": 3}}}
AL = {("ANCH", "start_i"): 3}


def test_exception_passes_only_when_master_pin_and_count_are_exact():
    assert tapgate.verdict(BASE, 1)[0]                                    # without the exception the open pins fail
    assert tapgate.verdict(BASE, 1, AL)[0] == []
    assert any("expected exactly 2" in b for b in tapgate.verdict(BASE, 1, {("ANCH", "start_i"): 2})[0])          # wrong number (fewer than found)
    assert tapgate.verdict(BASE, 1, {("ANCH", "start_i"): 4})[0]
    assert tapgate.verdict(BASE, 1, {("ANCH", "start_x"): 3})[0]          # wrong pin
    assert tapgate.verdict(BASE, 1, {("OTHER", "start_i"): 3})[0]         # wrong master


def test_exception_does_not_hide_another_pin_or_master():
    d = json.loads(json.dumps(BASE)); d["unconnected"]["ANCH"].update(reset_pins=1, reset_on_no_net=1); d["open_pins"]["ANCH"]["arst_n"] = 1
    assert tapgate.verdict(d, 1, AL)[0]                                   # a second open pin of the same master
    d = json.loads(json.dumps(BASE)); d["unconnected"]["BLK"] = {"clock_pins": 1, "clock_on_no_net": 1}; d["open_pins"]["BLK"] = {"clk": 1}
    assert tapgate.verdict(d, 1, AL)[0]                                   # an open pin of a master that has no exception
    d = json.loads(json.dumps(BASE)); del d["open_pins"]
    assert any("needs the open_pins" in b for b in tapgate.verdict(d, 1, AL)[0])      # no per-pin record: cannot prove it
    d = json.loads(json.dumps(BASE)); d["open_pins"]["ANCH"]["start_i"] = 2
    assert tapgate.verdict(d, 1, AL)[0]                                   # record disagrees with the counts


def test_cli_exception_ends_excepted_and_not_countable(tmp_path, capsys):
    f = tmp_path / "t.json"; f.write_text(json.dumps(BASE))
    assert tapgate.main(["tapgate", str(f), "--expect-taps", "1", "--allow-open-pin", "ANCH:start_i=3"]) == tapgate.RC_EXCEPTED
    out = capsys.readouterr().out
    assert "TAPGATE PASS_EXCEPTED" in out and "TAPGATE_NOT_COUNTABLE" in out and "TAPGATE_EXCEPTION ANCH:start_i=3" in out
    assert tapgate.main(["tapgate", str(f), "--expect-taps", "1", "--allow-open-pin", "ANCH:start_i=2"]) == 1
    assert tapgate.main(["tapgate", str(f), "--expect-taps", "1", "--allow-open-pin", "garbage"]) == 1
    assert tapgate.main(["tapgate", str(f), "--expect-taps", "1"]) == 1
