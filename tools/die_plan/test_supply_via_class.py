"""The supply via ruling (OWNER 2026-12-25): only VDD/VSS vias of the generated standard grid are deck-only; every other narrower cut blocks."""
import copy, hashlib, importlib.util, io, json, subprocess, sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("supply_via_class", HERE / "supply_via_class.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)

TECH = {"VIA45": [["M4", -23, -12, 23, 12], ["M5", -12, -23, 12, 23], ["V4", -12, -12, 12, 12]],
        "VIA23": [["M2", -14, -9, 14, 9], ["M3", -9, -14, 9, 14], ["V2", -9, -9, 9, 9]],
        "VIA56": [["M5", -12, -27, 12, 27], ["M6", -23, -16, 23, 16], ["V5", -12, -16, 12, 16]]}
A45 = dict(name="VIA45_1_2_58_58", block=True, boxes=[["M4", -52, -12, 52, 12], ["M5", -60, -23, 60, 23], ["V4", 17, -12, 41, 12], ["V4", -41, -12, -17, 12]])
A23 = dict(name="VIA23_1_3_36_36", block=True, boxes=[["M2", -50, -9, 50, 9], ["M3", -45, -14, 45, 14], ["V2", 27, -9, 45, 9], ["V2", -9, -9, 9, 9], ["V2", -45, -9, -27, 9]])


def rows_file(rows):
    """the rows file of the dump: a header line, then one row per line"""
    return "".join(json.dumps(x) + "\n" for x in [dict(block="b", dbu=1000, arrays={})] + list(rows))


def test_the_two_array_definitions_of_the_grid_are_recognised():
    assert S.generated_array(A45, TECH) and S.generated_array(A23, TECH)


@pytest.mark.parametrize("change", [
    dict(block=False), dict(name="VIA45"), dict(name="my_supply_via"), dict(name="VIA45_1_3_58_58"), dict(name="VIA45_1_2_60_58x"), dict(name="VIA46_1_2_58_58"),
    dict(boxes=A45["boxes"][:3]), dict(boxes=A45["boxes"][:3] + [["V4", -43, -12, -17, 12]]), dict(boxes=A45["boxes"][:3] + [["V4", -45, -12, -21, 12]])])
def test_a_definition_that_only_looks_like_the_grid_is_not(change):
    assert S.generated_array(dict(A45, **change), TECH) is False


def test_a_single_technology_via_is_not_an_array():
    assert S.generated_array(dict(name="VIA45_1_1_58_58", block=True, boxes=TECH["VIA45"]), TECH) is False


CUT = [17, -12, 41, 12]
OWN = dict(net="VDD", sig="POWER", special=True, shape="STRIPE", array=True, regenerated=True, id=1)
UP = [dict(box=[-60, -400, 60, 400], net="VDD", sig="POWER", kind="strap", id=2), dict(box=[-60, -23, 60, 23], net="VDD", sig="POWER", kind="via", id=1)]
DOWN = [dict(box=[-52, -12, 52, 12], net="VDD", sig="POWER", kind="via", id=1), dict(box=[-46, -12, 46, 12], net="VDD", sig="POWER", kind="via", id=3)]


def J(layer="V4", own=None, up=None, down=None, cut=CUT):
    return S.judge(cut, layer, dict(OWN, **(own or {})), UP if up is None else up, DOWN if down is None else down)[0]


def test_the_grid_via_is_covered():
    assert J() == "COVERED"


# every condition of the ruling, broken alone, must block
@pytest.mark.parametrize("own", [dict(net="rst_n", sig="SIGNAL", special=False), dict(sig="SIGNAL"), dict(sig="CLOCK"), dict(special=False), dict(array=False),
                                 dict(shape="ROUTE"), dict(shape="NONE"), dict(shape="FOLLOWPIN"), dict(regenerated=False)])
def test_a_signal_via_or_a_hand_made_supply_via_blocks(own):
    assert J(own=own) == "BLOCKS"


def test_a_signal_via_on_a_wide_pin_blocks():
    up = [dict(box=[-108, -300, 108, 300], net="rst_n", sig="SIGNAL", kind="block pin", id=0), dict(box=[-12, -23, 12, 23], net="rst_n", sig="SIGNAL", kind="via", id=1)]
    down = [dict(box=[-23, -12, 23, 12], net="rst_n", sig="SIGNAL", kind="via", id=1), dict(box=[-23, -12, 400, 12], net="rst_n", sig="SIGNAL", kind="wire", id=4)]
    assert J(own=dict(net="rst_n", sig="SIGNAL", special=False, shape="ROUTE", array=False), up=up, down=down, cut=[-12, -12, 12, 12]) == "BLOCKS"


@pytest.mark.parametrize("side", ["up", "down"])
@pytest.mark.parametrize("net,sig", [("VSS", "GROUND"), ("a", "SIGNAL"), ("(open pin)", "SIGNAL")])
def test_metal_of_another_net_at_the_cut_blocks(side, net, sig):
    s = copy.deepcopy(UP if side == "up" else DOWN) + [dict(box=[30, -12, 200, 12], net=net, sig=sig, kind="wire", id=9)]
    assert J(**{side: s}) == "BLOCKS"


def test_an_open_connection_blocks():
    assert J(down=DOWN[:1]) == "BLOCKS"                       # nothing below but the via's own pad
    assert J(down=[]) == "BLOCKS"
    assert J(up=UP[1:]) == "BLOCKS"                           # no strap above
    assert J(down=[dict(d, box=[-52, -12, 30, 12]) for d in DOWN]) == "BLOCKS"     # the cut sticks out of the metal below


def test_a_v2_needs_the_next_via_of_the_stack_above_it():
    own = [dict(box=[-45, -14, 45, 14], net="VDD", sig="POWER", kind="via", id=1)]
    rail = [dict(box=[-50, -9, 50, 9], net="VDD", sig="POWER", kind="via", id=1), dict(box=[-9000, -9, 9000, 9], net="VDD", sig="POWER", kind="special wire", id=7)]
    cut = [-9, -9, 9, 9]
    assert J("V2", None, own + [dict(own[0], box=[-40, -17, 40, 17], id=3)], rail, cut) == "COVERED"
    assert J("V2", None, own, rail, cut) == "BLOCKS"
    assert J("V2", None, own + [dict(own[0], box=[-40, -17, 40, 17], id=3)], rail[:1], cut) == "BLOCKS"
    assert J("V2", dict(array=False), own + [dict(own[0], box=[-40, -17, 40, 17], id=3)], rail, cut) == "BLOCKS"


def test_v5_is_judged_by_its_own_width_and_a_signal_v5_blocks():
    own = dict(net="a", sig="SIGNAL", special=False, shape="ROUTE", array=False)
    wire = lambda h: [dict(box=[-400, -h, 400, h], net="a", sig="SIGNAL", kind="wire", id=5), dict(box=[-23, -16, 23, 16], net="a", sig="SIGNAL", kind="via", id=1)]
    down = [dict(box=[-12, -27, 12, 27], net="a", sig="SIGNAL", kind="via", id=1)]
    v5 = [-12, -16, 12, 16]
    assert J("V5", own, wire(16), down, v5) == "LEGAL"        # what the deck wrongly reports
    assert J("V5", own, wire(144), down, v5) == "BLOCKS"
    up = [dict(box=[-400, -144, 400, 144], net="VDD", sig="POWER", kind="strap", id=2)]
    dn = [dict(box=[-60, -27, 60, 27], net="VDD", sig="POWER", kind=k, id=i) for k, i in (("via", 1), ("strap", 6))]
    c = [17, -16, 41, 16]
    assert J("V5", None, up, dn, c) == "COVERED"                        # narrow supply V5 of the generated grid: the same form as V4
    # controls: the same geometry blocks as soon as one criterion fails
    for bad in (dict(sig="SIGNAL", special=False), dict(sig="SIGNAL"), dict(sig="CLOCK"), dict(special=False), dict(array=False), dict(shape="ROUTE"),
                dict(regenerated=False)):
        assert J("V5", bad, up, dn, c) == "BLOCKS", bad
    assert J("V5", None, [dict(up[0], kind="via"), dict(up[0], kind="via", id=1)], dn, c) == "BLOCKS"      # no strap over it
    assert J("V5", None, up, dn[:1], c) == "BLOCKS"                     # open below
    assert J("V5", None, up + [dict(box=[30, -16, 200, 16], net="a", sig="SIGNAL", kind="wire", id=9)], dn, c) == "BLOCKS"


def test_width_is_measured_on_the_merged_metal():
    a = [dict(box=[-12, -300, 12, 300], net="a", sig="SIGNAL", kind="wire", id=5)]
    own = dict(net="a", sig="SIGNAL", special=False, shape="ROUTE", array=False)
    c = [-12, -12, 12, 12]
    assert J(own=own, up=a, down=[], cut=c) == "LEGAL"
    assert J(own=own, up=a + [dict(a[0], box=[12, -300, 60, 300])], down=[], cut=c) == "BLOCKS"       # abutting metal widens the wire
    assert J(own=own, up=a + [dict(a[0], box=[36, -300, 60, 300])], down=[], cut=c) == "LEGAL"        # a neighbour track does not


ROW = lambda cls, box, layer="V4": (layer, cls, "why", "v", "POWER", box, "VDD")


def test_markers_are_grid_only_over_covered_cuts():
    rows = [ROW("COVERED", [1000, 1000, 1024, 1024]), ROW("BLOCKS", [5000, 1000, 5024, 1024]), ROW("LEGAL", [9000, 1000, 9024, 1024])]
    m = lambda x, c="V4.M5.AUX.2": dict(category=c, bbox=[x, 1.0, x + .024, 1.024])
    assert S.split_markers([m(1.0)], rows, 1000) == {"V4.M5.AUX.2": dict(grid=1, blocks=0)}
    assert S.split_markers([m(1.0), m(5.0)], rows, 1000)["V4.M5.AUX.2"] == dict(grid=1, blocks=1)
    assert S.split_markers([m(9.0), m(20.0)], rows, 1000)["V4.M5.AUX.2"] == dict(grid=0, blocks=2)       # no narrow cut there, or none at all
    assert S.split_markers([m(1.0, "M5.W.3")], rows, 1000) == {}


def test_no_cut_is_no_verdict_and_one_block_is_enough():
    assert S.summarize([])["verdict"] == "NO-VERDICT"
    assert S.summarize([ROW("COVERED", [0, 0, 1, 1])] * 5)["verdict"] == "COVERED"
    r = S.summarize([ROW("COVERED", [0, 0, 1, 1])] * 5 + [ROW("BLOCKS", [0, 0, 1, 1])])
    assert r["verdict"] == "BLOCKS" and r["blocking"] == 1 and r["rules"]["V4.M5.AUX.2"]["COVERED"] == 5


def test_a_run_that_cannot_read_the_database_is_not_a_pass(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(S, "classify", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("no database")))
    assert S.main(["--odb", str(tmp_path / "x.odb"), "--out", str(tmp_path / "o.json")]) == 2
    assert "NO-VERDICT" in capsys.readouterr().out


def test_wide_metal_over_a_part_of_the_cut_is_seen():
    own = dict(net="a", sig="SIGNAL", special=False, shape="ROUTE", array=False)
    wire = dict(box=[-12, -300, 12, 300], net="a", sig="SIGNAL", kind="wire", id=5)
    for y in ((0, 300), (-300, 0), (-4, 4)):
        assert J(own=own, up=[wire, dict(wire, box=[-60, y[0], 60, y[1]])], down=[], cut=[-12, -12, 12, 12]) == "BLOCKS"
    assert J(own=own, up=[wire, dict(wire, box=[-60, 40, 60, 300])], down=[], cut=[-12, -12, 12, 12]) == "LEGAL"       # past the cut


def test_the_regenerated_via_list_is_read_whole_or_not_at_all():
    assert S.grid_vias("VDD VIA45_1_2_58_58 1000 500\nVSS VIA45 {7 8}\n") == {("VDD", "VIA45_1_2_58_58", 1000, 500), ("VSS", "VIA45", 7, 8)}
    with pytest.raises(ValueError):
        S.grid_vias("VDD VIA45_1_2_58_58 1000\n")


SRC = "0fa1bb84c2:physical/die_plan/s81/cores/svc/gen_core_kit_s81.py"
DEF = "VIA45_1_2_58_58 M4,-1,-1,1,1;V4,-1,-1,1,1\n"


def grid(out, old="VDD VIA45_1_2_58_58 1 1\n", new="VDD VIA45_1_2_58_58 1 1\n", olddefs=DEF, newdefs=DEF):
    v = str(out.with_suffix(".regen.vias"))
    for k, t in ((".old", old), ("", new), (".olddefs", olddefs), (".newdefs", newdefs)):
        open(v + k, "w").write(t)


V = "VDD VIA45_1_2_58_58 1 1\n"


@pytest.mark.parametrize("change,gone,more", [
    ({}, 0, 0),
    (dict(old=V + "VDD VIA45_1_2_58_58 {9 9}\n"), 1, 0),        # one via only in the old grid
    (dict(new=V + "VSS VIA56_3_2_66_58 9 9\n", newdefs=DEF + "VIA56_3_2_66_58 V5,0,0,1,1\n"), 0, 1),
    (dict(old=V + V), 1, 0),                                     # the same via twice
    (dict(new="VSS VIA45_1_2_58_58 1 1\n"), 1, 1),               # other net
    (dict(newdefs=DEF.replace("V4,-1,-1", "V4,-2,-1")), 0, 0)])  # same name, other cut
def test_the_new_grid_must_equal_the_old_one_both_ways(monkeypatch, tmp_path, change, gone, more):
    odb, out, rec = tmp_path / "x.odb", tmp_path / "o.json", tmp_path / "pdn.tcl"
    odb.write_bytes(b"db")
    rec.write_text("pdn")

    def run(cmd, **k):
        if "-python" in cmd:
            out.with_suffix(".rows.json").write_text(rows_file([ROW("COVERED", [0, 0, 24, 24])]))
        else:
            grid(out, **change)
        return subprocess.CompletedProcess(cmd, 0, "SVC_BEFORE 5\nSVC_EMPTY 0\nSVC_AFTER 5\n", "")
    monkeypatch.setattr(S.subprocess, "run", run)
    assert S.main(["--odb", str(odb), "--out", str(out), "--grid-recipe", str(rec), "--recipe-source", SRC]) == (1 if change else 0)
    g = json.loads(out.read_text())["regenerated"]
    assert (g["only_old"], g["only_new"], g["exact"]) == (gone, more, not change)
    assert g["recipe_check"] == "recipe not compared with a kit, grid " + ("NOT reproduced" if change else "reproduced exactly")


@pytest.mark.parametrize("args,code", [([], 2), (["--recipe-source", "my own text"], 2), (["--recipe-source", SRC], 0), (["--kit-recipe", "same"], 0), (["--kit-recipe", "other"], 2)])
def test_the_recipe_needs_an_origin(monkeypatch, tmp_path, args, code):
    odb, out, rec = tmp_path / "x.odb", tmp_path / "o.json", tmp_path / "pdn.tcl"
    odb.write_bytes(b"db")
    rec.write_text("pdn")
    (tmp_path / "same").write_text("pdn")
    (tmp_path / "other").write_text("pdn ")

    def run(cmd, **k):
        if "-python" in cmd:
            out.with_suffix(".rows.json").write_text(rows_file([ROW("COVERED", [0, 0, 24, 24])]))
        else:
            grid(out)
        return subprocess.CompletedProcess(cmd, 0, "SVC_BEFORE 5\nSVC_EMPTY 0\nSVC_AFTER 5\n", "")
    monkeypatch.setattr(S.subprocess, "run", run)
    args = [str(tmp_path / a) if a in ("same", "other") else a for a in args]
    assert S.main(["--odb", str(odb), "--out", str(out), "--grid-recipe", str(rec)] + args) == code
    if code == 0:
        assert json.loads(out.read_text())["regenerated"]["recipe_check"].startswith("recipe is the kit's file" if "--kit-recipe" in args else "recipe not compared with a kit")


@pytest.mark.parametrize("left,rc,ok", [(0, 0, True), (3, 0, False), (0, 1, False)])
def test_a_grid_that_was_not_really_made_again_is_no_verdict(monkeypatch, tmp_path, left, rc, ok):
    odb, out, rec = tmp_path / "x.odb", tmp_path / "o.json", tmp_path / "pdn.tcl"
    odb.write_bytes(b"db")
    rec.write_text("pdn")

    def run(cmd, **k):
        if "-python" in cmd:
            assert "SVC_GRID=/o/o.regen.vias" in cmd
            out.with_suffix(".rows.json").write_text(rows_file([ROW("COVERED", [0, 0, 24, 24])]))
            return subprocess.CompletedProcess(cmd, 0, "", "")
        grid(out)
        return subprocess.CompletedProcess(cmd, rc, "SVC_BEFORE 5\nSVC_EMPTY %d\nSVC_AFTER 5\n" % left, "")
    monkeypatch.setattr(S.subprocess, "run", run)
    assert S.main(["--odb", str(odb), "--out", str(out), "--grid-recipe", str(rec), "--recipe-source", SRC]) == (0 if ok else 2)
    assert out.exists() == ok


@pytest.mark.parametrize("x,code", [(1.0, 0), (5.0, 1), (20.0, 1)])
def test_a_marker_the_cuts_do_not_explain_blocks_the_result(monkeypatch, tmp_path, x, code):
    """classify() with a stand-in for the container: every cut is covered, only the marker's place differs"""
    odb, out = tmp_path / "x.odb", tmp_path / "o.json"
    odb.write_bytes(b"db")

    rec = tmp_path / "pdn.tcl"
    rec.write_text("pdn")

    def run(cmd, **k):
        if "-python" not in cmd:
            grid(out)
            return subprocess.CompletedProcess(cmd, 0, "SVC_BEFORE 5\nSVC_EMPTY 0\nSVC_AFTER 5\n", "")
        out.with_suffix(".rows.json").write_text(rows_file([ROW("COVERED", [1000, 1000, 1024, 1024]), ROW("LEGAL", [5000, 1000, 5024, 1024])]))
        return subprocess.CompletedProcess(cmd, 0, "", "")
    monkeypatch.setattr(S.subprocess, "run", run)
    m = tmp_path / "m.jsonl"
    m.write_text(json.dumps(dict(category="V4.M5.AUX.2", bbox=[x, 1.0, x + .024, 1.024])) + "\n")
    assert S.main(["--odb", str(odb), "--out", str(out), "--markers", str(m), "--grid-recipe", str(rec), "--recipe-source", SRC]) == code
    assert json.loads(out.read_text())["verdict"] == ("BLOCKS" if code else "COVERED")


# DECLARED REMOVALS (COORD 2026-12-26): the database may lack exactly the listed vias of the recipe grid
V2_ = "VSS VIA45 7 7\n"
DEF2 = DEF + "VIA45 V4,0,0,1,1\n"


@pytest.mark.parametrize("old,new,listed,olddefs,pg,exact", [
    (V, V + V2_, V2_, DEF, "PASS", True),                                       # the listed via is the one missing (its definition left the database with it)
    (V, V + V2_ + "VSS VIA45 8 8\n", V2_, DEF, "PASS", False),                  # an unlisted removal
    (V, V + V2_, V2_ + "VSS VIA45 8 8\n", DEF, "PASS", False),                  # a listed via the grid does not have
    (V + V2_, V + V2_, V2_, DEF2, "PASS", False),                               # listed as removed but still there
    (V, V + V2_ + V2_, V2_, DEF, "PASS", False),                                # two missing, one listed
    (V + "VDD VIA45 9 9\n", V + V2_, V2_, DEF2, "PASS", False),                 # an off-recipe via
    (V, V + V2_, V2_, DEF, "FAIL", False),                                      # supply connectivity does not pass
    (V, V + V2_, V2_, DEF, "PASS-WITH-DIE-OBLIGATION", False),
    (V, V + V2_, V2_, DEF.replace("V4,-1,-1", "V4,-2,-1"), "PASS", False)])     # a definition still in use differs
def test_declared_removals(monkeypatch, tmp_path, old, new, listed, olddefs, pg, exact):
    odb, out, rec, rm = tmp_path / "x.odb", tmp_path / "o.json", tmp_path / "pdn.tcl", tmp_path / "removed.txt"
    odb.write_bytes(b"db")
    rec.write_text("pdn")
    rm.write_text(listed)

    def run(cmd, **k):
        if "-python" in cmd:
            out.with_suffix(".rows.json").write_text(rows_file([ROW("COVERED", [0, 0, 24, 24])]))
        else:
            grid(out, old=old, new=new, olddefs=olddefs, newdefs=DEF2)
        return subprocess.CompletedProcess(cmd, 0, "SVC_BEFORE 5\nSVC_EMPTY 0\nSVC_AFTER 5\n", "")
    monkeypatch.setattr(S.subprocess, "run", run)
    monkeypatch.setattr(S, "pg_connectivity", lambda o, u: pg)
    code = S.main(["--odb", str(odb), "--out", str(out), "--grid-recipe", str(rec), "--recipe-source", SRC, "--declared-removals", str(rm)])
    assert code == (0 if exact else 1)
    assert json.loads(out.read_text())["regenerated"]["exact"] is exact


@pytest.mark.parametrize("text", ["", "# none\n", "VSS VIA45 7\n", "VSS VIA45 7.5 7\n"])
def test_a_removal_list_is_read_whole_or_not_at_all(text):
    with pytest.raises(ValueError):
        S.read_removals(text)


def test_without_a_declared_list_a_removed_via_still_blocks():
    assert not S.same_grid(V, V + V2_, DEF2, DEF2)["exact"]


def _classify_with_real_connectivity(monkeypatch, tmp_path, listed, new, newdefs, run_result):
    """only the containers and PG.run are stand-ins: S.pg_connectivity itself is called"""
    import sys, types
    odb, out, rec, rm = tmp_path / "x.odb", tmp_path / "o.json", tmp_path / "pdn.tcl", tmp_path / "removed.txt"
    odb.write_bytes(b"db")
    rec.write_text("pdn")
    rm.write_text(listed)
    fake, seen = types.ModuleType("pg_connectivity"), []
    fake.run = lambda db, od, *a, **k: seen.append(Path(db)) or run_result
    monkeypatch.setitem(sys.modules, "pg_connectivity", fake)

    def run(cmd, **k):
        if "-python" in cmd:
            out.with_suffix(".rows.json").write_text(rows_file([ROW("COVERED", [0, 0, 24, 24])]))
        else:
            grid(out, old=V, new=new, olddefs=DEF, newdefs=newdefs)
        return subprocess.CompletedProcess(cmd, 0, "SVC_BEFORE 5\nSVC_EMPTY 0\nSVC_AFTER 5\n", "")
    monkeypatch.setattr(S.subprocess, "run", run)
    code = S.main(["--odb", str(odb), "--out", str(out), "--grid-recipe", str(rec), "--recipe-source", SRC, "--declared-removals", str(rm)])
    return code, json.loads(out.read_text())["regenerated"], seen


@pytest.mark.parametrize("result,code", [(dict(verdict="PASS"), 0), (dict(finding_verdict="PASS", verdict="REPORT"), 0), (dict(verdict="FAIL"), 1),
                                         (dict(finding_verdict="FAIL", verdict="PASS"), 1), (dict(verdict="NOT RUN"), 1),
                                         (dict(verdict="PASS-WITH-DIE-OBLIGATION"), 1), (dict(verdict="PASS-WITH-BLOCK-RAIL-OBLIGATION"), 1), ({}, 1)])
def test_the_real_connectivity_call_decides(monkeypatch, tmp_path, capsys, result, code):
    got, g, seen = _classify_with_real_connectivity(monkeypatch, tmp_path, V2_, V + V2_, DEF2, result)
    assert got == code and seen == [(tmp_path / "x.odb").resolve()]
    assert "DECLARED-REMOVALS 1 of 5 grid vias (20.000%)" in capsys.readouterr().out


ARR = "VSS VIA45_1_2_58_58 7 7\n"


@pytest.mark.parametrize("listed,newdefs", [(ARR, DEF + "VIA45_1_2_58_58 M4,0,0,1,1 V4,0,0,1,1 V4,2,0,3,1\n"),   # a generated array may not be declared removed
                                            (ARR, "VIA45_1_2_58_58 M4,0,0,1,1;V4,0,0,1,1;V4,2,0,3,1\n"),
                                            (V2_, DEF)])                                                             # no definition: unknown form
def test_only_a_single_cut_via_may_be_declared_removed(monkeypatch, tmp_path, listed, newdefs):
    got, g, seen = _classify_with_real_connectivity(monkeypatch, tmp_path, listed, V + listed, newdefs, dict(verdict="PASS"))
    assert got == 1 and g["listed_not_single_cut"] == 1 and not g["exact"] and seen == []


def kit(tmp_path):
    k = tmp_path / "kit"; k.mkdir()
    (k / "pdn.tcl").write_text("if {![file exists /work/paths.json]} { error no }\nsource /work/native.tcl\nreturn\n# source /work/comment_only.tcl\n")
    (k / "native.tcl").write_text("source /work/insts.tcl ;# patterns\n")
    (k / "insts.tcl").write_text("set x 1\n")
    (k / "paths.json").write_text("{}")
    return k


def test_the_files_the_recipe_reads_from_the_kit_are_followed_and_hashed(tmp_path):
    k = kit(tmp_path)
    got = S.kit_inputs(k / "pdn.tcl", k)
    assert sorted(got) == ["insts.tcl", "native.tcl", "paths.json"]
    assert got["insts.tcl"] == hashlib.sha256((k / "insts.tcl").read_bytes()).hexdigest()
    (k / "insts.tcl").unlink()
    assert S.kit_inputs(k / "pdn.tcl", k)["insts.tcl"] == "absent"


def test_a_kit_file_that_leads_out_of_the_kit_is_refused(tmp_path):
    k = kit(tmp_path)
    (tmp_path / "other.tcl").write_text("")
    (k / "insts.tcl").unlink(); (k / "insts.tcl").symlink_to(tmp_path / "other.tcl")
    with pytest.raises(RuntimeError, match="out of the kit"):
        S.kit_inputs(k / "pdn.tcl", k)


@pytest.mark.parametrize("with_kit", [True, False])
def test_the_grid_is_made_again_with_the_kit_at_work(tmp_path, monkeypatch, with_kit):
    k = kit(tmp_path)
    (tmp_path / "db.odb").write_text("x")
    calls = []

    def run(cmd, **kw):
        calls.append(cmd)
        return subprocess.CompletedProcess(cmd, 1, "", "stop here")

    monkeypatch.setattr(S.subprocess, "run", run)
    with pytest.raises(RuntimeError, match="not made again"):
        S.classify(tmp_path / "db.odb", tmp_path / "out.json", recipe=k / "pdn.tcl",
                   kit_recipe=k / "pdn.tcl" if with_kit else None, source=None if with_kit else "abcdef0:gen.py")
    assert ("%s:/work:ro" % k.resolve() in calls[0]) is with_kit


def test_the_recipe_must_still_be_the_kits(tmp_path):
    k = kit(tmp_path)
    (tmp_path / "db.odb").write_text("x")
    (tmp_path / "other.tcl").write_text("pdngen\n")
    with pytest.raises(RuntimeError, match="not the kit's"):
        S.classify(tmp_path / "db.odb", tmp_path / "out.json", recipe=tmp_path / "other.tcl", kit_recipe=k / "pdn.tcl")


class Obj:
    def __init__(self, **kw):
        for k, v in kw.items():
            setattr(self, k, lambda *a, _v=v: _v)


def shape(layer, x0, y0, x1, y1):
    return Obj(getTechLayer=Obj(getName=layer), xMin=x0, yMin=y0, xMax=x1, yMax=y1)


def fake_design(tmp_path, monkeypatch, n=40):
    """a grid of n VDD V4 array vias across a 100000 wide die, each under a strap and on two metals; every fifth has no metal below"""
    block_via = Obj(getName="VIA45_1_2_58_58", getBoxes=[shape(*b) for b in A45["boxes"]])
    wires, grid = [], []
    for i in range(n):
        x = 1000 + i * 2477                                    # some vias sit across a band edge
        wires.append(Obj(isVia=True, getWireShapeType="STRIPE", getBlockVia=block_via, getViaXY=(x, 500)))
        wires.append(Obj(isVia=False, getWireShapeType="STRIPE", getTechLayer=Obj(getName="M5"), xMin=x - 60, yMin=0, xMax=x + 60, yMax=1000))
        if i % 5:
            wires.append(Obj(isVia=False, getWireShapeType="FOLLOWPIN", getTechLayer=Obj(getName="M4"), xMin=x - 70, yMin=488, xMax=x + 70, yMax=512))
        grid.append("VDD VIA45_1_2_58_58 {%d 500}" % x)
    net = Obj(getName="VDD", getSigType="POWER", getSWires=[Obj(getWires=wires)], getWire=None)
    tech_via = [Obj(getName=k, getBoxes=[shape(*b) for b in v]) for k, v in TECH.items()]
    block = Obj(getName="fake", getDbUnitsPerMicron=1000, getVias=[block_via], getNets=[net], getInsts=[], getBTerms=[], getDieArea=Obj(xMin=0, xMax=100000))
    db = Obj(getChip=Obj(getBlock=block), getTech=Obj(getVias=tech_via))
    odb = type(sys)("odb")
    odb.dbDatabase, odb.read_db = Obj(create=db), lambda *a: None
    monkeypatch.setitem(sys.modules, "odb", odb)
    (tmp_path / "grid").write_text("\n".join(grid) + "\n")
    monkeypatch.setenv("SVC_ODB", "x")
    monkeypatch.setenv("SVC_GRID", str(tmp_path / "grid"))


def dumped(monkeypatch, bands):
    monkeypatch.setenv("SVC_BANDS", str(bands))
    out = io.StringIO()
    S.dump(out)
    head, *rows = [json.loads(x) for x in out.getvalue().splitlines()]
    return head, rows


@pytest.mark.parametrize("bands", [2, 7, 100])
def test_bands_give_the_same_rows_as_one_pass(tmp_path, monkeypatch, bands):
    fake_design(tmp_path, monkeypatch)
    head, one = dumped(monkeypatch, 1)
    head_b, many = dumped(monkeypatch, bands)
    assert head_b == head
    assert sorted(many, key=json.dumps) == sorted(one, key=json.dumps)
    got = S.summarize(iter(many))
    assert got["cuts"] == 80 and got["rules"]["V4.M5.AUX.2"]["COVERED"] == 64 and got["blocking"] == 16
    assert got["rules"] == S.summarize(one)["rules"]


def test_every_x_is_in_exactly_one_band():
    edges = S.band_edges(0, 1000, 3)
    for x in (-5, 0, 333, 334, 666, 999, 1000, 5000):
        assert sum(lo <= x < hi for lo, hi in edges) == 1


def test_the_grid_list_can_be_cut_to_a_band():
    lines = ["VDD a {10 0}\n", "VDD a {500 0}\n"]
    assert S.grid_vias(lines, 0, 100) == {("VDD", "a", 10, 0)}
