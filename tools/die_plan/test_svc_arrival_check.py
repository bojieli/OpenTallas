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


def hbm_beat(s, pc, part=None, late=0, credit_late=0, drop=(), late_port="r_data"):
    mem, lo = [], 280 * pc
    for port, w in (("r_beat", 4), ("r_data", 200), ("r_data", 56), ("r_tag", 17), ("rv", 1), ("rk", 1)):
        n = 11 + (credit_late if port == "rk" else late if port == late_port and w != 200 else 0)
        if port not in drop:
            mem.append(dict(source=f"u_ctrl_{s:02d}.rd", sink_port=port, source_bits=[[lo, lo + w - 1]], sink_bits=[[0, w - 1]], asbuilt_stages=22,
                            landed_stages=n, lane="LB" if n > 11 else "LA"))
        lo += w
    return dict(sink=f"u_rsv_{s:02d}.u.g_pc[{pc}].u_pc", sink_part=part or f"svc_{s}", src_part=f"hbm_{s}", members=mem)


def make(tmp, lane=0, bump=None, tear=None, cut=(), group72=False, types=None, dn_sl=0, dn_w=805):
    """lane: stages on every lane; bump: {(kind, a, b): extra}; tear: (kind, a, b); cut: sids with the cut core"""
    defines = {"OT_SVC_H8": "", **({"OT_SVC_GROUP72": ""} if group72 else {}),
               **({"OT_RD_SLICE": "", "OT_SVC_DN_SL": str(dn_sl)} if dn_sl else {})}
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
        die.append(f"  {t} #(.X(1)) u_rsv_{s:02d} (.ck(ck), {', '.join(wires)}, .rv({{w_hrd_{s:02d}_lnd[557:557], w_hrd_{s:02d}_lnd[277:277]}}));")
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
        for kind, w in (("dn", dn_w), ("up", 16), ("pr", 514), ("sg", 1), ("ss", 1)):
            if kind not in kinds:
                continue
            n = lane + (bump or {}).get((kind, a, b), 0)
            for width in ((1, 1076) if kind in ("sg", "ss") else (w,)):
                cell += 1
                parts = [(width, n)]
                if tear == (kind, a, b) and width > 1:
                    parts = [(1, n), (width - 1, n + 2)]
                group(f"u_rsv_{b:02d}.${cell}", f"u_rsv_{a:02d}.$9.Y", parts)
    for s in range(16):                          # HBM controller -> slice, two channels, from a partition of its own
        for pc in (0, 1):
            land.append(hbm_beat(s, pc))
    for s in cut:
        group(f"u_rsv_{s:02d}.u.u_att.$driver$cq_v", f"u_rsv_{s:02d}.u.$driver$cs.Q", [(8, 0)], f"svc_{s}", f"svc_{s}_rs")
        group(f"u_rsv_{s:02d}.u.$76", f"u_rsv_{s:02d}.u.u_att.$driver$l_d.Q", [(8, 0)], f"svc_{s}_rs", f"svc_{s}")
    (tmp / "die.v").write_text("\n".join(die) + "\n")
    (tmp / "cores.sv").write_text(CORES)
    ys = " ".join(f"-D{k}={v}" if v else f"-D{k}" for k, v in defines.items())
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


def test_sliced_dn_word_width(tmp_path):
    rc, rep = run(make(tmp_path, dn_sl=4, dn_w=203), go_offset=0)     # 128 + 73 + 2
    assert rc == 0 and rep["verdict"] == "PASS" and len(rep["nodes"]) == 15


@pytest.mark.parametrize("dn_sl,dn_w", [(4, 805), (0, 203)])
def test_dn_word_of_the_other_form_is_undetermined(tmp_path, dn_sl, dn_w):
    rc, rep = run(make(tmp_path, dn_sl=dn_sl, dn_w=dn_w), go_offset=0)
    assert rc == 2 and any(f"no unique {805 if not dn_sl else 203}-bit word" in u["reason"] for u in rep["undetermined"])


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


# ---- SVC-ARRIVAL-STOP: torn words / misaligned nodes stop the bind unless a list names them (--allow-torn-words FILE / OT_ALLOW_TORN_WORDS=FILE) ----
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
    assert res["misaligned_nodes"] and len(res["stop"]) == res["misaligned_nodes"] and all("SVC_MISALIGNED_NODE sid" in x for x in res["stop"] if "NODE" in x)
    with pytest.raises(SystemExit) as e:
        C.enforce(res)
    assert "SVC_MISALIGNED_NODE sid" in str(e.value)


def test_clean_passes(tmp_path, monkeypatch):
    monkeypatch.delenv(C.OVERRIDE_ENV, raising=False)
    res = C.bind_check(make(tmp_path), TREE, "1" * 64)
    assert res["stop"] == [] and res["override"] is None
    C.enforce(res)                                    # no SystemExit
    assert json.loads((tmp_path / "bind_svc_arrival.json").read_text())["override"] is None


def wordlist(tmp_path, *rows):
    f = tmp_path / "words.tsv"
    f.write_text("# approved words\n" + "".join(f"{x}\tnote\n" for x in rows))
    return str(f)


REP = dict(verdict="FAIL", torn=[dict(word="dn_09_08", stages={"a": 1}), dict(word="ss_11_13", stages={"b": 2})],
           nodes=[dict(status="MISMATCH", sid=4, a=1, b=2, diff=1)], errors=[])


@pytest.mark.parametrize("scoped,slices,rows,left,passed", [
    (False, None, ["dn_09_08", "ss_11_13", "sid 4"], [], 2),
    (False, None, ["dn_09_08", "ss_11_13"], ["sid 4"], 2),              # a node needs its own entry
    (False, None, ["dn_09_08", "sid 4"], ["ss_11_13"], 1),              # the word that is not on the list still stops
    (True, {9}, ["dn_09_08"], [], 1),
    (True, {11}, ["dn_09_08"], ["ss_11_13"], 0),
    (True, {9, 11}, ["dn_09_08"], ["ss_11_13"], 1),
    (True, {9}, ["dn_09_0"], ["dn_09_08"], 0)])                         # exact words, no prefix
def test_the_list_opens_exactly_its_own_words(monkeypatch, tmp_path, scoped, slices, rows, left, passed):
    monkeypatch.setattr(C, "groups_sha256", lambda d: "0" * 64)
    monkeypatch.setattr(C, "report", lambda *a, **k: json.loads(json.dumps(REP)))
    f = wordlist(tmp_path, *rows)
    dec = C.bind_decision(tmp_path, TREE, "1" * 64, scoped=scoped, slices=slices, allow=f, trial=False)
    assert len(dec["stop"]) == len(left) and all(w in x for w, x in zip(left, dec["stop"]))
    ov = dec["summary"]["override"]
    assert (ov["torn_words"] if ov else 0) == passed and (tmp_path / C.TRIAL_MARKER).exists() is bool(passed)
    sha = __import__("hashlib").sha256(Path(f).read_bytes()).hexdigest()
    assert any(sha in x for x in dec["logs"]) and (not ov or json.loads((tmp_path / C.TRIAL_MARKER).read_text())["list_sha256"] == sha)


def test_a_listed_word_that_is_not_torn_any_more_is_reported(monkeypatch, tmp_path):
    monkeypatch.setattr(C, "groups_sha256", lambda d: "0" * 64)
    monkeypatch.setattr(C, "report", lambda *a, **k: json.loads(json.dumps(REP)))
    dec = C.bind_decision(tmp_path, TREE, "1" * 64, scoped=True, slices={9}, allow=wordlist(tmp_path, "dn_09_08", "ss_11_13", "up_03_01"), trial=False)
    named = [x for x in dec["logs"] if "listed and not torn" in x]
    assert dec["stop"] == [] and len(named) == 1 and "up_03_01" in named[0]


@pytest.mark.parametrize("bad", [True, "1", "missing.tsv", "empty", "text"])
def test_the_switch_without_a_usable_list_lets_nothing_through(monkeypatch, tmp_path, bad):
    monkeypatch.setattr(C, "groups_sha256", lambda d: "0" * 64)
    monkeypatch.setattr(C, "report", lambda *a, **k: json.loads(json.dumps(REP)))
    bad = {"missing.tsv": str(tmp_path / "missing.tsv"), "empty": wordlist(tmp_path)}.get(bad, bad)
    if bad == "text":
        bad = wordlist(tmp_path, "dn (805) svc_09 -> svc_08")
    for scoped in (False, True):
        dec = C.bind_decision(tmp_path, TREE, "1" * 64, scoped=scoped, slices={9}, allow=bad, trial=False)
        assert any("SVC_TORN_WORD dn_09_08" in x for x in dec["stop"]) and any("SVC_TORN_WORD_LIST" in x for x in dec["stop"])
        assert not (tmp_path / C.TRIAL_MARKER).exists()


def test_a_list_does_not_open_a_check_that_did_not_run(monkeypatch, tmp_path):
    f = wordlist(tmp_path, "dn_09_08")
    assert C.bind_decision(tmp_path / "nothing", TREE, "1" * 64, scoped=True, slices={9}, allow=f, trial=False)["stop"]
    monkeypatch.setattr(C, "bind_check", lambda *a, **k: 1 / 0)
    assert C.bind_decision(tmp_path, TREE, "1" * 64, scoped=True, slices={9}, allow=f, trial=False)["stop"]


@pytest.mark.parametrize("via", ["arg", "env"])
def test_override_passes_and_is_recorded(tmp_path, monkeypatch, via):
    monkeypatch.delenv(C.OVERRIDE_ENV, raising=False)
    a, b = _ss(tmp_path / "p")
    (tmp_path / "t").mkdir()
    d = make(tmp_path / "t", tear=("ss", a, b))
    if via == "env":
        monkeypatch.setenv(C.OVERRIDE_ENV, wordlist(tmp_path, f"ss_{a:02d}_{b:02d}"))
        res = C.bind_check(d, TREE, "1" * 64)
    else:
        res = C.bind_check(d, TREE, "1" * 64, allow=wordlist(tmp_path, f"ss_{a:02d}_{b:02d}"))
    C.enforce(res)                                    # passes
    ov = res["override"]
    assert ov["torn_words"] == 1 and ov["flag"] == "--allow-torn-words" and ov["findings"]
    rec = json.loads((d / "bind_svc_arrival.json").read_text())
    assert rec["override"]["torn_words"] == 1 and rec["stop"] == []


def test_override_without_findings_records_nothing(tmp_path):
    res = C.bind_check(make(tmp_path), TREE, "1" * 64, allow=wordlist(tmp_path, "dn_09_08"))
    assert res["override"] is None and res["stop"] == []


def test_cli_override_rc_and_record(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv(C.OVERRIDE_ENV, raising=False)
    a, b = _ss(tmp_path / "p")
    (tmp_path / "t").mkdir()
    d = make(tmp_path / "t", tear=("ss", a, b))
    args = [str(d), "--tree", str(TREE), "--go-offset", "0", "--json", str(d / "o.json")]
    assert C.main(args) == 1
    assert C.main(args + ["--allow-torn-words", wordlist(tmp_path, "dn_01_00")]) == 1 and C.main(args + ["--allow-torn-words", "1"]) == 1
    capsys.readouterr()
    assert C.main(args + ["--allow-torn-words", wordlist(tmp_path, f"ss_{a:02d}_{b:02d}")]) == 0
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


def test_scoped_bind_stops_on_its_own_torn_word_only(tmp_path, monkeypatch):
    monkeypatch.delenv(C.OVERRIDE_ENV, raising=False)
    monkeypatch.delenv(C.TRIAL_ENV, raising=False)
    d = _torn_dir(tmp_path)
    full = C.bind_decision(d, TREE, "1" * 64)
    a, b = sorted(C.word_slices(full["summary"]["stop"][0].split()[1]))
    other = next(s for s in range(16) if s not in (a, b))
    for slices, stops in (({a}, True), ({b, other}, True), (None, True), ({other}, False), (set(), False)):
        dec = C.bind_decision(d, TREE, "1" * 64, scoped=True, slices=slices)
        assert bool(dec["stop"]) is stops, slices
        ob = dec["summary"]["open_die_obligation"]
        assert ob["torn_words"] == 1 and ob["findings"]
        assert "bind: SVC-ARRIVAL OPEN DIE OBLIGATION (scoped bind): 1 words, 0 nodes" in dec["logs"]
        assert not (d / C.TRIAL_MARKER).exists()


def test_scoped_svc_bind_stops_when_the_check_cannot_read_its_input(tmp_path, monkeypatch):
    monkeypatch.delenv(C.OVERRIDE_ENV, raising=False)
    monkeypatch.delenv(C.TRIAL_ENV, raising=False)
    kw = dict(scoped=True)
    assert C.bind_decision(tmp_path, TREE, "1" * 64, slices={8}, **kw)["stop"]
    assert C.bind_decision(tmp_path, TREE, "1" * 64, slices=set(), **kw)["stop"] == []
    assert C.bind_decision(tmp_path, TREE, "1" * 64, slices={8}, trial=True, **kw)["stop"] == []


def test_unequal_seam_lanes_alone_do_not_stop_a_scoped_bind(monkeypatch, tmp_path):
    monkeypatch.setattr(C, "groups_sha256", lambda d: "0" * 64)
    rep = lambda w: dict(verdict="FAIL", torn=[dict(word=w, stages={"asbuilt 0 landed 2": 1884, "asbuilt 0 landed 15": 514})], nodes=[], errors=[])
    for word, stops in (("seam_out_09", False), ("dn_09_08", True)):
        monkeypatch.setattr(C, "report", lambda *a, _w=word, **k: rep(_w))
        dec = C.bind_decision(tmp_path, TREE, "1" * 64, scoped=True, slices={9}, allow=False, trial=False)
        assert bool(dec["stop"]) is stops and dec["summary"]["open_die_obligation"]["torn_words"] == 1
        named = [x for x in dec["logs"] if "SEAM NOT JUDGED" in x]
        assert len(named) == (0 if stops else 1) and all(word in x and "1884" in x for x in named)      # by name, with its bit counts


def test_scoped_trial_env_passes_with_marker(tmp_path, monkeypatch):
    monkeypatch.setenv(C.TRIAL_ENV, "1")
    d = _torn_dir(tmp_path)
    dec = C.bind_decision(d, TREE, "1" * 64, scoped=True, slices=None)
    assert dec["stop"] == [] and dec["summary"]["override"]["flag"] == "--trial"
    assert json.loads((d / C.TRIAL_MARKER).read_text())["findings"]
    assert C.bind_decision(d, TREE, "1" * 64)["stop"], "--trial does not open a full bind"


def test_scoped_clean_has_no_obligation(tmp_path):
    dec = C.bind_decision(make(tmp_path), TREE, "1" * 64, scoped=True)
    assert dec["stop"] == [] and dec["summary"]["open_die_obligation"] is None
    assert not any("OPEN DIE" in x for x in dec["logs"])


def test_override_in_full_bind_via_decision(tmp_path):
    d = _torn_dir(tmp_path)
    word = C.bind_decision(d, TREE, "1" * 64)["stop"][0].split()[1].rstrip(":")
    dec = C.bind_decision(d, TREE, "1" * 64, allow=wordlist(tmp_path, word))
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
    scoped = C.bind_decision(empty, TREE, "1" * 64, scoped=True, slices=set())          # emits no svc slice
    unknown = C.bind_decision(empty, TREE, "1" * 64, scoped=True)                       # svc slices not recognised
    assert any("SVC-ARRIVAL UNDETERMINED:" in x for x in full["logs"] + scoped["logs"])
    assert full["stop"] and scoped["stop"] == [] and unknown["stop"] == full["stop"]


def test_raised_check_full_stops_scoped_records(monkeypatch, tmp_path):
    def boom(*a, **k):
        raise RuntimeError("boom")
    monkeypatch.setattr(C, "bind_check", boom)
    full = C.bind_decision(tmp_path, TREE, "1" * 64)
    scoped = C.bind_decision(tmp_path, TREE, "1" * 64, scoped=True, slices=set())
    assert C.bind_decision(tmp_path, TREE, "1" * 64, scoped=True)["stop"] == full["stop"]
    assert full["stop"] and "boom" in full["stop"][0] and full["logs"] == ["bind: SVC-ARRIVAL CHECK RAISED: RuntimeError: boom"]
    assert scoped["stop"] == [] and scoped["logs"] == full["logs"] and scoped["summary"]["verdict"] == "UNDETERMINED"


@pytest.mark.parametrize("raises", [False, True])
@pytest.mark.parametrize("slices,own", [({9}, True), (None, True), (set(), False)])
@pytest.mark.parametrize("flag", ["", "trial", "list"])
def test_scoped_bind_that_cannot_tell(monkeypatch, tmp_path, raises, slices, own, flag):
    """undetermined or raised: a bind with own (or unrecognised) svc slices stops; --trial lets it pass with the marker, a word
    list does not; one without svc
    slices passes unmarked"""
    monkeypatch.setattr(C, "groups_sha256", lambda d: "0" * 64)

    def rep(*a, **k):
        if raises:
            raise ValueError("no bus_groups")
        return dict(verdict="UNDETERMINED", torn=[], nodes=[], errors=[], undetermined=[dict(reason="cannot read")])
    monkeypatch.setattr(C, "report", rep)
    dec = C.bind_decision(tmp_path, TREE, "1" * 64, scoped=True, slices=slices, allow=wordlist(tmp_path, "dn_09_08") if flag == "list" else None, trial=flag == "trial")
    assert bool(dec["stop"]) is (own and flag != "trial")
    d = C.bind_do_not_count(tmp_path)
    assert bool(d) is (own and flag == "trial")
    if d:
        assert ("no bus_groups" if raises else "cannot read") in d["findings"][0] and any("DO_NOT_COUNT" in x for x in dec["logs"])


# ---- HBM read beat and the slices named with a torn word (SVC-RTL 12-25) ----
def edit_groups(d, f):
    """f(list of landing groups) changes it in place"""
    p = d / "bus_groups.json"
    bg = json.loads(p.read_text())
    f(bg["landing"])
    p.write_text(json.dumps(bg))


def add_hbm(d, pc=1, **kw):
    """slice 13's own beat on one channel, sunk in svc_13_att"""
    def f(land):
        land[:] = [g for g in land if not g["sink"].startswith("u_rsv_13.u.g_pc")] + [hbm_beat(13, k, "svc_13_att", **(kw if k == pc else {})) for k in (0, 1)]
    edit_groups(d, f)


def test_hbm_read_beat(tmp_path):
    add_hbm(make(tmp_path))
    assert run(tmp_path)[1]["torn"] == []


def test_hbm_credit_may_arrive_apart(tmp_path):
    add_hbm(make(tmp_path), credit_late=3)
    assert run(tmp_path)[1]["torn"] == []


def test_hbm_read_beat_missing_a_port_cannot_determine(tmp_path):
    add_hbm(make(tmp_path), drop=("r_tag",))
    rep = run(tmp_path)[1]
    assert rep["verdict"] == "UNDETERMINED" and "HBM read beat of slice 13" in str(rep["undetermined"])      # not only the open root offset


def test_torn_hbm_read_beat_names_its_slices(tmp_path):
    add_hbm(make(tmp_path), late=2)
    rc, rep = run(tmp_path)
    assert rc == 1 and [t["word"] for t in rep["torn"]] == ["hbm_13_pc1"]
    assert rep["torn"][0]["slices"] == ["svc_13_att"] and rep["torn"][0]["slices_complete"] is False       # no bit-to-lane map
    leaf = [["leaf", "u_ctrl_13", "rd", b] for b in range(560)]
    buses = [dict(lane="LA", src="hbm_13", dst="svc_13_att", source_bits=leaf), dict(lane="L0", src="hbm_13", dst="svc_12", source_bits=leaf),
             dict(lane="LB", src="svc_12", dst="svc_13_att", source_bits=[["forward", "L0", b] for b in range(560)])]
    lat = tmp_path / "bind_latency.json"
    lat.write_text(json.dumps(dict(buses=buses)))
    t = run(tmp_path)[1]["torn"][0]
    assert t["slices"] == ["svc_12", "svc_13_att"] and t["slices_complete"] is True
    os.utime(lat, (1, 1))                                                                                    # map of an older bind: not used
    assert run(tmp_path)[1]["torn"][0]["slices_complete"] is False


def test_a_listed_word_does_not_hide_a_check_that_cannot_tell(monkeypatch, tmp_path):
    monkeypatch.setattr(C, "groups_sha256", lambda d: "0" * 64)
    monkeypatch.setattr(C, "report", lambda *a, **k: dict(json.loads(json.dumps(REP)), nodes=[], undetermined=[dict(reason="cannot read")]))
    f = wordlist(tmp_path, "dn_09_08", "ss_11_13")
    for scoped in (False, True):
        dec = C.bind_decision(tmp_path, TREE, "1" * 64, scoped=scoped, slices={9}, allow=f, trial=False)
        assert dec["stop"] == ["SVC_ARRIVAL_UNDETERMINED cannot read"]


def test_a_torn_hbm_read_beat_stops_its_own_slice(tmp_path):
    add_hbm(make(tmp_path), late=2)
    for slices, stops in (({13}, True), ({12}, False)):
        assert bool(C.bind_decision(tmp_path, TREE, "1" * 64, scoped=True, slices=slices, trial=False)["stop"]) is stops


@pytest.mark.parametrize("pc", [0, 1])
@pytest.mark.parametrize("port", ["r_beat", "r_data", "r_tag", "rv"])
def test_each_port_of_the_beat_can_tear_it(tmp_path, pc, port):
    add_hbm(make(tmp_path), pc=pc, late=1, late_port=port)
    assert [t["word"] for t in run(tmp_path)[1]["torn"]] == [f"hbm_13_pc{pc}"]


def test_a_map_without_the_lane_or_the_bit_is_not_complete(tmp_path):
    add_hbm(make(tmp_path), late=2)
    leaf = [["leaf", "u_ctrl_13", "rd", b] for b in range(560)]
    la, lb = (dict(lane=n, src="hbm_13", dst="svc_13_att", source_bits=leaf) for n in ("LA", "LB"))
    for buses, full in (([la, lb], True), ([la], False), ([la, dict(lb, source_bits=leaf[:300])], False)):
        (tmp_path / "bind_latency.json").write_text(json.dumps(dict(buses=buses)))
        assert run(tmp_path)[1]["torn"][0]["slices_complete"] is full


def rename(a, b, key="sink"):
    def f(land):
        n = 0
        for g in land:
            if a in g[key]:
                g[key] = g[key].replace(a, b)
                n += 1
        assert n
    return f


def drop(a):
    def f(land):
        n = len(land)
        land[:] = [g for g in land if a not in g["sink"]]
        assert len(land) < n
    return f


@pytest.mark.parametrize("change, says", [
    (rename("u_pc", "u_pcx"), "HBM read beat of 2 channel(s) not found"),
    (rename("u_rsv_05.u.g_pc[0].u_pc", "u_rsv_05.u.g_qc[0].u_pc"), "HBM read beat of 1 channel(s) not found"),
    (drop("u_rsv_05.u.g_pc"), "HBM read beat of 2 channel(s) not found"),
    (drop("u_rsv_05.u.g_pc[1]"), "HBM read beat of 1 channel(s) not found"),
    (rename("g_pc[1]", "g_pc[2]"), "the die text has 2"),
    (rename(".$", ".x$"), "no unique"),
    (lambda land: (rename(".u_att.", ".u_atx.")(land), [m.update(source=m["source"].replace(".u_att.", ".u_atx.")) for g in land for m in g["members"]]), "no att seam"),
])
def test_a_word_whose_receiver_is_not_found_is_never_clean(tmp_path, change, says):
    edit_groups(make(tmp_path, cut=(3,)), change)
    rep = run(tmp_path, go_offset=0)[1]
    assert rep["verdict"] == "UNDETERMINED" and says in str(rep["undetermined"]), rep["undetermined"]
    assert C.bind_decision(tmp_path, TREE, "1" * 64, scoped=True, slices={5}, trial=False)["stop"]


@pytest.mark.parametrize("old, new, says", [("w_dn_", "w_dx_", "not found in the die text"), ("w_ss_", "w_sx_", "not found in the die text"),
                                            (".rv(", ".rvx(", "no HBM read valid port")])
def test_a_port_the_die_text_does_not_name_is_never_clean(tmp_path, old, new, says):
    f = make(tmp_path) / "die.v"
    assert old in f.read_text()
    f.write_text(f.read_text().replace(old, new))
    rep = run(tmp_path, go_offset=0)[1]
    assert rep["verdict"] == "UNDETERMINED" and says in str(rep["undetermined"]), rep["undetermined"]


@pytest.mark.parametrize("gone, verdict", [("u_rsv_05.u.g_pc", "PASS"), ("u_rsv_05.u.g_pc[0]", "UNDETERMINED")])
def test_slice_and_controller_in_one_partition_have_no_beat_to_judge(tmp_path, gone, verdict):
    def f(land):
        drop(gone)(land)
        one = dict(asbuilt_stages=0, landed_stages=0, sink_bits=[[0, 0]])
        land.append(dict(sink="u_rsv_05.u.x", sink_part="svc_5", src_part="eng", members=[dict(one, source="eng.q")]))
        land.append(dict(sink="u_phy_hbm", sink_part="phy_hbm", src_part="svc_5", members=[dict(one, source="u_ctrl_05.k_v")]))
        for g in land:
            g["sink_part"] = "svc_5" if g["sink"].startswith("u_rsv_05") else g["sink_part"]
            g["src_part"] = "svc_5" if g["members"][0]["source"].startswith(("u_rsv_05", "u_ctrl_05")) else g["src_part"]
    edit_groups(make(tmp_path), f)
    assert run(tmp_path, go_offset=0)[1]["verdict"] == verdict


def test_a_beat_with_the_right_bit_count_but_a_missing_port_cannot_tell(tmp_path):
    def f(land):
        for g in land:
            for m in g["members"]:
                if g["sink"].startswith("u_rsv_05.u.g_pc[0]") and m["sink_port"] == "rv":
                    m["sink_port"] = "r_tag"
    edit_groups(make(tmp_path), f)
    assert "bits of" in str(run(tmp_path, go_offset=0)[1]["undetermined"])


# ------------------------------------------------------------------ OT_SVC_SOX_10 / _12: one more register on part of two scatter words
FMS = ("0110101001 4224242442 1111101001 c66c2c2cc2 3333101001 c66c0e0ee0 9999101001 c66c868448 1221101001 a44aa42442 a33a101001 "
       "6aa60e0ee0 8888101001 aaaa868668 1111101001 cccc848448").split()          # face masks of the 16 slices of the die
SX_NEW = "module dsdv_svc_sx ();\n`ifdef OT_SVC_SOX_10\nif (1) begin : g_sox end\n`elsif OT_SVC_SOX_12\nif (1) begin : g_sox end\n`endif\nendmodule\n"
SX_OLD = "module dsdv_svc_sx ();\nendmodule\n"


def sox_bind(tmp, defines, short, fms=FMS, sx=SX_NEW):
    """short: {(a, b): n}: the valid and the n low bits of ss_a_b travel on lanes one cycle shorter"""
    make(tmp, types={s: f"dsdv_svc_rs_fv_x{s:02d}" for s in range(16)})
    (tmp / "cores.sv").write_text(CORES + "".join(
        f"module dsdv_svc_rs_fv_x{s:02d} ();\n    dsdv_svc_rs_c #(.ENTRY(0), .FM(40'h{fm}), .H(8)) u (.ck(ck));\nendmodule\n" for s, fm in enumerate(fms)))
    (tmp / "sx.sv").write_text(sx)
    ys = (tmp / "asbuilt.ys").read_text().replace("read_slang ", "read_slang " + "".join(f"-D{d} " for d in defines))
    (tmp / "stubs.sv").write_text("module dsdv_svc_sx ();\nendmodule\n")          # the bind elaborates the exchange as a closed leaf
    (tmp / "asbuilt.ys").write_text(ys.rstrip() + f" {tmp}/stubs.sv\n")
    f = str(tmp / "sx.sv")
    (tmp / "asbuilt_sources.json").write_text(json.dumps(dict(lib=[f], full=[], sha256={f: hashlib.sha256(sx.encode()).hexdigest()})))
    d = json.loads((tmp / "bus_groups.json").read_text())
    for g in d["landing"]:
        m = re.fullmatch(r"u_rsv_(\d\d)\.\$(\d+)", g["sink"])
        if not m:
            continue
        a, b, n = int(g["members"][0]["source"][6:8]), int(m[1]), len(g["members"])
        for x in g["members"]:
            x["source"], x["source_bits"] = f"u_rsv_{a:02d}.${m[2]}.Y", x["sink_bits"]
        cells = sorted(int(h["sink"].split("$")[1]) for h in d["landing"] if h["sink"].startswith(f"u_rsv_{b:02d}.$")
                       and int(h["members"][0]["source"][6:8]) == a)
        if (a, b) in short and int(m[2]) in cells[-2:] and n == 1:          # the scatter word: the last valid and the last data cell
            x, lanes = g["members"][0], x["landed_stages"] + 1
            hi, k = x["sink_bits"][0][1], short[(a, b)] - 1
            x["landed_stages"] = lanes - 1
            if hi and k < hi:
                x["sink_bits"] = x["source_bits"] = [[0, k]]
                g["members"].append(dict(x, sink_bits=[[k + 1, hi]], source_bits=[[k + 1, hi]], landed_stages=lanes))
    (tmp / "bus_groups.json").write_text(json.dumps(d))
    return tmp


SHORT = {(10, 12): 18, (12, 10): 1033}
BOTH = ("OT_SVC_SOX_10=18", "OT_SVC_SOX_12=1033")


def torn(rep):
    return sorted(t["word"] for t in rep["torn"])


@pytest.mark.parametrize("defines, left", [
    (BOTH, []), ((), ["ss_10_12", "ss_12_10"]), (BOTH[:1], ["ss_12_10"]), (BOTH[1:], ["ss_10_12"]),
    (("OT_SVC_SOX_10=17", BOTH[1]), ["ss_10_12"]), (("OT_SVC_SOX_10=19", BOTH[1]), ["ss_10_12"]),        # one bit too few / too many
    ((BOTH[0], "OT_SVC_SOX_12=1032"), ["ss_12_10"]), (("OT_SVC_SOX_10=0", BOTH[1]), ["ss_10_12"])])
def test_output_register_levels_exactly_its_bits(tmp_path, defines, left):
    rc, rep = run(sox_bind(tmp_path, defines, SHORT), go_offset=0)
    assert rep["undetermined"] == [] and torn(rep) == left and rc == (1 if left else 0)
    if defines == BOTH:
        assert [(r["word"], r["bits"]) for r in rep["output_registers"]] == [("ss_10_12", 19), ("ss_12_10", 1034)]
        assert all("NOT seen in the bound netlist" in r["evidence"] for r in rep["output_registers"])


def test_output_register_on_level_lanes_tears_the_word(tmp_path):
    _, rep = run(sox_bind(tmp_path, BOTH, {}), go_offset=0)
    assert torn(rep) == ["ss_10_12", "ss_12_10"]


def test_output_register_helps_no_other_face_and_no_other_slice(tmp_path):
    """a word of slice 10 over another face, and the slice's masks moved to another slice: the short lanes stay torn"""
    base = run(sox_bind(tmp_path, BOTH, {}), go_offset=0)[1]
    a, b = next((int(k[3:5]), int(k[6:8])) for k in sorted(base["lanes"]) if k.startswith("ss_10_") and k != "ss_10_12")
    assert f"ss_{a:02d}_{b:02d}" in torn(run(sox_bind(tmp_path, BOTH, {**SHORT, (a, b): 18}), go_offset=0)[1])
    fms = list(FMS)
    fms[10], fms[12] = "1111101001", "1111101001"
    _, rep = run(sox_bind(tmp_path, BOTH, SHORT, fms=fms), go_offset=0)
    assert torn(rep) == ["ss_10_12", "ss_12_10"] and rep["output_registers"] == []


@pytest.mark.parametrize("kw, says", [(dict(sx=SX_OLD), "has no such register"), (dict(fms=["zz"] * 16), "face masks of slice 00")])
def test_output_register_without_its_evidence_cannot_tell(tmp_path, kw, says):
    rc, rep = run(sox_bind(tmp_path, BOTH, SHORT, **kw), go_offset=0)
    assert rc == 2 and says in rep["undetermined"][0]["reason"]


@pytest.mark.parametrize("sx", [SX_NEW.replace("g_sox", "g_other"),                                 # the switch is read, but no register comes of it
                                SX_NEW.replace("OT_SVC_SOX_10", "OT_SVC_OTHER"),                   # .. or not read at all
                                "module dsdv_svc_sx ();\nif (1) begin : g_sox end\nendmodule\n"])
def test_output_register_must_come_from_its_switch(tmp_path, sx):
    rc, rep = run(sox_bind(tmp_path, BOTH, SHORT, sx=sx), go_offset=0)
    assert rc == 2 and "OT_SVC_SOX_10 set, but the as-built dsdv_svc_sx has no such register" in rep["undetermined"][0]["reason"]


def test_output_register_needs_valid_and_data_apart(tmp_path):
    d = sox_bind(tmp_path, BOTH, SHORT)

    def one_source(land):
        n = 0
        for g in land:
            for m in g["members"]:
                if g["sink"].startswith("u_rsv_12.$") and m["source"].startswith("u_rsv_10.$"):
                    m["source"], n = "u_rsv_10.$1.Y", n + 1
        assert n
    edit_groups(d, one_source)
    rc, rep = run(d, go_offset=0)
    assert rc == 2 and "ss_10_12: valid and data are not told apart in bus_groups" in rep["undetermined"][0]["reason"]


def test_output_register_source_changed_after_the_elaboration_cannot_tell(tmp_path):
    d = sox_bind(tmp_path, BOTH, SHORT)
    (d / "sx.sv").write_text(SX_NEW + "// later\n")
    rc, rep = run(d, go_offset=0)
    assert rc == 2 and "is not the file the elaboration read" in rep["undetermined"][0]["reason"]


def test_output_registers_reach_the_bind_summary(tmp_path):
    res = C.bind_check(sox_bind(tmp_path, BOTH, SHORT), TREE, "1" * 64)
    assert res["torn_words"] == 0 and [r["define"] for r in res["output_registers"]] == list(BOTH)


# ------------------------------------------------------------------ start offsets (OT_SVC_GDX), from #1445
def uneven(tmp_path, **kw):
    base = run(make(tmp_path), go_offset=0)[1]
    bump = {(k[:2], int(k[3:5]), int(k[6:8])): (7 * i) % 11 for i, k in enumerate(sorted(base["lanes"]))}
    return make(tmp_path, bump=bump, lane=1, cut=(1, 3, 4, 9, 12, 14), **kw)


def gdx(d, *more):
    rc = C.main([str(d), "--tree", str(TREE), "--start-offsets", "--json", str(d / "o.json"), *more])
    return rc, json.loads((d / "o.json").read_text())


def test_start_offsets_align_uneven_lanes(tmp_path):
    d = uneven(tmp_path)
    assert len(bad(run(d, go_offset=4)[1])) > 5                            # without offsets most nodes miss
    rc, rep = gdx(d, "--go-offset", "4")
    off = rep["start_offsets"]
    assert rc == 0 and rep["misaligned_nodes"] == 0 and all(n["diff"] == 0 for n in rep["nodes"])
    assert min(off.values()) == 0 and 0 < max(off.values()) <= C.START_MAX


def test_start_offsets_are_zero_on_nominal_lanes(tmp_path):
    rc, rep = gdx(make(tmp_path), "--go-offset", "0")
    assert rc == 0 and set(rep["start_offsets"].values()) == {0}


def test_wrong_start_offset_is_seen(tmp_path, monkeypatch):
    """red control: the offset of any one slice one cycle off misaligns a node"""
    d, real = uneven(tmp_path), C.Model.solve_start
    for s in range(16):
        monkeypatch.setattr(C.Model, "solve_start", lambda self, across, s=s: (real(self, across), self.start.update({s: self.start[s] + 1}), dict(self.start))[2])
        rc, rep = gdx(d, "--go-offset", "4")
        assert rc == 1 and bad(rep) and any(x.startswith("SVC_MISALIGNED_NODE") for x in C.stop_lines(*C.stop_findings(rep))), s


def test_boot_frame_values_are_a_condition(tmp_path):
    """the nodes meet only if the boot frame loads these offsets: the record and the bind summary say so, value by value"""
    d = uneven(tmp_path)
    rep = gdx(d, "--go-offset", "4")[1]
    want = "BOOT_START_OFFSETS " + " ".join(f"{s:02d}={rep['start_offsets'][f'{s:02d}']}" for s in range(16))
    assert rep["conditions"] == [C.ROOT, want] and rep["functional_signoff_ok"] is False
    assert run(d, go_offset=4)[1]["conditions"] == [C.ROOT]                 # judged without offsets
    ys = d / "asbuilt.ys"
    ys.write_text(ys.read_text().replace("read_slang ", "read_slang -DOT_SVC_GDX "))
    res = C.bind_check(d, TREE, "1" * 64)
    assert res["conditions"][0] == C.ROOT and res["conditions"][1].startswith("BOOT_START_OFFSETS 00=") and len(res["conditions"]) == 2


def test_no_boot_condition_when_every_offset_is_zero(tmp_path):
    assert gdx(make(tmp_path), "--go-offset", "0")[1]["conditions"] == [C.ROOT]


def test_the_open_root_names_the_go_offset_that_closes_it(tmp_path):
    """GO offset unknown: the difference between the halves is not hidden in the start offsets, it is the offset the report asks for"""
    d = uneven(tmp_path)
    open_ = gdx(d)[1]
    ask = open_["undetermined"][0]["required_e_minus_w"]
    assert ask != 0
    rc, rep = gdx(d, "--go-offset", str(ask))
    assert rc == 0 and rep["start_offsets"] == open_["start_offsets"]
    rc, rep = gdx(d, "--go-offset", str(ask + 1))                            # another offset: one half has to wait
    assert rc == 0 and rep["start_offsets"] != open_["start_offsets"]


def test_start_offsets_without_go_offset_leave_the_root_open(tmp_path):
    rc, rep = gdx(uneven(tmp_path))
    root = [n for n in rep["nodes"] if n["cross"]]
    assert rc == 2 and not bad(rep) and len(root) == 1 and root[0]["status"] == "UNDETERMINED"
    for h in (range(8), range(8, 16)):
        assert min(rep["start_offsets"][f"{s:02d}"] for s in h) == 0


def test_start_offset_out_of_range_stops(tmp_path):
    base = run(make(tmp_path), go_offset=0)[1]
    k = sorted(x for x in base["lanes"] if x.startswith("sg_"))[0]
    d = make(tmp_path, bump={(k[:2], int(k[3:5]), int(k[6:8])): 700})
    rc, rep = gdx(d, "--go-offset", "0")
    assert rc == 1 and any(x.startswith("SVC_START_RANGE a start offset above 511") for x in C.stop_lines(*C.stop_findings(rep)))


def test_offsets_only_with_the_define_and_the_output_says_which(tmp_path, capsys):
    d = uneven(tmp_path)
    rep = run(d, go_offset=4)[1]
    assert rep["start_offsets"] is None and "start offsets NOT counted: no OT_SVC_GDX" in capsys.readouterr().out
    stop = C.bind_check(d, TREE, "1" * 64)
    assert stop["start_offsets_used"]["used"] is False and stop["stop"]
    ys = (d / "asbuilt.ys").read_text()
    (d / "asbuilt.ys").write_text(ys.replace("read_slang ", "read_slang -DOT_SVC_GDX ", 1))
    rep, out = run(d, go_offset=4)[1], capsys.readouterr().out
    assert rep["start_offsets"] and not bad(rep) and "start offsets COUNTED: OT_SVC_GDX in" in out and "the boot frame must load: 00=" in out
    res = C.bind_check(d, TREE, "1" * 64)
    assert res["start_offsets_used"]["used"] is True and res["start_offsets"] and res["stop"] == []


def test_a_street_between_svc_units_stops_on_their_torn_word_only(tmp_path, monkeypatch):
    """12-26: street_stn__svc_14__svc_15 has no u_rsv cell; it must not stop on every word, and a real torn word of its units still stops"""
    monkeypatch.delenv(C.OVERRIDE_ENV, raising=False)
    monkeypatch.delenv(C.TRIAL_ENV, raising=False)
    d = _torn_dir(tmp_path)                                    # one planted torn svc word
    a, b = sorted(C.word_slices(C.bind_decision(d, TREE, "1" * 64)["summary"]["stop"][0].split()[1]))
    u, v = [s for s in range(16) if s not in (a, b)][:2]
    for units, stops in (((a, b), True), ((u, v), False)):
        t = "street_stn__svc_%d__svc_%d" % units
        slices = C.bound_slices({"u_street.u_stn_0": {t}}, [t])
        assert slices == set(units)
        assert bool(C.bind_decision(d, TREE, "1" * 64, scoped=True, slices=slices)["stop"]) is stops, units


def test_a_street_does_not_hide_an_svc_type_whose_cells_are_not_recognised():
    street, svc = "street_stn__svc_14__svc_15", "svc_lo_x"
    paths = {"u_street.u_stn_0": {street}, "u_renamed_03": {svc}}
    assert C.bound_slices(paths, [street, svc]) is None
    assert C.bound_slices(dict(paths, **{"u_rsv_03.u_x": {svc}}), [street, svc]) == {3, 14, 15}
    assert C.bound_slices({}, ["street_stn__svc__x"]) is None          # svc in the name but no unit number: every word stops, as before
    assert C.bound_slices({}, ["street_stn__s_7S_x10__s_7S_x11"]) == set()
