"""PROVISIONAL die clock guide for the M9 grant (PV-WIDEN 12-06): boxes follow the taps of every placed instance."""
import json
from pathlib import Path
import die_infra as DI
import m8_grant as MG
import m9_provisional_guide as PG
import schema

TAPS = lambda P, t: [("clk", 10.0, 20.0), ("clk_t1", 30.0, 40.0)]  # noqa: E731


def plan():
    return schema.Plan(json.loads((Path(__file__).parent / "examples/tiny_plan.json").read_text()))


def test_one_net_per_instance_and_tap_readable_by_die_infra(tmp_path):
    P = plan()
    tn = sorted(q["type"] for q in P.parts.values())[0]
    parts = [n for n, q in P.parts.items() if q["type"] == tn]
    G, count = PG.boxes(P, [f"^{tn}$"], taps=TAPS)
    assert count == {tn: 2} and len(G) == 2 * len(parts)
    part = parts[0]
    x0, y0, x1, y1 = P.rect(part)
    dx, dy = P.to_die(part, (10.0, 20.0))
    m9, m8 = G[f"clk_PROVISIONAL_{part}__clk"]
    assert m9[0] == "M9" and (m9[2], m9[4]) == (y0, y1) and abs((m9[1] + m9[3]) / 2 - dx) < 0.55
    assert m8[0] == "M8" and (m8[1], m8[3]) == (x0, x1) and abs((m8[2] + m8[4]) / 2 - dy) < 0.55
    out = tmp_path / "p.guide"
    PG.write_guides(G, out)
    R = DI.read_guides(out)
    assert set(R) == set(G) and all(MG.CLOCK_NET_RE.search(n) for n in R)
    assert any(L == "M9" for bx in R.values() for L, *_ in bx)             # check_m9_clock clause 1
    got = R[f"clk_PROVISIONAL_{part}__clk"][0]
    assert got[0] == "M9" and all(abs(u - v) < 1e-3 for u, v in zip(got[1:], m9[1:]))


def test_cli_writes_provisional_sidecar_with_pending_lock(tmp_path, monkeypatch):
    src = Path(__file__).parent / "examples/tiny_plan.json"
    tn = sorted(q["type"] for q in json.loads(src.read_text())["partitions"])[0]
    monkeypatch.setattr(PG, "tap_ports", lambda P, t: [("clk", 10.0, 20.0)])
    out = tmp_path / "p.guide"
    assert PG.main([str(src), str(out), "--types", f"^{tn}$"]) == 0
    doc = json.loads(Path(str(out) + ".json").read_text())
    assert doc["provisional"] is True and doc["lock"]["state"].startswith("PENDING") and doc["taps_per_type"] == {tn: 1}


def test_reset_hops_over_a_type_are_reserved_on_the_die_l_route():
    P = plan()
    tn = sorted(q["type"] for q in P.parts.values())[0]
    part = [n for n, q in P.parts.items() if q["type"] == tn][0]
    x0, y0, x1, y1 = P.rect(part)
    inside, outside = ((x0 - 50.0, y0 + 10.0), (x0 + 20.0, y0 + 30.0)), ((x1 + 5000.0, y1 + 5000.0), (x1 + 5100.0, y1 + 5200.0))
    R, hops = PG.reset_boxes(P, [f"^{tn}$"], wires=[("rstw_a.b", "reset", *inside), ("stw_far", "start", *outside)])
    assert hops == 2 and list(R) == ["rst_PROVISIONAL_0_rstw_a_b"]
    assert [b[0] for b in R["rst_PROVISIONAL_0_rstw_a_b"]] == ["M8", "M9"]
    assert MG.RESET_NET_RE.search("rst_PROVISIONAL_0_rstw_a_b") and not MG.CLOCK_NET_RE.search("rst_PROVISIONAL_0_rstw_a_b")


def test_unsolved_taps_are_read_unvalidated_and_recorded(monkeypatch):
    import taps as TP
    P = plan()
    tn = sorted(q["type"] for q in P.parts.values())[0]
    P.types[tn].setdefault("clock", {}).update(tap_mode="density", added_taps=[{"name": "clk_t9", "xy": [5.0, 6.0]}])
    monkeypatch.setattr(schema, "tap_grid", lambda P, t: (_ for _ in ()).throw(ValueError("density added tap clk_t9 violates outline")))
    monkeypatch.setattr(TP, "_density_base", lambda P, t, control=True: [("clk", 1.0, 2.0, 0, 0), ("clk_t1", 3.0, 4.0, 0, 0)])
    monkeypatch.setattr(schema, "core_taps", lambda P, t: [])
    PG.UNVALIDATED.clear()
    assert PG.tap_ports(P, tn) == [("clk", 1.0, 2.0), ("clk_t1", 3.0, 4.0), ("clk_t2", 5.0, 6.0)]
    assert "violates outline" in PG.UNVALIDATED[tn]


def test_cli_reads_the_plan_as_a_tree_path(tmp_path, monkeypatch):
    """a gate row: input in the work dir, repository-relative inputs resolved in the tree"""
    import os
    src = Path(__file__).parent / "examples/tiny_plan.json"
    tn = sorted(q["type"] for q in json.loads(src.read_text())["partitions"])[0]
    seen = {}
    monkeypatch.setattr(PG, "tap_ports", lambda P, t: seen.setdefault("path", str(P.path)) and [("clk", 10.0, 20.0)])
    monkeypatch.setenv("OT_REPO_ROOT", "unset")
    tree = tmp_path / "tree" / "plan_of_record"
    tree.mkdir(parents=True)
    assert PG.main([str(src), str(tmp_path / "g.guide"), "--types", f"^{tn}$", "--repo-root", str(tmp_path / "tree"),
                    "--as-plan-path", str(tree / "x.json")]) == 0
    assert seen["path"] == str(tree / "x.json") and os.environ["OT_REPO_ROOT"] == str((tmp_path / "tree").resolve())
