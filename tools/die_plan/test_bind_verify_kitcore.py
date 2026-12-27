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
    assert V.final_verdict(True, dict(raw_mismatched_credited_match=0)) == ("PASS", 0)
    assert V.final_verdict(True, dict(raw_mismatched_credited_match=1)) == ("PASS_PREDICTED_CREDIT", 3)
    assert V.final_verdict(False, dict(raw_mismatched_credited_match=1)) == ("FAIL", 1)


def test_the_retired_evidence_key_stops_even_when_empty(monkeypatch, tmp_path, capsys):
    (tmp_path / "bind_report.json").write_text('{"files": [], "types": {}}')
    (tmp_path / "asbuilt_sources.json").write_text("{}")
    import bind_sink_sidecar as SS
    monkeypatch.setattr(SS, "required_sink_sidecar", lambda out: out / "bind_sinks.json")
    for value in ("", None, "ev.json"):
        monkeypatch.setattr(V, "load_plan", lambda p: dict(asbuilt=dict(kit_station_evidence=value)))
        assert V.cmd_verify(N(plan="p.json", out=str(tmp_path), mem=4, asbuilt=None)) == 2
    assert "nothing was verified" in capsys.readouterr().out
