"""R8-REGEN-PVV: the pv_v_pads table is regenerated inside the R8 refresh (no hand install)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import r8_refresh as RR
import r8_regen_pvv as RG
import regen_constants as RC

SPEC = dict(cores=[dict(inst="comp_0", members=["pvw_1__u_s0_b0", "pvw_1__u_s0_b1"], ports={
    "s0__pe2": dict(bits=[[dict(member="pvw_1__u_s0_b0", port="pe2", bit=0)]]),
    "s1__pe2": dict(bits=[[dict(member="pvw_1__u_s0_b1", port="pe2", bit=0)]]),
    "bad": dict(bits=[[dict(member="pvw_1__u_s0_b0", port="pe2", bit=1)]]),          # bit 0 of the composite port <- bit 1: no alias
    "mixed": dict(bits=[[dict(member="m1", port="p", bit=0)], [dict(member="m2", port="p", bit=1)]])})])


def test_inverse_alias_is_whole_identity_ports_only():
    inv = RG.inverse_alias(SPEC)
    assert inv == {("comp_0", "s0__pe2"): ("pvw_1__u_s0_b0", "pe2"), ("comp_0", "s1__pe2"): ("pvw_1__u_s0_b1", "pe2")}


def test_rename_id_keeps_bit_range_and_asbuilt():
    assert RG.rename_id("comp_0.s0__pe2[0:15]<-astk_x.response_data@65", "pvw_1__u_s0_b0", "pe2") == \
        "pvw_1__u_s0_b0.pe2[0:15]<-astk_x.response_data@65"


def _bind(tmp, bound):
    """one composite landing group: bank b0 pe2 from an astk source, plus its command member"""
    bg = dict(landing=[
        dict(sink="comp_0", sink_part="pv_N_0", src_part="hub", members=[
            dict(sink_port="s0__pe2", sink_bits=[[0, 15]], source="astk_WN_owner_7__u_owner.response_data", asbuilt_stages=65,
                 bound_stages=bound, landed_stages=bound, lane="L56")]),
        dict(sink="comp_0", sink_part="pv_N_0", src_part="ctl", members=[
            dict(sink_port="s0__bc", sink_bits=[[0, 22]], source="pvw_1__u_ctl.cmd", asbuilt_stages=10, bound_stages=12,
                 landed_stages=12, lane="L1")])])
    d = tmp / "nv"; d.mkdir(); (d / "bus_groups.json").write_text(json.dumps(bg)); return d


def test_mapped_bound_presents_member_names():
    import tempfile
    d = _bind(Path(tempfile.mkdtemp()), 72)
    inv = {**RG.inverse_alias(SPEC), ("comp_0", "s0__bc"): ("pvw_1__u_s0_b0", "bc")}
    B = RG.make_bound(RC, inv)(str(d))
    (m,) = B.members(source=RG.re.escape("astk_WN_owner_7__u_owner.response_data"), sink=r"^pvw_\d__u_s\d+_b\d+$", port=r"^pe2$")
    assert (m["sink"], m["port"], m["bound"], m["asb"], m["bits"]) == ("pvw_1__u_s0_b0", "pe2", 72, 65, 16)
    assert B.members(sink=r"^comp_0$") == []          # composite names are not visible any more


def _tree(tmp):
    root = tmp / "tree"; (root / "physical/die_plan/qwen_kvsys/r8").mkdir(parents=True)
    # stub law code: one member, pad lifts the astk member to its command + 10 stages (uses the tree's own Bound view like the real one)
    (root / RG.PADS_REL).write_text(
        "import regen_constants as RC\n"
        "def pads(bind_dir, r8, e_min_pad=0):\n"
        "    B = RC.Bound(bind_dir)\n"
        "    (m,) = B.members(source=r'astk', sink=r'^pvw_', port=r'^pe2$')\n"
        "    (x,) = [x for x in r8['members'] if (x['sink'], x['sink_port']) == (m['sink'], m['port'])]\n"
        "    assert x['bound'] == m['bound'], 'stale R8 table'\n"
        "    add = e_min_pad\n"
        "    return dict(plan_binding=dict(plan_sha256='new'), pv_rule=dict(version=2), own_vport=dict(rows=3), coverage=dict(complete=True), source_r8_sha256='0', summary=dict(members=1), members=[dict(x, pad=x['pad'] + add, landed=x['landed'] + add, pv_v_pad=add)])\n")
    return root


def test_regen_pv_v_rewrites_stale_table_and_reports_zero_stale(tmp_path, monkeypatch):
    root = _tree(tmp_path)
    ab = root / "ab.json"; ab.write_text(json.dumps(dict(compose="spec.json")))
    (root / "spec.json").write_text(json.dumps(SPEC))
    old_id = "pvw_1__u_s0_b0.pe2[0:15]<-astk_WN_owner_7__u_owner.response_data@65"
    mem = dict(id=old_id, sink="pvw_1__u_s0_b0", sink_part="pv_N_0", sink_port="pe2", sink_bits=[[0, 15]],
               source="astk_WN_owner_7__u_owner.response_data", asbuilt=65, bound=69, pad=15, landed=84, lane="L56", pv_v_pad=15)
    table = root / "pv.json"; table.write_text(json.dumps(dict(kind="kv_pv_v_landing", summary=dict(min_pe2_pad=10), note="n", plan_binding=dict(plan_sha256="old"), pv_rule=dict(version=1), members=[mem])))
    base = root / "r8.json"                       # the refreshed base table: composite name, fresh bound 72
    base.write_text(json.dumps(dict(members=[dict(mem, id="comp_0.s0__pe2[0:15]<-astk_WN_owner_7__u_owner.response_data@65",
                                                  sink="comp_0", sink_port="s0__pe2", bound=72, pad=0, landed=72)])))
    nv = _bind(tmp_path, 72)
    monkeypatch.setattr(RG, "run_nopvv_prepass", lambda *a, **k: (nv, 0))
    ok, info = RG.regen_pv_v(table, base, "plan.json", ab, nv / "bus_groups.json", str(root), {}, 1)
    assert ok, info
    assert info["stale_before"] == 1 and info["stale_after"] == 0 and info["ids_kept"] == 1
    t = json.loads(table.read_text())                                                       # plan, rule and coverage are the new table's (PV-V-RULE-2 12-25)
    assert (t["plan_binding"], t["pv_rule"], t["own_vport"], t["coverage"]) == (dict(plan_sha256="new"), dict(version=2), dict(rows=3), dict(complete=True))
    (m,) = json.loads(table.read_text())["members"]
    assert m["id"] == old_id and m["bound"] == 72 and m["landed"] == 82 and m["pad"] == 10   # e-min-pad read from the old summary


def test_regen_pv_v_fails_closed_on_prepass_error(tmp_path, monkeypatch):
    root = _tree(tmp_path)
    ab = root / "ab.json"; ab.write_text("{}")
    table = root / "pv.json"; table.write_text(json.dumps(dict(kind="kv_pv_v_landing", members=[])))
    monkeypatch.setattr(RG, "run_nopvv_prepass", lambda *a, **k: (tmp_path / "none", 3))
    ok, why = RG.regen_pv_v(table, table, "p", ab, tmp_path / "x" / "bus_groups.json", str(root), {}, 5)
    assert not ok and "rc 3" in why


def _main(tmp_path, monkeypatch, regen):
    import os
    table = tmp_path / "r8.json"; table.write_text(json.dumps(dict(members=[])))
    x0 = tmp_path / "pv_v_pads.json"; x0.write_text(json.dumps(dict(kind="kv_pv_v_landing", members=[dict(id="pvw_q", bound=7, landed=7, pad=2)])))
    ab = tmp_path / "ab.json"; ab.write_text(json.dumps(dict(land_r8_extra=["pv_v_pads.json"])))
    bgp = tmp_path / "bus_groups.json"; bgp.write_text("{}")
    sf = tmp_path / "r8_stale_all.json"; sf.write_text(json.dumps(dict(by_table={"pv_v_pads.json": 1030})))
    os.utime(sf, (os.path.getmtime(bgp),) * 2)

    class R:
        returncode, stdout, stderr = 0, "", ""
    monkeypatch.setattr(RR.subprocess, "run", lambda *a, **k: R())
    monkeypatch.setattr(RG, "regen_pv_v", regen)
    return RR.main(["p.json", str(bgp), str(table), "--asbuilt", str(ab), "--root", str(tmp_path)], dict(cwd=str(tmp_path)))


def test_refresh_regenerates_underived_pv_v_table_instead_of_failing(tmp_path, monkeypatch, capsys):
    seen = {}

    def regen(table, base, plan, ab, bg, root, ctx, n):
        seen.update(table=Path(table).name, n=n, ctx=ctx)
        return True, dict(members=3, stale_before=n, stale_after=0)
    assert _main(tmp_path, monkeypatch, regen) == 0
    out = capsys.readouterr().out
    assert seen["table"] == "pv_v_pads.json" and seen["n"] == 1030 and seen["ctx"]["cwd"] == str(tmp_path)
    assert "R8_REFRESH REGEN pv_v_pads.json" in out and "R8_REFRESH OK" in out and "UNDERIVED" not in out


def test_refresh_fails_when_regeneration_fails(tmp_path, monkeypatch, capsys):
    assert _main(tmp_path, monkeypatch, lambda *a: (False, "boom")) == 5
    out = capsys.readouterr().out
    assert "R8_REFRESH FAIL REGEN pv_v_pads.json: boom" in out and "R8_REFRESH OK" not in out


def test_equal_size_splits_of_one_bank_stay_distinguishable(tmp_path):
    split = lambda lo, hi, b: dict(sink_port="s0__pe2", sink_bits=[[lo, hi]], source="astk_x", asbuilt_stages=5, bound_stages=b,  # noqa: E731
                                   landed_stages=9, lane="L1")
    bg = dict(landing=[dict(sink="comp_0", members=[split(0, 11, 4), split(12, 23, 6)])])
    d = tmp_path / "nv"; d.mkdir(); (d / "bus_groups.json").write_text(json.dumps(bg))
    B = RG.make_bound(RC, RG.inverse_alias(SPEC))(str(d))
    a, b = B.members(source="astk_x")
    assert a["bits"] == b["bits"] == 12 and a["lane"] != b["lane"] and a["lane"].split("#")[0] == "L1"
