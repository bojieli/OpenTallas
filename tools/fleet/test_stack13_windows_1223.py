"""OWNER 12-23 "up to M11 is no longer an exception": ot_m12_hold admits M10 / M11 on a stack13 kit without a unit row when the kit PROVES the windows: its pdn.tcl
carries the `# STACK13 BEGIN .. END` block listing {M8 .. M<n>} and stack13_kit.json has max_routing_layer >= n.  The kit may be the --dir itself or sit in <dir>/gen/<name>/
(the launch form of private-spec units).  M12 / M13 and a non-stack13 tech stay refused."""
import json
from pathlib import Path

import pytest

import ot_m12_hold as H

BLOCK = "a\n# STACK13 BEGIN v1\nforeach l {M8 M9 M10 M11} { x }\n# STACK13 END\nb\n"
CFG_M11 = "export MAX_ROUTING_LAYER = M11\nexport TECH_LEF = /x/stack13.lef\n"


def kit(d, layer="M11", pdn=BLOCK, maxl="M11"):
    d.mkdir(parents=True, exist_ok=True)
    if pdn is not None:
        (d / "pdn.tcl").write_text(pdn)
    if maxl is not None:
        (d / "stack13_kit.json").write_text(json.dumps({"max_routing_layer": maxl}))
    return d


class NoRows(set):
    bound = ()
    note = ""


def test_windows_proven_in_the_kit_dir_and_in_gen_subdir(tmp_path):
    k = kit(tmp_path / "k")
    assert H.stack13_windows(str(k), 11) and H.stack13_windows(str(k), 10)
    u = tmp_path / "unit"
    kit(u / "gen" / "slw_x")
    assert H.stack13_windows(str(u), 11)                     # --dir = the unit dir, kit in gen/<name>/


@pytest.mark.parametrize("what", ["no_block", "windows_stop_at_m9", "no_json", "json_lower", "json_junk"])
def test_windows_not_proven(tmp_path, what):
    k = {"no_block": dict(pdn="nothing\n"), "windows_stop_at_m9": dict(pdn=BLOCK.replace("{M8 M9 M10 M11}", "{M8 M9}")),
         "no_json": dict(maxl=None), "json_lower": dict(maxl="M9"), "json_junk": dict(maxl="x")}[what]
    d = kit(tmp_path / "k", **k)
    assert not H.stack13_windows(str(d), 11)
    u = kit(tmp_path / "u" / "gen" / "g", **k)
    assert not H.stack13_windows(str(tmp_path / "u"), 11)


def test_other_host_fails_closed(tmp_path):
    assert not H.stack13_windows(str(kit(tmp_path / "k")), 11, "epyc10")


def test_judge_four_cases(tmp_path):
    proven = kit(tmp_path / "p")
    unproven = kit(tmp_path / "q", pdn="x\n")
    allowed = NoRows()
    assert H.judge(CFG_M11, str(proven), allowed, where="local") == ""                                   # 1 stack13 + proven windows: no row needed
    assert H.judge(CFG_M11, str(unproven), allowed, where="local").startswith("HELD")                    # 2 stack13, windows not in the kit: refused
    assert H.judge(CFG_M11.replace("M11", "M12"), str(proven), allowed, where="local").startswith("HELD")  # 3 M12 / M13 never
    assert H.judge(CFG_M11.replace("M11", "M13"), str(proven), allowed, where="local").startswith("HELD")
    assert "not stack13" in H.judge("export MAX_ROUTING_LAYER = M11\nexport TECH_LEF = /x/asap7_tech_1x.lef\n", str(proven), allowed, where="local")   # 4 other tech
