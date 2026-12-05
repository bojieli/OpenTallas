"""FRAME-SHIFT: a row that moves a type's contents east inside its frame declares it; NORMALIZE compares in the shifted frame."""
import copy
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
