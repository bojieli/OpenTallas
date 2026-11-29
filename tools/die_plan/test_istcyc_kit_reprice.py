"""ISTCYC-KIT-1129 (S81 formE up_s_3N_L1, COORD): leaf_reach_ops regrouped kv_leaf__t3 leafup_o0 (4 one-stage rows -> one 2-stage
row, source kit depth 1 -> 2); the lane's fixed_cycles 2 != source 1 + destination 2, so the native-rule reprice skipped it and
the receiver delay D = fixed + pad - source fell 1 -> 0: delivered 6 != table 4 at the strict bind.  The reprice now moves every
kit-priced lane whose source kit depth changed by the source delta (D kept), scoped like native_istations.annotate_kit."""
import copy
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import plan_gate_pre as G  # noqa: E402
import schema  # noqa: E402
import stn_reprice as SR  # noqa: E402

EX = H / "examples" / "tiny_plan.json"
KSP = {"kit_source_station_pricing": True}


def row(bus, n, **kw):
    return dict(conn="bus:" + bus, regs_um=[[10.0 + i, 5.0] for i in range(n)], **kw)


def formE():
    """the formE shape: src OUT bus 4 per-capture one-stage rows, dst IN bus one 2-stage row, fixed 2 (lpad-priced, not src+dst)"""
    return {"partitions": [{"name": "L", "type": "leaf"}, {"name": "S", "type": "slice"}],
            "ports": [{"id": "p", "src": {"part": "L", "bus": "up_o"}, "dst": {"part": "S", "bus": "up_i"}}],
            "lanes": [{"id": "up_L1", "ports": ["p"], "fixed_cycles": 2}],
            "latency": {"lanes": {"up_L1": {"fixed": 2, "cycles": 4, "natural": 4, "boundary": 2}}},
            "partition_types": {"leaf": {"internal_stations": [row("up_o", 1, capture=f"c{i}") for i in range(4)]},
                                "slice": {"internal_stations": [row("up_i", 2)]}}}


def regroup(b):
    n = copy.deepcopy(b)
    n["partition_types"]["leaf"]["internal_stations"] = [row("up_o", 2, bit_site_cell_um=[1.0, 1.0])]
    return n


def files(tmp_path, b, n):
    pb, pn = tmp_path / "base.json", tmp_path / "new.json"
    pb.write_text(json.dumps(b)); pn.write_text(json.dumps(n))
    return str(pn), str(pb)


def test_formE_regroup_repriced_by_source_delta(tmp_path):
    b = formE(); n = regroup(b)
    assert G.istcyc_lanes(n, b) == []                     # the miss: native rule only (fixed 2 != 1 + 2)
    pn, pb = files(tmp_path, b, n)
    f = G.check_istcyc(pn, pb, asbuilt=KSP)
    assert f[0].startswith("FAIL ISTCYC lane up_L1: kit source stations leaf.up_o 1 -> 2") and f[0].endswith("required 3")
    out = tmp_path / "fixed.json"
    assert G.reprice(pn, pb, str(out), asbuilt=KSP) == {"up_L1": (2, 3)}
    d = json.loads(out.read_text())
    assert d["lanes"][0]["fixed_cycles"] == 3 and d["latency"]["lanes"]["up_L1"] == {"fixed": 3, "cycles": 5, "natural": 5, "boundary": 2}
    assert G.check_istcyc(str(out), pb, asbuilt=KSP) == []
    # receiver delay D = fixed - source kit depth is unchanged (1)
    import native_istations as NI
    assert 2 - NI.kit_source_depth(b["partition_types"]["leaf"], "up_o") == 3 - NI.kit_source_depth(d["partition_types"]["leaf"], "up_o") == 1
    # no as-built known: assumed on (reprice CLI without --asbuilt, a plan outside any tree)
    assert G.reprice(pn, pb, str(tmp_path / "f2.json")) == {"up_L1": (2, 3)}
    # the normalize / wrap path takes the same rule
    assert SR.reprice_raw(copy.deepcopy(n), b, KSP) == {"up_L1": (2, 3)}


def test_kit_rule_scoped_like_annotate_kit(tmp_path):
    b = formE(); n = regroup(b)
    raw = lambda: copy.deepcopy(n)  # noqa: E731
    assert G.istcyc_required(raw(), b, {"kit_source_station_pricing": False}) == []
    assert G.istcyc_required(raw(), b, {}) == []
    assert G.istcyc_required(raw(), b, {"kit_source_station_pricing": ["other"]}) == []
    assert [x["lane"] for x in G.istcyc_required(raw(), b, {"kit_source_station_pricing": ["leaf"]})] == ["up_L1"]
    assert G.istcyc_required(raw(), b, dict(KSP, internal_stations_types=["leaf"])) == []        # native type: native rule
    b0 = copy.deepcopy(b); b0["lanes"][0]["fixed_cycles"] = 0                                    # stations not priced in fixed
    n0 = copy.deepcopy(n); n0["lanes"][0]["fixed_cycles"] = 0
    assert G.istcyc_required(n0, b0, KSP) == []
    # D only shrinks (fixed 4: D 3 -> 2, receiver IN stations still packed; fixed 3 = 1 + 2 is the native rule): nothing to move
    b3 = copy.deepcopy(b); b3["lanes"][0]["fixed_cycles"] = 4
    n3 = copy.deepcopy(n); n3["lanes"][0]["fixed_cycles"] = 4
    assert G.istcyc_required(n3, b3, KSP) == []
    # no receiver IN stations (base fixed 2, D 1): D may reach 0 (source 1 -> 2), not below (source 1 -> 3: D -1)
    bz = copy.deepcopy(b); bz["partition_types"]["slice"]["internal_stations"] = []; bz["lanes"][0]["fixed_cycles"] = 2
    nz = copy.deepcopy(n); nz["partition_types"]["slice"]["internal_stations"] = []; nz["lanes"][0]["fixed_cycles"] = 2
    assert G.istcyc_required(copy.deepcopy(nz), bz, KSP) == []
    nz["partition_types"]["leaf"]["internal_stations"] = [row("up_o", 3)]
    assert [(x["rule"], x["fixed"], x["required"]) for x in G.istcyc_required(nz, bz, KSP)] == [("kit", 2, 4)]
    # destination-only change on a kit-priced lane: the receiver pad absorbs IN stations, nothing to move
    nd = copy.deepcopy(b); nd["partition_types"]["slice"]["internal_stations"] = [row("up_i", 3)]
    assert G.istcyc_required(nd, b, KSP) == []


def _lat_table(P):
    out = {}
    for lid in P.lanes:
        d = P.lane_latency(lid)
        out[lid] = {k: d[k] for k in ("cycles", "natural", "fixed", "pad", "stations", "boundary")}
    return out


def test_lane_latency_equals_table_after_regroup_and_reprice(tmp_path):
    """COORD: after the two ops (station regroup, then reprice) Plan.lane_latency() == the latency table on EVERY lane"""
    b = json.loads(EX.read_text())
    b["partition_types"]["src"]["internal_stations"] = [row("x_o", 1, capture=f"c{i}") for i in range(4)]
    b["partition_types"]["sink"]["internal_stations"] = [row("x_i", 2)]
    for L in b["lanes"]:
        if L["id"] == "x":                        # pa.x_o -> pb.x_i: fixed 2 = lpad-priced (source 1 + receiver delay 1)
            L["fixed_cycles"] = 2
    b["latency"]["lanes"] = _lat_table(schema.Plan(copy.deepcopy(b)))
    base_tbl = copy.deepcopy(b["latency"]["lanes"])
    n = copy.deepcopy(b)                          # op 1: the regroup (leaf_reach_ops form: one exact 2-stage row)
    n["partition_types"]["src"]["internal_stations"] = [row("x_o", 2, bit_site_cell_um=[1.0, 1.0])]
    pn, pb = files(tmp_path, b, n)
    out = tmp_path / "repriced.json"
    done = G.reprice(pn, pb, str(out), asbuilt=KSP)   # op 2: the reprice
    assert done == {"x": (2, 3)}                 # cfg01 (src.cfg_o, no stations) and the lanes into src: untouched
    d = json.loads(out.read_text())
    P = schema.Plan(copy.deepcopy(d))
    for lid in P.lanes:
        got = P.lane_latency(lid)
        tbl = d["latency"]["lanes"][lid]
        assert got["cycles"] == tbl["cycles"] and got["fixed"] == tbl["fixed"], (lid, got, tbl)
    assert d["latency"]["lanes"]["x"]["cycles"] == base_tbl["x"]["cycles"] + 1
    assert all(d["latency"]["lanes"][k] == v for k, v in base_tbl.items() if k != "x")
    assert G.check_istcyc(str(out), pb, asbuilt=KSP) == []
