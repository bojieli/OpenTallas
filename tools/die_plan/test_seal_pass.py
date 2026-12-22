"""seal_pass.py (S81-SVC-PLAN 12-22): die rows rigid_refloor does not write -- seal rings / corner keepouts / outline (rows) and
die.io + die.pg.domains rows of moved host partitions (phy).  Every guard has a test that goes red when the guard is broken
(the mutation log is in the PR)."""
import copy
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

import seal_pass as SP

HERE = Path(__file__).resolve().parent
D = 604.8
W0, H0 = 2000.0, 1000.0


def _plan():
    """two PHY rows: lkE (east, moves with the cut) and lkW (west, stays); a domain per row with the full set of die-frame keys"""
    dom_e = {"name": "phy_E", "io": ["io_E"], "nets": ["VDDPHY", "VSS"], "rect_um": [1000, 0, 1300, 50],
             "phy_macro_um": [1050, 5, 1250, 45], "esd_um": [[1000, 0, 1010, 10]], "core_strip_um": [[1000, 50, 1300, 60]],
             "bumps": {"rect_um": [1020, 10, 1280, 40], "pitch_um": 45.0, "origin_um": [1030.0, 12.0], "counts": [5, 1],
                       "exclude_um": [[1115, 10, 1125, 20]]},
             "core_band_bumps": {"origin_um": [1000.0, 50.0], "counts": [7, 2], "pitch_um": 45.0,
                                 "rects_um": [[1000, 50, 1300, 55]], "exclude_um": [[1130, 50, 1140, 55]]},
             "grid": [{"layer": "M9", "width_um": 1.0, "pitch_um": 8.64, "offset_um": 2.0}]}
    dom_w = {"name": "phy_W", "io": ["io_W"], "nets": ["VDDPHY", "VSS"], "rect_um": [100, 0, 400, 50],
             "bumps": {"rect_um": [120, 10, 380, 40], "pitch_um": 45.0},
             "core_band_bumps": {"origin_um": [100.0, 50.0], "counts": [7, 2], "pitch_um": 45.0, "rects_um": [[100, 50, 400, 55]]},
             "grid": [{"layer": "M9", "width_um": 1.0, "pitch_um": 8.64, "offset_um": 2.0}]}
    io_e = {"name": "io_E", "kind": "phy_macro", "part": "lkE", "rect_um": [1000, 0, 1300, 50], "sites": 4,
            "bump_exclude_um": [[1020, 10, 1030, 20]]}
    io_w = {"name": "io_W", "kind": "phy_macro", "part": "lkW", "rect_um": [100, 0, 400, 50], "sites": 4}
    ring = lambda r, **k: dict(reason="seal ring", rect_um=r, **k)  # noqa: E731
    return {"partition_types": {"tE": {"outline_um": [400, 100]}, "tW": {"outline_um": [400, 100]}, "tM": {"outline_um": [300, 100]}},
            "partitions": [{"name": "lkE", "type": "tE", "origin_um": [900, 0]}, {"name": "lkW", "type": "tW", "origin_um": [50, 0]},
                           {"name": "mid", "type": "tM", "origin_um": [500, 0]}],
            "die": {"name": "t", "reach_um": 405.0, "grid_um": 8.64, "outline_um": [W0, H0], "io": [io_e, io_w], "pg": {"domains": [dom_e, dom_w]},
                    "channels": [ring([W0 - 103.68, 0, W0, H0 - 103.68]), ring([0, 0, 103.68, H0 - 103.68]),
                                 ring([0, H0 - 103.68, W0, H0]), ring([0, 0, W0, 103.68]),
                                 {"reason": "die-corner PHY keepout", "rect_um": [W0 - 300, 0, W0 - 200, 100]},
                                 {"reason": "die-corner HBM keepout", "rect_um": [0, 0, 100, 100]},
                                 {"reason": "gap between mid and lkE", "rect_um": [800, 0, 900, 100]}]},
            "reset": {"keep_outs": {"tE": [1, 2]}}, "lanes": [], "ports": []}


def _cut(base, dx=D, dy=0.0, part="lkE", grow=True):
    """what rigid_refloor gives: the east partition moved, the die grown, no die rows touched"""
    n = copy.deepcopy(base)
    for q in n["partitions"]:
        if q["name"] == part:
            q["origin_um"] = [q["origin_um"][0] + dx, q["origin_um"][1] + dy]
    if grow:
        n["die"]["outline_um"] = [W0 + dx, H0 + dy]
    return n


def _paths(a, b, p=""):
    """every differing leaf path between two JSON values (list length change = the list path)"""
    if type(a) is not type(b):
        return [p]
    if isinstance(a, dict):
        out = []
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append(p + "/" + k)
            else:
                out += _paths(a[k], b[k], p + "/" + k)
        return out
    if isinstance(a, list):
        if len(a) != len(b):
            return [p]
        out = []
        for i, (x, y) in enumerate(zip(a, b)):
            out += _paths(x, y, "%s[%d]" % (p, i))
        return out
    return [] if a == b else [p]


def _phy(new, base):
    return SP.seal_phy(new, base)


def _sites(dom, key="core_band_bumps"):
    return SP.domain_lattices(dom)[key]


# ---- phy: the shift ----------------------------------------------------------------------------------------------

def test_east_rows_shift_west_rows_stay_and_only_intended_keys_change():
    base = _plan()
    new = _cut(base)
    rc, out, rep = _phy(new, base)
    assert rc == 0, rep
    e = out["die"]["io"][0]
    assert e["rect_um"] == [1604.8, 0, 1904.8, 50] and e["bump_exclude_um"] == [[1624.8, 10, 1634.8, 20]]
    d = out["die"]["pg"]["domains"][0]
    assert d["rect_um"] == [1604.8, 0, 1904.8, 50] and d["phy_macro_um"] == [1654.8, 5, 1854.8, 45]
    assert d["esd_um"] == [[1604.8, 0, 1614.8, 10]] and d["core_strip_um"] == [[1604.8, 50, 1904.8, 60]]
    assert d["bumps"]["rect_um"] == [1624.8, 10, 1884.8, 40] and d["bumps"]["exclude_um"] == [[1719.8, 10, 1729.8, 20]]
    assert d["core_band_bumps"]["rects_um"] == [[1604.8, 50, 1904.8, 55]]
    assert d["core_band_bumps"]["exclude_um"] == [[1734.8, 50, 1744.8, 55]]
    # west rows untouched, byte for byte
    assert out["die"]["io"][1] == base["die"]["io"][1] and out["die"]["pg"]["domains"][1] == base["die"]["pg"]["domains"][1]
    # JSON diff: exactly the shifted keys, nothing else (no key added / removed / reordered)
    want = {"/die/io[0]/rect_um[0]", "/die/io[0]/rect_um[2]", "/die/io[0]/bump_exclude_um[0][0]", "/die/io[0]/bump_exclude_um[0][2]"}
    got = set(_paths(new, out))
    assert want <= got
    allowed = ("/die/io[0]/rect_um", "/die/io[0]/bump_exclude_um", "/die/pg/domains[0]/")
    assert all(g.startswith(allowed) for g in got), sorted(got)
    assert not any(k.endswith(("/grid", "pitch_um", "counts", "nets", "name", "io")) for k in got)
    assert list(out["die"]["pg"]["domains"][0]) == list(new["die"]["pg"]["domains"][0])
    assert {k: v for k, v in out.items() if k != "die"} == {k: v for k, v in new.items() if k != "die"}
    assert {k: v for k, v in out["die"].items() if k not in ("io", "pg")} == {k: v for k, v in new["die"].items() if k not in ("io", "pg")}


def test_lattice_origins_shift_and_site_count_is_equal():
    base = _plan()
    new = _cut(base)
    rc, out, rep = _phy(new, base)
    assert rc == 0
    d0, d1 = base["die"]["pg"]["domains"][0], out["die"]["pg"]["domains"][0]
    assert d1["core_band_bumps"]["origin_um"] == [1604.8, 50.0]
    assert d1["bumps"]["origin_um"] == [1634.8, 12.0]
    assert d1["core_band_bumps"]["counts"] == d0["core_band_bumps"]["counts"]
    assert _sites(d0) == _sites(d1) == 6 and _sites(d0, "bumps") == _sites(d1, "bumps") == 4
    assert rep["core_band_sites"]["phy_E"] == {"before": {"core_band_bumps": 6, "bumps": 4}, "after": {"core_band_bumps": 6, "bumps": 4}}
    # the F1 defect: rects moved, origin left behind -> sites lost.  Prove the counter sees it.
    bad = copy.deepcopy(out)
    bad["die"]["pg"]["domains"][0]["core_band_bumps"]["origin_um"] = [1000.0, 50.0]
    assert _sites(bad["die"]["pg"]["domains"][0]) != 6


def test_y_shift_is_supported():
    base = _plan()
    for e in base["die"]["io"]:
        pass
    new = _cut(base, dx=0.0, dy=86.4, grow=True)
    # the host moves up; the base rows sit inside the host in y only if the host rect covers them: raise the host type
    base2 = _plan()
    base2["partition_types"]["tE"]["outline_um"] = [400, 100]
    new2 = _cut(base2, dx=0.0, dy=86.4)
    rc, out, rep = _phy(new2, base2)
    assert rc == 0, rep
    assert out["die"]["io"][0]["rect_um"] == [1000, 86.4, 1300, 136.4]
    assert out["die"]["pg"]["domains"][0]["core_band_bumps"]["origin_um"] == [1000.0, 136.4]
    assert out["die"]["pg"]["domains"][0]["core_band_bumps"]["rects_um"] == [[1000, 136.4, 1300, 141.4]]
    assert out["die"]["io"][1] == base2["die"]["io"][1]
    assert new  # (y-only cut without growth room is judged by the containment guard below)


def test_dry_run_returns_report_and_cli_writes_nothing(tmp_path):
    base = _plan()
    new = _cut(base)
    (tmp_path / "b.json").write_text(json.dumps(base))
    (tmp_path / "i.json").write_text(json.dumps(new))
    r = subprocess.run([sys.executable, "-I", str(HERE / "seal_pass.py"), "phy", str(tmp_path / "i.json"), str(tmp_path / "b.json"),
                        str(tmp_path / "o.json"), "--dry", "--report", str(tmp_path / "r.json")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert not (tmp_path / "o.json").exists()
    assert json.loads((tmp_path / "r.json").read_text())["moved_io"][0]["io"] == "io_E"
    r = subprocess.run([sys.executable, "-I", str(HERE / "seal_pass.py"), "phy", str(tmp_path / "i.json"), str(tmp_path / "b.json"),
                        str(tmp_path / "o.json")], capture_output=True, text=True)
    assert r.returncode == 0 and (tmp_path / "o.json").exists()
    first = (tmp_path / "o.json").read_bytes()
    # an existing output is never silently replaced
    r = subprocess.run([sys.executable, "-I", str(HERE / "seal_pass.py"), "phy", str(tmp_path / "i.json"), str(tmp_path / "b.json"),
                        str(tmp_path / "o.json")], capture_output=True, text=True)
    assert r.returncode == 3 and (tmp_path / "o.json").read_bytes() == first
    r = subprocess.run([sys.executable, "-I", str(HERE / "seal_pass.py"), "phy", str(tmp_path / "i.json"), str(tmp_path / "b.json"),
                        str(tmp_path / "o.json"), "--overwrite"], capture_output=True, text=True)
    assert r.returncode == 0 and (tmp_path / "o.json").read_bytes() == first          # deterministic


def test_idempotent_and_no_move_no_change():
    base = _plan()
    new = _cut(base)
    rc, out, _ = _phy(new, base)
    rc2, out2, rep2 = _phy(out, out)                      # base = its own output: nothing moves
    assert rc2 == 0 and out2 == out and not rep2["moved_io"] and not rep2["moved_domains"]
    rc3, out3, rep3 = _phy(copy.deepcopy(base), base)
    assert rc3 == 0 and out3 == base and rep3["untouched"]
    a = json.dumps(_phy(new, base)[1])
    assert a == json.dumps(_phy(new, base)[1])           # deterministic


# ---- phy: guards -------------------------------------------------------------------------------------------------

def test_double_shift_refused_io_guard_alone():
    base = _plan()
    rc, out, _ = _phy(_cut(base), base)
    # an io entry already shifted while its domain was not: the io guard stands alone (io_phy_hbm has no domain)
    mixed = copy.deepcopy(out)
    mixed["die"]["pg"]["domains"][0] = copy.deepcopy(base["die"]["pg"]["domains"][0])
    rc2, o2, rep2 = _phy(mixed, base)
    assert rc2 == 3 and o2 is None and any("io" in r and "differs" in r["why"] for r in rep2["refused"])


def test_double_shift_refused_domain_guard_alone():
    base = _plan()
    rc, out, _ = _phy(_cut(base), base)
    mixed = copy.deepcopy(out)
    mixed["die"]["io"][0] = copy.deepcopy(base["die"]["io"][0])
    rc2, o2, rep2 = _phy(mixed, base)
    assert rc2 == 3 and o2 is None and any("domain" in r for r in rep2["refused"])


def test_io_guard_compares_bump_exclude_too():
    base = _plan()
    new = _cut(base)
    new["die"]["io"][0]["bump_exclude_um"] = [[1624.8, 10, 1634.8, 20]]         # exclude already moved, rect not
    rc, o, rep = _phy(new, base)
    assert rc == 3 and o is None and any(r.get("io") == "io_E" for r in rep["refused"])


def test_zero_displacement_host_with_changed_row_is_refused():
    base = _plan()
    new = copy.deepcopy(base)
    new["die"]["io"][1]["rect_um"] = [110, 0, 410, 50]                           # west host did not move, row differs
    rc, o, rep = _phy(new, base)
    assert rc == 3 and o is None


def test_refuse_stale_base_rows_never_shifted():
    """chained cut: the base is an already-grown plan whose partitions moved but whose rows were never shifted"""
    base = _plan()
    stale = _cut(base)                                   # host at 1504, rows at 1000
    new = _cut(stale, dx=D)                              # second cut on top
    rc, o, rep = _phy(new, stale)
    assert rc == 3 and o is None
    assert any("not inside its host" in r["why"] for r in rep["refused"])


def test_refuse_result_outside_host_or_die():
    base = _plan()
    new = _cut(base, grow=False)                         # the die was not grown: the shifted io leaves the 2000 x 1000 die
    new["die"]["outline_um"] = [1700.0, H0]
    rc, o, rep = _phy(new, base)
    assert rc in (3, 4) and o is None and any("outside" in r["why"] or "not inside" in r["why"] for r in rep["refused"] + rep["unclassified"])


def test_straddler_host_is_unclassified_not_untouched():
    base = _plan()
    new = copy.deepcopy(base)
    new["partition_types"]["tE"]["outline_um"] = [400 + D, 100]                  # origin kept, partition grown
    rc, o, rep = _phy(new, base)
    assert rc == 4 and o is None
    assert any("straddler" in u["why"] for u in rep["unclassified"])
    new2 = copy.deepcopy(base)
    new2["partitions"][0]["type"] = "tW"                                          # retyped host, origin same
    assert _phy(new2, base)[0] == 4


def test_missing_host_unclassified_and_missing_rows_refused():
    base = _plan()
    new = _cut(base)
    new["partitions"] = [q for q in new["partitions"] if q["name"] != "lkE"]
    rc, o, rep = _phy(new, base)
    assert rc == 4 and any("missing" in u["why"] for u in rep["unclassified"])
    new = _cut(base)
    del new["die"]["io"][1]
    rc, o, rep = _phy(new, base)
    assert rc == 3 and any(r.get("io") == "io_W" and "missing" in r["why"] for r in rep["refused"])
    new = _cut(base)
    del new["die"]["pg"]["domains"][1]
    assert _phy(new, base)[0] == 3


def test_mixed_hosts_in_a_domain_unclassified():
    base = _plan()
    base["die"]["pg"]["domains"][0]["io"] = ["io_E", "io_W"]
    new = _cut(base)
    rc, o, rep = _phy(new, base)
    assert rc == 4 and o is None and any("displacements" in u["why"] for u in rep["unclassified"])


@pytest.mark.parametrize("where,key,val", [
    ("dom", "mystery_um", [1, 2, 3, 4]),                       # 4-number rect
    ("dom", "anchor_um", [1000.0, 50.0]),                      # 2-number point (the F1 class)
    ("dom", "reseated_from_um", [[1, 2, 3, 4]]),               # a RECT_KEYS-table key we do not handle
    ("domcb", "pins_um", [[1.0, 2.0], [3.0, 4.0]]),            # nested key under a handled dict
    ("io", "keepouts_um", [[1, 2, 3, 4]]),
    ("io", "tap_um", [1.0, 2.0]),
    ("dom", "xy", [1.0, 2.0]),                                  # a table key that does not end in _um
    ("io", "relay_sites", [[1.0, 2.0]]),
])
def test_unknown_coordinate_key_flagged_anywhere(where, key, val):
    base = _plan()
    tgt = {"dom": base["die"]["pg"]["domains"][0], "domcb": base["die"]["pg"]["domains"][0]["core_band_bumps"], "io": base["die"]["io"][0]}[where]
    tgt[key] = val
    rc, o, rep = _phy(_cut(base), base)
    assert rc == 4 and o is None and any(key in u["why"] for u in rep["unclassified"])


def test_scalars_and_lengths_are_not_coordinates():
    base = _plan()
    base["die"]["pg"]["domains"][0]["phy_area_um"] = 12.5
    base["die"]["pg"]["domains"][0]["core_band_bumps"]["halo_um"] = [1.0, 2.0]    # LENGTH_KEYS: a size, not a point
    assert _phy(_cut(base), base)[0] == 0


def test_lattice_count_mismatch_is_refused(monkeypatch):
    base = _plan()
    real = SP._apply

    def lose_origin(entry, jobs, d):
        real(entry, [(p, k) for p, k in jobs if SP._tuple(p)[-1] != "origin_um"], d)
    monkeypatch.setattr(SP, "_apply", lose_origin)
    rc, o, rep = _phy(_cut(base), base)
    assert rc == 3 and o is None and any("lattice site count" in r["why"] for r in rep["refused"])


def test_grid_phase_warning_and_not_handled_listing():
    base = _plan()
    new = _cut(base, dx=100.0)                         # not a multiple of 8.64
    new["die"]["outline_um"] = [W0 + 100, H0]
    rc, o, rep = _phy(new, base)
    assert rc == 0 and rep["warnings"] and "8.64" in rep["warnings"][0]["why"]
    classes = [x["class"] for x in rep["not_handled"]]
    assert any("reset.keep_outs" in c for c in classes) and any("die.channels other" in c for c in classes)
    assert any("hop-over" in c for c in classes)
    assert _phy(_cut(base), base)[2]["warnings"] == []


def test_inputs_are_not_mutated():
    base = _plan()
    new = _cut(base)
    b0, n0 = copy.deepcopy(base), copy.deepcopy(new)
    _phy(new, base)
    SP.seal_rows(base, 10.0, 0.0, base_outline=[W0, H0])
    assert base == b0 and new == n0


def test_handled_keys_come_from_the_die_frame_stretch_tables():
    import die_frame_stretch as DFS
    for p, kind in SP.DOMAIN_HANDLED + SP.IO_HANDLED:
        k = p if isinstance(p, str) else p[-1]
        assert k in (DFS.POINT_KEYS if kind == "point" else DFS.RECT_KEYS | {"bump_exclude_um", "rects_um"}), k


# ---- rows --------------------------------------------------------------------------------------------------------

def test_rows_moves_rings_corner_keepouts_and_outline():
    base = _plan()
    rc, out, rep = SP.seal_rows(base, D, 0.0, base_outline=[W0, H0])
    assert rc == 0 and out["die"]["outline_um"] == [W0 + D, H0]
    ch = out["die"]["channels"]
    assert ch[0]["rect_um"] == [round(W0 - 103.68 + D, 4), 0, W0 + D, round(H0 - 103.68, 4)]       # east ring
    assert ch[1]["rect_um"] == [0, 0, 103.68, round(H0 - 103.68, 4)]                      # west ring stays
    assert ch[2]["rect_um"] == [0, round(H0 - 103.68, 4), W0 + D, H0]                     # north ring spans: x1 grows
    assert ch[3]["rect_um"] == [0, 0, W0 + D, 103.68]
    assert ch[4]["rect_um"] == [W0 - 300 + D, 0, W0 - 200 + D, 100]             # corner keepout east of cut-x 0
    assert ch[5]["rect_um"] == [0, 0, 100, 100]                                 # default cut-x = W/2: the west corner is not on the grown side
    assert ch[6] == base["die"]["channels"][6]                                  # other channels untouched
    assert [x["class"] for x in rep["not_handled"]]


def test_rows_cut_x_and_cut_y():
    base = _plan()
    rc, out, _ = SP.seal_rows(base, D, 86.4, cut_x=1000.0, cut_y=50.0, base_outline=[W0, H0])
    ch = out["die"]["channels"]
    assert ch[4]["rect_um"] == [W0 - 300 + D, 0, W0 - 200 + D, 100]
    assert ch[6]["rect_um"] == base["die"]["channels"][6]["rect_um"]
    assert ch[5]["rect_um"] == [0, 0, 100, 100]                                 # west of cut-x
    rc, out, _ = SP.seal_rows(base, 0.0, 86.4, base_outline=[W0, H0])
    assert out["die"]["channels"][4]["rect_um"] == base["die"]["channels"][4]["rect_um"]   # no cut-y: no y move
    assert out["die"]["channels"][2]["rect_um"] == [0, round(H0 - 103.68 + 86.4, 4), W0, H0 + 86.4]
    assert out["die"]["channels"][0]["rect_um"] == [W0 - 103.68, 0, W0, round(H0 - 103.68 + 86.4, 4)]   # side rings grow in y to the north ring
    assert out["die"]["channels"][1]["rect_um"] == [0, 0, 103.68, round(H0 - 103.68 + 86.4, 4)]  # north ring follows north growth


def test_rows_refuse_already_grown_input_and_unclassified_ring():
    base = _plan()
    grown = _cut(base)
    rc, out, rep = SP.seal_rows(grown, D, 0.0, base_outline=[W0, H0])
    assert rc == 3 and out is None and "double" in rep["refused"]
    assert SP.seal_rows(grown, D, 0.0, base_outline=[W0, H0], allow_input_outline=True)[0] == 0
    odd = _plan()
    odd["die"]["channels"].append({"reason": "seal ring", "rect_um": [500, 300, 600, 400]})
    rc, out, rep = SP.seal_rows(odd, D, 0.0, base_outline=[W0, H0])
    assert rc == 0 and rep["unclassified"] and out["die"]["channels"][-1]["rect_um"] == [500, 300, 600, 400]


def test_rows_output_is_byte_identical_to_the_plan_side_seal_rows_script(tmp_path):
    """sha256 of the file the plan-side seal_rows.py (564c48fa...) wrote for this fixture: --dx 604.8 --cut-x 0 --base-outline 2000 1000"""
    (tmp_path / "i.json").write_text(json.dumps(_plan()))
    r = subprocess.run([sys.executable, "-I", str(HERE / "seal_pass.py"), "rows", str(tmp_path / "i.json"), str(tmp_path / "o.json"),
                        "--dx", "604.8", "--cut-x", "0", "--base-outline", "2000", "1000"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert hashlib.sha256((tmp_path / "o.json").read_bytes()).hexdigest() == GOLDEN_ROWS_SHA


GOLDEN_ROWS_SHA = "7b9022e3e8543bc5ee422bc17ee981f53e27a959a1a713eeca506ae9460ddeee"


# ---- rigid_refloor opt-in pass ----------------------------------------------------------------------------------

def test_rigid_refloor_seal_pass_is_opt_in_and_resets_the_outline():
    import rigid_refloor as RR
    base = _plan()
    base["ports"] = []
    spec = {"parts": {"lkE": {"delta_um": [D, 0.0]}}, "die_outline_um": [W0 + D, H0], "respace_limit": 0}
    plain, _ = RR.apply(copy.deepcopy(base), spec)
    assert plain["die"]["io"][0]["rect_um"] == [1000, 0, 1300, 50] and plain["die"]["outline_um"] == [W0 + D, H0]
    spec2 = dict(spec, seal_pass={"rows": True, "phy": True})
    out, rep = RR.apply(copy.deepcopy(base), spec2)
    assert rep["seal_pass"]["blocking"] == []
    assert out["die"]["outline_um"] == [W0 + D, H0]                              # base + dx, not doubled
    assert out["die"]["channels"][0]["rect_um"][2] == W0 + D
    assert out["die"]["io"][0]["rect_um"] == [1604.8, 0, 1904.8, 50]
    assert out["die"]["pg"]["domains"][0]["core_band_bumps"]["origin_um"] == [1604.8, 50.0]
    # explicit dx that disagrees with the spec outline blocks
    out3, rep3 = RR.apply(copy.deepcopy(base), dict(spec, seal_pass={"rows": {"dx": D / 2}}))
    assert rep3["seal_pass"]["blocking"] and "die_outline_um" in rep3["seal_pass"]["blocking"][0]
    assert out3["die"]["io"][0]["rect_um"] == [1000, 0, 1300, 50]            # a blocked rows pass does not stop the plan being returned


def test_allow_straddle_keeps_rows_when_inside_the_grown_host():
    base = _plan()
    new = copy.deepcopy(base)
    new["partition_types"]["tE"]["outline_um"] = [400 + D, 100]                  # origin kept, partition grown east
    assert _phy(new, base)[0] == 4                                                # not allowed: reported, rc 4
    rc, out, rep = SP.seal_phy(new, base, {"lkE"})
    assert rc == 0 and out["die"]["io"] == base["die"]["io"] and rep["straddle_unmoved"]
    assert {r.get("io") or r.get("domain") for r in rep["straddle_unmoved"]} >= {"io_E", "phy_E"}
    other = SP.seal_phy(new, base, {"lkW"})                                      # allowing another host does not help
    assert other[0] == 4
    new["partition_types"]["tE"]["outline_um"] = [100, 100]                      # shrunk: the io rect is no longer inside
    assert SP.seal_phy(new, base, {"lkE"})[0] == 4
    moved = _cut(base)
    moved["partition_types"]["tE"]["outline_um"] = [400 + D, 100]                # moved AND grown: never allowed
    assert SP.seal_phy(moved, base, {"lkE"})[0] == 4


def test_offset_check_reported_per_domain():
    base = _plan()
    rc, out, rep = _phy(_cut(base), base)
    assert rep["checks"] and all(c["unchanged"] for c in rep["checks"])


def test_domain_guard_alone_sees_any_key():
    base = _plan()
    new = _cut(base)
    new["die"]["pg"]["domains"][0]["core_band_bumps"]["origin_um"] = [1604.8, 50.0]     # one lattice key already moved, rects not
    rc, o, rep = _phy(new, base)
    assert rc == 3 and any(r.get("domain") == "phy_E" for r in rep["refused"])


def test_offset_check_fires_independently(monkeypatch):
    base = _plan()
    real = SP.shift_point
    monkeypatch.setattr(SP, "shift_point", lambda v, d: real(v, (d[0] - 45.0, d[1])))   # a whole pitch short: wrong phase of the offset
    rc, o, rep = _phy(_cut(base), base)
    assert rc == 3 and any("offset changed" in r["why"] for r in rep["refused"])
    assert any(c["unchanged"] is False for c in rep["checks"])


def test_bump_exclude_outside_the_host_is_not_classified():
    base = _plan()
    base["die"]["io"][0]["bump_exclude_um"] = [[1020, 10, 1030, 120]]           # sticks out of the host (y 0..100)
    rc, o, rep = _phy(_cut(base), base)
    assert rc == 4 and o is None and any("not inside" in u["why"] for u in rep["unclassified"])


def test_allow_straddle_refused_when_the_host_also_moved():
    base = _plan()
    new = copy.deepcopy(base)
    new["partitions"][0]["origin_um"] = [850, 0]                                  # moved 50 west AND grown: io rect still inside
    new["partition_types"]["tE"]["outline_um"] = [450, 100]
    rc, o, rep = SP.seal_phy(new, base, {"lkE"})
    assert rc == 4 and not rep["straddle_unmoved"]
    assert any(u.get("io") == "io_E" for u in rep["unclassified"]) and any(u.get("domain") == "phy_E" for u in rep["unclassified"])


def test_allow_straddle_shrunk_host_is_not_unmoved():
    base = _plan()
    new = copy.deepcopy(base)
    new["partition_types"]["tE"]["outline_um"] = [100, 100]
    rc, o, rep = SP.seal_phy(new, base, {"lkE"})
    assert rc == 4 and not rep["straddle_unmoved"] and any(u.get("io") == "io_E" for u in rep["unclassified"])


def test_cli_refused_writes_nothing_and_allow_straddle_flag(tmp_path):
    base = _plan()
    new = _cut(base)
    new["die"]["io"][1]["rect_um"] = [110, 0, 410, 50]
    (tmp_path / "b.json").write_text(json.dumps(base))
    (tmp_path / "i.json").write_text(json.dumps(new))
    r = subprocess.run([sys.executable, "-I", str(HERE / "seal_pass.py"), "phy", str(tmp_path / "i.json"), str(tmp_path / "b.json"),
                        str(tmp_path / "o.json")], capture_output=True, text=True)
    assert r.returncode == 3 and not (tmp_path / "o.json").exists()
    g = copy.deepcopy(base)
    g["partition_types"]["tE"]["outline_um"] = [400 + D, 100]
    (tmp_path / "g.json").write_text(json.dumps(g))
    args = [sys.executable, "-I", str(HERE / "seal_pass.py"), "phy", str(tmp_path / "g.json"), str(tmp_path / "b.json"), str(tmp_path / "o2.json")]
    assert subprocess.run(args, capture_output=True, text=True).returncode == 4 and not (tmp_path / "o2.json").exists()
    assert subprocess.run(args + ["--allow-straddle", "lkE"], capture_output=True, text=True).returncode == 0 and (tmp_path / "o2.json").exists()


def test_run_spec_passes_allow_straddle():
    base = _plan()
    new = copy.deepcopy(base)
    new["partition_types"]["tE"]["outline_um"] = [400 + D, 100]
    assert SP.run_spec(base, new, {"phy": True})[1]["blocking"]
    out, rep = SP.run_spec(base, new, {"phy": True, "allow_straddle": ["lkE"]})
    assert rep["blocking"] == [] and out["die"]["io"] == base["die"]["io"]
