"""DIE-PADS 12-25 (COORD): detailed route of an S81 die block is refused unless every die pad over the block is blocked in the routed database.
    python3 -m pytest -q tools/die_plan/test_die_pads_block_1225.py"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import core_flow  # noqa: E402
import die_pads_block as D  # noqa: E402

MAKE = HERE.parents[1] / "physical" / "common_flow" / "grt183_make.sh"
PG = (1000, 2060, 1288, 2260, "pg", None, None)
TAP = (5000, 5000, 5400, 5400, "tap", "clknet", "clk_t1")
FULL = {ly: [PG[:4], (4900, 4900, 5500, 5500)] for ly in D.LAYERS}


def judge(pads, obs, top="M11"):
    layers = D.layers_to(top)
    return D.verdict(pads, D.missing(pads, obs, layers), layers)


def test_the_layers_end_at_the_top_signal_layer():
    assert D.layers_to("M11") == ["M8", "M9", "M10", "M11"]
    assert D.layers_to("M9") == ["M8", "M9"]
    assert D.layers_to("M7") == []
    with pytest.raises(ValueError):
        D.layers_to(None)


def test_layers_missing_from_the_technology():
    assert D.present(["M8", "M9", "M10", "M11"], ["M10", "M11"]) == ["M8", "M9"]
    with pytest.raises(SystemExit):
        D.present(["M8", "M9"], ["M8", "M9"])


def test_all_pads_blocked_passes():
    assert judge([PG, TAP], FULL)[0] == "blocked"


@pytest.mark.parametrize("layer", D.LAYERS)
def test_one_missing_layer_fails(layer):
    state, why = judge([PG, TAP], {k: v for k, v in FULL.items() if k != layer})
    assert state == "not blocked" and layer + " 2 of 2" in why


def test_a_blockage_that_covers_only_part_of_the_pad_fails():
    obs = dict(FULL, M8=[PG[:4], (5000, 5000, 5399, 5400)])
    assert D.missing([PG, TAP], obs, ["M8"]) == {"M8": [TAP]}
    assert judge([PG, TAP], obs)[0] == "not blocked"


def test_a_pad_across_a_bin_border_is_found():
    pad = (D.BIN - 100, 50, D.BIN + 100, 250, "pg", None, None)
    assert D.missing([pad], {"M8": [(0, 0, 3 * D.BIN, 300)]}, ["M8"]) == {"M8": []}


@pytest.mark.parametrize("pads", ([], [PG], [TAP]))
def test_nothing_examined_is_not_a_pass(pads):
    assert judge(pads, FULL)[0] == "not judged"


def test_layers_above_the_top_signal_layer_are_not_asked_for():
    assert judge([PG, TAP], {k: FULL[k] for k in ("M8", "M9")}, top="M9")[0] == "blocked"


def test_crossing_lists_foreign_nets_only():
    shapes = [("sig", "M8", (0, 2100, 9000, 2140)), ("clknet", "M8", (4000, 5100, 6000, 5140)), ("other", "M9", (5100, 0, 5140, 9000)),
              ("edge", "M8", (0, 2260, 9000, 2300))]
    assert [(n, ly, p[4], k) for n, ly, p, k in D.crossing(shapes, [PG, TAP])] == [("sig", "M8", "pg", "overlap"), ("other", "M9", "tap", "overlap")]


def test_crossing_with_a_spacing_lists_wires_that_are_too_close():
    def got(y0, space=40):
        return [k for *_, k in D.crossing([("n", "M8", (0, y0, 9000, y0 + 40))], [PG], space)]
    assert got(2260) == ["spacing"] and got(2299) == ["spacing"] and got(2300) == [] and got(2259) == ["overlap"] and got(2260, 0) == []


def kit(tmp_path, name="s81p_leaf", top="M11", die="s81", files=None):
    k = tmp_path / "kit"
    k.mkdir()
    for f in files if files is not None else D.DIE_FILES if die else ():
        (k / f).write_text(json.dumps(dict(die=die)))
    (k / "config.mk").write_text("export DESIGN_NAME = %s\nexport MAX_ROUTING_LAYER = M7\noverride export MAX_ROUTING_LAYER = %s\n" % (name, top))
    return str(k)


def rec(state):
    return lambda *a: dict(state=state, reason="r")


@pytest.mark.parametrize("state,rc", (("blocked", 0), ("not blocked", 3), ("not judged", 3)))
def test_the_gate_holds_everything_but_blocked(tmp_path, state, rc):
    got, line = D.gate(kit(tmp_path), "x.odb", env={}, runner=rec(state))
    assert got == rc and ("OT_DIE_PADS_HOLD" in line) == bool(rc)


def test_the_gate_uses_the_last_top_layer_of_the_config(tmp_path):
    seen = []
    D.gate(kit(tmp_path, top="M9"), "x.odb", env={}, runner=lambda k, d, t: seen.append(t) or dict(state="blocked", reason=""))
    assert seen == ["M9"]


def test_a_check_that_cannot_run_holds(tmp_path, monkeypatch):
    monkeypatch.setenv("OPENROAD_EXE", shutil.which("false"))
    rc, line = D.gate(kit(tmp_path), str(tmp_path / "none.odb"), env={})
    assert rc == 3 and "no verdict" in line


def test_a_stale_record_is_not_read(tmp_path, monkeypatch):
    k = kit(tmp_path)
    Path(k, "die_pads_check.json").write_text(json.dumps(dict(state="blocked", reason="old run")))
    monkeypatch.setenv("OPENROAD_EXE", shutil.which("true"))
    assert D.gate(k, "x.odb", env={})[0] == 3


def never(*a):
    raise AssertionError("checked")


COLUMN = "col_h9_r1__t1__cl49d7a23e__pv2f96c04f"


@pytest.mark.parametrize("name", ("s81p_leaf", COLUMN, "col_h10_r0_p1__t1", "svc_hi_dsdv_svc_rs__t3"))
@pytest.mark.parametrize("die", ("s81", "phybr"))
def test_every_block_of_the_die_is_checked_whatever_its_name(tmp_path, name, die):
    assert D.gate(kit(tmp_path, name=name, die=die), "x.odb", env={}, runner=rec("not blocked"))[0] == 3


@pytest.mark.parametrize("die", D.OTHER_DIES)
def test_blocks_of_another_die_are_not_held(tmp_path, die):
    rc, line = D.gate(kit(tmp_path, name="kv3_pv", die=die), "x.odb", env={}, runner=never)
    assert rc == 0 and die in line and "not checked" in line


def test_an_s81_block_name_is_checked_even_under_another_die(tmp_path):
    assert D.gate(kit(tmp_path, name="s81p_x", die="s81_head"), "x.odb", env={}, runner=rec("not blocked"))[0] == 3


@pytest.mark.parametrize("name", (COLUMN, "ot_core"))
def test_a_kit_that_names_no_die_is_checked_and_says_so(tmp_path, name):
    k = kit(tmp_path, name=name, die=None)
    rc, line = D.gate(k, "x.odb", env={}, runner=rec("not blocked"))
    assert rc == 3 and "die of this kit unknown" in line
    assert D.gate(k, "x.odb", env={}, runner=rec("blocked"))[0] == 0


def test_one_file_is_enough_and_two_dies_or_a_broken_file_are_unknown(tmp_path):
    k = Path(kit(tmp_path, die="qwen_compute", files=("budget.json",)))
    assert D.kit_die(str(k)) == ("qwen_compute", "budget.json")
    (k / "freeze.json").write_text(json.dumps(dict(die="s81")))
    assert D.kit_die(str(k))[0] is None and D.gate(str(k), "x", env={}, runner=rec("not blocked"))[0] == 3
    (k / "freeze.json").write_text("{")
    assert D.kit_die(str(k))[0] is None


def test_a_core_that_ends_below_m8_is_not_checked(tmp_path):
    assert D.gate(kit(tmp_path, name="ot_core", top="M7", die=None), "x.odb", env={}, runner=never)[0] == 0


def test_the_top_layer_comes_from_the_environment_when_the_config_has_none(tmp_path):
    k = Path(kit(tmp_path, die=None))
    (k / "config.mk").write_text("export DESIGN_NAME = ot_core\n")
    assert D.gate(str(k), "x", env={"MAX_ROUTING_LAYER": "M7"}, runner=never)[0] == 0
    assert D.gate(str(k), "x", env={}, runner=never)[0] == 3


@pytest.mark.parametrize("side", range(4))
def test_every_edge_of_the_pad_is_compared(side):
    b = list(PG[:4])
    b[side] += 1 if side < 2 else -1
    assert D.missing([PG], {"M8": [tuple(b)]}, ["M8"]) == {"M8": [PG]}


def test_a_failed_run_holds_even_with_a_good_record(tmp_path, monkeypatch):
    exe = tmp_path / "openroad"
    exe.write_text("#!/bin/sh\necho '{\"state\": \"blocked\", \"reason\": \"x\"}' > \"$DPB_JSON\"\nexit ${FAKE_RC:-0}\n")
    exe.chmod(0o755)
    monkeypatch.setenv("OPENROAD_EXE", str(exe))
    k = kit(tmp_path)
    assert D.gate(k, "x.odb", env={})[0] == 0
    monkeypatch.setenv("FAKE_RC", "7")
    rc, line = D.gate(k, "x.odb", env={})
    assert rc == 3 and "openroad exit 7" in line


def test_an_acceptance_needs_a_reason(tmp_path):
    k = kit(tmp_path)
    assert D.gate(k, "x", env={D.ACCEPT_ENV: " "}, runner=rec("not blocked"))[0] == 3
    rc, line = D.gate(k, "x", env={D.ACCEPT_ENV: "trial route"}, runner=rec("not blocked"))
    assert rc == 0 and "accepted by" in line and "trial route" in line


def test_the_kit_generator_ships_both_files(tmp_path):
    core_flow.stage_grt183(tmp_path)
    for f in ("die_pads_block.py", "odb_short_scan.py"):
        assert (tmp_path / f).read_bytes() == (HERE / f).read_bytes()


def wrapped(tmp_path, ship=True, runs=1, name="s81p_x", die="s81"):
    """detail_route.tcl after the wrapper ran on a disposable copy of the ORFS scripts"""
    w, sd = tmp_path / "work", tmp_path / "scripts"
    w.mkdir()
    sd.mkdir()
    (w / "config.mk").write_text("export DESIGN_NAME = %s\nexport MAX_ROUTING_LAYER = M9\n" % name)
    if die:
        (w / "freeze.json").write_text(json.dumps(dict(die=die)))
    (sd / "global_route.tcl").write_text("load_design 4_cts.odb 4_cts.sdc\n")
    (sd / "detail_route.tcl").write_text("load_design 5_1_grt.odb 5_1_grt.sdc\n")
    for f in ("die_pads_block.py", "odb_short_scan.py") if ship else ():
        shutil.copyfile(HERE / f, w / f)
    env = dict(os.environ, OT_GRT183_WORK=str(w), OT_GRT183_SCRIPTS=str(sd))
    for _ in range(runs):
        p = subprocess.run(["bash", str(MAKE), "true"], env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, cwd=str(w))
    return w, (sd / "detail_route.tcl").read_text().splitlines(), p.stdout


def test_the_wrapper_puts_the_gate_before_the_design_is_loaded_once(tmp_path):
    w, lines, out = wrapped(tmp_path, runs=2)
    at = [i for i, x in enumerate(lines) if "OT_DIE_PADS gate" in x]
    assert len(at) == 1 and at[0] < lines.index("load_design 5_1_grt.odb 5_1_grt.sdc"), (lines, out)
    text = (w / "die_pads_gate.tcl").read_text()
    assert "$::env(RESULTS_DIR)/5_1_grt.odb" in text and "DESIGN_NAME" not in text and "error" in text


def test_a_kit_without_the_files_says_so(tmp_path):
    w, lines, out = wrapped(tmp_path, ship=False)
    assert not any("OT_DIE_PADS" in x for x in lines) and "OT_DIE_PADS NOT-RUN" in out


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh on this host")
@pytest.mark.parametrize("name,die,code", (("s81p_x", "s81", 1), (COLUMN, "s81", 1), (COLUMN, None, 1), ("kv3_pv", "qwen_kvsys", 0)))
def test_the_tcl_gate_stops_the_route(tmp_path, name, die, code):
    w, _, _ = wrapped(tmp_path, name=name, die=die)
    env = dict(os.environ, DESIGN_NAME=name, RESULTS_DIR=str(tmp_path), OPENROAD_EXE=shutil.which("false"))
    p = subprocess.run(["tclsh", str(w / "die_pads_gate.tcl")], env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    assert (p.returncode != 0) == bool(code), p.stdout
    assert ("OT_DIE_PADS_HOLD" in p.stdout) == bool(code)


# ---- a core inside a block: the pads come from the parent's list (S81 core E, COORD 12-25)
W, H = 410400, 466560                          # core E
PLACE = [855468, 639372]                       # its place in the parent database: origin 855.36, 639.36 + track offset 0.108, 0.012
ROW = dict(inst="u_eng.u_e", module="dsdv_eng_rr_e", orient="R0", origin_um=[855.36, 639.36], track_offset_um=[0.108, 0.012], outline_um=[410.4, 466.56])
INNER = (PLACE[0] + 5000, PLACE[1] + 6000, PLACE[0] + 5288, PLACE[1] + 6200, "pg", "")
EDGE = (PLACE[0] + 410340, PLACE[1] + 2048, PLACE[0] + 410628, PLACE[1] + 2248, "pg", "")       # sticks out over the core's right edge
CTAP = (PLACE[0] + 200000, PLACE[1] + 200000, PLACE[0] + 200400, PLACE[1] + 200400, "tap", "clk_t1")


def parent_kit(tmp_path, pads=(INNER, EDGE, CTAP), row=None, head=None, **decl):
    k = Path(kit(tmp_path, name="dsdv_eng_rr_e", top="M9"))
    h = dict(schema=D.LIST_SCHEMA, parent_db_sha256="a" * 64, inst="u_bound.u_u_e", master="dsdv_eng_rr_e", orient="R0", place=PLACE, size=[W, H], dbu=1000, pads=len(pads))
    h.update(head or {})
    (k / D.PARENT_LIST).write_text("#" + json.dumps(h) + "\n" + "".join("\t".join([*map(str, p[:4]), p[4], "net", p[5]]) + "\n" for p in pads))
    (k / D.PARENT_ROW).write_text(json.dumps(dict(ROW, **(row or {}))))
    d = dict(schema=D.PARENT_SCHEMA, parent_db_sha256="a" * 64)
    for key, f in (("list_sha256", D.PARENT_LIST), ("row_sha256", D.PARENT_ROW)):
        d[key] = hashlib.sha256((k / f).read_bytes()).hexdigest()
    (k / D.PARENT).write_text(json.dumps(dict(d, **decl)))
    return k


def read_parent(k, master="dsdv_eng_rr_e", die=(0, 0, W, H), dbu=1000):
    return D.parent_pads(str(k / D.PARENT), master, die, dbu)


def test_parent_pads_arrive_in_the_core_frame_clipped_and_the_line_names_the_place(tmp_path):
    pads, text = read_parent(parent_kit(tmp_path))
    assert pads == [(5000, 6000, 5288, 6200, "pg", None, None), (410340, 2048, W, 2248, "pg", None, None), (200000, 200000, 200400, 200400, "tap", None, "clk_t1")]
    assert "aaaaaaaaaaaa" in text and "855.468,639.372 R0" in text and "u_bound.u_u_e" in text and text.startswith("3 pads")


@pytest.mark.parametrize("orient,box", (("R0", (10, 20, 30, 50)), ("MY", (970, 20, 990, 50)), ("MX", (10, 1950, 30, 1980)), ("R180", (970, 1950, 990, 1980))))
def test_the_four_orientations(orient, box):
    assert D.into_core((110, 220, 130, 250), (100, 200), orient, (1000, 2000)) == box


def test_a_core_placed_mx_gets_its_pads_mirrored(tmp_path):
    pads, _ = read_parent(parent_kit(tmp_path, row=dict(orient="MX"), head=dict(orient="MX")))
    assert pads[0][:4] == (5000, H - 6200, 5288, H - 6000)


BAD = (
    (dict(list_sha256="b" * 64), "die_pads_parent.tsv has sha256"), (dict(row_sha256="b" * 64), "die_pads_parent_row.json has sha256"), (dict(list_sha256=None), "has sha256"),
    (dict(parent_db_sha256="b" * 64), "parent database"), (dict(schema="x"), "schema"),
    (dict(head=dict(schema="x")), "schema"), (dict(head=dict(parent_db_sha256="a" * 12), parent_db_sha256="a" * 12), "parent database"),
    (dict(head=dict(master="other")), "list is for core other"), (dict(row=dict(module="other")), "plan row for other"),
    (dict(head=dict(size=[W, H + 12])), "outline"), (dict(row=dict(outline_um=[410.4, 466.572])), "outline"), (dict(head=dict(dbu=4000)), "outline"),
    (dict(head=dict(place=[855360, 639360])), "the core lies at"), (dict(row=dict(origin_um=[855.36, 639.372])), "the core lies at"),
    (dict(row=dict(track_offset_um=[0, 0])), "the core lies at"), (dict(row=dict(orient="MX")), "the core lies at"),
    (dict(row=dict(orient="R90"), head=dict(orient="R90")), "orientation"), (dict(pads=()), "holds 0 pads"), (dict(head=dict(pads=4)), "holds 3 pads"),
    (dict(pads=(INNER, CTAP, (0, 0, 288, 200, "pg", ""))), "no pad over the core"), (dict(pads=(INNER, CTAP, INNER[:4] + ("x", ""))), "no pad over the core"),
)


@pytest.mark.parametrize("change,why", BAD)
def test_a_list_that_does_not_fit_is_refused(tmp_path, change, why):
    with pytest.raises(ValueError, match=why):
        read_parent(parent_kit(tmp_path, **change))


@pytest.mark.parametrize("kw", (dict(master="other"), dict(die=(0, 0, W, H + 1)), dict(die=(10, 0, W + 10, H)), dict(dbu=2000)))
def test_a_list_of_another_core_is_refused(tmp_path, kw):
    with pytest.raises(ValueError):
        read_parent(parent_kit(tmp_path), **kw)


def test_the_list_mode_and_the_reader_agree(tmp_path):
    k = parent_kit(tmp_path)
    (k / D.PARENT_LIST).unlink()
    box = lambda *v: type("Box", (), {n: (lambda s, x=x: x) for n, x in zip(("xMin", "yMin", "xMax", "yMax"), v)})()
    inst = lambda name, master, b: type("Inst", (), dict(getName=lambda s: name, getMaster=lambda s: type("M", (), dict(getName=lambda s: master))(), getOrient=lambda s: "R0",
                                                         getBBox=lambda s: b))()
    e = inst("u_bound.u_u_e", "dsdv_eng_rr_e", box(*PLACE, PLACE[0] + W, PLACE[1] + H))
    block = lambda insts: type("Block", (), dict(getInsts=lambda s: insts, getName=lambda s: "eng", getDefUnits=lambda s: 1000))()
    far = [(PLACE[0] - 288, PLACE[1], PLACE[0], PLACE[1] + 200, "pg", None, None), (PLACE[0], PLACE[1] + H, PLACE[0] + 288, PLACE[1] + H + 200, "pg", None, None)]
    pads = [p[:5] + (None, p[5] or None) for p in (INNER, EDGE, CTAP)]
    D.write_list(block([e, inst("x", "y", box(0, 0, 9, 9))]), pads + far, "a" * 64, "dsdv_eng_rr_e", str(k / D.PARENT_LIST))
    d = json.loads((k / D.PARENT).read_text())
    d["list_sha256"] = hashlib.sha256((k / D.PARENT_LIST).read_bytes()).hexdigest()
    (k / D.PARENT).write_text(json.dumps(d))
    assert len(read_parent(k)[0]) == 3
    for b, p, core in ((block([e, e]), pads, "dsdv_eng_rr_e"), (block([e]), pads, "none"), (block([e]), far, "dsdv_eng_rr_e"), (block([e]), pads, "dsdv_eng_rr_e")):
        out = k / D.PARENT_LIST if (b.getInsts(), p) == ([e], pads) and core != "none" else k / "new.tsv"        # the last case: the file exists already
        with pytest.raises(SystemExit):
            D.write_list(b, p, "a" * 64, core, str(out))


def run_core(k, monkeypatch, obs, pads=()):
    """run() on a fake database: a core without pads of its own"""
    class Box:
        def __init__(self, ly, b): self.ly, self.b = ly, b
        def getTechLayer(self): return type("L", (), dict(getName=lambda s: self.ly))()
        def xMin(self): return self.b[0]
        def yMin(self): return self.b[1]
        def xMax(self): return self.b[2]
        def yMax(self): return self.b[3]
    block = type("Block", (), dict(getObstructions=lambda s: [type("O", (), dict(getBBox=lambda s, x=x: x))() for x in [Box(ly, b) for ly in obs for b in obs[ly]]],
                                   getDefUnits=lambda s: 1000, getName=lambda s: "dsdv_eng_rr_e", getDieArea=lambda s: Box("", (0, 0, W, H))))()
    tech = type("Tech", (), dict(findLayer=lambda s, n: n))()
    db = type("Db", (), dict(getChip=lambda s: type("C", (), dict(getBlock=lambda s: block))(), getTech=lambda s: tech))()
    monkeypatch.setitem(sys.modules, "odb", type("odb", (), dict(dbDatabase=type("X", (), dict(create=staticmethod(lambda: db))), read_db=staticmethod(lambda *a: None))))
    monkeypatch.setitem(sys.modules, "odb_short_scan", type("S", (), dict(die_pads_of=staticmethod(lambda b: list(pads)))))
    seen = {}

    def fake(cmd, env, **kw):
        seen.update(env)
        D.run(env)
        return type("P", (), dict(returncode=0, stdout=""))()
    monkeypatch.setattr(D.subprocess, "run", fake)
    rc, line = D.gate(str(k), "x.odb", env={})
    return rc, line, json.loads((k / "die_pads_check.json").read_text()), seen


GOOD = {ly: [(5000, 6000, 5288, 6200), (410340, 2048, W, 2248), (199900, 199900, 200500, 200500)] for ly in ("M8", "M9")}


def test_the_gate_judges_a_core_by_the_parents_pads(tmp_path, monkeypatch):
    k = parent_kit(tmp_path)
    rc, line, r, _ = run_core(k, monkeypatch, GOOD)
    assert rc == 0 and "all 3 pads blocked on M8 M9" in line and "855.468,639.372 R0" in line and "aaaaaaaaaaaa" in line and r["pg_pads"] == 2
    rc, line, r, _ = run_core(k, monkeypatch, dict(GOOD, M9=GOOD["M9"][1:]))
    assert rc == 3 and "M9 1 of 3" in line and r["state"] == "not blocked"
    rc, line, r, _ = run_core(k, monkeypatch, GOOD, pads=[(9000, 9000, 9288, 9200, "pg", None, None)])        # a pad of its own is judged too
    assert rc == 3 and "M8 1 of 4" in line


def test_the_gate_refuses_without_a_list_and_with_one_that_does_not_fit(tmp_path, monkeypatch):
    k = parent_kit(tmp_path)
    (k / D.PARENT_LIST).write_text((k / D.PARENT_LIST).read_text() + "\n")
    rc, line, r, _ = run_core(k, monkeypatch, GOOD)
    assert rc == 3 and "not judged" in line and "has sha256" in line and r["state"] == "not judged"
    for f in (D.PARENT_LIST, D.PARENT):                                # list missing, then no declaration either
        (k / f).unlink()
        rc, line, r, env = run_core(k, monkeypatch, GOOD)
        assert rc == 3 and "not judged" in line
    assert "DPB_PARENT" not in env and "found 0 power sites and 0 clock / reset pads" in line


def test_a_kit_without_a_declaration_ignores_one_from_the_environment(tmp_path, monkeypatch):
    k = parent_kit(tmp_path)
    monkeypatch.setenv("DPB_PARENT", str(k / D.PARENT))
    other = tmp_path / "b"
    other.mkdir()
    assert "DPB_PARENT" not in run_core(Path(kit(other)), monkeypatch, GOOD)[3]
    assert run_core(k, monkeypatch, GOOD)[3]["DPB_PARENT"] == str(k / D.PARENT)


def test_a_broken_declaration_link_is_not_skipped(tmp_path, monkeypatch):
    k = Path(kit(tmp_path, name="s81p_x"))
    os.symlink("nowhere", k / D.PARENT)
    own = [(5000, 6000, 5288, 6200, "pg", None, None), (200000, 200000, 200400, 200400, "tap", None, None)]
    full = {ly: GOOD["M8"] for ly in D.LAYERS}
    assert run_core(k, monkeypatch, full, pads=own)[0] == 3
    (k / D.PARENT).unlink()
    assert run_core(k, monkeypatch, full, pads=own)[0] == 0


def test_the_list_belongs_to_the_gate_not_to_a_build_stage():
    sys.path.insert(0, str(HERE.parents[1] / "tools" / "autopilot"))
    import kit_resume
    assert {D.PARENT, D.PARENT_LIST, D.PARENT_ROW} <= set(kit_resume.GATE_ROOTS)
