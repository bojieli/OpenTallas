"""START-TREE-1 tests: --start-tree clock (the start / reset-release tree follows the clock tree, METHODOLOGY 12.16b(iv))."""
import copy
import importlib.util
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location("cap_st", HERE / "count_align_plan.py")
cap = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cap)
import count_align_bind as CAB  # noqa: E402

T = 833.0
AP = T / 8
SEG = 90.0      # ps per spine tree level


def ctx_chain(n=6, seg=SEG, ocv_frac=0.10, fall=0.0):
    """clock spine h -> h0 -> h00 ... ; region Ri hangs off spine node i at 'h'+'0'*i+'1' with two taps (leaf legs
    40 / 60 ps).  ocv = ocv_frac x unshared (late branch) per side, a stand-in for clock_ocv_fn.
    fall (FLOW-ONEMODEL-1): MEASURED fall arrival = rise arrival + fall ps at every tap and node (0 = 50 % duty);
    a callable fall(level) gives a per-level distortion; None = the proof has rise arrivals only."""
    nl, ne, ns, nxy = {}, {}, {}, {}
    taps = {}

    def node(p, t, st):
        nl[p], ne[p], ns[p], nxy[p] = t, t - 2.0, st, [100.0 * len(p), 0.0]
    for i in range(n + 1):
        p = "h" + "0" * i
        node(p, seg * i, i)
    for i in range(n):
        rp = "h" + "0" * i + "1"
        node(rp, seg * i + 50.0, i + 1)
        for j, leg in enumerate((40.0, 60.0)):
            tp = rp + str(j)
            node(tp, nl[rp] + leg, i + 2)
            k = f"t_R{i}_{j}"
            taps[k] = dict(port=k, part=f"R{i}", cppr_node=f"R{i}", tree_path=tp, late_ps=nl[tp], early_ps=ne[tp],
                           stages_from_root=i + 2, xy_um=nxy[tp])
    meta = dict(node_late_ps=nl, node_early_ps=ne, node_stages=ns, node_xy_um=nxy, cppr_node_range_ps={})
    if fall is not None:
        fd = fall if callable(fall) else (lambda lev, f=fall: f)
        meta["node_fall_late_ps"] = {p: v + fd(len(p)) for p, v in nl.items()}
        meta["node_fall_early_ps"] = {p: v + fd(len(p)) for p, v in ne.items()}
        for t in taps.values():
            t["fall_late_ps"] = t["late_ps"] + fd(len(t["tree_path"]))
            t["fall_early_ps"] = t["early_ps"] + fd(len(t["tree_path"]))

    def ocv(a, b, check):
        A, B = taps[a], taps[b]
        f = cap._lcp(A["tree_path"], B["tree_path"])
        return ocv_frac * max(A["late_ps"] - nl[f], B["late_ps"] - nl[f])
    return {"TT": dict(meta=meta, taps=taps, ocv=ocv, rng={})}


def row(port, s, d, dd, up, dn, unsh=500.0):
    return dict(port=port, src=s, dst=d, d_ps=dd, p_up_ps=up, p_dn_ps=dn, unshared_a_ps=unsh, unshared_b_ps=unsh,
                margin_ps=0.0)


def by(out):
    return {o["port"]: o for o in out}


def chain_rows(n=6, wide=380.0):
    """neighbour crossings Ri -> Ri+1 with WIDE region-pair-union intervals (ambiguous as start edges) + a far loop
    R0 -> R(n-1) and its way back"""
    rows = [row(f"x{i}", f"R{i}", f"R{i+1}", 300.0, wide, wide) for i in range(n - 1)]
    rows += [row("far", "R0", f"R{n-1}", 450.0, 200.0, 200.0), row("back", f"R{n-1}", "R0", -450.0, 200.0, 200.0)]
    return rows


def test_default_unchanged_without_start_edges():
    rows = chain_rows()
    a = cap.plan(copy.deepcopy(rows), T, AP, 0.05)
    b = cap.plan(copy.deepcopy(rows), T, AP, 0.05, start_edges=None, start_root=None)
    assert json.dumps(a, sort_keys=True, default=str) == json.dumps(b, sort_keys=True, default=str)
    assert "start_tree" not in a[0] and all("start_hops" not in o for o in a[1])


def test_data_tree_accumulates_ambiguity_clock_tree_does_not():
    rows = chain_rows()
    s0, out0, _ = cap.plan(copy.deepcopy(rows), T, AP, 0.05)
    assert s0["max_path_ambiguous_cycles"] >= 3          # the root cause: ambiguity adds up along the start path
    root, edges, info = cap.clock_start_edges(rows, ctx_chain())
    s1, out1, regs = cap.plan(rows, T, AP, 0.05, start_edges=edges, start_root=root)
    st = s1["start_tree"]
    assert st["start_fail"] == 0 and st["start_clean"] == st["start_edges"] == len(edges)
    assert s1["max_path_ambiguous_cycles"] == 0 and s1["fail"] == 0
    assert all(o["kind"] == "nontree" and o["path_ambiguous_cycles"] == 0 for o in out1)
    worst = max(out0, key=lambda o: o["path_ambiguous_cycles"])
    assert worst["L_width_ps"] - by(out1)[worst["port"]]["L_width_ps"] >= 3 * T - 1   # >= 3 cycles narrower
    # the start tree follows the clock: every region hangs off a spine (virtual) node or another region
    assert {g["region"] for g in regs if not g.get("virtual")} == {f"R{i}" for i in range(6)}
    assert root.startswith("st:") and info["branch_nodes"] >= 4
    # each port's ends: virtual node tap -> region's shortest-leg tap
    e = next(e for e in edges if e["dst"] == "R3")
    assert e["capture"] == "t_R3_0" and e["launch"].startswith("__st__")
    n, bad, wl, wh = cap.mc_check(rows + edges, out1, regs, T, 600)
    assert bad == 0


def test_mc_catches_wrong_start_step():
    rows = chain_rows()
    root, edges, _ = cap.clock_start_edges(rows, ctx_chain())
    s, out, regs = cap.plan(rows, T, AP, 0.05, start_edges=edges, start_root=root)
    n, bad, _, _ = cap.mc_check(rows + edges, out, regs, T, 300)
    assert bad == 0
    g = next(g for g in regs if g["region"] == "R4")
    g["start_from"]["rtl"]["PAD"] += 3                    # mutant: start origin 3 counts late
    n, bad, _, _ = cap.mc_check(rows + edges, out, regs, T, 300)
    assert bad > 0


def test_long_edge_is_retimed_on_tree_nodes():
    """one region far down a slow, high-variation spine: the direct port is too wide, retime stages on spine nodes make
    every segment clean (bounded stages); --start-clean width demands it whatever the phase"""
    mk = lambda: ctx_chain(n=12, seg=150.0, ocv_frac=0.15)  # noqa: E731
    rows = [row("ab", "R0", "R11", 1800.0, 100.0, 100.0), row("ba", "R11", "R0", -1800.0, 100.0, 100.0)]
    root, edges, info = cap.clock_start_edges(rows, mk(), clean_by="width")
    s, out, regs = cap.plan(copy.deepcopy(rows), T, AP, 0.05, start_edges=edges, start_root=root)
    assert 1 <= info["retime_nodes"] <= 8 and s["start_tree"]["start_fail"] == 0
    assert all(e["dst"].startswith("st:") for e in edges if e["retime"])
    assert all(e["p_up_ps"] + e["p_dn_ps"] <= T / 2 - 2 * AP + 1e-9 for e in edges)
    assert s["max_path_ambiguous_cycles"] == 0
    root1, edges1, info1 = cap.clock_start_edges(rows, mk())                  # default: the CA (phase) rule
    assert info1["retime_nodes"] <= info["retime_nodes"]
    root2, edges2, info2 = cap.clock_start_edges(rows, mk(), retime_max=0, clean_by="width")
    s2, _, _ = cap.plan(copy.deepcopy(rows), T, AP, 0.05, start_edges=edges2, start_root=root2)
    assert info2["retime_nodes"] == 0 and s2["start_tree"]["start_fail"] >= 1   # unclean reset release FAILs


def test_bind_and_verify_with_start_ports_region_and_parts():
    rows = chain_rows()
    for r in rows:
        r["src_part"], r["dst_part"] = r["src"], r["dst"]
    root, edges, _ = cap.clock_start_edges(rows, ctx_chain())
    s, out, regs = cap.plan(copy.deepcopy(rows), T, AP, 0.05, start_edges=edges, start_root=root)
    doc = dict(summary=dict(s, period_ps=T, pad=0), regions=regs, crossings=out,
               start_edges=[{k: v for k, v in e.items() if not k.startswith("_")} for e in edges])
    for parts in (None, {r["port"]: (r["src_part"], r["dst_part"]) for r in rows}):
        b = CAB.bind(copy.deepcopy(doc), parts=parts)
        assert b["start_tree"] == "clock" and len(b["start_ports"]) == len(edges)
        v = CAB.verify(b, 600)
        assert v["identity_and_loop_errors"] == [] and v["sim_window_violations"] == 0
        assert v["fundamental_cycles"] == len(rows)
    bad = copy.deepcopy(doc)
    g = next(g for g in bad["regions"] if g["region"] == "R2")
    g["origin_cycles"] += 1
    with pytest.raises(CAB.BindError):
        CAB.bind(bad)


def test_cli_needs_proof_and_clock_variation(tmp_path):
    f = tmp_path / "x.json"
    f.write_text(json.dumps(dict(corners={"TT_x": dict(all=chain_rows())})))
    for extra in ([], ["--sta-proof", str(tmp_path), "--sta-plan", str(f)]):
        with pytest.raises(SystemExit):     # no proof / no --sta-clock-ocv table: refused (12.16b(iv))
            cap.main([str(f), "--corner", "TT_x", "--start-tree", "clock", "--margin-policy", "legacy"] + extra)


def test_die_sta_rechecks_start_ports_on_arrivals():
    """12.16d: the gate re-times every start port on the proof arrivals; a moved sync tap clock FAILs it"""
    import die_sta_related as DSR
    rows = chain_rows()
    ctx = ctx_chain()
    root, edges, _ = cap.clock_start_edges(rows, ctx)
    s, out, regs = cap.plan(rows, T, AP, 0.05, start_edges=edges, start_root=root)
    doc = dict(summary=dict(s, period_ps=T, pad=0), regions=regs, crossings=out,
               start_edges=[{k: v for k, v in e.items() if not k.startswith("_")} for e in edges])
    b = CAB.bind(doc)
    k = ctx["TT"]
    taps = {q: t for q, t in k["taps"].items() if not q.startswith("__st__")}
    old, DSR.CPPR_LCA = DSR.CPPR_LCA, True
    try:
        ok = DSR.count_align_start_ports(b, taps, k["meta"], T, {}, k["ocv"])
        assert len(ok) == len(edges) and all(r["ok"] for r in ok)
        assert not any(q.startswith("__st__") for q in taps)          # virtual pins removed again
        e = next(e for e in edges if e["dst"] == "R3")
        off = T / 2 if b["regions"]["R3"]["edge_fall"] else 0.0
        sh = (off - e["d_ps"]) % T                    # mutant: the sync tap clock moves the phase onto the boundary
        moved = dict(taps)
        moved[e["capture"]] = dict(moved[e["capture"]], late_ps=moved[e["capture"]]["late_ps"] + sh,
                                   early_ps=moved[e["capture"]]["early_ps"] + sh)
        bad = {r["port"]: r for r in DSR.count_align_start_ports(b, moved, k["meta"], T, {}, k["ocv"])}
        assert not bad[e["port"]]["ok"]
        b2 = copy.deepcopy(b)
        b2["start_ports"][e["port"]]["capture"] = "no_such_tap"
        miss = {r["port"]: r for r in DSR.count_align_start_ports(b2, taps, k["meta"], T, {}, k["ocv"])}
        assert miss[e["port"]]["ok"] is False and miss[e["port"]]["reason"] == "no taps"
    finally:
        DSR.CPPR_LCA = old


def ctx_deep(depth=6, seg=130.0, feed=120.0, ocv_frac=0.15, fall=0.0, extra=()):
    """region A (root h0, below the die root by a short feed) and region B fed THROUGH A's root (B root h02); each region
    has two taps `depth` levels of `seg` ps below its root (big-partition in-region insertion).
    fall (FLOW-ONEMODEL-1, as ctx_chain): MEASURED fall arrival = rise + fall ps at every tap and node; None = rise only."""
    nl, ne, ns, nxy = {}, {}, {}, {}
    taps = {}

    def node(p, t, st):
        nl[p], ne[p], ns[p], nxy[p] = t, t - 2.0, st, [50.0 * len(p), 0.0]
    node("h", 0.0, 0)
    node("h0", feed, 1)                       # A root
    node("h02", 2 * feed, 2)                  # B root, fed through A's root
    for rp, _ in extra:                       # more regions fed through A's root (multi-feed A)
        node(rp, 2 * feed, 2)
    for rp, part in (("h0", "A"), ("h02", "B")) + tuple(extra):
        for j in range(2):
            p = rp + str(j)
            node(p, nl[rp] + seg, ns[rp] + 1)
            for i in range(1, depth):
                p = p + "0"
                node(p, nl[rp] + seg * (i + 1), ns[rp] + i + 1)
            k = f"t_{part}_{j}"
            taps[k] = dict(port=k, part=part, cppr_node=part, tree_path=p, late_ps=nl[p] + 3.0 * j,
                           early_ps=ne[p] + 3.0 * j, stages_from_root=ns[p], xy_um=nxy[p])
    meta = dict(node_late_ps=nl, node_early_ps=ne, node_stages=ns, node_xy_um=nxy, cppr_node_range_ps={})
    if fall is not None:
        meta["node_fall_late_ps"] = {p: v + fall for p, v in nl.items()}
        meta["node_fall_early_ps"] = {p: v + fall for p, v in ne.items()}
        for t in taps.values():
            t["fall_late_ps"], t["fall_early_ps"] = t["late_ps"] + fall, t["early_ps"] + fall

    def ocv(a, b, check):
        A, B = taps[a], taps[b]
        f = cap._lcp(A["tree_path"], B["tree_path"])
        return ocv_frac * max(A["late_ps"] - nl[f], B["late_ps"] - nl[f])
    return {"TT": dict(meta=meta, taps=taps, ocv=ocv, rng={})}


def test_retime_up_climbs_launch_region_to_fork():
    """DIE-S81-13: the launch is a leaf deep in its own region (in-region insertion alone makes every capture-side
    segment too wide); --start-retime-up puts retime flops on ANCESTORS of the launch tap (up to the fork), then down the
    capture path; every port width-clean.  Default (off) leaves the port unclean (unchanged behaviour)."""
    rows = [row("ab", "A", "B", 0.0, 100.0, 100.0), row("ba", "B", "A", 0.0, 100.0, 100.0)]
    r0, e0, i0 = cap.clock_start_edges(rows, ctx_deep(), clean_by="width")
    s0, _, _ = cap.plan(copy.deepcopy(rows), T, AP, 0.05, start_edges=e0, start_root=r0)
    assert s0["start_tree"]["start_fail"] >= 1                     # default: the deep launch leaf stays unclean
    r1, e1, i1 = cap.clock_start_edges(rows, ctx_deep(), clean_by="width", retime_up=True)
    s1, _, _ = cap.plan(copy.deepcopy(rows), T, AP, 0.05, start_edges=e1, start_root=r1)
    assert s1["start_tree"]["start_fail"] == 0 and s1["max_path_ambiguous_cycles"] == 0
    assert all(e["p_up_ps"] + e["p_dn_ps"] <= T / 2 - 2 * AP + 1e-9 for e in e1)
    la = ctx_deep()["TT"]["taps"]["t_A_0"]["tree_path"]             # A's launch leaf path
    up = [e for e in e1 if e["retime"] and e["launch"] == "t_A_0"]
    assert len(up) == 1 and up[0]["dst"].startswith("st:") and up[0]["capture"].startswith("__st__")
    upp = up[0]["capture"][6:]                                        # the up stage's tree node
    assert la.startswith(upp) and len(upp) < len(la)                 # climbs to an ancestor of the A leaf
    assert all(e.get("fall_lo") is not None for e in e1)          # every stage judged on the MEASURED fall too
    assert 1 <= i1["retime_nodes"] <= 8
    # same answer as default when nothing needs to climb (phase rule on the chain fixture)
    rows2 = chain_rows()
    a = cap.clock_start_edges(rows2, ctx_chain())
    b = cap.clock_start_edges(rows2, ctx_chain(), retime_up=True)
    assert json.dumps(a, sort_keys=True, default=str) == json.dumps(b, sort_keys=True, default=str)


def test_retime_up_cli_needs_clock_tree(tmp_path):
    f = tmp_path / "x.json"
    f.write_text(json.dumps(dict(corners={"TT_x": dict(all=chain_rows())})))
    with pytest.raises(SystemExit):
        cap.main([str(f), "--corner", "TT_x", "--start-retime-up"])


def test_retime_up_fails_closed_without_measured_fall():
    """FLOW-ONEMODEL-1 composition: retime_up judges each candidate stage with the gate's pair function
    (die_sta_related.ca_pair_interval, rise AND measured fall, as sta_port_intervals); a rise-only proof leaves no
    width-clean stage, so the port stays unclean (fail closed), never rise + T/2."""
    rows = [row("ab", "A", "B", 0.0, 100.0, 100.0), row("ba", "B", "A", 0.0, 100.0, 100.0)]
    r, e, _ = cap.clock_start_edges(rows, ctx_deep(fall=None), clean_by="width", retime_up=True)
    s, _, _ = cap.plan(copy.deepcopy(rows), T, AP, 0.05, start_edges=e, start_root=r)
    assert s["start_tree"]["start_fail"] >= 1


def test_retime_up_stage_interval_equals_gate_pair_interval():
    """plan == gate: the retime_up stage's rise and fall intervals are die_sta_related.ca_pair_interval on its taps"""
    import die_sta_related as DSR
    rows = [row("ab", "A", "B", 0.0, 100.0, 100.0), row("ba", "B", "A", 0.0, 100.0, 100.0)]
    c = ctx_deep(fall=7.0)
    _, e1, _ = cap.clock_start_edges(rows, c, clean_by="width", retime_up=True)
    up = [x for x in e1 if x["retime"] and x["launch"] == "t_A_0"][0]
    tp = c["TT"]["taps"]
    old, DSR.CPPR_LCA = DSR.CPPR_LCA, True
    try:
        r = DSR.ca_pair_interval(tp[up["launch"]], tp[up["capture"]], up["launch"], up["capture"], {}, c["TT"]["ocv"])
        f = DSR.ca_pair_interval(tp[up["launch"]], tp[up["capture"]], up["launch"], up["capture"], {}, c["TT"]["ocv"],
                                 "fall")
    finally:
        DSR.CPPR_LCA = old
    assert abs((up["d_ps"] - up["p_dn_ps"]) - r[0]) < 1e-6 and abs((up["d_ps"] + up["p_up_ps"]) - r[1]) < 1e-6
    assert abs(up["fall_lo"] - f[0]) < 1e-6 and abs(up["fall_hi"] - f[1]) < 1e-6


def test_retime_up_multi_feed_region_one_tree():
    """DIE-QC-13: region A feeds B, C and D through its root; every child climbs from the same A launch leaf to the same
    ancestor.  The up stage is built ONCE and shared (no duplicate fork retime node), the start graph is one tree from
    the root, and every port is clean."""
    rows = [row(a + b, a, b, 0.0, 100.0, 100.0) for a, b in (("A", "B"), ("A", "C"), ("A", "D"))]
    c = ctx_deep(extra=(("h03", "C"), ("h04", "D")))
    r, e, _ = cap.clock_start_edges(rows, c, clean_by="width", retime_up=True)
    up = [x for x in e if x["retime"] and x["src"] == "A"]
    assert len(up) == 1                                                # one shared up stage, not one per child
    dsts = [x["dst"] for x in e]
    assert len(dsts) == len(set(dsts))                                 # each node has one parent
    cap.start_tree_check(r, e)
    s, _, _ = cap.plan(copy.deepcopy(rows), T, AP, 0.05, start_edges=e, start_root=r)
    assert s["start_tree"]["start_fail"] == 0


def test_start_tree_check_fails_closed():
    """a duplicate node (two parents) or an unreached node raises: the plan never runs on a start graph that is not a tree"""
    e = [dict(src="R", dst="st:x"), dict(src="R", dst="st:x")]
    with pytest.raises(ValueError, match="not a tree"):
        cap.start_tree_check("R", e)
    with pytest.raises(ValueError, match="not reached"):
        cap.start_tree_check("R", [dict(src="R", dst="A"), dict(src="Q", dst="B")])


def test_physical_reach_keeps_stages_and_retimes_phase_clean_chain():
    rows = chain_rows(12)
    _, default, _ = cap.clock_start_edges(rows, ctx_chain(12, seg=5))
    _, bounded, info = cap.clock_start_edges(rows, ctx_chain(12, seg=5), max_hop_um=150, retime_max=32)
    assert len(bounded) > len(default)
    assert info['reach_fail'] == 0 and info['retime_nodes'] > 0
    assert all(e['hop_um'] <= 150 and e['clean_ok'] for e in bounded)
    # The additional registered edges enter the existing boot/path price calculation.
    s, _, regs = cap.plan(rows, T, AP, 0.05, start_edges=bounded, start_root=info['root'])
    assert s['start_tree']['start_fail'] == 0
    old, _, _ = cap.plan(rows, T, AP, 0.05, start_edges=default, start_root=info['root'])
    assert s['max_tree_depth'] > old['max_tree_depth']
    assert max(g['origin_cycles'] for g in regs) > 3
    assert all('hop_um' in g['start_from'] for g in regs if g['start_from'])


def test_physical_reach_fails_closed_without_intermediate_nodes():
    _, edges, info = cap.clock_start_edges(chain_rows(), ctx_chain(), max_hop_um=50)
    assert info['reach_fail'] > 0
    assert any(e['hop_um'] > 50 and not e['clean_ok'] for e in edges)
    c = ctx_chain()
    del c['TT']['meta']['node_xy_um']
    with pytest.raises(ValueError, match='coordinates'):
        cap.clock_start_edges(chain_rows(), c, max_hop_um=405)
    with pytest.raises(ValueError, match='finite and positive'):
        cap.clock_start_edges(chain_rows(), ctx_chain(), max_hop_um=float('nan'))


def test_capture_override_uses_actual_declared_region_tap():
    _, edges, _ = cap.clock_start_edges(chain_rows(), ctx_chain(), capture_taps={'R3':'t_R3_1'})
    assert next(e for e in edges if e['dst']=='R3')['capture']=='t_R3_1'
    for bad in [{'R3':'t_R4_0'}, {'R3':'invented'}, {'R99':'t_R3_0'}]:
        with pytest.raises(ValueError, match='measured proof tap'):
            cap.clock_start_edges(chain_rows(), ctx_chain(), capture_taps=bad)


def test_fixed_launch_clock_and_actual_pin_coordinates_are_distinct():
    c=ctx_chain()
    c['TT']['taps']['t_R0_1']['tree_path']=c['TT']['taps']['t_R1_0']['tree_path']
    root, edges, _ = cap.clock_start_edges(chain_rows(), c,launch_taps={'R0':'t_R0_1'},max_hop_um=405,
        endpoint_xy={'capture':{'R3':[9000,300]}})
    launched=[e for e in edges if e['src']=='R0']
    assert root=='R0' and launched and all(e['launch']=='t_R0_1' for e in launched)
    target=next(e for e in edges if e['dst']=='R3')
    assert target['hop_um']>8000 and not target['clean_ok']
    for bad in [{'launch':{'R2':[float('nan'),0]}},{'invented':{}}]:
        with pytest.raises(ValueError,match='endpoint coordinates'):
            cap.clock_start_edges(chain_rows(),ctx_chain(),endpoint_xy=bad)
    with pytest.raises(ValueError,match='measured proof tap'):
        cap.clock_start_edges(chain_rows(),ctx_chain(),launch_taps={'R2':'t_R3_0'})


def test_native_start_clocks_reject_nearest_phase_substitution():
    rows = [dict(src='A', dst='B', src_part='pa', dst_part='pb')]
    taps = {'t_pa__clk': dict(part='pa'), 't_pb__clk': dict(part='pb'),
            't_pa__clk_t0': dict(part='pa')}
    ctx = {'TT': dict(taps=taps), 'FF': dict(taps=taps)}
    assert cap.native_start_clocks(rows, ctx) == {'A': 't_pa__clk', 'B': 't_pb__clk'}
    bad = copy.deepcopy(ctx)
    del bad['FF']['taps']['t_pa__clk']
    with pytest.raises(ValueError, match='every corner'):
        cap.native_start_clocks(rows, bad)


def test_partition_origin_split_preserves_data_hulls():
    rows = [dict(src='r', dst='s', src_part='pa', dst_part='pb', d_ps=47., p_dn_ps=20., p_up_ps=35.),
            dict(src='r', dst='s', src_part='pc', dst_part='pb', d_ps=48., p_dn_ps=21., p_up_ps=36.)]
    ctx = {'TT': dict(taps={f't_{p}__clk': dict(part=p) for p in ('pa', 'pb', 'pc')})}
    with pytest.raises(ValueError, match='split its origins'):
        cap.native_start_clocks(rows, ctx)
    old = [(r['d_ps'], r['p_dn_ps'], r['p_up_ps']) for r in rows]
    assert cap.partition_start_origins(rows) is rows
    assert [(r['src'], r['dst']) for r in rows] == [('pa', 'pb'), ('pc', 'pb')]
    assert [(r['d_ps'], r['p_dn_ps'], r['p_up_ps']) for r in rows] == old
    assert len(cap.native_start_clocks(rows, ctx)) == 3
    with pytest.raises(ValueError, match='actual src_part'):
        cap.partition_start_origins([dict(src='a', dst='b')])


def test_real_boot_root_preserved_with_reversed_clock_links():
    ctx = ctx_chain()
    rows = [dict(port='p', src='R0', dst='R5', d_ps=0., p_dn_ps=0., p_up_ps=0.)]
    root, edges, info = cap.clock_start_edges(rows, ctx, root_region='R5', retime_up=True)
    assert root == 'R5'
    cap.start_tree_check(root, edges)
    assert any(e['dst'] == 'R0' for e in edges)
    assert all(e['dst'] != 'R5' for e in edges)
    with pytest.raises(ValueError, match='not a real data region'):
        cap.clock_start_edges(rows, ctx, root_region='absent')
def test_data_count_frames_can_be_clock_tree_leaves():
    # A physical partition can have a clock root above other partitions. START
    # count origins must not become internal clock forwarding nodes in this form.
    rows=chain_rows()
    root,edges,info=cap.clock_start_edges(rows,ctx_chain(),leaf_origins=True)
    cap.start_tree_check(root,edges)
    parts={r[k] for r in rows for k in ('src','dst')}
    assert root.startswith('st:')
    assert parts <= {e['dst'] for e in edges}
    assert not parts & {e['src'] for e in edges}
    assert all(e['clean_ok'] for e in edges)
    assert info['leaf_origins']


def test_die_sta_ambiguous_start_port_judged_by_bind_simulation():
    """START-AMB-MC-1: a plan-declared AMBIGUOUS start edge (sync_values 2) passes on the bind's start-up simulation
    (0 window violations) when the STA sync count is one the simulation drew; no report / violations / a count outside
    the simulated set fail closed."""
    import die_sta_related as DSR
    rows = chain_rows()
    ctx = ctx_chain()
    root, edges, _ = cap.clock_start_edges(rows, ctx)
    s, out, regs = cap.plan(rows, T, AP, 0.05, start_edges=edges, start_root=root)
    doc = dict(summary=dict(s, period_ps=T, pad=0), regions=regs, crossings=out,
               start_edges=[{k: v for k, v in e.items() if not k.startswith("_")} for e in edges])
    b = CAB.bind(doc)
    k = ctx["TT"]
    taps = {q: t for q, t in k["taps"].items() if not q.startswith("__st__")}
    e = next(e for e in edges if e["dst"] == "R3")
    amb = copy.deepcopy(b)
    amb["regions"]["R3"].update(sync_values=2, start_skew_limit_ps=None,
                                sample_lo_ps=amb["start_ports"][e["port"]]["d_lo_ps"],
                                sample_hi_ps=amb["start_ports"][e["port"]]["d_hi_ps"])
    old, DSR.CPPR_LCA = DSR.CPPR_LCA, True
    try:
        run = lambda bb, tp=taps: {r["port"]: r for r in DSR.count_align_start_ports(bb, dict(tp), k["meta"], T, {},
                                                                                     k["ocv"])}
        r0 = run(amb)[e["port"]]                     # no simulation report: unchanged fail-closed behaviour
        assert r0["ok"] is False and "simulation" in r0["reason"]
        amb["report"] = dict(verify=dict(identity_and_loop_errors=[], sim_window_violations=0))
        r1 = run(amb)[e["port"]]
        assert r1["ok"] is True and r1["sta_counts"] and set(r1["sta_counts"]) <= set(r1["mc_counts"])
        bad = copy.deepcopy(amb)
        bad["report"]["verify"]["sim_window_violations"] = 3
        assert run(bad)[e["port"]]["ok"] is False
        moved = dict(taps)                           # capture clock one full period later: a count never simulated
        moved[e["capture"]] = dict(moved[e["capture"]], late_ps=moved[e["capture"]]["late_ps"] + T,
                                   early_ps=moved[e["capture"]]["early_ps"] + T)
        r3 = run(amb, moved)[e["port"]]
        assert r3["ok"] is False and "outside" in r3["reason"]
        assert all(r["ok"] for p, r in run(amb).items() if p != e["port"])   # clean ports keep the old rule
    finally:
        DSR.CPPR_LCA = old


def test_plan_exit_unclean_start_covered_by_mc():
    """START-AMB-MC-1: unclean start ports fail the plan only without a passing start-up MC over the start edges"""
    base = dict(fail=0, regions_reached=4, regions=4, start_tree=dict(start_fail=3))
    s = copy.deepcopy(base)
    assert cap.exit_code(s, True) == 1                                   # no MC: old behaviour
    s = copy.deepcopy(base); s["mc"] = dict(chips=300, violations=2)
    assert cap.exit_code(s, True) == 1                                   # MC violations: still fails
    s = copy.deepcopy(base); s["mc"] = dict(chips=300, violations=0)
    assert cap.exit_code(s, False) == 1                                  # MC did not include start edges
    s = copy.deepcopy(base); s["mc"] = dict(chips=300, violations=0)
    assert cap.exit_code(s, True) == 0 and s["start_tree"]["mc_covered"]["ports"] == 3
    s = copy.deepcopy(base); s["mc"] = dict(chips=300, violations=0); s["fail"] = 1
    assert cap.exit_code(s, True) == 1                                   # crossing failures are untouched
    s = dict(fail=0, regions_reached=4, regions=4)
    assert cap.exit_code(s, False) == 0                                  # no start tree: unchanged


# ---- --start-solved: the reach re-measured from the solved START legs (DIE-HEAD 12-22, COORD) -------------------------------------------
import hashlib


def _solved(parts, plan_sha="p" * 64, path="solved.json", **kw):
    return dict(parts=parts, path=path, sha256="s" * 64, plan_sha256=plan_sha, stages_sha256=None, **kw)


def _leg(n):
    return [{"from": [100.0, 100.0], "to": [100.0 + n, 100.0]}]


def _failing(max_hop=50):
    _, edges, info = cap.clock_start_edges(chain_rows(), ctx_chain(), max_hop_um=max_hop)
    return [e["dst"] for e in edges if e["hop_um"] > max_hop and not e["retime"] and not e["dst"].startswith("st:")], info


def _parts(edges):
    return {e["dst"]: e for e in edges if not e["retime"] and not e["dst"].startswith("st:")}


def test_start_solved_default_unchanged_and_remeasures_from_coordinates():
    bad, info0 = _failing()
    assert bad and info0["reach_fail"] >= len(bad)
    _, same, info_n = cap.clock_start_edges(chain_rows(), ctx_chain(), max_hop_um=50, solved=None)
    assert info_n["reach_fail"] == info0["reach_fail"] and "start_solved" not in info_n
    _, edges, info = cap.clock_start_edges(chain_rows(), ctx_chain(), max_hop_um=50, solved=_solved({p: _leg(40) for p in bad}))
    pe = _parts(edges)
    assert info["start_solved"]["edges_remeasured"] == len(bad) and info["start_solved"]["max_leg_um"] == 40.0
    assert all(pe[p]["hop_um"] == 40.0 and pe[p]["hop_pre_solve_um"] > 50 and pe[p]["clean_ok"] for p in bad)
    assert info["start_solved"]["parts"] == len(bad)


def test_start_solved_leg_over_the_reach_stays_a_failure():
    bad, _ = _failing()
    _, edges, info = cap.clock_start_edges(chain_rows(), ctx_chain(), max_hop_um=50, solved=_solved({p: _leg(51) for p in bad}))
    pe = _parts(edges)
    assert info["start_solved"]["over_max_hop"] == len(bad) and all(not pe[p]["clean_ok"] and pe[p]["hop_um"] == 51.0 for p in bad)
    one = {p: _leg(40) for p in bad}; one[bad[0]] = _leg(40) + [{"from": [0, 0], "to": [30, 30]}]       # an edge is as long as its longest leg
    _, e1, i1 = cap.clock_start_edges(chain_rows(), ctx_chain(), max_hop_um=50, solved=_solved(one))
    p1 = _parts(e1)
    assert p1[bad[0]]["hop_um"] == 60.0 and not p1[bad[0]]["clean_ok"] and i1["start_solved"]["over_max_hop"] == 1
    assert all(p1[p]["clean_ok"] for p in bad[1:])


def test_start_solved_missing_stage_stays_a_failure_and_unknown_port_is_an_error():
    bad, _ = _failing()
    part = {p: _leg(40) for p in bad[:-1]}
    _, edges, info = cap.clock_start_edges(chain_rows(), ctx_chain(), max_hop_um=50, solved=_solved(part))
    pe = _parts(edges)
    assert pe[bad[-1]]["hop_um"] > 50 and not pe[bad[-1]]["clean_ok"] and "hop_pre_solve_um" not in pe[bad[-1]]     # unlisted: pre-solve reach failure kept
    assert all(pe[p]["clean_ok"] for p in bad[:-1])
    with pytest.raises(ValueError, match="not destinations of the start tree"):
        cap.clock_start_edges(chain_rows(), ctx_chain(), max_hop_um=50, solved=_solved(dict(part, **{"nope": _leg(5)})))


def _stages_doc():
    st = [dict(id="b0", region="st:h", parent=None, root=True, clock_pin_xy_um=[0.0, 0.0]),
          dict(id="b1", region="st:h0", parent="st:h", clock_pin_xy_um=[100.0, 0.0]),
          dict(id="b2", region="st:h00", parent="st:h0", clock_pin_xy_um=[200.0, 0.0])]
    return dict(schema="ot_start_stages/1", stages=st, die_outputs=[dict(dst_part="P1", stage="b2")])


GOOD_LEGS = [{"from": [0.0, 0.0], "to": [100.0, 0.0]}, {"from": [100.0, 0.0], "to": [200.0, 0.0]}, {"from": [200.0, 0.0], "to": [250.0, 10.0]}]
PINS = lambda plan, parts: {p: [250.0, 10.0] for p in parts}          # the built plan's cland_tstart_in pin (die um), injected


def _mk(tmp_path, parts=None, stages_mut=None, record=True, plan_sha_in_kit=None, **over):
    """-> (solved file, plan file, kit dir): a consistent trio unless overridden.  The kit dir is what the BUILD wrote: kit.json with die_cells_file
    {name, sha256} and the copy of the stages file"""
    plan = tmp_path / "plan.json"; plan.write_text(json.dumps(dict(die=dict(outline_um=[1000.0, 1000.0]))))
    psha = hashlib.sha256(plan.read_bytes()).hexdigest()
    sd = _stages_doc()
    if stages_mut: stages_mut(sd)
    kit = tmp_path / "kit"; (kit / "die_cells").mkdir(parents=True)
    sf = kit / "die_cells" / "start_stages.json"; sf.write_text(json.dumps(sd))
    ssha = hashlib.sha256(sf.read_bytes()).hexdigest()
    kj = dict(plan_sha256=plan_sha_in_kit or psha)
    if record: kj["die_cells_file"] = dict(name="die_cells/start_stages.json", sha256=ssha)
    (kit / "kit.json").write_text(json.dumps(kj))
    d = dict(schema="ot_start_solved/1", plan_sha256=psha, stages_sha256=ssha, parts=parts if parts is not None else {"P1": GOOD_LEGS})
    d.update(over)
    f = tmp_path / "solved.json"; f.write_text(json.dumps(d)); _record(kit)
    return f, plan, kit


_RECS = {}


def _record(kit):
    """the build job's write-once record of the kit as built (outside the kit dir); a kit that records nothing has none"""
    import kit_record as KR
    try:
        _RECS[str(kit)] = KR.write(kit, Path(kit).parent / "kit_records")[0]
    except ValueError:
        _RECS.pop(str(kit), None)


def _load(f, plan, kit, **kw):
    rec = kw.pop("kit_record", _RECS.get(str(kit)))
    return cap.load_start_solved(f, plan, kit, pins_of=kw.pop("pins_of", PINS), kit_record=rec)


def test_load_start_solved_accepts_a_consistent_trio_and_records_the_kit(tmp_path):
    f, plan, kit = _mk(tmp_path)
    ok = _load(f, plan, kit)
    sha = hashlib.sha256((kit / "die_cells" / "start_stages.json").read_bytes()).hexdigest()
    assert ok["stages_sha256"] == sha and ok["stages_verified_parts"] == 1 and ok["stages_recorded_by_build"] is True and ok["kit_dir"] == str(kit)
    assert ok["sha256"] == hashlib.sha256(f.read_bytes()).hexdigest() and ok["plan_sha256"] == hashlib.sha256(plan.read_bytes()).hexdigest()


def test_load_start_solved_fails_closed_on_the_file(tmp_path):
    f, plan, kit = _mk(tmp_path)
    with pytest.raises(ValueError, match="made for plan"):                       # another plan's sha
        _load(_mk(tmp_path / "a" if (tmp_path / "a").mkdir() is None else tmp_path, plan_sha256="b" * 64)[0], plan, kit)
    with pytest.raises(ValueError, match="unreadable"):                          # missing file
        _load(tmp_path / "none.json", plan, kit)
    with pytest.raises(ValueError, match="unreadable"):                          # missing plan
        _load(f, tmp_path / "noplan.json", kit)
    for k, (kw, msg) in enumerate(((dict(schema="x/1"), "ot_start_solved/1"), (dict(parts={"P1": []}), "no legs"),
                    (dict(parts={"P1": [{"from": [0, 0], "to": [float("nan"), 1]}]}), "finite"), (dict(parts={"P1": [{"from": [0, 0]}]}), "finite"))):
        sub = tmp_path / f"v{k}"; sub.mkdir()
        g, p, kd = _mk(sub, **kw)
        with pytest.raises(ValueError, match=msg):
            _load(g, p, kd)


def test_the_stages_must_be_recorded_by_the_build_and_the_record_must_hold(tmp_path):
    f, plan, kit = _mk(tmp_path)
    d = json.loads(f.read_text()); del d["stages_sha256"]; f.write_text(json.dumps(d))
    with pytest.raises(ValueError, match="no stages_sha256"):
        _load(f, plan, kit)
    d["stages_sha256"] = "c" * 64; f.write_text(json.dumps(d))
    with pytest.raises(ValueError, match="not the stages the build recorded"):   # the file names other stages than the kit recorded
        _load(f, plan, kit)
    g, p2, k2 = _mk(tmp_path / "b" if (tmp_path / "b").mkdir() is None else tmp_path)
    with pytest.raises(ValueError, match="--start-solved-kit"):                  # no kit given
        _load(g, p2, None)
    with pytest.raises(ValueError, match="kit.json unreadable"):
        _load(g, p2, tmp_path / "nokit", kit_record=_RECS[str(k2)])
    h, p3, k3 = _mk(tmp_path / "c" if (tmp_path / "c").mkdir() is None else tmp_path, record=False)
    with pytest.raises(ValueError, match="records no die_cells_file sha256"):    # the build recorded nothing: NOT_PROVEN
        _load(h, p3, k3)
    i, p4, k4 = _mk(tmp_path / "d" if (tmp_path / "d").mkdir() is None else tmp_path)
    (k4 / "die_cells" / "start_stages.json").write_text(json.dumps(dict(_stages_doc(), note="hand edited")))
    with pytest.raises(ValueError, match="not the one the build recorded|is not the file kit.json records"):      # a hand-edited stages file in the kit
        _load(i, p4, k4)
    j2, p5, k5 = _mk(tmp_path / "e" if (tmp_path / "e").mkdir() is None else tmp_path, plan_sha_in_kit="d" * 64)
    with pytest.raises(ValueError, match="kit was built from plan"):             # a kit of another plan
        _load(j2, p5, k5)


def test_fabricated_stages_file_with_matching_legs_and_own_sha_is_refused(tmp_path):
    """PR-REVIEW-2's bypass: one root stage per failing part at [10,10], legs that match it, the fabricated file's own sha in the legs file: the two files
    only vouch for each other.  The kit's record (made by the build from the real stages) does not name it, so it is refused."""
    f, plan, kit = _mk(tmp_path)
    fake = dict(schema="ot_start_stages/1", stages=[dict(id="x0", region="st:x", parent=None, root=True, clock_pin_xy_um=[10.0, 10.0])],
                die_outputs=[dict(dst_part="P1", stage="x0")])
    fk = tmp_path / "fake_stages.json"; fk.write_text(json.dumps(fake))
    d = json.loads(f.read_text()); d["stages_sha256"] = hashlib.sha256(fk.read_bytes()).hexdigest()
    d["parts"] = {"P1": [{"from": [10.0, 10.0], "to": [250.0, 10.0]}]}; f.write_text(json.dumps(d))
    with pytest.raises(ValueError, match="not the stages the build recorded"):
        _load(f, plan, kit)
    # even with the kit's copy replaced by the fabricated file the build's record no longer matches
    (kit / "die_cells" / "start_stages.json").write_bytes(fk.read_bytes())
    with pytest.raises(ValueError, match="not the one the build recorded|is not the file kit.json records"):
        _load(f, plan, kit)


def test_the_part_start_pin_is_the_built_plans_not_the_files(tmp_path):
    f, plan, kit = _mk(tmp_path)
    with pytest.raises(ValueError, match="not the built plan's pin"):            # file says [250,10], the plan's pin is elsewhere
        _load(f, plan, kit, pins_of=lambda p, parts: {x: [260.0, 10.0] for x in parts})
    with pytest.raises(ValueError, match="not the built plan's pin"):            # the plan has no such pin
        _load(f, plan, kit, pins_of=lambda p, parts: {x: None for x in parts})
    near = [dict(g) for g in GOOD_LEGS]; near[2] = {"from": [200.0, 0.0], "to": [250.0004, 10.0]}
    g, p2, k2 = _mk(tmp_path / "n" if (tmp_path / "n").mkdir() is None else tmp_path, parts={"P1": near})
    assert _load(g, p2, k2)["parts"]["P1"][-1]["to"] == [250.0, 10.0]            # the measured end is the plan's pin


def test_legs_must_match_the_placed_stages_in_number_and_end_points(tmp_path):
    n = [0]
    def run(parts=None, mut=None):
        n[0] += 1; sub = tmp_path / f"c{n[0]}"; sub.mkdir()
        f, plan, kit = _mk(sub, parts=parts, stages_mut=mut)
        return _load(f, plan, kit)
    run()                                                                          # the control passes
    with pytest.raises(ValueError, match="2 legs, the placed chain"):             # one leg fewer than the chain
        run(parts={"P1": GOOD_LEGS[:2]})
    with pytest.raises(ValueError, match="4 legs"):                                # one leg more
        run(parts={"P1": GOOD_LEGS + [{"from": [250.0, 10.0], "to": [260.0, 10.0]}]})
    moved = [dict(g) for g in GOOD_LEGS]; moved[1] = {"from": [100.0, 0.0], "to": [200.0, 5.0]}
    with pytest.raises(ValueError, match="leg 1 end points differ"):               # a middle end point is not the placed pin
        run(parts={"P1": moved})
    start = [dict(g) for g in GOOD_LEGS]; start[0] = {"from": [1.0, 0.0], "to": [100.0, 0.0]}
    with pytest.raises(ValueError, match="leg 0 end points differ"):
        run(parts={"P1": start})
    last = [dict(g) for g in GOOD_LEGS]; last[2] = {"from": [201.0, 0.0], "to": [250.0, 10.0]}
    with pytest.raises(ValueError, match="leg 2 end points differ"):               # the last leg must start at the last placed stage
        run(parts={"P1": last})
    with pytest.raises(ValueError, match="no placed stage feeds"):                 # a part no placed stage feeds
        run(parts={"P1": GOOD_LEGS, "P9": GOOD_LEGS})
    def move_stage(sd): sd["stages"][1]["clock_pin_xy_um"] = [100.0, 3.0]          # the placed stage moved: the old leg list is wrong
    with pytest.raises(ValueError, match="end points differ"):
        run(mut=move_stage)


def test_legs_are_derived_from_the_placed_stages_not_taken_from_the_file(tmp_path):
    near = [dict(g) for g in GOOD_LEGS]; near[1] = {"from": [100.0004, 0.0], "to": [199.9996, 0.0]}      # within the 1e-3 um comparison tolerance
    f, plan, kit = _mk(tmp_path, parts={"P1": near})
    assert _load(f, plan, kit)["parts"]["P1"] == GOOD_LEGS


def test_root_outline_and_gaps(tmp_path):
    n = [0]
    def run(parts=None, mut=None, pins=None):
        n[0] += 1; sub = tmp_path / f"d{n[0]}"; sub.mkdir()
        f, plan, kit = _mk(sub, parts=parts, stages_mut=mut)
        return _load(f, plan, kit, **({"pins_of": pins} if pins else {}))
    def notroot(sd): sd["stages"][0]["root"] = False
    with pytest.raises(ValueError, match="does not start at the root"):
        run(mut=notroot)
    def orphan(sd): sd["stages"][1]["parent"] = "st:nowhere"                         # a gap in the chain: the walk ends below the root
    with pytest.raises(ValueError, match="does not start at the root"):
        run(mut=orphan)
    def outside(sd): sd["stages"][2]["clock_pin_xy_um"] = [1.0e6, 0.0]
    with pytest.raises(ValueError, match="outside the die outline"):
        run(mut=outside)
    far = [dict(g) for g in GOOD_LEGS]; far[2] = {"from": [200.0, 0.0], "to": [1.0e6, 0.0]}        # a part pin far outside the die
    with pytest.raises(ValueError, match="START pin is outside the die outline"):
        run(parts={"P1": far}, pins=lambda p, parts: {x: [1.0e6, 0.0] for x in parts})


def test_the_reviewers_bypasses_are_rejected(tmp_path):
    """6 parts each with one leg [0,0]->[0,0] and no stages sha; legs of 1e6 um: neither may reach clean_ok"""
    f, plan, kit = _mk(tmp_path, parts={f"P{i}": [{"from": [0, 0], "to": [0, 0]}] for i in range(6)}, stages_sha256=None)
    with pytest.raises(ValueError, match="no stages_sha256"):
        _load(f, plan, kit)
    g, p2, k2 = _mk(tmp_path / "z" if (tmp_path / "z").mkdir() is None else tmp_path, parts={"P1": [{"from": [0, 0], "to": [0, 0]}]})
    with pytest.raises(ValueError, match="1 legs, the placed chain"):
        _load(g, p2, k2)
    h, p3, k3 = _mk(tmp_path / "y" if (tmp_path / "y").mkdir() is None else tmp_path, parts={"P1": [{"from": [0, 0], "to": [1e6, 0]}] * 3})
    with pytest.raises(ValueError, match="outside the die outline|end points differ"):
        _load(h, p3, k3)


def test_start_solved_cli_needs_clock_tree_and_reach(tmp_path):
    f = tmp_path / "rows.json"; f.write_text("[]")
    for extra in (["--start-solved", "x.json"], ["--start-tree", "clock", "--start-solved", "x.json"]):
        with pytest.raises(SystemExit):
            cap.main([str(f), "--corner", "TT_x", "--margin-policy", "legacy"] + extra)
