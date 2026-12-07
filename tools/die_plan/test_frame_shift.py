"""FRAME-SHIFT: a row that moves a type's contents east inside its frame declares it; NORMALIZE compares in the shifted frame."""
import copy
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame_shift as FS  # noqa: E402
import row_normalize as RN  # noqa: E402

NOHOOK = dict(resite=lambda b, t, r: None, base_count=lambda tn: 0, legal_for=lambda tn: (lambda x, y: True, []),
              retap=lambda b, r, ty: {}, landremap=lambda b, r, ty: ({}, {}))


def _plan():
    return {"partitions": [{"name": "pa", "type": "a", "origin_um": [0, 0]}], "ports": [], "lanes": [],
            "latency": {"lanes": {}}, "reset": {"in_sites": {"a": [8.0, 100.0]}},
            "partition_types": {"a": {
                "outline_um": [1000.0, 500.0],
                "buses": [{"name": "n", "face": "N", "window_um": [100.0, 200.0]}, {"name": "e", "face": "E", "window_um": [10.0, 20.0]}],
                "hard_cores": [{"inst": "c", "origin_um": [50.0, 60.0], "outline_um": [100.0, 100.0]}],
                "clock": {"taps": [{"name": "clk_t1", "xy": [300.0, 200.0]}], "keepouts_um": [[1.0, 2.0, 3.0, 4.0]]},
                "ft_slots": [{"name": "ft0", "in_face": "E", "out_face": "W", "regs_um": [[1000.0, 5.0], [400.0, 9.0]],
                              "bit_sites_um": [[[400.0, 9.0]]], "bit_site_cell_um": [1.4, 0.27]}]}}}


def _shifted(raw, dx):
    out = copy.deepcopy(raw)
    FS.shift_type(out["partition_types"]["a"], dx, 2 * dx)
    out["reset"]["in_sites"]["a"][0] += dx
    out[FS.KEY] = {"a": [dx, 2 * dx]}
    return out


def test_shift_moves_contents_not_sizes():
    t = _shifted(_plan(), 100.0)["partition_types"]["a"]
    assert t["outline_um"] == [1200.0, 500.0]
    assert t["hard_cores"][0]["origin_um"] == [150.0, 60.0] and t["hard_cores"][0]["outline_um"] == [100.0, 100.0]
    assert t["clock"]["taps"][0]["xy"] == [400.0, 200.0] and t["clock"]["keepouts_um"] == [[101.0, 2.0, 103.0, 4.0]]
    assert t["ft_slots"][0]["regs_um"] == [[1100.0, 5.0], [500.0, 9.0]] and t["ft_slots"][0]["bit_site_cell_um"] == [1.4, 0.27]
    assert t["buses"][0]["window_um"] == [200.0, 300.0] and t["buses"][1]["window_um"] == [10.0, 20.0]


def test_base_is_shifted_by_the_declaration_only():
    base, raw = _plan(), _shifted(_plan(), 100.0)
    sb = FS.shifted_base(base, raw)
    assert sb["partition_types"]["a"] == raw["partition_types"]["a"] and sb["reset"]["in_sites"]["a"] == [108.0, 100.0]
    assert base["partition_types"]["a"]["outline_um"] == [1000.0, 500.0]      # the base itself is never edited
    assert FS.shifted_base(base, base) is base                                  # nothing declared: identity
    assert FS.shifted_base(raw, raw) is raw                                     # base already carries it: no second shift


def test_normalize_sees_only_real_changes():
    base, raw = _plan(), _shifted(_plan(), 100.0)
    rep = RN.normalize_plan(base, copy.deepcopy(raw), hooks=NOHOOK)
    assert rep["touched_types"] == []                       # without frame_base this is ["a"]: every tap would read as moved
    raw["partition_types"]["a"]["ft_slots"][0]["regs_um"].append([700.0, 9.0])
    assert RN.normalize_plan(base, raw, hooks=NOHOOK)["touched_types"] == ["a"]


def test_identity_remap_reads_old_identity_in_the_unshifted_frame():
    """a widened type re-solves its relay tree, so the shifted base no longer holds the bound relay; the identity is read on the
    unshifted base, moved by dx, and the nearest same-depth same-kind NEW relay takes the reference (fails without the frame branch)"""
    import landing_remap as LR

    def mk():
        br = {"name": "b", "base": "rst_rl_7", "stages": [{"original": "rst_rl_9"}]}
        return {"partition_types": {"T": {"outline_um": [1000.0, 500.0], "clock": {"landing_raw_branches": [br]}}}}
    base, raw = mk(), mk()
    raw[FS.KEY] = {"T": [100.0, 200.0]}
    sb = FS.shifted_base(base, raw)
    OLD0 = {"rst_rl_7": (3, (500.0, 100.0), "wire"), "rst_rl_9": (4, (600.0, 100.0), "wire")}       # bound tree, old frame
    SHIFTED_REBUILD = {"rst_rl_7": (3, (123.0, 9.0), "wire")}                                       # rebuilt on the wider outline: unrelated
    NEW = {"rst_rl_7": (3, (123.0, 9.0), "wire"), "rst_rl_11": (4, (702.0, 100.0), "wire"), "rst_rl_12": (4, (900.0, 400.0), "wire"),
           "rst_rl_13": (3, (601.0, 100.0), "wire")}
    new = mk()

    def ident(r, tn):
        return OLD0 if r is base else NEW if r is new else SHIFTED_REBUILD
    rec = LR.identity_remap(sb, new, ["T"], ident, tol_um=50.0)
    assert [(r["old"], r["new"]) for r in rec] == [("rst_rl_9", "rst_rl_11"), ("rst_rl_7", "rst_rl_13")] or \
        sorted((r["old"], r["new"]) for r in rec) == [("rst_rl_7", "rst_rl_13"), ("rst_rl_9", "rst_rl_11")]
    plain = mk()
    assert FS.origin_of(base) is None and LR._frame_dx(plain, "T") == 0.0


def test_cland_copy_chain_follows_a_deeper_predecessor_only_for_frame_shifted_types(monkeypatch):
    monkeypatch.setenv("OT_STAGE", "2")      # the stock (stage >= 2) refusals; stage 1 = CX_REANCHOR advisory (test_widen_bind.py)
    """a widened type re-solves a deeper reset tree: the chain keeps its predecessor and moves by the +1 depth (frame_shift_um types);
    the stock rule (same depth required) still refuses it"""
    import street_rule as SR

    def old():
        pred = dict(name="u_rst_n_t130", q="rst_n_t130", d="root", depth=10, kind="tap", xy=[1042.2, 523.8])
        cx = [dict(name="u_rst_cx_0", q="rst_cx_0", d="rst_n_t130", depth=11, kind="cland_copy", base_node="rst_n_t130", xy=[697.5, 531.4]),
              dict(name="u_rst_cx_1", q="rst_cx_1", d="rst_cx_0", depth=12, kind="cland_copy", base_node="rst_n_t130", xy=[352.8, 531.4])]
        return dict(relays=[pred] + cx)

    def new():       # the same tap node, one level deeper, 315 um from the chain head; the nearest depth-10 relay is far
        return dict(relays=[dict(name="u_rst_n_t130", q="rst_n_t130", d="root", depth=11, kind="tap", xy=[750.6, 793.8]),
                            dict(name="u_rst_n_t9", q="rst_n_t9", d="root", depth=10, kind="tap", xy=[1500.0, 1400.0])])
    with pytest.raises(ValueError, match="moved in the re-solved tree"):
        SR._carry_cland_copies(old(), new(), info=[])
    nt, info = new(), []
    SR._carry_cland_copies(old(), nt, info=info, follow_depth=True)
    cp = {r["q"]: r for r in nt["relays"] if r.get("kind") == "cland_copy"}
    assert [(cp[q]["d"], cp[q]["depth"], cp[q]["xy"]) for q in ("rst_cx_0", "rst_cx_1")] == \
        [("rst_n_t130", 12, [697.5, 531.4]), ("rst_cx_0", 13, [352.8, 531.4])]
    assert info and info[0]["depth_delta"] == 1 and info[0]["new_pred"] == "rst_n_t130"
    same = new()
    same["relays"][0]["depth"] = 10                      # nothing moved in depth: no delta even with follow_depth
    SR._carry_cland_copies(old(), same, info=[], follow_depth=True)
    assert [r["depth"] for r in same["relays"] if r.get("kind") == "cland_copy"] == [11, 12]


def test_follow_depth_mutants_are_killed(monkeypatch):
    monkeypatch.setenv("OT_STAGE", "2")      # the stock refusals; stage 1 = CX_REANCHOR advisory (test_widen_bind.py)
    import inspect
    import street_rule as SR
    src = inspect.getsource(SR._carry_cland_copies)

    def run(fn, far=False):
        pred = dict(name="u_p", q="rst_n_t130", d="root", depth=10, kind="tap", xy=[1042.2, 523.8])
        cx = [dict(name="u_c0", q="rst_cx_0", d="rst_n_t130", depth=11, kind="cland_copy", base_node="rst_n_t130", xy=[697.5, 531.4]),
              dict(name="u_c1", q="rst_cx_1", d="rst_cx_0", depth=12, kind="cland_copy", base_node="rst_n_t130", xy=[352.8, 531.4])]
        nt = dict(relays=[dict(name="u_n", q="rst_n_t130", d="root", depth=11, kind="tap", xy=[1500.0, 1400.0] if far else [750.6, 793.8])])
        try:
            fn(dict(relays=[pred] + cx), nt, info=[], follow_depth=True)
        except ValueError as e:
            return ("err", str(e)[:80])
        return [(r["q"], r["d"], r["depth"]) for r in nt["relays"] if r.get("kind") == "cland_copy"]
    good = (run(SR._carry_cland_copies), run(SR._carry_cland_copies, True))
    assert good[1][0] == "err"
    assert good[0] == [("rst_cx_0", "rst_n_t130", 12), ("rst_cx_1", "rst_cx_0", 13)]
    for name, (a, b) in {
        "delta not applied": ('c["depth"] = int(c["depth"]) + dl', "pass"),
        "chain tail keeps old depth": ('dl = dshift.get(r.get("q")) or dshift.get(r.get("d")) or 0', 'dl = dshift.get(r.get("q")) or 0'),
        "reach ignored": ("<= reach_um + 1e-9:\n            return p", "<= 1e9:\n            return p"),
        "follow off": ("if not ok and follow_depth and", "if not ok and False and"),
    }.items():
        assert src.count(a) == 1, name
        ns = dict(SR.__dict__)
        exec(src.replace(a, b, 1), ns)
        assert (run(ns["_carry_cland_copies"]), run(ns["_carry_cland_copies"], True)) != good, "mutant survived: " + name


def _shallower_case():
    """the widened type re-solves a SHALLOWER tree (tap depth 5 -> 4, KV kv3_hgi_v3 rst_rl_276: 0 relays at depth 10, the successor at 9)"""
    def mk():
        br = {"name": "b", "base": "rst_rl_7", "stages": [{"original": "rst_rl_9"}]}
        return {"partition_types": {"T": {"outline_um": [1000.0, 500.0], "clock": {"landing_raw_branches": [br]}}}}
    base, raw = mk(), mk()
    raw[FS.KEY] = {"T": [100.0, 200.0]}
    OLD0 = {"rst_rl_7": (3, (500.0, 100.0), "wire"), "rst_rl_9": (4, (600.0, 100.0), "wire"), "rst_rl_t": (5, (700.0, 100.0), "tap")}
    NEW = {"rst_rl_7": (3, (123.0, 9.0), "wire"), "rst_rl_21": (2, (602.0, 100.0), "wire"), "rst_rl_22": (3, (702.0, 110.0), "wire"),
           "rst_rl_23": (3, (702.0, 400.0), "wire"), "rst_rl_t": (4, (800.0, 100.0), "tap")}
    return base, raw, OLD0, NEW


def test_identity_remap_frame_branch_follows_a_shallower_resolved_tree():
    """fails without the depth-delta from the tree depths: delta 0..+3 only, so no relay of old depth+0 / kind wire is found"""
    import landing_remap as LR
    base, raw, OLD0, NEW = _shallower_case()
    sb = FS.shifted_base(base, raw)
    new = copy.deepcopy(base)
    rec = LR.identity_remap(sb, new, ["T"], lambda r, tn: OLD0 if r is base else NEW, tol_um=50.0)
    assert sorted((r["old"], r["new"]) for r in rec) == [("rst_rl_7", "rst_rl_21"), ("rst_rl_9", "rst_rl_22")]
    # tolerance still binds: nothing within 5 um -> the reference is refused, not guessed
    import pytest
    with pytest.raises(LR.RemapError):
        LR.identity_remap(sb, copy.deepcopy(base), ["T"], lambda r, tn: OLD0 if r is base else NEW, tol_um=5.0)
    assert LR.frame_depth_delta(OLD0, NEW) == -1


def test_pre_landremap_judges_the_shifted_frame(tmp_path):
    """plan_gate_pre.check_landremap: a frame_shift_um type whose stale reference has a shifted-frame successor is FAIL LANDREMAP
    (landing_remap fixes it), never LANDREMAP-NOREMAP; an unplaceable one (far beyond tol) stays NOREMAP"""
    import json
    import plan_gate_pre as G

    def typ(cy, with_shift):
        t = {"outline_um": [1000.0, 500.0],
             "hard_cores": [{"inst": "c", "origin_um": [100.0, cy], "outline_um": [50.0, 40.0]}],
             "clock": {"landing_raw_branches": [{"base": "rst_rl_7", "stages": [{"raw_reset": "rst_rl_7"}]}]}}
        return t
    base = {"partition_types": {"T": typ(500.0, False)}}
    new = {"partition_types": {"T": typ(700.0, True)}, FS.KEY: {"T": [100.0, 200.0]}}
    b, n = tmp_path / "base.json", tmp_path / "new.json"
    b.write_text(json.dumps(base)); n.write_text(json.dumps(new))
    OLD = {"rst_rl_7": (3, (500.0, 100.0), "wire"), "rst_rl_t": (5, (700.0, 100.0), "tap")}
    NEW = {"rst_rl_21": (2, (602.0, 100.0), "wire"), "rst_rl_t": (4, (800.0, 100.0), "tap")}
    f = G.check_landremap(str(n), str(b), tree_fn=lambda r, p, tn: OLD if "base" in p else NEW)
    assert any(x.startswith("FAIL LANDREMAP T:") for x in f) and not any("NOREMAP" in x for x in f), f
    G._frame_placeable.__defaults__[0].clear()
    FAR = {"rst_rl_21": (2, (990.0, 490.0), "wire"), "rst_rl_t": (4, (800.0, 100.0), "tap")}
    f = G.check_landremap(str(n), str(b), tree_fn=lambda r, p, tn: OLD if "base" in p else FAR)
    assert any("FAIL LANDREMAP-NOREMAP T" in x for x in f), f


def test_top_level_relay_sites_move_with_the_contents():
    t = {"outline_um": [100.0, 50.0], "relay_sites": {"a.q": [30.0, 5.0]}, "hard_cores": [{"origin_um": [20.0, 1.0], "outline_um": [5.0, 5.0]}]}
    FS.shift_type(t, 12.0, 20.0)
    assert t["relay_sites"] == {"a.q": [42.0, 5.0]} and t["hard_cores"][0]["origin_um"] == [32.0, 1.0] and t["outline_um"] == [120.0, 50.0]


# ---- CUTS form (KV-DIEPLAN-N 12-06): frame_shift_um {type: [dx, dw, [[x_cut, gap], ...]]} = full-height x gaps between cores ----
def _cut_plan():
    """type a: two cores (50-150 and 650-750) with a street between them; a tap and a relay site in the east core region"""
    return {"partitions": [{"name": "pa", "type": "a", "origin_um": [0, 0]}], "ports": [], "lanes": [],
            "latency": {"lanes": {}}, "reset": {"in_sites": {"a": [8.0, 100.0]}},
            "partition_types": {"a": {
                "outline_um": [1000.0, 500.0],
                "buses": [{"name": "n", "face": "N", "window_um": [700.0, 800.0]}, {"name": "e", "face": "E", "window_um": [10.0, 20.0]}],
                "hard_cores": [{"inst": "c0", "origin_um": [50.0, 60.0], "outline_um": [100.0, 100.0]},
                               {"inst": "c1", "origin_um": [650.0, 60.0], "outline_um": [100.0, 100.0]}],
                "relay_sites": {"r.q": [900.0, 5.0]},
                "clock": {"taps": [{"name": "clk_t1", "xy": [300.0, 200.0]}, {"name": "clk_t2", "xy": [700.0, 200.0]}],
                          "keepouts_um": [[1.0, 2.0, 3.0, 4.0]]},
                "ft_slots": [{"name": "ft0", "in_face": "E", "out_face": "N", "in_window_um": [10.0, 20.0], "out_window_um": [660.0, 740.0],
                              "regs_um": [[1000.0, 5.0], [400.0, 9.0], [100.0, 9.0]]}]}}}


def _cut_shifted(raw, dx, cuts):
    out = copy.deepcopy(raw)
    gap = sum(g for _, g in cuts)
    FS.shift_type(out["partition_types"]["a"], dx, 2 * dx + gap, cuts=cuts)
    out["reset"]["in_sites"]["a"][0] = FS.cut_fn(cuts)(out["reset"]["in_sites"]["a"][0] + dx)
    out[FS.KEY] = {"a": [dx, 2 * dx + gap, cuts]}
    return out


def test_cuts_open_a_street_cores_stay_rigid():
    cuts = [[400.0, 300.0]]
    t = _cut_shifted(_cut_plan(), 100.0, cuts)["partition_types"]["a"]
    assert t["outline_um"] == [1500.0, 500.0]                                   # 1000 + 2 * 100 + 300
    c0, c1 = t["hard_cores"]
    assert c0["origin_um"] == [150.0, 60.0] and c1["origin_um"] == [1050.0, 60.0]   # west core +dx, east core +dx + gap
    assert c0["outline_um"] == c1["outline_um"] == [100.0, 100.0]                    # no core is cut or resized
    assert [q["xy"] for q in t["clock"]["taps"]] == [[700.0, 200.0], [1100.0, 200.0]]   # 300 + 100 = 400 < cut: no gap; 700 + 100 = 800 >= cut: +300
    assert t["relay_sites"] == {"r.q": [1300.0, 5.0]} and t["ft_slots"][0]["regs_um"] == [[1400.0, 5.0], [800.0, 9.0], [200.0, 9.0]]
    assert t["buses"][0]["window_um"] == [1100.0, 1200.0] and t["buses"][1]["window_um"] == [10.0, 20.0]
    assert t["ft_slots"][0]["out_window_um"] == [1060.0, 1140.0]


def test_cuts_shifted_base_equals_the_row_output_and_normalize_sees_no_move():
    base = _cut_plan()
    raw = _cut_shifted(base, 100.0, [[400.0, 300.0]])
    sb = FS.shifted_base(base, raw)
    assert sb["partition_types"]["a"] == raw["partition_types"]["a"] and sb["reset"]["in_sites"]["a"] == [108.0, 100.0]
    assert FS.shifted_base(raw, raw) is raw
    rep = RN.normalize_plan(base, copy.deepcopy(raw), hooks=NOHOOK)
    assert rep["touched_types"] == []
    # a uniform declaration of the same plan (the OLD tool behaviour, cuts dropped) reads every tap east of the cut as moved
    old = copy.deepcopy(raw)
    old[FS.KEY] = {"a": [100.0, 500.0]}
    assert RN.normalize_plan(base, old, hooks=NOHOOK)["touched_types"] == ["a"]


def test_cuts_second_cut_row_is_refused_and_two_element_form_is_unchanged():
    base = _cut_plan()
    raw = _cut_shifted(base, 100.0, [[400.0, 300.0]])
    with pytest.raises(ValueError, match="cuts"):
        FS.shifted_base(raw, _cut_shifted(raw, 0.0, [[400.0, 60.0]]) | {FS.KEY: {"a": [100.0, 560.0, [[400.0, 60.0]]]}})
    assert FS.decl_cuts([100.0, 200.0]) == [] and FS.point_fn([100.0, 200.0])(5.0) == 105.0


def test_cuts_frame_ident_moves_identities_across_the_cut_not_by_dx_alone():
    """the 207.7 um > tol 200 failure: a relay east of the cut moved by dx only sits `gap` um from its successor"""
    import landing_remap as LR
    base = _cut_plan()
    raw = _cut_shifted(base, 100.0, [[400.0, 300.0]])
    sb = FS.shifted_base(base, raw)
    fo = FS.origin_of(sb)
    tb0 = {"rst_a": (3, (700.0, 100.0), "wire"), "rst_b": (3, (200.0, 100.0), "wire"), "rst_e": (5, (1000.0, 50.0), "tap")}
    got = LR.frame_ident(tb0, fo, "a", 100.0)
    assert got["rst_a"][1] == (1100.0, 100.0) and got["rst_b"][1] == (300.0, 100.0)    # 700 + 100 + 300 ; 200 + 100 (< cut)
    assert got["rst_e"][1] == (1500.0, 50.0)                                            # east face: x + dw (500)
    NEW = {"n1": (3, (1100.0, 100.0), "wire"), "n2": (3, (300.0, 100.0), "wire")}
    assert LR.frame_successor(got["rst_a"], NEW, [0], tol_um=200.0) == "n1"
    uniform = {n: (d, (xy[0] + 100.0, xy[1]), k) for n, (d, xy, k) in tb0.items()}
    assert LR.frame_successor(uniform["rst_a"], NEW, [0], tol_um=200.0) is None         # 300 um off: refused without the cuts


def test_cuts_rekey_point_map_and_schema():
    import schema as S
    f = FS.point_fn([100.0, 500.0, [[400.0, 300.0]]])
    assert (f(100.0), f(299.0), f(300.0), f(900.0)) == (200.0, 399.0, 700.0, 1300.0)
    bad = {"frame_shift_um": {"a": [1.0, 2.0, [[3.0, 4.0]]]}}
    ok = S.validate(bad) if hasattr(S, "validate") else []
    assert not [e for e in ok if "frame_shift_um" in str(e)]
    assert [e for e in S.validate({"frame_shift_um": {"a": [1.0, 2.0, [], 4]}}) if "frame_shift_um" in str(e)]


def test_cuts_mutants_are_killed():
    import inspect
    src = inspect.getsource(FS)
    muts = {"gap ignored": ("sum(g for c, g in cs if c <= y + 1e-9)", "0.0"),
            "cut after the point": ("if c <= y + 1e-9", "if c > y + 1e-9"),
            "decl cuts dropped": ("d.append(decl_cuts(v))", "pass"),
            "dw not reduced": ("shift_type(t, dx, dw - gap, stat)", "shift_type(t, dx, dw, stat)"),
            "windows not mapped": ('b["window_um"] = [f(b["window_um"][0]), f(b["window_um"][1])]', "pass")}
    def run(mod):
        base = _cut_plan()
        raw = copy.deepcopy(base)
        cuts = [[400.0, 300.0]]
        mod.shift_type(raw["partition_types"]["a"], 100.0, 500.0, cuts=cuts)
        raw[mod.KEY] = {"a": [100.0, 500.0, cuts]}
        sb = mod.shifted_base(base, raw)
        return (raw["partition_types"]["a"]["outline_um"], raw["partition_types"]["a"]["hard_cores"][1]["origin_um"],
                raw["partition_types"]["a"]["buses"][0]["window_um"], sb["partition_types"]["a"] == raw["partition_types"]["a"])
    import types
    good = run(FS)
    assert good == ([1500.0, 500.0], [1050.0, 60.0], [1100.0, 1200.0], True)
    for name, (a, b) in muts.items():
        assert src.count(a) == 1, name
        m = types.ModuleType("fs_mut"); m.__dict__["__name__"] = "fs_mut"
        exec(src.replace(a, b, 1), m.__dict__)
        try:
            r = run(m)
        except Exception:
            continue
        assert r != good, "mutant survived: " + name


def test_cut_shifted_base_renames_grid_taps_like_the_row_and_uniform_declaration_is_unchanged(monkeypatch):
    """CUTS form: a wider outline regenerates the tap grid, so the base seen in the declared frame gets the row's grid-tap renames
    (rigid_refloor.tap_renames + _rename); a uniform [dx, dw] declaration keeps the old behaviour (no rename call at all)"""
    import re
    import types
    calls = []
    fake = types.ModuleType("rigid_refloor")
    fake.TAP_REF_RE = re.compile(r"clk_t\d+")
    fake.tap_renames = lambda old_types, new_types, raw, tn, off: (calls.append((tn, tuple(off))) or {"clk_t5": "clk_t7"})
    fake._rename = lambda t, fn: {k: (fn(v) if isinstance(v, str) else v) for k, v in t.items()} | {"clock": {**t["clock"], "added_taps": [dict(a, name=fn(a["name"])) for a in t["clock"]["added_taps"]]}}
    monkeypatch.setitem(sys.modules, "rigid_refloor", fake)
    monkeypatch.setattr(FS, "relegalize_density_added", lambda full, tn, path=None: [])     # the tap grid itself is not under test here

    def plan():
        p = _cut_plan()
        p["partition_types"]["a"]["clock"] = {"tap_mode": "grid+explicit", "taps": [], "added_taps": [{"name": "clk_t5", "xy": [300.0, 200.0]}]}
        return p
    base = plan()
    raw = copy.deepcopy(base)
    raw[FS.KEY] = {"a": [100.0, 500.0, [[400.0, 300.0]]]}
    sb = FS.shifted_base(base, raw)
    assert calls == [("a", (100.0, 0.0))]
    assert [a["name"] for a in sb["partition_types"]["a"]["clock"]["added_taps"]] == ["clk_t7"]
    assert [a["name"] for a in base["partition_types"]["a"]["clock"]["added_taps"]] == ["clk_t5"]      # the base itself is never edited
    calls.clear()
    uni = copy.deepcopy(base)
    uni[FS.KEY] = {"a": [100.0, 200.0]}
    sb2 = FS.shifted_base(base, uni)
    assert calls == [] and [a["name"] for a in sb2["partition_types"]["a"]["clock"]["added_taps"]] == ["clk_t5"]



def test_uniform_base_reuses_the_candidates_explicit_tap_keys(monkeypatch):
    import rigid_refloor as R

    monkeypatch.setattr(FS, "relegalize_density_added", lambda *args: [])
    base = _cut_plan()
    clock = {
        "tap_mode": "grid+explicit",
        "taps": [],
        "added_taps": [
            {"name": "clk_t5", "xy": [300.0, 200.0]},
            {"name": "clk_t6", "xy": [350.0, 220.0]},
        ],
    }
    base["partition_types"]["a"]["clock"] = clock
    base["partition_types"]["a"]["tap_ref"] = "clk_t5"
    raw = copy.deepcopy(base)
    raw[FS.KEY] = {"a": [100.0, 200.0]}
    candidate = raw["partition_types"]["a"]
    FS.shift_type(candidate, 100.0, 200.0)
    monkeypatch.setattr(R, "tap_renames", lambda *args: {"clk_t5": "clk_t7", "clk_t6": "clk_t8"})
    candidate["clock"]["added_taps"][0]["name"] = "clk_t7"
    candidate["clock"]["added_taps"][1]["name"] = "clk_t8"

    shifted = FS.shifted_base(base, raw)["partition_types"]["a"]
    assert shifted["clock"]["added_taps"] == candidate["clock"]["added_taps"]
    assert shifted["tap_ref"] == "clk_t7"
    assert base["partition_types"]["a"]["tap_ref"] == "clk_t5"

    candidate["clock"]["added_taps"][1]["name"] = "clk_custom"
    shifted = FS.shifted_base(base, raw)["partition_types"]["a"]
    assert shifted["tap_ref"] == "clk_t5"
