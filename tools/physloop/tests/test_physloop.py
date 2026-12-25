"""tools/physloop: fixtures under fix/ are cut from the reports of real kits (names in FIXTURES.txt); planted cases say so."""
import json
import os
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import census as CS  # noqa: E402
import kitgeom as KG  # noqa: E402
import monotone as M  # noqa: E402
import phys_classify as C  # noqa: E402
import physio as P  # noqa: E402
import physloop as L  # noqa: E402
import physloop_enqueue as E  # noqa: E402
import registry as R  # noqa: E402

FIX = HERE / "fix"


def run(name, die="QC", type_id=None):
    req = C.classify(die, type_id or name, str(FIX / name))
    R.fill_actions(req)
    P.check_request(req)
    return req


def classes(req):
    return {q["class"] for q in req["requests"]}


# ------------------------------------------------------------ one real kit per class
@pytest.mark.parametrize("name,cls,first", [
    ("cong_channel", "CONG-CHANNEL", "cell-pad-density"),
    ("cong_pinface", "CONG-PINFACE", "pin-spread"),
    ("cong_pinface", "CONG-MACROEDGE", "macro-halo"),
    ("drc_seam", "DRC-SEAM", "merged-seam-obs"),
    ("drc_pg", "DRC-PG", "eco-reroute"),
    ("drc_viewpin", "DRC-VIEW-PIN", "view-eol-rule"),
    ("drc_abort", "DRC-ROUTER-ABORT", "patched-router-reroute"),
    ("drc_residual", "DRC-RESIDUAL", "eco-reroute"),
])
def test_class(name, cls, first):
    req = run(name)
    got = [q for q in req["requests"] if q["class"] == cls]
    assert got, "%s: %s" % (name, classes(req))
    assert got[0]["action"] == first


def test_details():
    ch = run("cong_channel")["requests"][0]
    assert ch["region"]["width_um"] == pytest.approx(17.28, abs=0.01) and len(ch["region"]["between"]) == 2
    assert run("cong_channel")["sensor"]["overflow_total"] == 2129
    ab = run("drc_abort")["requests"][0]
    assert ab["evidence"]["error"] == "DRT-0255" and ab["region"]["bbox_um"][0] == pytest.approx(892.62)
    seam = run("drc_seam")["requests"][0]
    assert any(x.endswith("u_c") for x in seam["region"]["between"]) and seam["region"]["bbox_um"][0] == pytest.approx(259.308)
    assert run("drc_pg")["sensor"]["markers_total"] == 2


def test_mass_and_threshold(monkeypatch):
    # real t68 markers cut to 60: between the two thresholds it is not guessed ...
    assert "UNCLASSIFIED" in classes(run("drc_mass"))
    # ... and with the mass threshold scaled to the cut it is DRC-MASS
    monkeypatch.setattr(C, "MASS_MIN", 55)
    assert "DRC-MASS" in classes(run("drc_mass"))


def test_diewide_planted(monkeypatch):
    # no kit of 12-03 exceeds 25 % of gcells; planted by lowering the fraction on a real map
    monkeypatch.setattr(C, "DIEWIDE_FRAC", 1e-7)
    req = run("cong_channel")
    assert classes(req) == {"CONG-DIEWIDE"} and req["requests"][0]["action"] == "grow-outline"


def test_shapes_override(tmp_path):
    q = run("drc_pg")["requests"][0]["evidence"]["markers"][0]
    probe = tmp_path / "p.txt"
    probe.write_text("### CLASS Metal Spacing net:x 1\n  MARKER net:a net:b bbox %s M3\n    NET a sig SIGNAL\n"
                     "    MACRO-AT m ot_x (0 0 1 1) R0\n      OBS m (0 0 1 1)\n" % (tuple("%.4f" % v for v in q["bbox_um"]),))
    req = C.classify("QC", "t", str(FIX / "drc_pg"), shapes_file=str(probe))
    assert "DRC-VIEW-PIN" in classes(req)


# ------------------------------------------------------------ control: a passing build yields nothing
def test_passing_kit_has_no_request():
    req = run("pass_tt_ctlm")
    assert req["requests"] == [] and req["sensor"]["markers_total"] == 0 and req["sensor"]["overflow_total"] <= C.GRT_PASS


def test_congarch_inherent_skips_space_rungs(tmp_path):
    v = tmp_path / "census.tsv"
    v.write_text("type\thot_box\tclass\tbits_B\ncong_channel\t(530-560,550-600)\tINHERENT\t512\n")
    req = C.classify("QC", "cong_channel", str(FIX / "cong_channel"))
    C.apply_verdicts(req, C.load_verdicts([str(v)], "cong_channel"))
    R.fill_actions(req)
    assert req["requests"][0]["evidence"]["congarch"]["verdict"] == "INHERENT" and req["requests"][0]["action"] == "netpipe"


# ------------------------------------------------------------ monotone
def geo():
    return {"die": [0, 0, 100, 100], "macros": [{"name": "a", "bbox": [10, 10, 30, 60], "halo": [1, 1, 1, 1]},
                                               {"name": "b", "bbox": [50, 10, 70, 60], "halo": [0, 0, 0, 0]}]}


def test_monotone(tmp_path):
    old = geo()
    assert M.check(old, geo()) == []
    grown = geo()
    grown["die"] = [0, 0, 120, 100]
    grown["macros"][1]["bbox"] = [60, 10, 80, 60]
    assert M.check(old, grown) == []
    shrunk = geo()                                  # planted: b moved 5 um into the channel
    shrunk["macros"][1]["bbox"] = [45, 10, 65, 60]
    assert [v["what"] for v in M.check(old, shrunk)] == ["channel-x"]
    for key, planted in (("outline-width", dict(die=[0, 0, 99, 100])), ):
        bad = dict(geo(), **planted)
        assert key in [v["what"] for v in M.check(old, bad)]
    halo = geo()
    halo["macros"][0]["halo"] = [1, 1, 0, 1]
    assert [v["what"] for v in M.check(old, halo)] == ["halo-right"]
    added = geo()
    added["macros"].append({"name": "c", "bbox": [35, 20, 45, 30]})
    assert "macro-added" in [v["what"] for v in M.check(old, added)]
    a, b = tmp_path / "a.json", tmp_path / "b.json"
    a.write_text(json.dumps(old))
    b.write_text(json.dumps(shrunk))
    assert M.main([str(a), str(a)]) == 0 and M.main([str(a), str(b)]) == 3


# ------------------------------------------------------------ driver: same state and exit codes as autoloop, nothing real run
class FakeWorld(L.World):
    def __init__(self, request, response=None, spec_out=""):
        self.request, self.response, self.spec_out, self.scripts = request, response, spec_out, []

    def submit(self, jobdir, unit):
        self.scripts.append((jobdir / "cmd.sh").read_text())
        step = jobdir.name.rstrip("0123456789")
        if step == "measure":
            P.write_json(self.request(), str(jobdir / P.REQUEST_FILE))
        elif step == "apply":
            P.write_json(self.response(P.load_request(str(jobdir / P.REQUEST_FILE))), str(jobdir / P.RESPONSE_FILE))
        else:
            (jobdir / "rebuild.out").write_text(self.spec_out)

    def poll(self, jobdir, unit):
        return 0

    def kit_state(self, host, kit):
        return "done"

    def unit_state(self, unit):
        return "inactive"

    def kit_reports(self, host, kit):
        return True

    def run_spec(self, tree, spec):
        return 0, self.spec_out


def adapters(tmp_path):
    tree = tmp_path / "tree"
    (tree / "tools").mkdir(parents=True)
    for n in ("one.py", "two.py"):
        (tree / "tools" / n).write_text("")
    reg = tmp_path / "actions.json"
    reg.write_text(json.dumps({"ladders": {"CONG-CHANNEL": [{"rung": "one", "adapter": ["python3", "tools/one.py"]},
                                                           {"rung": "two", "adapter": ["python3", "tools/two.py"]}]},
                               "inherent_ladder": []}))
    return tree, reg


def applied(sent):
    resp = P.new_response(sent)
    for q in sent["requests"]:
        P.add_result(resp, q["id"], "APPLIED")
    P.set_verify(resp, "grt_probe", "bash -c \"echo AUTOLOOP_KIT h /k\"")
    return resp


def loop(tmp_path, world, die="QC", type_id="t", owners="/nonexistent", **kw):
    tree, reg = adapters(tmp_path) if not (tmp_path / "tree").is_dir() else (tmp_path / "tree", tmp_path / "actions.json")
    return L.PhysLoop(die, type_id, "/kit", "h", root=tmp_path / "state", world=world, tree=tree, owners=owners, actions=reg, **kw)


def test_loop_ladder_then_stuck_then_exit_codes(tmp_path):
    base = run("cong_channel", type_id="t")
    w = FakeWorld(lambda: base, applied, "AUTOLOOP_KIT h /k2\n")
    lp = loop(tmp_path, w)
    assert lp.run() == 10 and lp.st["kit"]["dir"] == "/k2" and lp.st["history"][0]["applied"] == ["CONG-CHANNEL=one"]
    lp.save()
    w.spec_out = "AUTOLOOP_KIT h /k3\n"          # same overflow again: rung one is spent, rung two
    assert lp.run() == 10 and lp.st["history"][-1]["applied"] == ["CONG-CHANNEL=two"]
    w.spec_out = "AUTOLOOP_KIT h /k4\n"
    assert lp.run() == 20 and lp.st["verdict"] == "STUCK"
    assert (tmp_path / "state/QC/t/autoloop_state.json").is_file()


def test_loop_pass(tmp_path):
    clean = run("pass_tt_ctlm", type_id="t")
    assert loop(tmp_path, FakeWorld(lambda: clean)).run() == 0


def test_loop_held_family_and_other_owner(tmp_path):
    base = run("cong_channel", type_id="t")
    w = FakeWorld(lambda: base, applied)
    lp = loop(tmp_path, w, die="S81", type_id="ot_s81sl_leaf__t5")
    assert lp.run() == 30 and len(w.scripts) == 1        # classified, nothing applied
    owners = tmp_path / "CLASS-OWNERS.tsv"
    owners.write_text("# x\ndie\ttype\towner_lane\towner_alive\nQC\tt\tQC-FIX\tyes\n")
    assert L.owner_of("t", owners, "QC") == "QC-FIX" and L.owner_of("t", owners, "KV") == ""
    assert loop(tmp_path, FakeWorld(lambda: base, applied), owners=owners).run() == 30
    owners.write_text("die\ttype\towner_lane\towner_alive\nQC\tt\tQC-FIX\tno\n")
    assert L.owner_of("t", owners, "QC") == ""


# ------------------------------------------------------------ entry
def test_enqueue_selects_physical_rows_only(tmp_path):
    rows = CS.rows_of("die\ttype\thost\tkit_dir\tcause_class\tcause\tfix_in_flight\n"
                      "QC\ta\th\t/a\tOVERFLOW\tGRT overflow 9\t\n"
                      "QC\tb\th\t/b\tDRC\tx\tlive: h 5_2_route\n"
                      "S81\tcol_x\th\t/c\tDRC\tx\t\n"
                      "HBM\td\th\t/d\tDRC\tx\t\n"
                      "QC\te\th\t/e\tSETUP\tx\t\n"
                      "QC\tf\th\t/f\tSTAGE-FAIL\t[ERROR DRT-0255] y\t\n"
                      "QC\tg\th\t/g\tSTAGE-FAIL\tyosys died\t\n")
    got = {(r["type"], ap) for r, ap in E.select(rows, {}, tmp_path, E.DEFAULTS, active=lambda u: False)}
    assert got == {("a", True), ("b", False), ("col_x", False), ("f", True)}


def test_geometry_falls_back_to_placement_tcl(tmp_path):
    (tmp_path / "config.mk").write_text("export DIE_AREA = 0 0 100 100\n")
    (tmp_path / "macros").mkdir()
    (tmp_path / "macros/m.lef").write_text("MACRO ot_m\n  SIZE 10 BY 20 ;\nEND ot_m\n")
    (tmp_path / "macro_place.tcl").write_text("place_macro -macro_name {u.a\\[0\\]} -location {5.0 6.0} -orientation R0 -exact\n")
    (tmp_path / "1_synth_odb.v").write_text(" ot_m \\u.a[0]  (.clk(c));\n")
    g = KG.load(str(tmp_path))
    assert g["macros"][0]["bbox"] == (5.0, 6.0, 15.0, 26.0)
