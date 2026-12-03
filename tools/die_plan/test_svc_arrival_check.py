"""svc_arrival_check on synthetic bus_groups + die netlist + cores, with the tree's real role ROMs."""
import json
import re
from pathlib import Path

import pytest

import svc_arrival_check as C

TREE = Path(__file__).resolve().parents[2]
ROMS = TREE / "rtl/dsrom_sys/s81_dv/svc_rs"

CORES = """
module dsdv_svc_rs_c ();
    dsdv_svc_att #(.H(8)) u_att (.clk(ck));
endmodule
module dsdv_svc_rs_c_hi ();
    dsdv_svc_att_cut #(.H(8)) u_att (.clk(ck));
endmodule
module dsdv_svc_att_cut ();
    always @(posedge clk) begin cq_v <= q_v; l_v <= a_l_v; end
endmodule
module dsdv_svc_rs_fv_lo ();
    dsdv_svc_rs_c #(.ENTRY(0)) u (.ck(ck));
endmodule
module dsdv_svc_rs_fv_hi ();
    dsdv_svc_rs_c_hi #(.ENTRY(0)) u (.ck(ck));
endmodule
"""


def make(tmp, lane=0, bump=None, tear=None, cut=(), group72=False, types=None):
    """lane: stages on every lane; bump: {(kind, a, b): extra}; tear: (kind, a, b); cut: sids with the cut core"""
    defines = {"OT_SVC_H8": "", **({"OT_SVC_GROUP72": ""} if group72 else {})}
    g72 = "_group72" if group72 else ""
    rs = C.rom_words((ROMS / f"dsdv_svc_rs_roles{g72}.svh").read_text(), "rs_role", 22)
    sx = C.rom_words((ROMS / f"dsdv_svc_sx_roles{g72}_h8.svh").read_text(), "sx_role", 44)
    links = {}
    for s in range(16):
        par = (rs[s] >> 8) & 7
        if par:
            p = C.nbr(s, par - 1)
            links.setdefault((p, s), set()).add("dn")
            links.setdefault((s, p), set()).update({"up", "pr"})
        for f in range(4):
            if (sx[s] >> (6 + 3 * f)) & 7:
                links.setdefault((s, C.nbr(s, f)), set()).add("sg")
            if (sx[s] >> (24 + 3 * f)) & 7:
                links.setdefault((s, C.nbr(s, f)), set()).add("ss")
    die, land = ["module dv_die ();"], []
    for s in range(16):
        wires = [f".p{i}(w_{k}_{a:02d}_{b:02d}_lnd[0:0])" for i, (a, b, k) in
                 enumerate((a, b, k) for (a, b), ks in links.items() if b == s for k in sorted(ks))]
        t = (types or {}).get(s, "dsdv_svc_rs_fv_hi" if s in cut else "dsdv_svc_rs_fv_lo")
        die.append(f"  {t} #(.X(1)) u_rsv_{s:02d} (.ck(ck), {', '.join(wires)});")
    die.append("endmodule")

    def group(sink, source, parts, sink_part="p_rs", src_part="q_rs"):
        mem, lo = [], 0
        for w, n in parts:
            mem.append(dict(source=source, sink_bits=[[lo, lo + w - 1]], asbuilt_stages=3 if parts else 0,
                            landed_stages=n))
            lo += w
        land.append(dict(sink=sink, sink_part=sink_part, src_part=src_part, members=mem))

    for (a, b), kinds in links.items():
        cell = 0
        for kind, w in (("dn", 805), ("up", 16), ("pr", 514), ("sg", 1), ("ss", 1)):
            if kind not in kinds:
                continue
            n = lane + (bump or {}).get((kind, a, b), 0)
            for width in ((1, 1076) if kind in ("sg", "ss") else (w,)):
                cell += 1
                parts = [(width, n)]
                if tear == (kind, a, b) and width > 1:
                    parts = [(1, n), (width - 1, n + 2)]
                group(f"u_rsv_{b:02d}.${cell}", f"u_rsv_{a:02d}.$9.Y", parts)
    for s in cut:
        group(f"u_rsv_{s:02d}.u.u_att.$driver$cq_v", f"u_rsv_{s:02d}.u.$driver$cs.Q", [(8, 0)], f"svc_{s}", f"svc_{s}_rs")
        group(f"u_rsv_{s:02d}.u.$76", f"u_rsv_{s:02d}.u.u_att.$driver$l_d.Q", [(8, 0)], f"svc_{s}_rs", f"svc_{s}")
    (tmp / "die.v").write_text("\n".join(die) + "\n")
    (tmp / "cores.sv").write_text(CORES)
    ys = " ".join(f"-D{k}" for k in defines)
    (tmp / "asbuilt.ys").write_text(f"read_slang {ys} {tmp}/die.v {tmp}/cores.sv\n")
    (tmp / "bus_groups.json").write_text(json.dumps({"landing": land}))
    return tmp


def run(d, **kw):
    rc = C.main([str(d), "--tree", str(TREE), "--json", str(d / "o.json"), "--tsv", str(d / "o.tsv")]
                + [x for k, v in kw.items() for x in (f"--{k.replace('_', '-')}", str(v))])
    return rc, json.loads((d / "o.json").read_text())


def bad(rep):
    return {e["sid"] for e in rep["errors"] if e["code"] == "SVC_ARRIVAL_MISMATCH"}


def test_aligned_control(tmp_path):
    rc, rep = run(make(tmp_path), go_offset=0)
    assert rc == 0 and rep["verdict"] == "PASS"
    assert len(rep["nodes"]) == 15 and all(n["diff"] == 0 for n in rep["nodes"])


def test_root_undetermined_without_go_offset(tmp_path):
    rc, rep = run(make(tmp_path))
    assert rc == 2 and [u["sid"] for u in rep["undetermined"]] == [9]
    assert rep["undetermined"][0]["required_e_minus_w"] == 0


def test_one_gather_lane_late(tmp_path):
    base = run(make(tmp_path), go_offset=0)[1]
    a, b = next((int(k[3:5]), int(k[6:8])) for k in base["lanes"] if k.startswith("sg_"))
    rc, rep = run(make(tmp_path, bump={("sg", a, b): 1}), go_offset=0)
    # exactly the nodes with one operand path through that lane (a node with it on both paths stays aligned)
    tag = f"sg {a:02d}>{b:02d} "
    dep = {n["sid"] for n in rep["nodes"]
           if any(t.startswith(tag) for t in n["a_terms"]) != any(t.startswith(tag) for t in n["b_terms"])}
    assert rc == 1 and dep and bad(rep) == dep


def test_torn_word(tmp_path):
    base = run(make(tmp_path), go_offset=0)[1]
    a, b = next((int(k[3:5]), int(k[6:8])) for k in base["lanes"] if k.startswith("ss_"))
    rc, rep = run(make(tmp_path, tear=("ss", a, b)), go_offset=0)
    assert rc == 1 and rep["torn_words"] == 1 and rep["torn"][0]["word"] == f"ss_{a:02d}_{b:02d}"


def test_cut_on_odd_sids_only(tmp_path):
    rc, rep = run(make(tmp_path, cut=tuple(range(1, 16, 2))), go_offset=0)
    assert rc == 1 and bad(rep)


def test_cut_uniform(tmp_path):
    rc, rep = run(make(tmp_path, cut=tuple(range(16))), go_offset=0)
    assert rc == 0 and not bad(rep)


def test_uniform_plus3_hop5_rom_fails(tmp_path):
    rc, rep = run(make(tmp_path, lane=3), go_offset=0)
    assert rep["rom_hop"] == 5 and rc == 1 and bad(rep)


def test_uniform_plus3_hop8_rom_passes(tmp_path):
    rc, rep = run(make(tmp_path, lane=3, group72=True), go_offset=0)
    assert rep["rom_hop"] == 8 and rc == 0, rep["errors"][:3]


def test_undeterminable_core(tmp_path):
    rc, rep = run(make(tmp_path, types={3: "dsdv_svc_rs_fv_unknown"}), go_offset=0)
    assert rc == 2 and rep["undetermined"][0]["code"] == "SVC_ARRIVAL_CANNOT_DETERMINE"


def test_native_bind_hook_records_a_diagnostic_without_wrapper_provenance(tmp_path):
    d = make(tmp_path, lane=3)
    plan_sha = "1" * 64
    summ = C.bind_check(d, TREE, plan_sha)
    assert summ["verdict"] == "FAIL"
    receipt = json.loads((d / "bind_svc_arrival.json").read_text())
    assert receipt["bound_identity"]["plan_sha256"] == plan_sha
    assert C.gate_record(d, plan_sha)[0] is False
    assert C.gate_record(tmp_path / "none", plan_sha)[0] is False


def test_svc_touched_scope():
    base = dict(partition_types={"svc_lo_x": {"a": 1}, "col_y": {"a": 1}},
                partitions=[{"name": "svc_0", "type": "svc_lo_x"}, {"name": "c0", "type": "col_y"}],
                lanes=[{"id": "attn__svc_0__svc_1", "n": 1}, {"id": "col__a__b", "n": 1}])
    new = json.loads(json.dumps(base))
    new["partition_types"]["col_y"]["a"] = 2
    new["lanes"][1]["n"] = 2
    assert C.svc_touched(base, new) == []
    new["lanes"][0]["n"] = 2
    assert C.svc_touched(base, new)
    assert C.svc_touched(base, base, ["svc_hi_z"]) == ["svc_hi_z"]


def test_svc_touched_detects_latency_only_lane_edit():
    base = {"latency": {"lanes": {"attn__svc_0__svc_1": {"cycles": 6}, "col__0__1": {"cycles": 1}}}}
    new = json.loads(json.dumps(base))
    new["latency"]["lanes"]["col__0__1"]["cycles"] = 2
    assert C.svc_touched(base, new) == []
    new["latency"]["lanes"]["attn__svc_0__svc_1"]["cycles"] = 8
    assert C.svc_touched(base, new) == ["latency.lanes:attn__svc_0__svc_1"]


def test_gate_refuses_reused_arrival_receipt(tmp_path):
    d = make(tmp_path)
    plan_sha = "1" * 64
    (d / "svc_go_arrival.json").write_text(json.dumps({"e_minus_w": 0}))
    C.bind_check(d, TREE, plan_sha)
    assert C.gate_record(d, plan_sha)[0]
    assert not C.gate_record(d, "2" * 64)[0]
    groups = d / "bus_groups.json"
    groups.write_text(groups.read_text() + "\n")
    assert not C.gate_record(d, plan_sha)[0]
