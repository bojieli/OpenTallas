"""landing_row_sync: a stamped type's sidecar row must describe the plan's collector tree (S81 svc_hi_dsdv_svc_rs__t5 12-25)."""
import copy
import hashlib
import json

import pytest

import landing_row_sync as L

T = "svc"


def tree(x, n):
    """chain root <- t0 <- t1 ... of n relays starting at (x, 100)"""
    rel = [dict(q=f"rst_n_t{i}", d=f"rst_n_t{i-1}" if i else "rst_root_n", xy=[x + 100 * (i + 1), 100.0], depth=i + 1) for i in range(n)]
    return dict(root=[x, 100.0], depth=n, relays=rel)


def src(tap, x):
    return dict(name="a_i", ready="landing_ready_a_i", fault="landing_fault_a_i", tap=tap, node=f"rst_n_t{tap}", xy_um=[x, 5.0])


def kid(tap, x):
    return dict(part="leaf0", ready="cland_dn_ready_0", fault="cland_dn_fault_0", seam=True, node=f"rst_n_t{tap}", xy_um=[x, 9.0])


def fixture():
    """plan: tree at x=1000 with 5 stages; sidecar: the old one at x=0 with 2.  parts: root <- p <- p2(same type) <- leaf0"""
    lc = dict(collector_tree=tree(1000, 5), collector_local_sources=[src(4, 1500)], collector_children=[kid(3, 1400)],
              bands={"a_i": {"rect_um": [1500, 0, 1600, 50]}}, collector_root_node="rst_root_n",
              pins=[dict(name="cland_up_ready", xy_um=[1006.0, 90.0]), dict(name="cland_up_fault", xy_um=[1006.0, 92.0])])
    olc = dict(lc, collector_tree=tree(0, 2), collector_local_sources=[src(1, 200)], collector_children=[kid(0, 100)],
               bands={"a_i": {"rect_um": [200, 0, 300, 50]}})
    old = dict(partition_types={T: {"clock": {"landing_contract": olc}}, "other": {"clock": {"landing_contract": copy.deepcopy(olc)}},
                                "plain": {}}, reset={"in_sites": {T: [0, 100.0]}})
    plan = copy.deepcopy(old)
    plan["partition_types"][T]["clock"]["landing_contract"] = lc
    plan["reset"]["in_sites"][T] = [1000, 100.0]
    row = dict(base_type=T, mask=dict(active=True, up_xy=[6.0, 90.0], children=1), tree=tree(0, 2), local_sources=[src(1, 200)],
               children=[kid(0, 100)], bands={"a_i": {"rect_um": [200, 0, 300, 50]}}, collector_root_node="rst_root_n",
               collector_root_xy=[0, 100.0], reset_entry_um=[0, 100.0])
    side = dict(collector=dict(
        root="root", parts={"root": dict(type="other", parent=None, active=True), "p": dict(type=T, parent="root", active=True),
                            "p2": dict(type=T, parent="p", active=True), "leaf0": dict(type="plain", parent="p2", active=False)},
        types={T: row, "other": copy.deepcopy(row), "plain": dict(mask=dict(active=False), tree=None)},
        boot_budget=dict(local_registered_depths=dict(root=9, p=10, p2=10), ready_at_glue_max_cycles=100)),
        count_aligned=dict(root_settle_cycles=106))
    return old, plan, side


def files(tmp_path, *objs):
    out = []
    for n, o in objs:
        (tmp_path / n).write_text(json.dumps(o))
        out.append(str(tmp_path / n))
    return out


def tally(tmp_path, *rows):
    p = tmp_path / "tally.tsv"
    p.write_text("# 2026-12-24 stage1_tally.py\ndie\tunit\tkind\tstage1\tbasis\n" + "".join(f"S81\t{u}\ttype\t{y}\t\n" for u, y in rows))
    return ["--tally", str(p)]


def test_stale_row_is_named_field_by_field():
    _, plan, side = fixture()
    keep = copy.deepcopy(side)
    _, stale, bad = L.sync(plan, side, [T])
    assert not bad and side == keep
    assert [f for f, _ in stale[T]] == ["tree", "local_sources", "children", "bands", "collector_root_xy", "reset_entry_um", "mask",
                                        "boot_budget.local_registered_depths[p]", "boot_budget.local_registered_depths[p2]",
                                        "boot_budget.ready_at_glue_max_cycles"]


def test_regenerated_row_is_the_plan_and_then_clean():
    _, plan, side = fixture()
    new, _, _ = L.sync(plan, side, [T])
    lc, r = plan["partition_types"][T]["clock"]["landing_contract"], new["collector"]["types"][T]
    assert (r["tree"], r["local_sources"], r["children"], r["bands"]) == (
        lc["collector_tree"], lc["collector_local_sources"], lc["collector_children"], lc["bands"])
    assert r["collector_root_xy"] == [1000, 100.0] and r["reset_entry_um"] == [1000, 100.0] and r["mask"]["up_xy"] == [1006.0, 90.0]
    # +3 stages in each of two parts on one path to the root: the ready bound takes both
    assert new["collector"]["boot_budget"] == dict(local_registered_depths=dict(root=9, p=13, p2=13), ready_at_glue_max_cycles=106)
    assert new["collector"]["types"]["other"] == side["collector"]["types"]["other"]
    again, stale, bad = L.sync(plan, new, [T])
    assert again == new and not stale and not bad


def test_each_field_alone_is_seen():
    _, plan, side = fixture()
    good, _, _ = L.sync(plan, side, [T])
    for k in ("tree", "local_sources", "children", "bands", "reset_entry_um"):
        s = copy.deepcopy(good)
        s["collector"]["types"][T][k] = copy.deepcopy(side["collector"]["types"][T][k])
        s["count_aligned"]["root_settle_cycles"] = 200
        _, stale, bad = L.sync(plan, s, [T])
        assert not bad and k in [f for f, _ in stale[T]], k


def test_budget_below_the_chain_is_raised_even_when_the_row_is_current():
    _, plan, side = fixture()
    good, _, _ = L.sync(plan, side, [T])
    good["collector"]["boot_budget"]["local_registered_depths"]["p"] = 5       # chain t4..root = 5 hops + 1
    good["count_aligned"]["root_settle_cycles"] = 200
    new, stale, bad = L.sync(plan, good, [T])
    assert not bad and [f for f, _ in stale[T]] == ["boot_budget.local_registered_depths[p]", "boot_budget.ready_at_glue_max_cycles"]
    assert new["collector"]["boot_budget"]["local_registered_depths"]["p"] == 6


def test_budget_never_falls():
    old, plan, side = fixture()
    fwd, _, _ = L.sync(plan, side, [T])
    back, stale, bad = L.sync(old, fwd, [T])                # the shorter tree again
    assert not bad and stale and back["collector"]["boot_budget"] == fwd["collector"]["boot_budget"]


def test_up_link_point_follows_the_convention_of_the_row():
    _, plan, side = fixture()
    side["collector"]["types"][T]["mask"]["up_xy"] = [0, 100.0]                # = the old root site
    new, _, _ = L.sync(plan, side, [T])
    assert new["collector"]["types"][T]["mask"]["up_xy"] == [1000, 100.0]


def test_clean_row_whose_up_point_is_not_the_pin_stays():
    _, plan, side = fixture()
    good, _, _ = L.sync(plan, side, [T])
    good["collector"]["types"][T]["mask"]["up_xy"] = [1000, 100.0]
    new, stale, bad = L.sync(plan, good, [T])
    assert new == good and not stale and not bad


def test_refusals():
    def one(edit, text):
        _, plan, side = fixture()
        edit(plan["partition_types"][T]["clock"]["landing_contract"], side)
        _, _, bad = L.sync(plan, side, [T])
        assert len(bad) == 1 and text in bad[0], (text, bad)
    one(lambda lc, s: lc["collector_local_sources"][0].update(name="b_i"), "landing sources differ")
    one(lambda lc, s: lc["collector_children"][0].update(part="leaf9"), "collector children differ")
    one(lambda lc, s: lc["collector_children"][0].update(seam=False), "collector children differ")
    one(lambda lc, s: lc.pop("collector_tree"), "states no collector_tree")
    one(lambda lc, s: lc["collector_local_sources"][0].update(node="rst_n_t77"), "rst_n_t77")
    one(lambda lc, s: lc.update(collector_root_node="rst_n_t88"), "no site")
    one(lambda lc, s: lc.update(pins=[]), "0 cland_up_ready")
    one(lambda lc, s: s["collector"]["types"].pop(T), "no collector.types row")
    one(lambda lc, s: s["collector"]["boot_budget"]["local_registered_depths"].pop("p2"), "local_registered_depths[p2]")
    one(lambda lc, s: s["count_aligned"].update(root_settle_cycles=105), "root_settle_cycles 105 < new ready bound 106")
    one(lambda lc, s: s["collector"]["parts"]["p"].update(parent="p2"), "loop")
    one(lambda lc, s: s["collector"]["types"][T].update(collector_root_xy=[7, 7]), "states none for the moved root")
    _, plan, side = fixture()
    assert "not a type of the plan" in L.sync(plan, side, ["nope"])[2][0]
    assert L.sync(plan, side, ["plain"])[1:] == ({}, [])


def test_since_selects_what_the_stamp_changed():
    old, plan, _ = fixture()
    assert L.changed_types(old, plan) == [T]
    only_entry = copy.deepcopy(old)
    only_entry["reset"]["in_sites"]["other"] = [3, 3]
    assert L.changed_types(old, only_entry) == ["other"]
    only_bands = copy.deepcopy(old)
    only_bands["partition_types"]["other"]["clock"]["landing_contract"]["bands"] = {}
    assert L.changed_types(old, only_bands) == ["other"]
    del old["partition_types"]["plain"]
    assert L.changed_types(old, plan) == ["plain", T]


def test_cli_check_and_out(tmp_path, capsys):
    old, plan, side = fixture()
    o, p, s = files(tmp_path, ("old.json", old), ("plan.json", plan), ("side.json", side))
    sha = hashlib.sha256(open(s, "rb").read()).hexdigest()
    ab, = files(tmp_path, ("ab.json", dict(clock_landing_table="side.json", inputs=[dict(sha256=sha)])))
    base = ["--plan", p, "--sidecar", s]
    assert L.main(base + ["--types", T]) == 1
    cap = capsys.readouterr().out
    assert f"STALE {T} tree: root [0, 100.0] depth 2 relays 2 -> root [1000, 100.0] depth 5 relays 5" in cap
    out, abo = tmp_path / "new.json", tmp_path / "newab.json"
    full = base + ["--since", o, "--out", str(out), "--asbuilt", ab, "--asbuilt-out", str(abo), "--root", str(tmp_path),
                   *tally(tmp_path, (T, "no"))]
    assert L.main(full) == 0
    a = json.loads(abo.read_text())
    assert a == dict(clock_landing_table="new.json", inputs=[dict(sha256=hashlib.sha256(out.read_bytes()).hexdigest())])
    assert L.main(["--plan", p, "--sidecar", str(out), "--types", T]) == 0
    before = out.read_bytes()
    assert L.main(full) == 1 and out.read_bytes() == before                     # never overwritten
    capsys.readouterr()
    assert L.main(base + ["--since", p]) == 1 and "no type selected" in capsys.readouterr().err


def test_cli_clean_row_keeps_the_bytes(tmp_path):
    old, plan, side = fixture()
    p, = files(tmp_path, ("plan.json", old))
    s = tmp_path / "side.json"
    s.write_text(json.dumps(side, indent=3))
    assert L.main(["--plan", p, "--sidecar", str(s), "--types", T]) == 0
    assert L.main(["--plan", p, "--sidecar", str(s), "--types", T, "--out", str(tmp_path / "n.json"),
                   *tally(tmp_path, (T, "yes"))]) == 0        # nothing stale: a routed type passes
    assert (tmp_path / "n.json").read_bytes() == s.read_bytes()


def test_cli_refusal_writes_nothing(tmp_path):
    _, plan, side = fixture()
    plan["partition_types"][T]["clock"]["landing_contract"]["pins"] = []
    p, s, ab = files(tmp_path, ("plan.json", plan), ("side.json", side), ("ab.json", dict(clock_landing_table="else.json")))
    out = tmp_path / "n.json"
    assert L.main(["--plan", p, "--sidecar", s, "--types", T, "--out", str(out), *tally(tmp_path, (T, "no"))]) == 1 and not out.exists()
    _, plan, _ = fixture()
    p, = files(tmp_path, ("plan.json", plan))
    assert L.main(["--plan", p, "--sidecar", s, "--types", T, "--out", str(out), "--asbuilt", ab, "--asbuilt-out",
                   str(tmp_path / "x.json"), "--root", str(tmp_path), *tally(tmp_path, (T, "no"))]) == 1 and not out.exists()


def test_mask_children_follow(tmp_path):
    for at, want in (([100, 9.0], [1400, 9.0]), ([104, 2.0], [1404, 2.0])):      # = the child's site, or the pin's
        _, plan, side = fixture()
        side["collector"]["types"][T]["mask"]["children"] = [dict(part="leaf0", xy_um=at)]
        lc = plan["partition_types"][T]["clock"]["landing_contract"]
        lc["pins"].append(dict(name="fclk_in_cland_dn_0", xy_um=[1404, 2.0]))
        new, _, bad = L.sync(plan, side, [T])
        assert not bad and new["collector"]["types"][T]["mask"]["children"][0]["xy_um"] == want
        clean = copy.deepcopy(new)
        clean["collector"]["types"][T]["mask"]["children"][0]["xy_um"] = [1, 1]
        assert L.sync(plan, clean, [T])[1:] == ({}, [])
        if at == [104, 2.0]:
            lc["pins"].pop()
            assert "no cland_dn pin" in L.sync(plan, side, [T])[2][0]


def test_bound_hop_limit(tmp_path, capsys):
    def run(hops, *arg):
        d = tmp_path / "bound"
        d.mkdir(exist_ok=True)
        (d / "bind_clock_landings.json").write_text(json.dumps(dict(reset_placements={
            t: dict(collector=dict(max_hop_um=h)) if h is not None else dict(a_i={}) for t, h in hops.items()})))
        return L.main(["--bound", str(d), *arg])
    assert run({T: 700.0}, "--types", T) == 0
    assert run({T: 700.1}, "--types", T) == 1 and f"{T}: collector max hop 700.1 um > 700 um" in capsys.readouterr().err
    assert run({T: 700.1}, "--types", T, "--max-hop", "800") == 0
    assert run({T: None}, "--types", T) == 1 and run({T: 5.0}, "--types", "gone") == 1
    assert run({T: 5.0, "b": 900.0}, "--all") == 1 and run({T: 5.0, "b": None}, "--all") == 0
    assert run({}, "--all") == 1
    assert run({T: float("nan")}, "--types", T) == 1


def test_routed_row_is_never_rebuilt(tmp_path, capsys):
    _, plan, side = fixture()
    p, s = files(tmp_path, ("plan.json", plan), ("side.json", side))
    out = tmp_path / "n.json"
    run = lambda *arg: L.main(["--plan", p, "--sidecar", s, "--types", T, "--out", str(out), *arg])
    for rows, why in (([(T, "yes")], "is routed"), ([("else", "no")], "is not in the tally"), ([(T, "")], "is routed"),
                      ([(T, "yes"), (T, "no")], "is routed"), ([(T, "no"), (T, "yes")], "is routed")):
        assert run(*tally(tmp_path, *rows)) == 1 and not out.exists(), rows
        assert why in capsys.readouterr().err
    assert run(*tally(tmp_path, (T, "yes")), "--new-layout", "else") == 1 and not out.exists()
    (tmp_path / "empty").write_text("")
    assert run("--tally", str(tmp_path / "empty")) == 1 and run("--tally", str(tmp_path / "gone")) == 1 and not out.exists()
    with pytest.raises(SystemExit):
        run()
    assert run(*tally(tmp_path, (T, "yes")), "--new-layout", f"else,{T}") == 0 and out.exists()
