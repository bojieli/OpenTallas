import json
import socket
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eco_reroute as E  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import physio as P  # noqa: E402

RPT = """violation type: Metal Spacing
\tsrcs: net:u_bound.u_bin/net1 net:VSS
\tbbox = (516.1890, 256.5160) - (516.2040, 256.5170) on Layer M3
violation type: Short
\tsrcs: net:a\\[3\\] inst:u_mac
\tbbox = ( 1.0000, 2.0000 ) - ( 1.5000, 2.5000 ) on Layer M2
"""


def test_parse_markers():
    m = E.parse_markers(RPT)
    assert [x["layer"] for x in m] == ["M3", "M2"]
    assert m[0]["srcs"] == ["net:u_bound.u_bin/net1", "net:VSS"] and m[1]["bbox_um"] == [1.0, 2.0, 1.5, 2.5]


def test_write_marks_dedup(tmp_path):
    assert E.write_marks(tmp_path / "m", E.parse_markers(RPT) * 2) == 2


def test_classify_facts():
    rows = [{"kinds": ["net:signal", "net:pg"], "macros": []}, {"kinds": ["inst:macro", "net:signal"], "macros": ["m"]},
            {"kinds": ["net:signal", "net:signal"], "macros": []}]
    assert E.classify_facts(rows) == ["DRC-PG", "DRC-VIEW-PIN", "DRC-RESIDUAL"]


def test_no_request_on_clean_report(tmp_path):
    (tmp_path / "r.rpt").write_text("")
    assert E.main(["classify", "--db", "x", "--drc-rpt", str(tmp_path / "r.rpt"), "--work", str(tmp_path / "w")]) == 0
    assert not (tmp_path / "w" / "phys_request.json").exists()


def _req(cls, kit):
    return {"schema": "physloop.request.v1", "die": "d", "type": "t", "kit": {"dir": str(kit), "db": ""}, "sensor": {"reports": []},
            "requests": [{"id": "p001", "class": cls, "region": {}, "evidence": {}, "action": ""}]}


@pytest.mark.parametrize("cls,why", [("DRC-ROUTER-ABORT", "NOT-MY-CLASS"), ("DRC-PG", "NO-TOOL")])
def test_apply_refuses(tmp_path, cls, why):
    """another class, or a kit whose route never wrote a database: refused, exit 3, nothing run"""
    (tmp_path / "r.json").write_text(json.dumps(_req(cls, tmp_path)))
    assert E.main(["apply", "--request", str(tmp_path / "r.json"), "--out", str(tmp_path / "o")]) == 3
    resp = json.loads((tmp_path / "o" / "phys_response.json").read_text())
    P.check_response(resp, _req(cls, tmp_path))          # the registry driver's own validator
    r = resp["results"]
    assert r[0]["status"] == "REFUSED" and r[0]["reason"].startswith(why)


def test_still_there():
    m = E.parse_markers(RPT)
    assert E.still_there(m, m[:1]) == m[:1] and E.still_there(m, []) == []


@pytest.mark.parametrize("host", ["", socket.gethostname()])
def test_registry_argv(tmp_path, host, monkeypatch):
    """the exact actions.json call from the tree root: <argv> apply --request R --out DIR -> DIR/phys_response.json, exit 3 / refusal"""
    tree = Path(__file__).resolve().parents[3]
    argv = next(r["adapter"] for r in json.loads((tree / "tools/physloop/actions.json").read_text())["ladders"]["DRC-RESIDUAL"])
    assert argv == ["python3", "tools/physloop/actions/eco_reroute.py"]
    req = _req("DRC-RESIDUAL", tmp_path)
    if host:                    # a host name that is this machine: no ssh round trip may be needed to refuse
        monkeypatch.setenv("PATH", str(tmp_path) + ":/usr/bin:/bin")
        (tmp_path / "ssh").write_text("#!/bin/sh\necho %s\n" % host)
        (tmp_path / "ssh").chmod(0o755)
        req["kit"]["host"] = host
    (tmp_path / "phys_request.json").write_text(json.dumps(req))
    p = subprocess.run(argv + ["apply", "--request", str(tmp_path / "phys_request.json"), "--out", str(tmp_path / "o")], cwd=tree,
                       capture_output=True, text=True, timeout=120)
    assert p.returncode == 3, p.stdout + p.stderr
    P.check_response(json.loads((tmp_path / "o" / "phys_response.json").read_text()), req)


def test_grt_database_is_not_a_route(tmp_path):
    """the classifier names 5_1_grt.odb for an unfinished route: refused, never ripped and re-routed"""
    (tmp_path / "5_1_grt.odb").write_text("x")
    req = _req("DRC-PG", tmp_path)
    req["kit"]["db"] = str(tmp_path / "5_1_grt.odb")
    (tmp_path / "r.json").write_text(json.dumps(req))
    assert E.main(["apply", "--request", str(tmp_path / "r.json"), "--out", str(tmp_path / "o")]) == 3
    assert json.loads((tmp_path / "o" / "phys_response.json").read_text())["results"][0]["reason"].startswith("NO-TOOL")


def test_keepouts_and_rip_nets_reach_the_session_env(tmp_path, monkeypatch):
    """R37: --keepouts / --rip-nets files are copied beside the session and named by ER_KEEPOUTS / ER_RIPNETS (default sessions carry neither)"""
    import argparse
    seen = {}

    class R:
        returncode = 0

    def fake_run(cmd, **kw):
        seen["cmd"] = cmd
        return R()

    monkeypatch.setattr(E.subprocess, "run", fake_run)
    (tmp_path / "in").mkdir()
    db = tmp_path / "in" / "r.odb"
    db.write_text("x")
    (tmp_path / "ko.tsv").write_text("1 2 3 4\n")
    (tmp_path / "rn.txt").write_text("a\n")
    kit = E.Kit(None, "img")
    base = dict(threads=2, mem=8, sdc=None)
    out = tmp_path / "out"
    E.session(kit, db, out, "nets", argparse.Namespace(**base))
    assert "ER_KEEPOUTS" not in " ".join(seen["cmd"]) and "ER_RIPNETS" not in " ".join(seen["cmd"])
    E.session(kit, db, out, "nets", argparse.Namespace(**base, keepouts=str(tmp_path / "ko.tsv"), keepout_top="M7", keepout_bottom="M3", rip_nets=str(tmp_path / "rn.txt")))
    cmd = " ".join(seen["cmd"])
    assert "ER_KEEPOUTS=/out/keepouts.tsv" in cmd and "ER_KEEPOUT_TOP=M7" in cmd and "ER_KEEPOUT_BOTTOM=M3" in cmd and "ER_RIPNETS=/out/rip_nets.txt" in cmd
    assert (out / "keepouts.tsv").read_text() == "1 2 3 4\n" and (out / "rip_nets.txt").read_text() == "a\n"


def test_tcl_has_the_keepout_and_ripnets_steps():
    t = (Path(__file__).resolve().parent / "eco_reroute.tcl").read_text()
    assert t.index("ER_KEEPOUTS") < t.index("detailed_route -droute_end_iter") < t.index("dbObstruction_destroy") < t.rindex("write_db $out/edited.odb")
    assert "ER_RIPNETS" in t and t.index("ER_RIPNETS") < t.index("global_route -allow_congestion")


def test_thaw_nets_reach_the_session_env_and_the_tcl_honours_them(tmp_path, monkeypatch):
    """--thaw-nets: the file is copied as thaw.txt and named by ER_THAW; the tcl skips thawed nets in the freeze loop and lets them be ripped"""
    import argparse
    seen = {}

    class R:
        returncode = 0

    monkeypatch.setattr(E.subprocess, "run", lambda cmd, **kw: (seen.__setitem__("cmd", cmd), R())[1])
    (tmp_path / "in").mkdir()
    db = tmp_path / "in" / "r.odb"
    db.write_text("x")
    (tmp_path / "th.txt").write_text("clknet_leaf_1\n")
    kit = E.Kit(None, "img")
    base = dict(threads=2, mem=8, sdc=None)
    out = tmp_path / "out"
    E.session(kit, db, out, "nets", argparse.Namespace(**base))
    assert "ER_THAW" not in " ".join(seen["cmd"])
    E.session(kit, db, out, "nets", argparse.Namespace(**base, thaw_nets=str(tmp_path / "th.txt")))
    assert "ER_THAW=/out/thaw.txt" in " ".join(seen["cmd"]) and (out / "thaw.txt").read_text() == "clknet_leaf_1\n"
    t = (Path(__file__).resolve().parent / "eco_reroute.tcl").read_text()
    assert "ER_THAW" in t and "clock net thawed" in t and "![dict exists $thaw $nm]" in t


def test_rip_only_ignores_seed_check_markers():
    src = (Path(__file__).resolve().parent / "eco_reroute.py").read_text()
    assert "--rip-only" in src and 'originals = [] if getattr(a, "rip_only", False)' in src


def test_thaw_also_applies_under_the_sta_freeze_census():
    tcl = (Path(__file__).resolve().parent / "eco_reroute.tcl").read_text()
    sta = tcl.split("if {$freeze} {\n  read_sdc", 1)[1].split("} else {", 1)[0]
    assert "dict keys $thaw" in sta and "lsearch -exact $::ot_clk_frozen_nets $nm" in sta and "setDoNotTouch 0" in sta


def test_verify_pins_option_is_wired_into_the_rung_pass():
    src = (Path(__file__).resolve().parent / "eco_reroute.py").read_text()
    assert "--verify-pins" in src and "def verify_pins(" in src and "and truth_ok and pins_ok:" in src and "clones connected" in src


def test_a_thawed_marker_clock_net_is_ripped_not_kept():
    tcl = (Path(__file__).resolve().parent / "eco_reroute.tcl").read_text()
    assert "if {[is_clock $n] && ![dict exists $thaw $nm]} {" in tcl


def test_still_there_needs_the_same_rule():
    """T45-30: same layer and overlapping bbox but a different rule is not the same marker"""
    orig = [{"rule": "Short", "layer": "M3", "bbox_um": [0.0, 0.0, 1.0, 1.0], "srcs": []}]
    same = {"rule": "Short", "layer": "M3", "bbox_um": [0.5, 0.5, 1.5, 1.5], "srcs": []}
    other_rule = {"rule": "Metal Spacing", "layer": "M3", "bbox_um": [0.5, 0.5, 1.5, 1.5], "srcs": []}
    other_layer = {"rule": "Short", "layer": "M4", "bbox_um": [0.5, 0.5, 1.5, 1.5], "srcs": []}
    assert E.still_there([same, other_rule, other_layer], orig) == [same]
    assert E.still_there([other_rule], orig) == []
    ruleless = {"layer": "M3", "bbox_um": [0.0, 0.0, 1.0, 1.0]}               # no rule on a side: layer + box, as before
    assert E.still_there([ruleless], orig) == [ruleless] and E.still_there([same], [ruleless]) == [same]


REPORT = ("violation type: Short\n  srcs: a b\n  bbox = ( 1.0, 1.0 ) - ( 2.0, 2.0 ) on Layer M3\n"
          "violation type: Metal Spacing\n  srcs: c d\n  bbox = ( 5.0, 5.0 ) - ( 6.0, 6.0 ) on Layer M4\n")


def test_route_report_missing_or_empty_is_a_note_not_a_crash(tmp_path):
    ms, note = E.route_report_markers(str(tmp_path / "nope.rpt"))
    assert ms == [] and "missing" in note
    e = tmp_path / "empty.rpt"; e.write_text("")
    ms, note = E.route_report_markers(str(e))
    assert ms == [] and "empty" in note
    f = tmp_path / "r.rpt"; f.write_text(REPORT)
    ms, note = E.route_report_markers(str(f))
    assert len(ms) == 2 and note == "" and E.route_report_markers(None)[0] == []


def test_originals_are_the_seed_check_drc_markers_not_the_two_shorts():
    """T45-31: an empty route report (or --rip-only) must not narrow the originals to the geometry shorts while the seed has 90 check_drc markers"""
    seed = E.parse_markers(REPORT)
    shorts = [{"rule": "Short", "layer": "M2", "bbox_um": [9.0, 9.0, 9.5, 9.5], "srcs": []}]
    got, basis = E.accounting_originals([], seed, shorts)
    assert basis == "seed-check_drc" and got == seed
    got, basis = E.accounting_originals(seed[:1], seed, shorts)
    assert basis == "route-report" and got == seed[:1]
    got, basis = E.accounting_originals([], [], shorts)
    assert basis == "geometry-shorts" and got == shorts
    new = E.parse_markers(REPORT)[1:]                       # one of the seed's markers is gone, one stands
    assert len(E.still_there(new, got_seed := seed)) == 1 and E.still_there(new, shorts) == []   # against the shorts alone 'original left' would read 0


def test_router_residuals_list_their_independent_check_drc_agreement():
    drt = E.parse_markers(REPORT)
    check = [{"rule": "Metal Spacing", "layer": "M4", "bbox_um": [5.5, 5.5, 6.5, 6.5], "srcs": []},
             {"rule": "EOL", "layer": "M3", "bbox_um": [1.5, 1.5, 3.0, 3.0], "srcs": []}]
    r = E.residual_agreement(drt, check)
    assert [x["check_drc_agrees"] for x in r] == [True, True] and [x["same_rule"] for x in r] == [False, True]
    assert E.residual_agreement(drt, [])[0]["check_drc_agrees"] is False


def test_improved_needs_nothing_added_no_shorts_and_strictly_fewer_markers():
    mk = lambda **k: dict(dict(rung="r", edited="/e.odb", added_vs_seed=0, geometry_shorts=0, check_drc_markers=57), **k)
    assert E.pick_improved([mk()], 90)["check_drc_markers"] == 57
    assert E.pick_improved([mk(added_vs_seed=1)], 90) is None            # something added
    assert E.pick_improved([mk(geometry_shorts=2)], 90) is None
    assert E.pick_improved([mk(geometry_shorts=-1)], 90) is None         # not measured is never a pass
    assert E.pick_improved([mk(check_drc_markers=90)], 90) is None       # not strictly fewer
    assert E.pick_improved([mk(edited="")], 90) is None
    best = E.pick_improved([mk(rung="a", check_drc_markers=70), mk(rung="b", check_drc_markers=57), mk(rung="c", check_drc_markers=57)], 90)
    assert best["rung"] == "b"


def test_wide_rungs_opt_in_and_order():
    default = [x[0] for x in E.rung_list(",".join(x[0] for x in E.LADDER))]
    assert default == ["nets", "box0.5", "box2", "move", "clock"]                      # box4 / box8 are not in the default ladder
    assert [x[0] for x in E.rung_list("box8,box4,box2,nets")] == ["nets", "box2", "box4", "box8"]   # ladder order, not spec order
    assert dict((n, m) for n, _, m in E.rung_list("box4,box8")) == {"box4": 4.0, "box8": 8.0}
    assert [x[1] for x in E.rung_list("box4,box8")] == ["box", "box"]
    assert E.rung_list("nope") == []


def test_refused_truth_note_wide_rung():
    n = E.refused_truth_note("box8", 6, 0)
    assert "box8" in n and "6 standalone markers added" in n and "real 0" in n and "stays REFUSED" in n and "rung_box8/edited.odb" in n and "DRC clean" in n
    assert "not clean" in E.refused_truth_note("box8", 6, 2)
    assert "NOT MEASURED" in E.refused_truth_note("box4", 1, -1)


def test_ot_hei_max_layer_raises_the_ceiling_and_reaches_the_container(tmp_path, monkeypatch):
    """OT_HEI_MAX_LAYER set -> ER_MAX_LAYER / MAX_ROUTING_LAYER take it, in Kit.env() AND on the docker command line; unset -> config.mk's"""
    import argparse
    seen = {}

    class R:
        returncode = 0

    monkeypatch.setattr(E.subprocess, "run", lambda cmd, **kw: (seen.__setitem__("cmd", cmd), R())[1])
    (tmp_path / "in").mkdir()
    db = tmp_path / "in" / "r.odb"
    db.write_text("x")
    kit = E.Kit(None, "img")
    kit.vars = {"MIN_ROUTING_LAYER": "M2", "MAX_ROUTING_LAYER": "M8"}
    ns = argparse.Namespace(threads=2, mem=8, sdc=None)

    def pairs():
        c = seen["cmd"]
        return {c[i + 1] for i in range(len(c) - 1) if c[i] == "-e"}

    monkeypatch.delenv("OT_HEI_MAX_LAYER", raising=False)
    e = kit.env()
    assert e["ER_MAX_LAYER"] == "M8" and e["MAX_ROUTING_LAYER"] == "M8" and e["ER_MIN_LAYER"] == "M2"
    E.session(kit, db, tmp_path / "o1", "nets", ns)
    assert {"ER_MAX_LAYER=M8", "MAX_ROUTING_LAYER=M8", "ER_MIN_LAYER=M2"} <= pairs()

    monkeypatch.setenv("OT_HEI_MAX_LAYER", "M9")
    e = kit.env()
    assert e["ER_MAX_LAYER"] == "M9" and e["MAX_ROUTING_LAYER"] == "M9" and e["ER_MIN_LAYER"] == "M2" and e["MIN_ROUTING_LAYER"] == "M2"
    E.session(kit, db, tmp_path / "o2", "nets", ns)
    p = pairs()
    assert {"ER_MAX_LAYER=M9", "MAX_ROUTING_LAYER=M9", "ER_MIN_LAYER=M2"} <= p and "ER_MAX_LAYER=M8" not in p and "MAX_ROUTING_LAYER=M8" not in p

    monkeypatch.setenv("OT_HEI_MAX_LAYER", "")          # empty = unset
    assert kit.env()["ER_MAX_LAYER"] == "M8"
    nokit = E.Kit(None, "img")                          # no kit layers: the knob alone adds nothing (the tcl keeps its defaults)
    monkeypatch.setenv("OT_HEI_MAX_LAYER", "M9")
    assert "ER_MAX_LAYER" not in nokit.env() and "MAX_ROUTING_LAYER" not in nokit.env()
