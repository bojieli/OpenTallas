"""seal_pass.py, review of #633: H1 (a refused seal pass is first, loud, writes nothing), N2 (corner keep-outs follow the grown
side, y growth), N3 (stale output, domain checks) and the mutation gaps (io straddle check standing alone, hook blocking lines,
rows CLI flags, y growth)."""
import copy
import json
import subprocess
import sys
from pathlib import Path

import seal_pass as SP
from test_seal_pass import D, H0, W0, _cut, _phy, _plan

HERE = Path(__file__).resolve().parent


def _cli(*a):
    return subprocess.run([sys.executable, "-I", str(HERE / "seal_pass.py"), *map(str, a)], capture_output=True, text=True)


def _with_hbm(base):
    """a domain-less io row on its own host (phy_hbm on the real die)"""
    b = copy.deepcopy(base)
    b["partition_types"]["tH"] = {"outline_um": [500, 100]}
    b["partitions"].append({"name": "lkH", "type": "tH", "origin_um": [1400, 0]})
    b["die"]["io"].append({"name": "io_H", "kind": "phy_macro", "part": "lkH", "rect_um": [1450, 0, 1850, 50], "sites": 2,
                           "bump_exclude_um": [[1460, 10, 1470, 20]]})
    return b


def test_straddling_domainless_io_host_io_check_stands_alone():
    base = _with_hbm(_plan())
    new = copy.deepcopy(base)
    new["partition_types"]["tH"]["outline_um"] = [500 + D, 100]
    rc, o, rep = _phy(new, base)
    assert rc == 4 and any(u.get("io") == "io_H" for u in rep["unclassified"])
    rc, o, rep = SP.seal_phy(new, base, {"lkH"})
    assert rc == 0 and any(r.get("io") == "io_H" for r in rep["straddle_unmoved"]) and o["die"]["io"][2] == base["die"]["io"][2]
    assert SP.seal_phy(new, base, {"lkE"})[0] == 4                                # another host allowed: still refused
    moved = copy.deepcopy(new)                                                     # allowed, but the host also moved in y only
    moved["partitions"][3]["origin_um"] = [1400, -20]                              # y move down, x kept, grown in y: rows still inside
    moved["partition_types"]["tH"]["outline_um"] = [500 + D, 130]
    assert SP.seal_phy(moved, base, {"lkH"})[0] == 4


def test_straddle_allowed_but_bump_exclude_leaves_the_grown_host():
    base = _with_hbm(_plan())
    base["die"]["io"][2]["rect_um"] = [1450, 0, 1550, 50]
    base["die"]["io"][2]["bump_exclude_um"] = [[1800, 10, 1810, 20]]               # inside the base host (1400..1900)
    new = copy.deepcopy(base)
    new["partition_types"]["tH"]["outline_um"] = [300, 100]                        # host now 1400..1700: rect inside, exclude out
    rc, o, rep = SP.seal_phy(new, base, {"lkH"})
    assert rc == 4 and any(u.get("io") == "io_H" for u in rep["unclassified"]) and not rep["straddle_unmoved"]


def test_domain_straddle_not_allowed_is_reported_for_the_domain_too():
    base = _plan()
    new = copy.deepcopy(base)
    new["partition_types"]["tE"]["outline_um"] = [400 + D, 100]
    rc, o, rep = _phy(new, base)
    assert any(u.get("domain") == "phy_E" for u in rep["unclassified"]) and any(u.get("io") == "io_E" for u in rep["unclassified"])


def test_io_not_in_base_and_missing_base_host_refused():
    base = _plan()
    new = _cut(base)
    new["die"]["io"].append({"name": "io_X", "kind": "bump", "part": "lkW", "rect_um": [10, 0, 20, 10], "sites": 1})
    rc, o, rep = _phy(new, base)
    assert rc == 3 and any(r.get("io") == "io_X" for r in rep["refused"])
    base2 = _with_hbm(_plan())
    base2["die"]["io"][2]["part"] = "nope"                                          # domain-less io row on a missing host
    rc, o, rep = _phy(copy.deepcopy(base2), base2)
    assert rc == 3 and any(r.get("io") == "io_H" and "not inside its host" in r["why"] for r in rep["refused"])


def test_bad_shapes_are_unclassified():
    base = _plan()
    base["die"]["io"][0]["bump_exclude_um"] = [[1, 2, 3]]
    assert _phy(_cut(base), base)[0] == 4
    base = _plan()
    base["die"]["pg"]["domains"][0]["esd_um"] = [[1, 2, 3]]
    assert _phy(_cut(base), base)[0] == 4
    base = _plan()
    base["die"]["pg"]["domains"][0]["bumps"]["origin_um"] = [1, 2, 3]
    assert _phy(_cut(base), base)[0] == 4


def test_walker_descends_into_lists_of_dicts():
    base = _plan()
    base["die"]["pg"]["domains"][0]["grid"][0]["origin_um"] = [1.0, 2.0]
    rc, o, rep = _phy(_cut(base), base)
    assert rc == 4 and any("origin_um" in u["why"] for u in rep["unclassified"])


def test_result_in_die_north_edge_and_domain_rect_in_die():
    base = _plan()
    new = _cut(base, dx=0.0, dy=980.0, grow=False)
    rc, o, rep = _phy(new, base)
    assert rc in (3, 4) and o is None
    base = _plan()
    new = _cut(base)
    assert _phy(new, base)[0] == 0
    new["die"]["outline_um"] = [1800.0, H0]                                         # io rect and domain rect leave the die
    rc, o, rep = _phy(new, base)
    assert rc == 3 and any(r.get("domain") == "phy_E" for r in rep["refused"])


def test_stale_base_domain_rect_outside_host_refused():
    base = _plan()
    base["die"]["pg"]["domains"][0]["rect_um"] = [5000, 0, 5300, 50]
    rc, o, rep = _phy(copy.deepcopy(base), base)
    assert rc == 3 and any(r.get("domain") == "phy_E" and "not inside" in r["why"] for r in rep["refused"])


def test_stale_base_io_row_alone_and_io_in_die_alone():
    base = _plan()
    base["die"]["io"][1]["rect_um"] = [3000, 0, 3300, 50]                          # io row outside its host; its domain is fine
    rc, o, rep = _phy(copy.deepcopy(base), base)
    assert rc == 3 and any(r.get("io") == "io_W" and "not inside its host" in r["why"] for r in rep["refused"])
    base = _with_hbm(_plan())                                                       # domain-less io row pushed out of an un-grown die
    new = copy.deepcopy(base)
    new["partitions"][3]["origin_um"] = [1400 + D, 0]
    new["partition_types"]["tH"]["outline_um"] = [500, 100]
    rc, o, rep = _phy(new, base)
    assert rc == 3 and any(r.get("io") == "io_H" and "outside the die" in r["why"] for r in rep["refused"])
    new = copy.deepcopy(base)                                                       # north edge: moved up 980, die not grown
    new["partitions"][3]["origin_um"] = [1400, 980]
    rc, o, rep = _phy(new, base)
    assert rc == 3 and any(r.get("io") == "io_H" and "outside the die" in r["why"] for r in rep["refused"])


def test_corner_keepouts_default_to_the_grown_side_x_and_y():
    base = _plan()
    base["die"]["channels"].append({"reason": "die-corner NE keepout", "rect_um": [W0 - 100, H0 - 100, W0, H0]})
    base["die"]["channels"].append({"reason": "die-corner NW keepout", "rect_um": [0, H0 - 100, 100, H0]})
    rc, out, _ = SP.seal_rows(base, D, 86.4, base_outline=[W0, H0])
    ch = out["die"]["channels"]
    assert ch[4]["rect_um"] == [W0 - 300 + D, 0, W0 - 200 + D, 100]                 # SE: east moves in x, south stays
    assert ch[5]["rect_um"] == [0, 0, 100, 100]                                      # SW: not the grown side
    assert ch[7]["rect_um"] == [W0 - 100 + D, H0 - 100 + 86.4, W0 + D, H0 + 86.4]   # NE: both
    assert ch[8]["rect_um"] == [0, H0 - 100 + 86.4, 100, H0 + 86.4]                  # NW: y only
    rc, out, _ = SP.seal_rows(base, D, 86.4, cut_x=0.0, cut_y=0.0, base_outline=[W0, H0])   # explicit cuts: everything moves
    assert out["die"]["channels"][5]["rect_um"] == [D, 86.4, 100 + D, 186.4]


def test_rows_outline_y_and_guard_on_height():
    base = _plan()
    rc, out, rep = SP.seal_rows(base, 0.0, 86.4, base_outline=[W0, H0])
    assert out["die"]["outline_um"] == [W0, H0 + 86.4] and rep["after_outline"] == [W0, H0 + 86.4]
    wrong_h = copy.deepcopy(base)
    wrong_h["die"]["outline_um"] = [W0, H0 + 50]
    assert SP.seal_rows(wrong_h, 10.0, 0.0, base_outline=[W0, H0])[0] == 3
    wrong_w = copy.deepcopy(base)
    wrong_w["die"]["outline_um"] = [W0 + 50, H0]
    assert SP.seal_rows(wrong_w, 10.0, 0.0, base_outline=[W0, H0])[0] == 3


def test_rows_cli_flags(tmp_path):
    base = _plan()
    base["die"]["channels"].append({"reason": "die-corner NE keepout", "rect_um": [W0 - 100, H0 - 100, W0, H0]})
    i, o, r = tmp_path / "i.json", tmp_path / "o.json", tmp_path / "r.json"
    i.write_text(json.dumps(base))
    bo = ["--base-outline", str(W0), str(H0)]
    p = _cli("rows", i, o, "--dx", D, "--dy", 86.4, "--report", r, *bo)
    assert p.returncode == 0 and json.loads(r.read_text())["after_outline"] == [W0 + D, H0 + 86.4]
    out = json.loads(o.read_text())
    assert out["die"]["channels"][7]["rect_um"] == [W0 - 100 + D, H0 - 100 + 86.4, W0 + D, H0 + 86.4]
    assert _cli("rows", i, o, "--dx", D, *bo).returncode == 3                       # exists
    o.unlink()
    _cli("rows", i, o, "--dx", D, "--cut-x", W0 + 1, *bo)                           # keep-out west of the cut: stays
    assert json.loads(o.read_text())["die"]["channels"][7]["rect_um"] == [W0 - 100, H0 - 100, W0, H0]
    o.unlink()
    _cli("rows", i, o, "--dy", 86.4, "--cut-y", H0 + 1, *bo)
    assert json.loads(o.read_text())["die"]["channels"][7]["rect_um"] == [W0 - 100, H0 - 100, W0, H0]
    o.unlink()
    assert _cli("rows", i, o, "--dx", D, "--dry", *bo).returncode == 0 and not o.exists()
    assert _cli("rows", i, o, "--dx", D).returncode == 3 and not o.exists()         # default base outline = the S81 die
    assert _cli("rows", i, o, "--dx", D, "--allow-input-outline").returncode == 0 and o.exists()
    o.unlink()
    j = tmp_path / "j.json"
    j.write_text(json.dumps(_cut(_plan())))                                          # already grown
    assert _cli("rows", j, o, "--dx", D, *bo).returncode == 3 and not o.exists()
    o.write_text("STALE")
    assert _cli("rows", j, o, "--dx", D, "--overwrite", *bo).returncode == 3 and not o.exists()   # refused: no stale output left
    assert _cli("rows", i, o, "--overwrite", "--dx", D, *bo).returncode == 0


def test_overwrite_with_a_refused_phy_run_leaves_no_stale_output(tmp_path):
    base = _plan()
    new = _cut(base)
    new["die"]["io"][1]["rect_um"] = [110, 0, 410, 50]
    b, i, o = tmp_path / "b.json", tmp_path / "i.json", tmp_path / "o.json"
    b.write_text(json.dumps(base))
    i.write_text(json.dumps(new))
    o.write_text("STALE")
    assert _cli("phy", i, b, o, "--overwrite").returncode == 3 and not o.exists()
    o.write_text("STALE")
    assert _cli("phy", i, b, o, "--dry").returncode == 3 and o.read_text() == "STALE"
    i.write_text(json.dumps(_cut(base)))
    assert _cli("phy", i, b, o, "--dry").returncode == 0 and o.read_text() == "STALE"      # --dry needs no --overwrite, touches nothing


def _grown(dy=0.0, dx=D):
    base = _plan()
    return base, _cut(base, dx=dx, dy=dy)


def test_run_spec_y_defaults_and_outline_agreement():
    base, new = _grown(dx=0.0, dy=86.4)
    out, rep = SP.run_spec(base, new, {"rows": True})
    assert rep["blocking"] == [] and out["die"]["outline_um"] == [W0, H0 + 86.4]
    assert out["die"]["channels"][2]["rect_um"][3] == H0 + 86.4                      # north ring followed dy
    out, rep = SP.run_spec(base, new, {"rows": {"dy": 43.2}})
    assert rep["blocking"] and "die_outline_um" in rep["blocking"][0]
    base, new = _grown()
    out, rep = SP.run_spec(base, new, {"rows": {"dx": D, "dy": 50.0}})                # y disagrees with the spec outline
    assert rep["blocking"]


def test_cut_values_must_be_numbers_in_the_hook():
    base, new = _grown()
    out, rep = SP.run_spec(base, new, {"rows": {"cut_x": "east"}})
    assert rep["blocking"] and "numbers" in rep["blocking"][0] and out is new
    out, rep = SP.run_spec(base, new, {"rows": {"cut_x": "0", "cut_y": 0}})
    assert rep["blocking"] == []


def test_corner_keepout_is_selected_by_x0_and_y0_not_the_far_edge():
    base = _plan()
    base["die"]["channels"].append({"reason": "die-corner mid keepout", "rect_um": [W0 / 2 - 50, H0 / 2 - 50, W0 / 2 + 50, H0 / 2 + 50]})
    rc, out, _ = SP.seal_rows(base, D, 86.4, base_outline=[W0, H0])
    assert out["die"]["channels"][7]["rect_um"] == [W0 / 2 - 50, H0 / 2 - 50, W0 / 2 + 50, H0 / 2 + 50]   # starts west/south of the middle: stays


def test_rows_cli_default_cut_and_pinned_base_outline(tmp_path):
    assert SP.BASE_OUTLINE == [33030.72, 25980.48]
    i, o = tmp_path / "i.json", tmp_path / "o.json"
    i.write_text(json.dumps(_plan()))
    assert _cli("rows", i, o, "--dx", D, "--base-outline", str(W0), str(H0)).returncode == 0
    ch = json.loads(o.read_text())["die"]["channels"]
    assert ch[5]["rect_um"] == [0, 0, 100, 100] and ch[4]["rect_um"][0] == W0 - 300 + D     # default cut-x = W/2, not 0


def test_run_spec_passes_cuts_through():
    base, new = _grown(dy=86.4)
    ko = {"reason": "die-corner NE keepout", "rect_um": [W0 - 100, H0 - 100, W0, H0]}
    base["die"]["channels"].append(dict(ko))
    new["die"]["channels"].append(dict(ko))
    out, rep = SP.run_spec(base, new, {"rows": {"cut_x": W0 + 1, "cut_y": H0 + 1}})
    assert out["die"]["channels"][7]["rect_um"] == [W0 - 100, H0 - 100, W0, H0]
    out, rep = SP.run_spec(base, new, {"rows": {}})
    assert out["die"]["channels"][7]["rect_um"] == [W0 - 100 + D, H0 - 100 + 86.4, W0 + D, H0 + 86.4]


def test_run_spec_blocks_on_unclassified_ring_and_on_phy_refusals():
    base, new = _grown()
    for x in (base, new):
        x["die"]["channels"].append({"reason": "seal ring", "rect_um": [500, 300, 600, 400]})
    out, rep = SP.run_spec(base, new, {"rows": True})
    assert any("UNCLASSIFIED" in b for b in rep["blocking"])
    base, new = _grown()
    new["die"]["io"][1]["rect_um"] = [110, 0, 410, 50]                                # rc 3 (refused)
    out, rep = SP.run_spec(base, new, {"phy": True})
    assert any("phy rc 3" in b for b in rep["blocking"]) and out is new
    base, new = _grown()
    for x in (base, new):
        x["die"]["pg"]["domains"][0]["mystery_um"] = [1, 2, 3, 4]
    out, rep = SP.run_spec(base, new, {"phy": True})
    assert any("phy rc 4" in b for b in rep["blocking"])


def test_hook_refusal_prints_first_writes_no_plan_and_exits_nonzero(tmp_path, monkeypatch, capsys):
    import rigid_refloor as RR
    base = _plan()
    base["die"]["pg"]["domains"][0]["mystery_um"] = [1, 2, 3, 4]                       # the pass refuses (rc 4)
    spec = {"parts": {"lkE": {"delta_um": [D, 0.0]}}, "die_outline_um": [W0 + D, H0], "respace_limit": 0,
            "seal_pass": {"rows": True, "phy": True}}
    (tmp_path / "p.json").write_text(json.dumps(base))
    (tmp_path / "s.json").write_text(json.dumps(spec))
    monkeypatch.setattr(RR, "layout_findings", lambda raw, lay, wh: ["IN-KEEPOUT filler %d" % i for i in range(44)])   # refusal is line 45+
    out = tmp_path / "o.json"
    out.write_text("STALE")
    rc = RR.main(["apply", str(tmp_path / "p.json"), str(tmp_path / "s.json"), str(out), "--report", str(tmp_path / "r.json")])
    txt = capsys.readouterr().out
    assert rc == 2 and not out.exists()
    assert txt.splitlines()[0].startswith("SEAL-PASS REFUSED") and "NOT WRITTEN" in txt
    assert json.loads((tmp_path / "r.json").read_text())["blocking"][0].startswith("SEAL-PASS")
    (tmp_path / "p.json").write_text(json.dumps(_plan()))                              # clean plan: written, exit like any growth run
    rc = RR.main(["apply", str(tmp_path / "p.json"), str(tmp_path / "s.json"), str(out)])
    assert rc == 1 and out.exists()                                                    # the 44 filler findings still block
    assert json.loads(out.read_text())["die"]["io"][0]["rect_um"] == [1604.8, 0, 1904.8, 50]
