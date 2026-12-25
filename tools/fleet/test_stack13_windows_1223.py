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
    (d / "config.mk").write_text(CFG_M11)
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


def fake_ssh(monkeypatch, fail=False):
    """ssh -n ... HOST SCRIPT runs SCRIPT in a local shell (the kit lives on 'the other host' = this machine); fail=True -> ssh itself fails (rc 255)"""
    import subprocess
    real, seen = subprocess.run, []

    def run(cmd, **kw):
        if cmd and cmd[0] == "ssh":
            seen.append(cmd[-2])
            if fail:
                return subprocess.CompletedProcess(cmd, 255, "", "ssh: connect failed")
            return real(["bash", "-c", cmd[-1]], **kw)
        return real(cmd, **kw)
    monkeypatch.setattr(H.subprocess, "run", run)
    return seen


def test_other_host_fails_closed_when_ssh_fails(tmp_path, monkeypatch):
    seen = fake_ssh(monkeypatch, fail=True)
    assert not H.stack13_windows(str(kit(tmp_path / "k")), 11, "epyc10") and seen == ["epyc10"]


def test_other_host_is_read_over_ssh_like_locally(tmp_path, monkeypatch):
    """QC-REBUILD-2 12-23: the kit is on epyc10, the hold runs on the hub: the same proof must come from the remote files"""
    seen = fake_ssh(monkeypatch)
    k = kit(tmp_path / "k")
    assert H.stack13_windows(str(k), 11, "epyc10") and H.stack13_windows(str(k), 10, "epyc10") and seen == ["epyc10", "epyc10"]
    u = tmp_path / "u"
    kit(u / "gen" / "x")
    assert H.stack13_windows(str(u), 11, "epyc10")                                  # --dir = the unit dir, kit in gen/<name>/ (one)
    kit(u / "gen" / "y")
    assert not H.stack13_windows(str(u), 11, "epyc10")                              # two gen folders and none named: refused, as locally
    assert not H.stack13_windows(str(kit(tmp_path / "a", pdn=BLOCK.replace("M10 ", ""))), 11, "epyc10")     # window list misses M10
    assert not H.stack13_windows(str(kit(tmp_path / "b", maxl="M9")), 11, "epyc10")                       # record stops at M9
    assert not H.stack13_windows(str(kit(tmp_path / "c", pdn=None)), 11, "epyc10")                        # no pdn.tcl
    assert not H.stack13_windows(str(kit(tmp_path / "d", maxl=None)), 11, "epyc10")                       # no stack13_kit.json
    assert not H.stack13_windows(str(tmp_path / "missing"), 11, "epyc10")
    assert not H.stack13_windows(str(k), 11, "bad host;rm") and not H.stack13_windows(str(k), 11, "")        # not a host name: no ssh at all


def test_judge_four_cases(tmp_path):
    proven = kit(tmp_path / "p")
    unproven = kit(tmp_path / "q", pdn="x\n")
    allowed = NoRows()
    assert H.judge(CFG_M11, str(proven), allowed, where="local") == ""                                   # 1 stack13 + proven windows: no row needed
    assert H.judge(CFG_M11, str(unproven), allowed, where="local").startswith("HELD")                    # 2 stack13, windows not in the kit: refused
    assert H.judge(CFG_M11.replace("M11", "M12"), str(proven), allowed, where="local").startswith("HELD")  # 3 M12 / M13 never
    assert H.judge(CFG_M11.replace("M11", "M13"), str(proven), allowed, where="local").startswith("HELD")
    assert "not stack13" in H.judge("export MAX_ROUTING_LAYER = M11\nexport TECH_LEF = /x/asap7_tech_1x.lef\n", str(proven), allowed, where="local")   # 4 other tech


# PR-REVIEW-4 on #928: the windows are proven in exactly the folder whose config.mk is judged
def test_two_gen_folders_none_named_is_refused_even_when_one_is_proven(tmp_path):
    u = tmp_path / "u"
    kit(u / "gen" / "a", pdn="x\n")                    # judged first, unproven
    kit(u / "gen" / "b")                               # proven
    assert not H.stack13_windows(str(u), 11)
    d, why = H.judged_kit_dir(str(u))
    assert d is None and "none named" in why and "a, b" in why
    assert H.judge(CFG_M11, str(u), NoRows(), where="local").startswith("HELD") and "none named" in H.judge(CFG_M11, str(u), NoRows(), where="local")
    assert H.stack13_windows(str(u / "gen" / "b"), 11) and not H.stack13_windows(str(u / "gen" / "a"), 11)     # named exactly: judged on its own folder


@pytest.mark.parametrize("a_kw,b_kw", [(dict(pdn="x\n"), None), (dict(), None)])
def test_stale_proof_in_the_unit_root_does_not_count_for_the_judged_gen_folder(tmp_path, a_kw, b_kw):
    u = tmp_path / "u"
    kit(u)                                              # proven pdn.tcl + json in the root, but ...
    (u / "config.mk").unlink()                         # ... no config.mk there: read_config reads gen/a
    kit(u / "gen" / "a", **a_kw)
    got = H.stack13_windows(str(u), 11)
    assert got == (not a_kw)                           # only gen/a's own proof counts: unproven -> False, proven -> True
    if a_kw:
        assert not got


def test_the_same_with_a_second_complete_gen_b_is_still_refused(tmp_path):
    u = tmp_path / "u"
    kit(u); (u / "config.mk").unlink()
    kit(u / "gen" / "a", pdn="x\n"); kit(u / "gen" / "b")
    assert not H.stack13_windows(str(u), 11)


def test_gen_a_with_pdn_but_no_json_and_gen_b_proven_is_refused(tmp_path):
    u = tmp_path / "u"
    kit(u / "gen" / "a", maxl=None); kit(u / "gen" / "b")
    assert not H.stack13_windows(str(u), 11)


def test_the_root_config_wins_over_gen_folders(tmp_path):
    u = tmp_path / "u"
    kit(u, pdn="x\n")                                  # config.mk at the root: judged there, unproven
    kit(u / "gen" / "b")
    assert not H.stack13_windows(str(u), 11)
