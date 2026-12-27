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


def _lockq(**fault):
    cell = lambda path, module, ports: N(path=path, module=module, ports=ports)
    cells = [cell("s." + fault.get("name", "u_rst_lockq"), "ot_dp_lockq", {"d": [1], "locked": [2], "q": [3]}),
             cell("s." + fault.get("root", "u_rst_root"), "ot_dp_rsync_s2", {"async_rst_n": [4], "sync_rst_n": [1]})]
    F = N(cells=cells)
    G = _G({1: [(1, "sync_rst_n", 0)]},
           {4: ("top", fault.get("port", "rst_n"), 0, 0), 2: fault.get("locked", ("const", "1", "literal"))})
    lock = fault.get("lock", dict(tied=True))
    return V.root_lock_reset(F, G, ("pin", 0, "q", 0, 0), lambda part: lock, "rst_n")


def test_root_lockq_is_reset_only_with_the_whole_root_proven():
    assert _lockq() is True
    assert _lockq(name="u_other_lockq") is False
    assert _lockq(root="u_rsync_elsewhere") is False              # d is not this root's synchroniser
    assert _lockq(port="other_i") is False                        # synchroniser not on the die reset
    assert _lockq(locked=("const", "0", "literal")) is False      # never releases
    assert _lockq(lock=None) is False                             # no qualifier planned
    assert _lockq(lock=dict(inst="u_pll", pin="locked")) is False  # PLL form planned, tie built


KIT = """module k (input clk);
  ot_dp_st u_ist_o_0 (.clk(clk));
  ot_dp_st u_ist_o_1 (.clk(clk));
endmodule
"""


def _evidence(tmp_path, text):
    import hashlib, json
    (tmp_path / "kit.sv").write_text(text)
    man = dict(types=dict(S=[dict(path="kit.sv", sha256=hashlib.sha256(text.encode()).hexdigest())]))
    (tmp_path / "ev.json").write_text(json.dumps(man))
    return V.kit_evidence_cuts(dict(asbuilt=dict(kit_station_evidence="ev.json")), tmp_path,
                               {("p", "o"): (2, "L0")}, {"p": "S"}.get)


def test_credit_is_what_the_kit_holds_and_one_removed_station_fails_the_sink(tmp_path):
    G = _chain("u_bout_o")
    cuts, rec = _evidence(tmp_path, KIT)
    assert cuts == {("p", "o"): (2, "L0")} and rec["proven"] == 1
    assert _cmp(G, V.KitSourceCredit(G, cuts), 3, 4)[0] is True
    for planted in (KIT.replace("  ot_dp_st u_ist_o_1 (.clk(clk));\n", ""),
                    KIT.replace("  ot_dp_st u_ist_o_1", "  // ot_dp_st u_ist_o_1")):
        cuts, rec = _evidence(tmp_path, planted)
        assert rec["differs"] == [["S", "o", 2, 1]]
        assert _cmp(G, V.KitSourceCredit(G, cuts), 3, 4)[0] is False


def test_no_kit_file_no_credit(tmp_path):
    (tmp_path / "ev.json").write_text('{"types": {}}')
    cuts, rec = V.kit_evidence_cuts(dict(asbuilt=dict(kit_station_evidence="ev.json")), tmp_path,
                                    {("p", "o"): (2, "L0")}, {"p": "S"}.get)
    assert cuts == {} and rec["no_file"] == [["S", "o", 2, 0]]


def test_station_depth_needs_an_unbroken_chain_and_adds_the_core_chain():
    assert V.kit_station_depth("x u_ist_o__c0_0 (a); x u_ist_o__c1_0 (a); x u_ist_o_0 (a);", "o") == 2
    assert V.kit_station_depth("x u_ist_o_1 (a);", "o") == 0
    assert V.kit_station_depth("x u_ist_o_beat_0 (a);", "o") == 0       # another bus, not a core of this one
    assert V.kit_station_depth("x u_ist_d__o_0 (a);", "d__o") == 1
