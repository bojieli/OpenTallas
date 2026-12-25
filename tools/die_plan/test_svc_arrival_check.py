"""svc_arrival_check on synthetic bus_groups + die netlist + cores, with the tree's real role ROMs."""
import hashlib
import json
import os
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


def make(tmp, lane=0, bump=None, tear=None, cut=(), group72=False, types=None, pv=None, pv_valid=0):
    """lane: stages on every lane; bump: {(kind, a, b): extra}; tear: (kind, a, b); cut: sids with the cut core;
    pv: {sid: stages} of a cut slice's P.V output word on the att -> rs seam; pv_valid: extra stages of its valid bit alone"""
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
        n = (pv or {}).get(s, 0)                     # the P.V word: data to the denominator stamper, valid to the word count
        group(f"u_rsv_{s:02d}.u.u_den_stamp", f"u_rsv_{s:02d}.u.u_att.$2.Y", [(200, n), (313, n)], f"svc_{s}_rs", f"svc_{s}")
        for m in land[-1]["members"]:
            m["sink_port"] = "pv_d"
        group(f"u_rsv_{s:02d}.u.$419", f"u_rsv_{s:02d}.u.u_att.$1.Y", [(1, n + pv_valid)], f"svc_{s}_rs", f"svc_{s}")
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


def test_pv_word_equal_owners_pass(tmp_path):
    """the P.V output word is its own class: +3 on every owner moves no score operand and gives one latency per half"""
    al = tuple(range(16))
    rc, rep = run(make(tmp_path, cut=al, pv={s: 3 if s < 8 else 5 for s in al}), go_offset=0)
    base = run(make(tmp_path, cut=al), go_offset=0)[1]
    assert rc == 0 and rep["verdict"] == "PASS", rep["errors"][:2]
    assert {h: rep["pv_lat_add"][h] - base["pv_lat_add"][h] for h in "WE"} == {"W": 3, "E": 5}


@pytest.mark.parametrize("sid,half", [(3, "W"), (9, "E")])
def test_pv_word_unequal_owner_stops(tmp_path, sid, half):
    d = make(tmp_path, cut=tuple(range(16)), pv={sid: 1})
    rc, rep = run(d, go_offset=0)
    assert rc == 1 and rep["misaligned_nodes"] == 0 and rep["torn_words"] == 0
    assert [(e["code"], e["half"]) for e in rep["errors"]] == [("SVC_PV_UNEQUAL", half)]
    assert half not in rep["pv_lat_add"]
    assert any("SVC_PV_UNEQUAL" in x for x in C.bind_check(d, TREE, "1" * 64)["stop"])


def test_pv_word_valid_apart_from_data_is_torn(tmp_path):
    rc, rep = run(make(tmp_path, cut=tuple(range(16)), pv_valid=1), go_offset=0)
    assert rc == 1 and {t["word"] for t in rep["torn"]} == {f"seam_pv_{s:02d}" for s in range(16)}


def test_pv_word_missing_cannot_determine(tmp_path):
    d = make(tmp_path, cut=(3,))
    bg = json.loads((d / "bus_groups.json").read_text())
    bg["landing"] = [g for g in bg["landing"] if not g["sink"].endswith("$419")]
    (d / "bus_groups.json").write_text(json.dumps(bg))
    rc, rep = run(d, go_offset=0)
    assert rc == 2 and "P.V output word" in rep["undetermined"][0]["reason"]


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


# ------------------------------------------------------------------ SVC-SCHED/GATE2: what blocks
PLAN = dict(partition_types={"svc_lo_x": {"a": 1}, "col_y": {"a": 1}},
            partitions=[{"name": "svc_0", "type": "svc_lo_x"}, {"name": "c0", "type": "col_y"}],
            lanes=[{"id": "attn__svc_0__svc_1", "n": 1}, {"id": "col__a__b", "n": 1}])


def edit(svc):
    new = json.loads(json.dumps(PLAN))
    new["lanes"][0 if svc else 1]["n"] = 2
    return new


def decide(d, new, types=(), sha="1" * 64):
    C.bind_check(d, TREE, "1" * 64)
    return C.gate_decision(PLAN, new, list(types), d, sha)


def test_non_svc_event_on_failing_bind_stays_admissible(tmp_path):
    rec, refuse = decide(make(tmp_path, lane=3), edit(False))
    assert refuse is None and rec["ok"] is False and rec["blocking"] is False and rec["touched"] == []


def test_non_svc_event_listing_svc_beside_others_stays_admissible(tmp_path):
    rec, refuse = decide(make(tmp_path, lane=3), edit(False), types=("col_y", "svc_lo_x"))
    assert refuse is None and rec["blocking"] is False


def test_svc_touching_event_on_failing_bind_is_refused(tmp_path):
    rec, refuse = decide(make(tmp_path, lane=3), edit(True))
    assert rec["blocking"] and refuse.startswith("SVC_ARRIVAL") and "FAIL" in refuse


def test_gate_asked_only_for_svc_types_is_refused(tmp_path):
    assert decide(make(tmp_path, lane=3), edit(False), types=("svc_lo_x",))[1]


def test_torn_word_alone_refuses_svc_event(tmp_path):
    base = run(make(tmp_path), go_offset=0)[1]
    a, b = next((int(k[3:5]), int(k[6:8])) for k in base["lanes"] if k.startswith("ss_"))
    d = make(tmp_path, tear=("ss", a, b))
    rec, refuse = decide(d, edit(True))
    assert refuse and "torn words 1" in refuse


def test_passing_svc_event_admitted_with_root_unproven_reported(tmp_path):
    rec, refuse = decide(make(tmp_path), edit(True))
    assert refuse is None and rec["blocking"] and rec["ok"]
    assert rec["conditions"] == [C.ROOT] and rec["functional_signoff_ok"] is False and C.ROOT in rec["why"]


def test_root_only_undetermined_does_not_refuse_adoption(tmp_path):
    rep = run(make(tmp_path))[1]
    assert rep["verdict"] == "UNDETERMINED" and rep["adoption_ok"] is True and rep["functional_signoff_ok"] is False


def test_bind_ignores_claimed_go_offset(tmp_path):
    d = make(tmp_path)
    (d / "svc_go_arrival.json").write_text(json.dumps({"e_minus_w": 7}))
    assert C.bind_check(d, TREE, "1" * 64)["adoption_ok"] is True


def test_cannot_determine_and_missing_bind_refuse_svc_event_only(tmp_path):
    d = make(tmp_path, types={3: "dsdv_svc_rs_fv_unknown"})
    rec, refuse = decide(d, edit(True))
    assert refuse and "cannot determine" in refuse
    assert C.gate_decision(PLAN, edit(True), [], None, "1" * 64)[1]
    assert C.gate_decision(PLAN, edit(False), [], None, "1" * 64)[1] is None


def test_event_check_cli(tmp_path):
    d = make(tmp_path, lane=3)
    base, new, other = tmp_path / "b.json", tmp_path / "n.json", tmp_path / "x.json"
    base.write_text(json.dumps(PLAN))
    new.write_text(json.dumps(edit(True)))
    other.write_text(json.dumps(edit(False)))

    def cli(p):
        (d / "provenance_bind.json").write_text(json.dumps(
            {"provenance": {"plan_sha256": hashlib.sha256(p.read_bytes()).hexdigest()}}))
        return C.main([str(d), "--tree", str(TREE), "--event-base", str(base), "--event-plan", str(p)])
    assert cli(new) == 1 and cli(other) == 0
    good = tmp_path / "good"
    good.mkdir()
    d = make(good)
    assert cli(new) == 0
    (d / "provenance_bind.json").write_text(json.dumps({"provenance": {"plan_sha256": "0" * 64}}))
    r = C.event_check(d, TREE, base, new)
    assert not r["admit"] and "another plan" in r["why"]


def test_svc_latency_table_and_global_svc_key_are_touched():
    assert C.svc_touched({"latency": {"svc_sched": 1}}, {"latency": {"svc_sched": 2}}) == ["latency.table:svc_sched"]
    assert C.svc_touched({"die": {"svc_hop": 5}}, {"die": {"svc_hop": 8}})
    assert C.svc_touched({"die": {"hop": 5}}, {"die": {"hop": 8}}) == []


def with_core(d):
    """give the cores the CUT_KR (file-local `define) / OT_SVC_ATT_K stage forms of the bound svc sources"""
    cores = (d / "cores.sv").read_text()
    kr = ("`define OT_SVC_CUT_KA 4\n`define OT_SVC_CUT_KR 5\n"
          "module dsdv_svc_rs_c_hi ();\n    localparam integer CUT_KA = `OT_SVC_CUT_KA;\n"
          "    localparam integer CUT_KR = `OT_SVC_CUT_KR;\n    for (g = 1; g <= CUT_KR; g++) begin : g_cutr end\n"
          "    dsdv_svc_att_cut #(.H(8), .CUT_D(1 + CUT_KA)) u_att (.clk(ck));\nendmodule\n"
          "`undef OT_SVC_CUT_KA\n`undef OT_SVC_CUT_KR\n")
    cores = re.sub(r"module dsdv_svc_rs_c_hi \(\);.*?endmodule\n", lambda m: kr, cores, flags=re.S)
    cores = cores.replace("module dsdv_svc_att_cut ();", "module dsdv_svc_att_cut #(parameter integer CUT_D = 1) ();")
    cores = cores.replace("module dsdv_svc_rs_c ();\n", "module dsdv_svc_rs_c ();\n    localparam integer AK_K = `OT_SVC_ATT_K;\n"
                          "    for (g = 1; g <= AK_K; g++) begin : g_attk end\n")
    (d / "cores.sv").write_text(cores)
    (d / "asbuilt.ys").write_text((d / "asbuilt.ys").read_text().replace("read_slang ", "read_slang -DOT_SVC_ATT_K=10 "))


def test_core_cut_registers_and_att_k_are_counted(tmp_path):
    d = make(tmp_path, cut=tuple(range(1, 16, 2)))
    with_core(d)
    rc, rep = run(d, go_offset=0)
    assert rep.get("slices"), rep.get("undetermined")
    assert [rep["slices"][f"{s:02d}"]["cut_d"] for s in (0, 1)] == [10, 10]
    assert rc == 0


def test_rs_rom_is_the_one_the_bound_slice_includes(tmp_path):
    d = make(tmp_path, lane=3, group72=True)
    cores = (d / "cores.sv").read_text().replace("module dsdv_svc_rs_c ();\n",
                                                 'module dsdv_svc_rs_c ();\n`include "dsdv_svc_rs_roles.svh"\n')
    (d / "cores.sv").write_text(cores)
    rep = run(d, go_offset=0)[1]
    assert rep["rom_hop"] == 5 and rep["rom_files"][0].endswith("/dsdv_svc_rs_roles.svh")


@pytest.fixture(autouse=True)
def _latency_strict(monkeypatch):
    """these tests assert the refusing (hard) mode; the default is advisory (OWNER 12-06), see test_row_gate_latency_last.py"""
    monkeypatch.setenv("OT_LATENCY_STRICT", "1")


# ---- SVC-ARRIVAL-STOP: torn words / misaligned nodes stop the bind unless --allow-torn-words / OT_ALLOW_TORN_WORDS=1 ----
def _ss(tmp_path):
    tmp_path.mkdir(exist_ok=True)
    base = run(make(tmp_path), go_offset=0)[1]
    return next((int(k[3:5]), int(k[6:8])) for k in base["lanes"] if k.startswith("ss_"))


def test_stop_torn_word(tmp_path, monkeypatch):
    monkeypatch.delenv(C.OVERRIDE_ENV, raising=False)
    a, b = _ss(tmp_path / "p")
    (tmp_path / "t").mkdir()
    d = make(tmp_path / "t", tear=("ss", a, b))
    res = C.bind_check(d, TREE, "1" * 64)
    assert res["stop"] and any(f"ss_{a:02d}_{b:02d}" in x and "stage counts" in x for x in res["stop"])
    with pytest.raises(SystemExit) as e:
        C.enforce(res)
    assert f"ss_{a:02d}_{b:02d}" in str(e.value) and "--allow-torn-words" in str(e.value)
    assert json.loads((d / "bind_svc_arrival.json").read_text())["stop"] == res["stop"]


def test_stop_misaligned_node(tmp_path, monkeypatch):
    monkeypatch.delenv(C.OVERRIDE_ENV, raising=False)
    d = make(tmp_path, lane=3)                       # hop 5 ROM with +3 lanes: misaligned nodes (see test_uniform_plus3_hop5_rom_fails)
    res = C.bind_check(d, TREE, "1" * 64)
    assert res["misaligned_nodes"] and sum("SVC_MISALIGNED_NODE sid" in x for x in res["stop"]) == res["misaligned_nodes"]
    assert all("SVC_MISALIGNED_NODE sid" in x or "SVC_PV_UNEQUAL half" in x for x in res["stop"])
    with pytest.raises(SystemExit) as e:
        C.enforce(res)
    assert "SVC_MISALIGNED_NODE sid" in str(e.value)


def test_clean_passes(tmp_path, monkeypatch):
    monkeypatch.delenv(C.OVERRIDE_ENV, raising=False)
    res = C.bind_check(make(tmp_path), TREE, "1" * 64)
    assert res["stop"] == [] and res["override"] is None
    C.enforce(res)                                    # no SystemExit
    assert json.loads((tmp_path / "bind_svc_arrival.json").read_text())["override"] is None


@pytest.mark.parametrize("via", ["arg", "env"])
def test_override_passes_and_is_recorded(tmp_path, monkeypatch, via):
    monkeypatch.delenv(C.OVERRIDE_ENV, raising=False)
    a, b = _ss(tmp_path / "p")
    (tmp_path / "t").mkdir()
    d = make(tmp_path / "t", tear=("ss", a, b))
    if via == "env":
        monkeypatch.setenv(C.OVERRIDE_ENV, "1")
        res = C.bind_check(d, TREE, "1" * 64)
    else:
        res = C.bind_check(d, TREE, "1" * 64, allow=True)
    C.enforce(res)                                    # passes
    ov = res["override"]
    assert ov["torn_words"] == 1 and ov["flag"] == "--allow-torn-words" and ov["findings"]
    rec = json.loads((d / "bind_svc_arrival.json").read_text())
    assert rec["override"]["torn_words"] == 1 and rec["stop"] == []


def test_override_without_findings_records_nothing(tmp_path):
    res = C.bind_check(make(tmp_path), TREE, "1" * 64, allow=True)
    assert res["override"] is None and res["stop"] == []


def test_cli_override_rc_and_record(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv(C.OVERRIDE_ENV, raising=False)
    a, b = _ss(tmp_path / "p")
    (tmp_path / "t").mkdir()
    d = make(tmp_path / "t", tear=("ss", a, b))
    args = [str(d), "--tree", str(TREE), "--go-offset", "0", "--json", str(d / "o.json")]
    assert C.main(args) == 1
    assert C.main(args + ["--allow-torn-words"]) == 0
    assert "OVERRIDE torn words allowed: 1 words, 0 nodes" in capsys.readouterr().out
    assert json.loads((d / "o.json").read_text())["override"]["torn_words"] == 1


def test_bind_py_call_site_enforces_stop():
    """bind.py cmd_bind: flag exists, scoped is derived from only_types_requested(), stop goes to B.errors and forces rc 1."""
    src = (Path(__file__).parent / "bind.py").read_text()
    assert '"--allow-torn-words"' in src
    assert "_scoped = bool(only_types_requested())" in src
    assert "SAC.bind_decision(out, B.base, plan_read_sha" in src and "scoped=_scoped)" in src
    assert "B.errors.extend(f\"SVC_ARRIVAL_STOP {ln}\" for ln in svc_arrival_stop)" in src
    assert "return 1 if rider_error or svc_arrival_stop or" in src
    assert "for _ln in _dec[\"logs\"]:" in src


# ---- three modes: (a) full bind stops, (b) scoped bind records an OPEN DIE OBLIGATION, (c) undetermined / raised is never silent ----
def _torn_dir(tmp_path):
    a, b = _ss(tmp_path / "p")
    (tmp_path / "t").mkdir()
    return make(tmp_path / "t", tear=("ss", a, b))


def test_full_bind_stops(tmp_path, monkeypatch):
    monkeypatch.delenv(C.OVERRIDE_ENV, raising=False)
    dec = C.bind_decision(_torn_dir(tmp_path), TREE, "1" * 64)
    assert dec["stop"] and "open_die_obligation" in dec["summary"] and dec["summary"]["open_die_obligation"] is None


def test_scoped_bind_records_obligation_and_does_not_stop(tmp_path, monkeypatch):
    monkeypatch.delenv(C.OVERRIDE_ENV, raising=False)
    d = _torn_dir(tmp_path)
    dec = C.bind_decision(d, TREE, "1" * 64, scoped=True)
    assert dec["stop"] == []
    ob = dec["summary"]["open_die_obligation"]
    assert ob["torn_words"] == 1 and ob["findings"]
    assert "bind: SVC-ARRIVAL OPEN DIE OBLIGATION (scoped bind, not stopped): 1 words, 0 nodes" in dec["logs"]
    assert json.loads((d / "bind_svc_arrival.json").read_text())["open_die_obligation"]["torn_words"] == 1


def test_scoped_clean_has_no_obligation(tmp_path):
    dec = C.bind_decision(make(tmp_path), TREE, "1" * 64, scoped=True)
    assert dec["stop"] == [] and dec["summary"]["open_die_obligation"] is None
    assert not any("OPEN DIE" in x for x in dec["logs"])


def test_override_in_full_bind_via_decision(tmp_path):
    dec = C.bind_decision(_torn_dir(tmp_path), TREE, "1" * 64, allow=True)
    assert dec["stop"] == [] and dec["summary"]["override"]["torn_words"] == 1
    assert "bind: OVERRIDE torn words allowed: 1 words, 0 nodes" in dec["logs"]


def test_root_go_offset_is_loud_named_reason_not_a_stop(tmp_path):
    for scoped in (False, True):
        dec = C.bind_decision(make(tmp_path / f"c{int(scoped)}") if (tmp_path / f"c{int(scoped)}").mkdir() is None else None,
                              TREE, "1" * 64, scoped=scoped)
        assert dec["stop"] == []
        assert any(x.startswith("bind: SVC-ARRIVAL UNDETERMINED: root GO offset unproven: sid 9") for x in dec["logs"])


def test_unreadable_input_is_loud_stops_full_records_scoped(tmp_path):
    empty = tmp_path / "empty"
    empty.mkdir()                                    # no bus_groups.json: report() turns it into a cannot-determine record
    (empty / "bus_groups.json").write_text("{}")     # readable but nothing recognisable
    full = C.bind_decision(empty, TREE, "1" * 64)
    scoped = C.bind_decision(empty, TREE, "1" * 64, scoped=True)
    assert any("SVC-ARRIVAL UNDETERMINED:" in x for x in full["logs"] + scoped["logs"])
    assert full["stop"] and scoped["stop"] == []


def test_raised_check_full_stops_scoped_records(monkeypatch, tmp_path):
    def boom(*a, **k):
        raise RuntimeError("boom")
    monkeypatch.setattr(C, "bind_check", boom)
    full = C.bind_decision(tmp_path, TREE, "1" * 64)
    scoped = C.bind_decision(tmp_path, TREE, "1" * 64, scoped=True)
    assert full["stop"] and "boom" in full["stop"][0] and full["logs"] == ["bind: SVC-ARRIVAL CHECK RAISED: RuntimeError: boom"]
    assert scoped["stop"] == [] and scoped["logs"] == full["logs"] and scoped["summary"]["verdict"] == "UNDETERMINED"


# ---- SO gather dates: per-slice stretches against the P.V drift (SVC_SO_PATH) ----
def _so(rep):
    return [e for e in rep["errors"] if e["code"] == "SVC_SO_PATH"]


def test_so_paths_add_up_and_the_bind_writes_the_cycles_table(tmp_path):
    al = tuple(range(16))
    d = make(tmp_path, cut=al, pv={s: 3 if s < 8 else 5 for s in al})
    dec = C.bind_decision(d, TREE, "1" * 64, allow=False)
    rep = json.loads((d / "bind_svc_arrival.json").read_text())
    assert dec["stop"] == [] and not _so(rep)
    for s, v in rep["pv_drift"].items():
        assert sum(rep["so_paths"][s][k] for k in ("dn", "start", "in", "pv", "rt")) == v
    tab = json.loads((d / "svc_cycles.json").read_text())
    assert tab["plan_sha256"] == "1" * 64 and tab["paths"] == rep["so_paths"] and tab["pv_drift"] == rep["pv_drift"]
    assert tab["adds"]["PIO"] is None and tab["adds"]["P_ARR"] is None      # measured, never invented by the bind
    with pytest.raises((ValueError, TypeError)):                          # so the compiler does not take it as it is
        C.svc_cycles.load(tab, "1" * 64)


def test_so_paths_add_up_with_cut_slices_and_unequal_lanes(tmp_path):
    """other findings (nodes, unequal halves) do not matter here: the two derivations must agree on any lanes"""
    base = run(make(tmp_path), go_offset=0)[1]
    bump = {(k[:2], int(k[3:5]), int(k[6:8])): i % 5 for i, k in enumerate(sorted(base["lanes"]))}
    rep = run(make(tmp_path, lane=1, bump=bump, cut=(1, 4, 9, 14), pv={1: 5, 4: 2, 9: 7, 14: 1}), go_offset=0)[1]
    assert not _so(rep) and len(set(rep["pv_drift"].values())) > 4
    assert all(sum(rep["so_paths"][s][k] for k in ("dn", "start", "in", "pv", "rt")) == v for s, v in rep["pv_drift"].items())


def test_one_return_lane_off_its_drift_stops_the_full_bind(tmp_path, monkeypatch):
    """red control: one pr lane one cycle longer in the lanes only, pv_drift as before"""
    real = C.svc_cycles.paths_of

    def longer(res):
        lanes = dict(res["lanes"])
        k = sorted(x for x in lanes if x.startswith("pr_"))[0]
        lanes[k] += 1
        return real(dict(res, lanes=lanes))
    d = make(tmp_path)
    monkeypatch.setattr(C.svc_cycles, "paths_of", longer)
    dec = C.bind_decision(d, TREE, "1" * 64, allow=False)
    assert any(x.startswith("SVC_SO_PATH slice ") for x in dec["stop"])
    assert not (d / "svc_cycles.json").exists()
    assert C.report(d, TREE)["adoption_ok"] is False


def test_slice_without_a_way_to_its_entry_stops(tmp_path, monkeypatch):
    real = C.svc_cycles.paths_of

    def cutoff(res):
        k = sorted(x for x in res["lanes"] if x.startswith("pr_"))[0]
        return real(dict(res, lanes={x: v for x, v in res["lanes"].items() if x != k}))
    monkeypatch.setattr(C.svc_cycles, "paths_of", cutoff)
    d = make(tmp_path)
    dec = C.bind_decision(d, TREE, "1" * 64, allow=False)
    assert any(x.startswith("SVC_SO_PATH") for x in dec["stop"]) and not (d / "svc_cycles.json").exists()


def test_scoped_bind_records_the_so_path_and_writes_no_table(tmp_path, monkeypatch):
    monkeypatch.setattr(C.svc_cycles, "path_mismatches", lambda p, d: ["slice 03 off"])
    d = make(tmp_path)
    (d / "svc_cycles.json").write_text("stale")
    dec = C.bind_decision(d, TREE, "1" * 64, scoped=True)
    assert dec["stop"] == [] and "SVC_SO_PATH slice 03 off" in dec["summary"]["open_die_obligation"]["findings"]
    assert not (d / "svc_cycles.json").exists()


def test_override_records_the_so_path_and_writes_no_table(tmp_path, monkeypatch):
    monkeypatch.setattr(C.svc_cycles, "path_mismatches", lambda p, d: ["slice 03 off"])
    d = make(tmp_path)
    dec = C.bind_decision(d, TREE, "1" * 64, allow=True)
    assert "SVC_SO_PATH slice 03 off" in dec["summary"]["override"]["findings"] and not (d / "svc_cycles.json").exists()


def test_scoped_clean_bind_writes_no_table(tmp_path):
    dec = C.bind_decision(make(tmp_path), TREE, "1" * 64, scoped=True)
    assert dec["stop"] == [] and not dec["summary"]["open_die_obligation"] and not (tmp_path / "svc_cycles.json").exists()


# ------------------------------------------------------------------ start offsets (-DOT_SVC_GDX)
UNEVEN = dict(lane=1, cut=(1, 3, 4, 9, 12, 14))


def uneven(tmp_path, **kw):
    base = run(make(tmp_path), go_offset=0)[1]
    bump = {(k[:2], int(k[3:5]), int(k[6:8])): (7 * i) % 11 for i, k in enumerate(sorted(base["lanes"]))}
    return make(tmp_path, bump=bump, **UNEVEN, **kw)


def gdx(d, *more):
    rc = C.main([str(d), "--tree", str(TREE), "--start-offsets", "--json", str(d / "o.json"), *more])
    return rc, json.loads((d / "o.json").read_text())


def test_start_offsets_align_uneven_lanes(tmp_path):
    d = uneven(tmp_path)
    assert len(bad(run(d, go_offset=4)[1])) > 5                            # without offsets most nodes miss
    rc, rep = gdx(d, "--go-offset", "4")
    off = rep["start_offsets"]
    assert not bad(rep) and rep["misaligned_nodes"] == 0 and all(n["diff"] == 0 for n in rep["nodes"])
    assert min(off.values()) == 0 and 0 < max(off.values()) <= C.START_MAX
    assert not _so(rep)                                                    # both derivations of the dates count the offsets
    assert {s: p["start"] for s, p in rep["so_paths"].items()} == {s: off[s] for s in rep["so_paths"]}


def test_start_offsets_are_zero_on_nominal_lanes(tmp_path):
    rc, rep = gdx(make(tmp_path), "--go-offset", "0")
    assert rc == 0 and set(rep["start_offsets"].values()) == {0} and not any(rep["pv_pad"].values())


def test_wrong_start_offset_is_seen(tmp_path):
    """red control: each offset one cycle off breaks a node"""
    d = uneven(tmp_path)
    seen = {}
    real = C.Model.solve_start

    def off_by_one(self, across):
        real(self, across)
        self.start[seen["s"]] += 1
        return dict(self.start)
    C.Model.solve_start = off_by_one
    try:
        for seen["s"] in range(16):
            assert bad(gdx(d, "--go-offset", "4")[1]), seen
    finally:
        C.Model.solve_start = real


def test_start_offsets_without_go_offset_leave_the_root_open(tmp_path):
    rc, rep = gdx(uneven(tmp_path))
    root = [n for n in rep["nodes"] if n["cross"]]
    assert not bad(rep) and len(root) == 1 and root[0]["status"] == "UNDETERMINED"
    for h in (range(8), range(8, 16)):
        assert min(rep["start_offsets"][f"{s:02d}"] for s in h) == 0


def test_pv_pad_levels_the_halves(tmp_path):
    """the slice drains pad cycles later: the return is level, and the SO dates (which do not pass the pad) still add up"""
    rc, rep = gdx(uneven(tmp_path), "--go-offset", "4")
    pad, own = rep["pv_pad"], {"W": [f"{s:02d}" for s in range(8)], "E": [f"{s:02d}" for s in range(8, 16)]}
    assert rc == 0 and rep["verdict"] == "PASS" and not _so(rep)
    for h, sids in own.items():
        assert len({rep["pv_drift"][s] for s in sids}) == 1 and rep["pv_lat_add"][h] == rep["pv_drift"][sids[0]]
        assert min(pad[s] for s in sids) == 0 and any(pad[s] for s in sids)
    real = C.svc_cycles.paths_of                                          # red control: one pad one cycle off in the frame
    C.svc_cycles.paths_of = lambda r: real(dict(r, pv_pad=dict(r["pv_pad"], **{"06": r["pv_pad"]["06"] + 1})))
    try:
        rc, rep = gdx(tmp_path, "--go-offset", "4")
        assert rc == 1 and [e["why"][:8] for e in rep["errors"]] == ["slice 06"]
    finally:
        C.svc_cycles.paths_of = real


def test_unequal_return_still_stops_without_the_define(tmp_path):
    rep = run(uneven(tmp_path), go_offset=4)[1]
    assert any(e["code"] == "SVC_PV_UNEQUAL" for e in rep["errors"])


def test_pv_pad_out_of_range_stops(tmp_path):
    al = tuple(range(16))
    for extra, stops in ((511, False), (512, True)):
        rc, rep = gdx(make(tmp_path, cut=al, pv={3: extra}), "--go-offset", "0")
        hit = [e for e in rep["errors"] if e["code"] == "SVC_PV_PAD_RANGE"]
        assert bool(hit) == stops == (rc == 1)
        if stops:
            assert any(x.startswith("SVC_PV_PAD_RANGE a P.V pad above 511") for x in C.stop_lines(*C.stop_findings(rep)))


def test_start_offset_out_of_range_stops(tmp_path):
    base = run(make(tmp_path), go_offset=0)[1]
    k = sorted(x for x in base["lanes"] if x.startswith("sg_"))[0]
    d = make(tmp_path, bump={(k[:2], int(k[3:5]), int(k[6:8])): 700})
    rc, rep = gdx(d, "--go-offset", "0")
    assert rc == 1 and any(e["code"] == "SVC_START_RANGE" for e in rep["errors"]) and C.stop_findings(rep)[1]


def test_offsets_only_with_the_define(tmp_path):
    d = uneven(tmp_path)
    assert run(d, go_offset=4)[1]["start_offsets"] is None
    ys = (d / "asbuilt.ys").read_text()
    (d / "asbuilt.ys").write_text(ys.replace("read_slang ", "read_slang -DOT_SVC_GDX ", 1))
    rep = run(d, go_offset=4)[1]
    assert rep["start_offsets"] and not bad(rep)


# ---- HBM read beat and the slices named with a torn word (SVC-RTL 12-25) ----
def add_hbm(d, late=0, credit_late=0, drop=()):
    f = d / "bus_groups.json"
    bg = json.loads(f.read_text())
    mem, lo = [], 0
    for port, w, n in (("r_beat", 4, 11), ("r_data", 200, 11), ("r_data", 56, 11 + late), ("r_tag", 17, 11), ("rv", 1, 11), ("rk", 1, 11 + credit_late)):
        if port not in drop:
            mem.append(dict(source="u_ctrl_13.rd", sink_port=port, source_bits=[[lo, lo + w - 1]], sink_bits=[[0, w - 1]], asbuilt_stages=22,
                            landed_stages=n, lane="LB" if n > 11 else "LA"))
        lo += w
    bg["landing"].append(dict(sink="u_rsv_13.u.g_pc[1].u_pc", sink_part="svc_13_att", src_part="hbm_13", members=mem))
    f.write_text(json.dumps(bg))


def test_hbm_read_beat(tmp_path):
    add_hbm(make(tmp_path))
    assert run(tmp_path)[1]["torn"] == []


def test_hbm_credit_may_arrive_apart(tmp_path):
    add_hbm(make(tmp_path), credit_late=3)
    assert run(tmp_path)[1]["torn"] == []


def test_hbm_read_beat_missing_a_port_cannot_determine(tmp_path):
    add_hbm(make(tmp_path), drop=("r_tag",))
    assert run(tmp_path)[1]["verdict"] == "UNDETERMINED"


def test_torn_hbm_read_beat_names_its_slices(tmp_path):
    add_hbm(make(tmp_path), late=2)
    rc, rep = run(tmp_path)
    assert rc == 1 and [t["word"] for t in rep["torn"]] == ["hbm_13_pc1"]
    assert rep["torn"][0]["slices"] == ["svc_13_att"] and rep["torn"][0]["slices_complete"] is False       # no bit-to-lane map
    leaf = [["leaf", "u_ctrl_13", "rd", b] for b in range(280)]
    buses = [dict(lane="LA", src="hbm_13", dst="svc_13_att", source_bits=leaf), dict(lane="L0", src="hbm_13", dst="svc_12", source_bits=leaf),
             dict(lane="LB", src="svc_12", dst="svc_13_att", source_bits=[["forward", "L0", b] for b in range(280)])]
    lat = tmp_path / "bind_latency.json"
    lat.write_text(json.dumps(dict(buses=buses)))
    t = run(tmp_path)[1]["torn"][0]
    assert t["slices"] == ["svc_12", "svc_13_att"] and t["slices_complete"] is True
    os.utime(lat, (1, 1))                                                                                    # map of an older bind: not used
    assert run(tmp_path)[1]["torn"][0]["slices_complete"] is False
