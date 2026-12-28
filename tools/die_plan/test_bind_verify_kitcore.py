"""QC-VERIFY-KITCORE: bind verify credits the source kit's per-core pin-face chains, finds a face whose bus name holds
"__", takes the pair_cdc cells as delays, and reads u_rst_lockq as the die reset only when its root is proven.  Every
rule has a planted fault that must still fail."""
import sys
from pathlib import Path
from types import SimpleNamespace as N

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_verify as V  # noqa: E402
import lane_asbuilt_latency as LAL  # noqa: E402
from bind import Graph, Rules  # noqa: E402
from test_lane_asbuilt_latency import dst_rtl, plan, src_rtl  # noqa: E402
from test_bind_verify_kit_pricing import _cmp, _leaf, _rows, _st  # noqa: E402


def _core_plan(depth=2):
    P = plan()
    P["partition_types"]["S"]["internal_stations"] = [
        dict(conn="bus:o", core="c0", regs_um=[[0, 0]] * depth)]
    return P


def _cuts(P, src=None, **kw):
    mods = {"p": LAL.ModuleIndex(src or src_rtl()), "q": LAL.ModuleIndex(dst_rtl(D=7))}
    pt = {p["name"]: p["type"] for p in P["partitions"]}
    rows = _rows(P)
    for r in rows:
        r.update(kw)
    return LAL.source_core_cuts(P, rows, mods.get, pt.get, P["partition_types"], True)


def test_core_chain_is_credited_only_where_the_kit_inserts_it():
    P = _core_plan()
    assert _cuts(P) == {("p", "o"): (2, "L0")}
    bound = src_rtl() + "\n ot_dp_st #(.W(1)) u_ist_o__c0_0 (.clk(clk));\n ot_dp_st #(.W(1)) u_ist_o__c0_1 (.clk(clk));\n"
    assert _cuts(P, bound) == {}                              # already in the bound module: no second credit
    assert _cuts(P, macro_pin_reg_ends=["src"]) == {}         # hard source wrapper: the kit inserts nothing
    assert _cuts(plan()) == {}                                # no core entry planned


def _chain(bout):
    cells = [_leaf("p.u_leaf", "y", 1, "output"), _st("p." + bout, 1, 2), _st("q.u_bin_i", 2, 3),
             _leaf("q.u_sink", "a", 3, "input")]
    errs = []
    G = Graph(N(cells=cells, const_drivers={}, top_ports={}), Rules(V.VERIFY_RULES), errs)
    assert not errs
    return G


def test_double_underscore_bus_face_is_found_and_a_short_lane_still_fails():
    G = _chain("u_bout_d2d__x")
    kit = V.KitSourceCredit(G, {("p", "d2d__x"): (3, "L0")})
    assert kit.unmatched == []
    assert _cmp(G, kit, 3, 5)[:2] == (True, 3)
    assert _cmp(G, kit, 3, 6)[0] is False


def test_pair_cells_are_delays_of_depth_D():
    R = Rules(V.VERIFY_RULES)
    for m in ("ot_pair_strobe_rx", "ot_pair_rst_rx"):
        t = R.transport_of(m)
        assert t["map"] == {"q": "d"} and t["stages_param"] == "D"
    assert R.transport_of("ot_pair_strobe_tx") is None


class _G:
    def __init__(self, drv, src):
        self.drv, self.src = drv, src

    def source(self, n):
        return self.src[n]


def _lockq(**f):
    cell = lambda path, module, ports: N(path=path, module=module, ports=ports)
    cells = [cell("s." + f.get("name", "u_rst_lockq"), f.get("lmod", "ot_dp_lockq"),
                  {"d": [1], "locked": [2], "q": [3], "clk": [5]}),
             cell("s." + f.get("root", "u_rst_root"), f.get("rmod", "ot_dp_rsync_s2"),
                  {"async_rst_n": [4], "sync_rst_n": [1], "clk": [6]}),
             cell(f.get("pll", "s.u_u_pll"), "pll", {"locked": [2]})]
    G = _G({1: [(1, "sync_rst_n", f.get("rbit", 0))]},
           {4: ("top", f.get("port", "rst_n"), 0, 0), 2: f.get("locked", ("const", "1", "literal")),
            5: ("top", f.get("lclk", "clk_region_s"), 0, 0), 6: ("top", f.get("rclk", "clk_region_s"), 0, 0)})
    lock = f.get("lock", dict(tied=True))
    s = ("pin", 0, "q", f.get("qbit", 0), f.get("qstages", 0))
    return V.root_lock_reset(N(cells=cells), G, s, lambda part: lock, "rst_n")


PLL = dict(inst="u_pll", pin="locked")


def _pll(bit=0, stages=0, **f):
    return _lockq(lock=f.pop("lock", PLL), locked=("pin", 2, "locked", bit, stages), **f)


def test_root_lockq_is_reset_only_with_the_whole_root_proven():
    assert _lockq() is True and _pll() is True
    for bad in (dict(name="u_other_lockq"), dict(lmod="ot_dp_rrelay"), dict(root="u_rsync_elsewhere"),
                dict(rmod="ot_dp_rrelay"), dict(rbit=1), dict(port="other_i"), dict(qbit=1), dict(qstages=1),
                dict(lclk="clk_region_t"), dict(lclk="x", rclk="x"), dict(locked=("const", "0", "literal")),
                dict(lock=None), dict(lock=PLL)):
        assert _lockq(**bad) is False, bad


def test_lock_pin_must_be_bit_0_direct_from_the_declared_instance_of_this_partition():
    assert _pll(pll="s.u_other_u_pll") is False               # name only ends the same
    assert _pll(pll="z.u_u_pll") is False                     # another partition
    assert _pll(bit=1) is False
    assert _pll(stages=3) is False
    assert _pll(lock=dict(inst="", pin="locked")) is False


def test_a_pass_on_predicted_stations_is_not_a_pass():
    assert V.final_verdict(True, dict(sinks_resting_on_predicted=0)) == ("PASS", 0)
    assert V.final_verdict(True, dict(sinks_resting_on_predicted=1)) == ("PASS_PREDICTED_CREDIT", 3)
    assert V.final_verdict(False, dict(sinks_resting_on_predicted=1)) == ("FAIL", 1)


def test_the_retired_evidence_key_stops_even_when_empty(monkeypatch, tmp_path, capsys):
    (tmp_path / "bind_report.json").write_text('{"files": [], "types": {}}')
    (tmp_path / "asbuilt_sources.json").write_text("{}")
    import bind_sink_sidecar as SS
    monkeypatch.setattr(SS, "required_sink_sidecar", lambda out: out / "bind_sinks.json")
    for value in ("", None, "ev.json"):
        monkeypatch.setattr(V, "load_plan", lambda p: dict(asbuilt=dict(kit_station_evidence=value)))
        assert V.cmd_verify(N(plan="p.json", out=str(tmp_path), mem=4, asbuilt=None)) == 2
    assert "nothing was verified" in capsys.readouterr().out


def _run_verify(tmp_path, monkeypatch, cuts, want_stages, dcuts=None, raw_extra=None, core_ports=None):
    """cmd_verify itself on the small die p.u_leaf -> p.u_bout_o -> q.u_bin_i -> q.u_sink (2 stages bound); yosys, lint
    and the plan loaders are stubbed, everything after the netlist is the real code."""
    import json
    import bind
    import bind_sink_sidecar as SS
    cells = [_leaf("p.u_leaf", "y", 1, "output"), _st("p.u_bout_o", 1, 2), _st("q.u_bin_i", 2, 3),
             _leaf("q.u_sink", "a", 3, "input")]
    F = N(cells=cells, const_drivers={}, top_ports={})
    (tmp_path / "bind_report.json").write_text(json.dumps(dict(files=[], types={}, proof={}, n_errors=0)))
    (tmp_path / "asbuilt_sources.json").write_text("{}")
    (tmp_path / "bind_names.json").write_text(json.dumps({"p.u_leaf": "src", "q.u_sink": "dst"}))
    (tmp_path / "bind_sinks.json").write_text(json.dumps({"dst.a[0]": ["pin", "src.y[0]", want_stages, False]}))
    monkeypatch.setattr(SS, "required_sink_sidecar", lambda out: out / "bind_sinks.json")
    monkeypatch.setattr(V, "load_plan",
                        lambda p: dict(dict(asbuilt={}, die=dict(name="x"), partition_types={}, partitions=[]), **(raw_extra or {})))
    monkeypatch.setattr(V, "require_declared", lambda *a: None)
    monkeypatch.setattr(bind, "plan_base", lambda *a: str(tmp_path))
    for f in ("other_bind_files", "pair_cell_sources", "core_split_stubs", "tech_cell_stubs"):
        monkeypatch.setattr(V, f, lambda *a, **k: [])
    monkeypatch.setattr(V, "native_lib_stubs", lambda lib, vdir: (vdir / "lib_stubs.sv").write_text("") or [])
    monkeypatch.setattr(V.E, "yosys_script", lambda *a, **k: "")
    monkeypatch.setattr(V.E, "run_yosys", lambda sc, log, m, mem: (tmp_path / "verify/bound.json").write_text("{}"))
    monkeypatch.setattr(V.E, "flatten", lambda *a: F)
    monkeypatch.setattr(V.E, "module_index", lambda *a: {})
    monkeypatch.setattr(V, "lint", lambda *a, **k: dict(ran=False))

    class Sources:
        def __init__(self, *a):
            self.added, self.ambiguous = {}, {}

        def closure(self, names):
            return [], []
    monkeypatch.setattr(V, "LintSources", Sources)

    def source_cuts(out, raw, predicted=None):
        if predicted is not None:
            predicted.update(source_bus_chain_stations=sum(n for n, _ in cuts.values()), source_core_chain_stations=0)
        return dict(cuts)
    monkeypatch.setattr(V, "kit_source_cuts", source_cuts)
    monkeypatch.setattr(V, "kit_dest_cuts", lambda out: dict(dcuts or {}))
    code = V.cmd_verify(N(plan=str(tmp_path / "p.json"), out=str(tmp_path), mem=4, asbuilt=None))
    return code, json.loads((tmp_path / "verify_report.json").read_text())


def test_cmd_verify_gives_predicted_credit_its_own_verdict_and_exit_code(tmp_path, monkeypatch):
    code, r = _run_verify(tmp_path, monkeypatch, {("p", "o"): (2, "L0")}, 4)
    assert (code, r["verdict"], r["counts"]["mismatched"]) == (3, "PASS_PREDICTED_CREDIT", 0)
    k = r["kit_source_credit"]
    assert (k["raw_mismatched_credited_match"], k["matched_both"]) == (1, 0)
    assert k["predicted"]["sinks_resting_on_predicted"] == 1 and k["predicted"]["source_bus_chain_stations"] == 2


def test_cmd_verify_plain_pass_needs_no_predicted_station_and_a_short_lane_fails(tmp_path, monkeypatch):
    code, r = _run_verify(tmp_path, monkeypatch, {}, 2)
    assert (code, r["verdict"]) == (0, "PASS")
    assert r["kit_source_credit"]["predicted"]["sinks_resting_on_predicted"] == 0
    code, r = _run_verify(tmp_path, monkeypatch, {}, 4)
    assert (code, r["verdict"]) == (1, "FAIL")


def test_a_refused_verify_leaves_no_earlier_pass_standing(tmp_path, monkeypatch):
    assert _run_verify(tmp_path, monkeypatch, {}, 2)[0] == 0
    monkeypatch.setattr(V, "load_plan", lambda p: dict(asbuilt=dict(kit_station_evidence="")))
    assert V.cmd_verify(N(plan="p.json", out=str(tmp_path), mem=4, asbuilt=None)) == 2
    assert not (tmp_path / "verify_report.json").exists() and (tmp_path / "verify_report.prev.json").exists()


def _through(modules, **f):
    """the qualifier's q reaches the sink net through `modules` (RESET-RELAY-1: the die reset tree hangs off it)"""
    cells = [N(path="s.u_rst_lockq", module="ot_dp_lockq", ports={"d": [1], "locked": [2], "q": [10], "clk": [5]}),
             N(path="s.u_rst_root", module="ot_dp_rsync_s2", ports={"async_rst_n": [4], "sync_rst_n": [1], "clk": [6]})]
    drv = {1: [(1, "sync_rst_n", 0)], 10: [(0, "q", 0)]}
    for i, m in enumerate(modules):
        cells.append(N(path=f"t.u_rrl_{i}", module=m, ports={"d": [10 + i], "q": [11 + i]}))
        drv[11 + i] = [(len(cells) - 1, "q", 0)]
    G = _G(drv, {4: ("top", "rst_n", 0, 0), 2: ("const", "1", "literal"),
                 5: ("top", "clk_region_s", 0, 0), 6: ("top", "clk_region_s", 0, 0)})
    G.kind, G.spec = ["transport"] * len(cells), [dict(map={"q": "d"})] * len(cells)
    s = ("pin", f.get("cell", 0), "q", 0, len(modules))
    return V.root_lock_reset(N(cells=cells), G, s, lambda part: dict(tied=True), "rst_n",
                             None if f.get("nonet") else 10 + len(modules))


def test_root_lockq_reaches_a_sink_through_reset_relay_cells_only():
    assert _through(("ot_dp_rrelay", "ot_dp_rrelay_nl", "ot_dp_lk", "ot_dp_rgate") * 18) is True
    for bad in (("ot_dp_rrelay", "ot_dp_st"), ("ot_dp_dly",), ("ot_dp_st", "ot_dp_rrelay")):
        assert _through(bad) is False, bad
    assert _through(("ot_dp_rrelay",), nonet=True) is False
    assert _through(("ot_dp_rrelay",), cell=1) is False


def test_cmd_verify_applies_the_measured_receiver_credit(tmp_path, monkeypatch):
    """the kit holds 2 stages to u_sink, the bound die 1 behind u_bin: measured credit 1 (plan predicts 2).  The netlist
    is not tied to a built database, so the match is never a plain PASS"""
    kit = dict(out={}, in_={"i": [[[2, ["macro", "u_bound.u_sink", "a", 0]]]]})
    monkeypatch.setattr(V, "kit_netlists", lambda raw, base: {"Q": dict(sha256="x")})
    monkeypatch.setattr(V, "measure_kit", lambda entry, base, module: kit)
    raw = dict(partitions=[dict(name="q", type="Q")], partition_types={"Q": {}})
    code, r = _run_verify(tmp_path, monkeypatch, {}, 3, {("q", "i"): (2, "L0")}, raw)
    assert (code, r["verdict"], r["counts"]["mismatched"]) == (3, "PASS_PREDICTED_CREDIT", 0), r["kit_source_credit"]
    m = r["kit_source_credit"]["measured"]
    assert m["receiver"]["bits"] == 1 and m["netlist_bound_to_built_db"] is False


def test_reset_relay_walk_ends_at_the_traced_qualifier_and_at_one_driver():
    F, spec = N(cells=[N(module="ot_dp_lockq", ports=dict(q=[10])), N(module="ot_dp_rrelay", ports=dict(d=[10], q=[11])),
                       N(module="ot_dp_lockq", ports=dict(q=[20]))]), [dict(map=dict(q="d"))] * 3
    G = _G({11: [(1, "q", 0)], 10: [(2, "q", 0)]}, {})           # the chain ends at ANOTHER qualifier
    G.kind, G.spec = ["transport"] * 3, spec
    assert V._reset_relays_only(F, G, 11, 0, 1) is False
    G.drv[10] = [(0, "q", 0), (2, "q", 0)]                       # two drivers
    assert V._reset_relays_only(F, G, 11, 0, 1) is False
    G.drv[10] = [(0, "q", 0)]
    assert V._reset_relays_only(F, G, 11, 0, 1) is True


def test_cmd_verify_never_gives_a_clean_pass_with_unverified_bits(tmp_path, monkeypatch):
    """end to end: the measure is run with the assigns of the listed RTL and reports unverified bits -> exit 3"""
    got = {}

    def face_credit(F, G, faces, measures, leaves, core_out=None, planned=None, assigns=None):
        got["assigns"] = assigns
        return {}, dict(bits_unverified_comb_core=1, bits_unverified_below_plan=1, bits_unrelated_below_plan=0,
                        declared={})
    monkeypatch.setattr(V, "measured_face_credit", face_credit)
    monkeypatch.setattr(V, "comb_assigns", lambda files: {"m": {"o": "i"}})
    monkeypatch.setattr(V, "kit_netlists", lambda raw, base: {"Q": dict(sha256="x")})
    monkeypatch.setattr(V, "measure_kit", lambda entry, base, module: dict(out={}, in_={}))
    raw = dict(partitions=[dict(name="q", type="Q")], partition_types={"Q": {}})
    code, r = _run_verify(tmp_path, monkeypatch, {}, 2, {("q", "i"): (0, "L0")}, raw)
    assert got["assigns"] == {"m": {"o": "i"}}
    assert (code, r["verdict"]) == (3, "PASS_UNVERIFIED_COMB_CORE"), r["kit_source_credit"]
    k = r["kit_source_credit"]
    assert k["unverified_comb_core_bits"] == 1 and k["predicted"]["unverified_bits_below_plan"] == 1
