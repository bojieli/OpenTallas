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
