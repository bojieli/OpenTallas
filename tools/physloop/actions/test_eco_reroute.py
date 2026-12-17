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
    # the ER_KEEPOUTS obstructions come off after DRT (the exact line: the pad-keepout fallback proc also destroys obstructions, S81-LEAF-OVF N3)
    keep_off = "foreach o $keepout_obs { odb::dbObstruction_destroy $o }"
    assert t.index("ER_KEEPOUTS") < t.index("detailed_route -droute_end_iter") < t.index(keep_off) < t.rindex("write_db $out/edited.odb")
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


def test_m19_session_stages_pad_keepout_tcl_beside_the_script(tmp_path, monkeypatch):
    """review-168 N2 (mutant M19): session() copies the tree's pad_keepout.tcl into the session dir (/out), beside eco_reroute.tcl, where
    the tcl's loader looks for it (S81-LEAF-OVF F5); byte-equal to the tree's copy"""
    import argparse

    class R:
        returncode = 0

    monkeypatch.setattr(E.subprocess, "run", lambda cmd, **kw: R())
    (tmp_path / "in").mkdir()
    db = tmp_path / "in" / "r.odb"
    db.write_text("x")
    out = tmp_path / "out"
    E.session(E.Kit(None, "img"), db, out, "nets", argparse.Namespace(threads=2, mem=8, sdc=None))
    tree = Path(__file__).resolve().parents[2] / "die_plan" / "pad_keepout.tcl"
    assert (out / "pad_keepout.tcl").read_bytes() == tree.read_bytes()
    assert "[file join [file dirname [info script]] pad_keepout.tcl]" in (out / "eco_reroute.tcl").read_text()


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


# ---- routing-ceiling override (--max-layer / OT_HEI_MAX_LAYER, --allow-above-m9 / OT_HEI_ALLOW_ABOVE_M9) ----
_REAL_KIT = E.Kit


def _kit(max_layer=None, src="--max-layer", allow="", lo="M2", hi="M8"):
    k = _REAL_KIT(None, "img", max_layer, src, allow)
    k.vars = {"MIN_ROUTING_LAYER": lo, "MAX_ROUTING_LAYER": hi}
    return k


@pytest.fixture
def clean_env(monkeypatch):
    monkeypatch.delenv("OT_HEI_MAX_LAYER", raising=False)
    monkeypatch.delenv("OT_HEI_ALLOW_ABOVE_M9", raising=False)
    return monkeypatch


def test_max_layer_raises_the_ceiling_and_reaches_the_container(tmp_path, clean_env):
    """the override -> ER_MAX_LAYER / MAX_ROUTING_LAYER (+ ER_MAX_LAYER_SRC) in Kit.env() AND on the docker command line; none -> config.mk's"""
    import argparse
    seen = {}

    class R:
        returncode = 0

    clean_env.setattr(E.subprocess, "run", lambda cmd, **kw: (seen.__setitem__("cmd", cmd), R())[1])
    (tmp_path / "in").mkdir()
    db = tmp_path / "in" / "r.odb"
    db.write_text("x")
    ns = argparse.Namespace(threads=2, mem=8, sdc=None)

    def pairs():
        c = seen["cmd"]
        return {c[i + 1] for i in range(len(c) - 1) if c[i] == "-e"}

    e = _kit().env()
    assert e["ER_MAX_LAYER"] == "M8" and e["MAX_ROUTING_LAYER"] == "M8" and e["ER_MIN_LAYER"] == "M2" and e["ER_MAX_LAYER_SRC"] == "config.mk"
    E.session(_kit(), db, tmp_path / "o1", "nets", ns)
    assert {"ER_MAX_LAYER=M8", "MAX_ROUTING_LAYER=M8", "ER_MIN_LAYER=M2", "ER_MAX_LAYER_SRC=config.mk"} <= pairs()
    kit = _kit("M9", "OT_HEI_MAX_LAYER")
    assert kit.ceiling() == ("M9", "OT_HEI_MAX_LAYER (config.mk M8)")
    E.session(kit, db, tmp_path / "o2", "nets", ns)
    p = pairs()
    assert {"ER_MAX_LAYER=M9", "MAX_ROUTING_LAYER=M9", "ER_MIN_LAYER=M2", "ER_MAX_LAYER_SRC=OT_HEI_MAX_LAYER (config.mk M8)"} <= p
    assert "ER_MAX_LAYER=M8" not in p and "MAX_ROUTING_LAYER=M8" not in p
    assert _kit("M8").ceiling() == ("M8", "--max-layer (config.mk M8)")       # the kit's own ceiling: allowed, a no-op
    assert _kit(" M9 ").ceiling()[0] == "M9"                                 # surrounding blanks are stripped
    for blank in ("", "   ", None):                                         # blank / whitespace-only = unset
        assert _kit(blank).ceiling() == ("M8", "config.mk")


def test_max_layer_refusals(clean_env):
    """refused loudly: not exactly M1..M13; above M9 without the exception; below config.mk's ceiling; below MIN_ROUTING_LAYER;
    any override with no kit layers (no --kit: it would be silently dropped and the tcl default used)"""
    for bad in ("m9", "9", "M9;x", "M99", "M0", "Metal9", "M14", "M 9"):
        with pytest.raises(ValueError, match="not a routing layer name M1..M13"):
            _kit(bad).ceiling()
    for bad in ("M10", "M11", "M13"):
        with pytest.raises(ValueError, match="above M9 needs --allow-above-m9"):
            _kit(bad).ceiling()
    for bad in ("M5", "M7"):
        with pytest.raises(ValueError, match="below config.mk's MAX_ROUTING_LAYER M8"):
            _kit(bad).ceiling()
    with pytest.raises(ValueError, match="below MIN_ROUTING_LAYER M6"):
        _kit("M5", lo="M6", hi="M4").ceiling()                              # a kit whose MAX < MIN: the MIN floor still holds
    with pytest.raises(ValueError, match="no kit routing layers"):
        _REAL_KIT(None, "img", "M9").ceiling()
    assert "ER_MAX_LAYER" not in _REAL_KIT(None, "img").env()                # no override, no kit: unchanged (tcl defaults)
    assert _kit("M11", allow="hd_lep0N_w").ceiling() == ("M11", "--max-layer (config.mk M8) OT_HEI_ALLOW_ABOVE_M9=hd_lep0N_w")
    with pytest.raises(ValueError, match="above M9"):
        _kit("M11", allow="  ").ceiling()                                   # blank exception = no exception
    assert [E.layer_level(x) for x in ("M1", "M9", "M13", "M14", "M0", "m9", "M9 ", "", None)] == [1, 9, 13, None, None, None, None, None, None]


def test_env_is_read_only_by_the_operator_side_repair_route(clean_env):
    """flags win; OT_HEI_* only for run / apply started here, never for classify / verify / plant, never on the far side (apply --local);
    blank env = unset; main() rejects a malformed value up front"""
    import argparse
    N = argparse.Namespace
    clean_env.setenv("OT_HEI_MAX_LAYER", "M10")
    clean_env.setenv("OT_HEI_ALLOW_ABOVE_M9", "u1")
    assert E.max_layer_arg(N(max_layer=None)) == ("M10", "OT_HEI_MAX_LAYER") and E.allow_arg(N(allow_above_m9=None)) == "u1"
    assert E.max_layer_arg(N(max_layer=None), env=False) == ("", "") and E.allow_arg(N(allow_above_m9=None), env=False) == ""
    assert E.max_layer_arg(N(max_layer=" M9 ")) == ("M9", "--max-layer") and E.allow_arg(N(allow_above_m9=" x ")) == "x"
    for op, local, ok in (("run", False, True), ("apply", False, True), ("apply", True, False), ("verify", False, False),
                          ("plant", False, False), ("classify", False, False)):
        assert E.env_ok(N(op=op, local=local)) is ok, (op, local)
    clean_env.setenv("OT_HEI_MAX_LAYER", "  ")
    clean_env.setenv("OT_HEI_ALLOW_ABOVE_M9", "  ")
    assert E.max_layer_arg(N(max_layer=None)) == ("", "") and E.allow_arg(N(allow_above_m9=None)) == ""
    assert E.allow_arg(N(allow_above_m9="  ")) == ""
    with pytest.raises(SystemExit):
        E.main(["run", "--work", "/tmp/x", "--max-layer", "m9"])
    clean_env.setenv("OT_HEI_MAX_LAYER", "M9;x")
    with pytest.raises(SystemExit):
        E.main(["run", "--work", "/tmp/x"])


def _run_args(tmp_path, **kw):
    import argparse
    db = tmp_path / "6_final.odb"
    db.write_text("x")
    d = dict(op="run", local=False, work=str(tmp_path / "w"), db=str(db), kit=None, image=None, max_layer=None, allow_above_m9=None,
             request=None, response=None, drc_rpt=None, sdc=None, rungs="nets", threads=2, mem=8, end_iter=1, timing=False, rip_nets=None,
             rip_only=False)
    d.update(kw)
    return argparse.Namespace(**d)


def _fake_tools(mp):
    """cmd_run without docker: a kit with M2-M8 layers built from the override cmd_run passes, a clean seed (-> ALREADY)"""
    made = []
    mp.setattr(E, "Kit", lambda kit, image, ml=None, src="--max-layer", allow_above_m9="": made.append((ml, src, allow_above_m9)) or _kit(ml, src, allow_above_m9))
    mp.setattr(E, "full_check", lambda *x, **k: "")
    mp.setattr(E, "short_scan", lambda *x, **k: {"shorts": 0, "examples": []})
    return made


def test_cmd_run_writes_the_ceiling_into_phys_response(tmp_path, clean_env, capsys):
    """behavioural: the written phys_response.json has tool.ceiling == [layer, source]; the log has the receipt line; a refused override
    stops before the seed check (no session, no response)"""
    _fake_tools(clean_env)
    assert E.cmd_run(_run_args(tmp_path)) == 0
    r = json.loads((tmp_path / "w" / "phys_response.json").read_text())
    assert r["results"][0]["status"] == "ALREADY" and r["results"][0]["tool"]["ceiling"] == ["M8", "config.mk"]
    clean_env.setenv("OT_HEI_MAX_LAYER", "M9")
    assert E.cmd_run(_run_args(tmp_path, work=str(tmp_path / "w2"))) == 0
    r = json.loads((tmp_path / "w2" / "phys_response.json").read_text())
    assert r["results"][0]["tool"]["ceiling"] == ["M9", "OT_HEI_MAX_LAYER (config.mk M8)"]
    assert "ECO_REROUTE ceiling M9 from OT_HEI_MAX_LAYER (config.mk M8)" in capsys.readouterr().out
    clean_env.setattr(E, "full_check", lambda *x, **k: (_ for _ in ()).throw(AssertionError("a session ran")))
    with pytest.raises(ValueError, match="refused"):
        E.cmd_run(_run_args(tmp_path, work=str(tmp_path / "w3"), max_layer="M5"))
    assert not (tmp_path / "w3" / "phys_response.json").exists()


def test_verify_and_plant_never_read_the_env(tmp_path, clean_env):
    """behavioural: verify / plant build their Kit from --max-layer only; a stray OT_HEI_MAX_LAYER does not reach them"""
    made = _fake_tools(clean_env)
    clean_env.setattr(E, "session", lambda *x, **k: (0, ""))
    clean_env.setenv("OT_HEI_MAX_LAYER", "M9")
    clean_env.setenv("OT_HEI_ALLOW_ABOVE_M9", "1")
    E.cmd_plant(_run_args(tmp_path, op="plant"))
    assert made[-1] == ("", "", "")
    a = _run_args(tmp_path, op="verify", edited=str(tmp_path / "6_final.odb"))
    E.cmd_verify(a)
    assert made[-1] == ("", "", "")
    E.cmd_verify(_run_args(tmp_path, op="verify", edited=a.edited, max_layer="M9"))
    assert made[-1] == ("M9", "--max-layer", "")


def test_cmd_apply_local_copies_the_ceiling_and_ignores_the_far_side_env(tmp_path, clean_env):
    """behavioural: apply --local (the far side) writes tool.ceiling into its phys_response.json from the FLAGS only: a stray
    OT_HEI_MAX_LAYER / OT_HEI_ALLOW_ABOVE_M9 in that shell does not change the ceiling; a forwarded flag does"""
    made = _fake_tools(clean_env)
    a0 = _run_args(tmp_path)
    req = {"die": "d", "type": "t", "kit": {"host": "", "dir": str(tmp_path), "db": a0.db}, "requests": [{"id": "p001", "class": "DRC-RESIDUAL"}]}
    (tmp_path / "req.json").write_text(json.dumps(req))
    clean_env.setenv("OT_HEI_MAX_LAYER", "M10")                             # stray far-side shell values
    clean_env.setenv("OT_HEI_ALLOW_ABOVE_M9", "1")

    def apply(out, **kw):
        a = _run_args(tmp_path, op="apply", local=True, request=str(tmp_path / "req.json"), out=str(tmp_path / out), db=None, kit=None, **kw)
        E.cmd_apply(a)
        return json.loads((tmp_path / out / "phys_response.json").read_text())["results"][0]["tool"]["ceiling"]

    assert apply("o1") == ["M8", "config.mk"] and made[-1][0] == ""
    assert apply("o2", max_layer="M9") == ["M9", "--max-layer (config.mk M8)"]
    assert apply("o3", max_layer="M11", allow_above_m9="hd") == ["M11", "--max-layer (config.mk M8) OT_HEI_ALLOW_ABOVE_M9=hd"]


def test_apply_remote_forwards_value_and_exception_and_refuses_before_any_copy(tmp_path, clean_env):
    """ssh / ot-run do not carry the caller's env and the far side ignores its own: the override AND the above-M9 exception travel as
    flags; a malformed override, or one above M9 without the exception, is refused here, before the tool tree is copied (no subprocess
    at all).  The checks against the far kit's config.mk (raise only, MIN floor) run only on the far side, after the copy."""
    import argparse
    cmds = []

    class P:
        returncode = 0
        stdout = json.dumps({"results": []}).encode()

    clean_env.setattr(E.subprocess, "run", lambda cmd, **kw: (cmds.append(" ".join(map(str, cmd))), P())[1])
    (tmp_path / "r.json").write_text("{}")
    base = dict(op="apply", local=False, request=str(tmp_path / "r.json"), threads=2, mem=8, end_iter=4, rungs="nets", timing=False)
    req = {"die": "d", "type": "t"}

    def remote(**kw):
        cmds.clear()
        E.apply_remote(argparse.Namespace(**{"max_layer": None, "allow_above_m9": None, **base, **kw}), req, "epyc7", tmp_path)
        return [c for c in cmds if "apply --local" in c]

    (c,) = remote()
    assert "--max-layer" not in c and "--allow-above-m9" not in c
    (c,) = remote(max_layer="M9")
    assert "--max-layer M9" in c and "--allow-above-m9" not in c
    clean_env.setenv("OT_HEI_MAX_LAYER", "M10")
    clean_env.setenv("OT_HEI_ALLOW_ABOVE_M9", "hd_lep0N_w")
    (c,) = remote()
    assert "--max-layer M10" in c and "--allow-above-m9 hd_lep0N_w" in c
    clean_env.delenv("OT_HEI_ALLOW_ABOVE_M9")
    with pytest.raises(ValueError, match="refused before the remote apply"):
        remote()
    assert cmds == []                                                       # nothing copied, no ot-run
    with pytest.raises(ValueError, match="refused before the remote apply"):
        remote(max_layer="m9")
    assert cmds == []


