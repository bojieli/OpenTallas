"""EXTRA-NETS 12-24 (S81-COLUMNS): hold_eco_internal_run.py --extra-nets / stage2_close.py --hei-extra-nets hand named odb nets to the ECO route
(OT_HEI_EXTRA_NETS), so a net that carries a known DRC marker is ripped and routed again with the ECO's own nets in ONE route.
Local, no OpenROAD.   python3 -m pytest -q tools/die_plan/test_extra_nets.py"""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hold_eco_internal_run as H  # noqa: E402
import stage2_close as S2  # noqa: E402


def test_parse_names_file_and_empty(tmp_path):
    assert H.parse_extra_nets("") == [] and H.parse_extra_nets(None) == [] and H.parse_extra_nets("  \n ") == []
    assert H.parse_extra_nets("u.w\\[21\\]  u.w\\[22\\]\nnet240798 u.w\\[21\\]") == ["u.w\\[21\\]", "u.w\\[22\\]", "net240798"]
    f = tmp_path / "n.txt"
    f.write_text("a\\[1\\]\nb\n\n")
    assert H.parse_extra_nets("@%s" % f) == ["a\\[1\\]", "b"]


def test_empty_argument_leaves_the_route_arguments_unchanged():
    restart = ["-v", "/x:/resume:ro", "-e", "OT_HEI_GRT_IN=/resume/hei_grt.odb"]
    assert H.route_extra_env([], restart) is restart                                  # no names: byte for byte the checkpoint restart
    assert H.route_extra_env([], []) == []
    got = H.route_extra_env(["a\\[1\\]", "b"], restart)
    assert got == ["-e", "OT_HEI_EXTRA_NETS={a\\[1\\]} {b}"] and "OT_HEI_GRT_IN=/resume/hei_grt.odb" not in got   # named nets start at the global route


def test_second_pass_keeps_the_users_nets_and_the_broken_ones_once():
    assert H.second_pass_extra(["x", "y"], ["y", "z"]) == ["x", "y", "z"]
    assert H.second_pass_extra(["x"], []) == ["x"]                                    # old behaviour with no --extra-nets


def _cmd(monkeypatch, extra_arg, flag):
    seen = []
    monkeypatch.setattr(S2, "sh", lambda cmd, *a, **k: seen.append([str(c) for c in cmd]) or 0)
    monkeypatch.setattr(S2, "read_step_result", lambda out, rc: (rc, {}))
    monkeypatch.setattr(S2, "die_spots_file", lambda name: None)
    monkeypatch.setattr(S2, "HEI_EXTRA_NETS", extra_arg)
    S2.eco_once("k", "b", "n", "so", Path("/o"), 4, "plan", extra_nets=flag)
    return seen[0]


def test_stage2_passes_the_names_only_to_the_route_that_asks(monkeypatch):
    base = _cmd(monkeypatch, "", True)
    assert "--extra-nets" not in base
    assert _cmd(monkeypatch, "a b", False) == base                                    # a later round: identical to a run without the option
    got = _cmd(monkeypatch, "a b", True)
    assert got[got.index("--extra-nets") + 1] == "a b" and [c for c in got if c != "--extra-nets" and c != "a b"] == base


def test_stage2_spends_the_names_on_the_first_pads_route_only():
    src = (HERE / "stage2_close.py").read_text()
    assert "extra_nets=not EXTRA_NETS_SPENT[0])" in src and "EXTRA_NETS_SPENT[0] = True" in src


ROUTE = HERE / "post_route_drv/hold_eco_internal_route.tcl"
STUB = r"""
namespace eval ord {proc get_db_block {} {return block}; proc get_db_tech {} {return tech}}
proc tech {method args} {return {}}
proc block {method args} {
  if {$method eq "findNet"} { if {[lindex $args 0] in {data other}} {return [lindex $args 0]} ; return NULL }
  return {}
}
proc data {method} {
  switch -- $method {
    getGuides {set ::ripping data; return guide}
    getSigType {return SIGNAL}
    getName {return data}
    getWire {return NULL}
    default {error "unexpected: $method"}
  }
}
proc other {method} {
  switch -- $method {
    getGuides {set ::ripping other; return guide}
    getSigType {return SIGNAL}
    getName {return other}
    getWire {return NULL}
    default {error "unexpected: $method"}
  }
}
namespace eval odb {proc dbGuide_destroy {g} {set f [open ripped.txt a]; puts $f $::ripping; close $f}}
foreach cmd {read_db set_thread_count set_routing_layers set_global_routing_layer_adjustment read_liberty} {
  proc $cmd {args} {}
}
foreach key [array names env OT_HEI_*] {unset env($key)}
set env(OT_HEI_CELLS) cells
set env(OT_HEI_LIBS) libs
set env(OT_HEI_OUT) out
set env(OT_HEI_IN) in.odb
set env(OT_HEI_EXTRA_NETS) [lindex $argv 1]
source [lindex $argv 0]
"""


def _tcl(tmp_path, names):
    (tmp_path / "cells").write_text("header\n")
    (tmp_path / "libs").touch()
    (tmp_path / "out").mkdir(exist_ok=True)
    (tmp_path / "stub.tcl").write_text(STUB)
    return subprocess.run(["tclsh", str(tmp_path / "stub.tcl"), str(ROUTE), names], cwd=tmp_path, capture_output=True, text=True)


@pytest.mark.skipif(not shutil.which("tclsh"), reason="tclsh unavailable")
def test_route_selects_the_named_nets_and_stops_on_an_unknown_one(tmp_path):
    p = _tcl(tmp_path, "{data} {other}")
    assert (tmp_path / "ripped.txt").read_text().split() == ["data", "other"], p.stderr   # both named nets lost their guides: ripped
    assert (tmp_path / "out/selected_nets.txt").read_text().split() == ["data", "other"]
    (tmp_path / "ripped.txt").unlink()
    p = _tcl(tmp_path, "{data} {nosuch}")
    assert p.returncode != 0 and "missing extra net nosuch" in p.stderr and not (tmp_path / "ripped.txt").exists(), p.stderr


# ---- the route loop and the flag wiring end to end (PR-REVIEW-4 on #1186)
def _passes(tmp_path, logs, user, restart=("-v", "/c:/resume:ro")):
    """run route_passes with a fake route: pass k writes logs[k] to the route log and returns rc k"""
    log = tmp_path / "route.log"
    seen, res = [], {"limits": {}}

    def run_pass(xe):
        seen.append(list(xe))
        log.write_text(logs[len(seen) - 1])
        return len(seen) - 1
    rc = H.route_passes(run_pass, log, user, list(restart), res)
    return rc, seen, res


BROKEN = "DRT-0206\ncheckConnectivity break, net clkA\ncheckConnectivity break, net clkB\n"
RESUME = ["-v", "/c:/resume:ro"]


def test_loop_no_user_nets_clean_route_is_one_pass_unchanged(tmp_path):
    rc, seen, res = _passes(tmp_path, ["fine\n"], [])
    assert rc == 0 and seen == [RESUME] and res["limits"] == {}                        # the checkpoint restart, nothing recorded


def test_loop_drt0206_once_retries_with_the_broken_nets_only(tmp_path):
    rc, seen, res = _passes(tmp_path, [BROKEN, "fine\n"], [])
    assert rc == 1 and seen == [RESUME, ["-e", "OT_HEI_EXTRA_NETS={clkA} {clkB}"]]
    assert res["limits"] == {"rerouted_broken_nets": ["clkA", "clkB"]} and (tmp_path / "route_drt0206.log").read_text() == BROKEN


def test_loop_drt0206_twice_stops_after_two_passes(tmp_path):
    second = "DRT-0206\ncheckConnectivity break, net other\n"
    rc, seen, res = _passes(tmp_path, [BROKEN, second, "never\n"], [])
    assert len(seen) == 2 and rc == 1                                                   # no third pass, no loop on the second failure
    assert (tmp_path / "route_drt0206.log").read_text() == BROKEN and res["limits"]["rerouted_broken_nets"] == ["clkA", "clkB"]   # the second failure is not recorded as a retry


def test_loop_user_nets_only_go_into_the_first_pass_and_stay_in_the_second(tmp_path):
    rc, seen, res = _passes(tmp_path, ["fine\n"], ["u1", "u2"])
    assert seen == [["-e", "OT_HEI_EXTRA_NETS={u1} {u2}"]] and res["limits"]["extra_nets"] == ["u1", "u2"]   # a user net ends the checkpoint restart
    rc, seen, res = _passes(tmp_path, [BROKEN, "fine\n"], ["u1", "clkA"])
    assert seen[0] == ["-e", "OT_HEI_EXTRA_NETS={u1} {clkA}"]
    assert seen[1] == ["-e", "OT_HEI_EXTRA_NETS={clkA} {clkB} {u1}"]
    assert res["limits"]["extra_nets"] == ["u1", "clkA"] and res["limits"]["rerouted_broken_nets"] == ["clkA", "clkB"]


def test_runner_reads_the_option_before_any_work(monkeypatch):
    seen = []

    class Stop(Exception):
        pass

    def parse(text):
        seen.append(text)
        raise Stop
    monkeypatch.setattr(H, "parse_extra_nets", parse)
    for argv, want in ((["--extra-nets", "a b"], "a b"), ([], "")):
        seen.clear()
        with pytest.raises(Stop):
            H.main(["--base", "x", "--kit", "x", "--name", "x", "--out", "x", "--dry-run"] + argv)
        assert seen == [want]


def test_runner_reads_a_missing_file_as_an_error():
    with pytest.raises(OSError):
        H.parse_extra_nets("@/nonexistent/nets.txt")


def test_stage2_flag_reaches_the_global_and_the_first_eco_call(monkeypatch):
    got = {}
    monkeypatch.setattr(S2, "run", lambda a: got.update(nets=S2.HEI_EXTRA_NETS) or 0)
    monkeypatch.setattr(S2, "HEI_EXTRA_NETS", "")
    S2.main(["run", "--kit", "k", "--base", "b", "--name", "n", "--out", "o", "--steps", "pads", "--hei-extra-nets", "x y"])
    assert got["nets"] == "x y"
    S2.main(["run", "--kit", "k", "--base", "b", "--name", "n", "--out", "o", "--steps", "pads"])
    assert got["nets"] == ""

    calls = []
    monkeypatch.setattr(S2, "memory_wait", lambda gb: {"waited_for_memory_s": 0, "enough": True})
    monkeypatch.setattr(S2, "record_memory", lambda *a, **k: None)
    monkeypatch.setattr(S2, "cgroup_memory_peak_gb", lambda: 0)
    monkeypatch.setattr(S2, "eco_once", lambda *a, **k: calls.append(k) or (0, {}))
    S2.eco("k", "b", "n", "so", Path("/o"), 4, "plan", extra_nets=True)
    S2.eco("k", "b", "n", "so", Path("/o"), 4, "plan")
    assert calls[0].get("extra_nets") is True and "extra_nets" not in calls[1]
