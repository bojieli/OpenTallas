"""DIE-KV-16: PV V-word landing pads (V-D-H = 0 per bank, astk pe2 one offset per source).  Synthetic pair side: 2 vports
x 4 banks, header / command / V / pe2 crossings; check FAILs on the unpadded bind, the table's targets PASS, a one-stage
mutant on one bank FAILs on exactly that member, and a V that lands after its command fails closed."""
import copy
import json
import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[3] / "tools/die_plan"))
import kv_pv_v_pads as P  # noqa: E402
import regen_constants as RC  # noqa: E402
import r8  # noqa: E402

DV = {("vport_A", 0): -20, ("vport_A", 1): -35, ("vport_B", 2): -5, ("vport_B", 3): -50}   # landed - as-built of V


def mk(port, bits, src, a, b, lane="L1"):
    return dict(sink_port=port, sink_bits=[bits], source=src, source_bits=[bits], asbuilt_stages=a, bound_stages=b,
                landed_stages=b, lane=lane)


def landing(dcmd=3, dh=None):
    dh = dh or {"vport_A": 4, "vport_B": -6}
    g = [dict(sink="pvw_0__u_ctl", sink_part="hub_C", src_part="pv_S_0",
              members=[mk("in_t", [14 * i, 14 * i + 13], f"{vp}.out_t", 40, 40 + dh[vp]) for i, vp in enumerate(dh)]
              + [mk("in_valid", [i, i], f"{vp}.out_valid", 40, 40 + dh[vp]) for i, vp in enumerate(dh)])]
    for (vp, b), dv in DV.items():
        g.append(dict(sink=f"pvw_0__u_s0_b{b}", sink_part="pv_S_0", src_part="pv_S_1",
                      members=[mk("bc", [0, 22], "pvw_0__u_ctl.cmd", 50, 50 + dcmd),
                               mk("pv2", [0, 127], f"{vp}.out_v_lo", 90, 90 + dv, lane=f"L{b}"),
                               mk("pe2", [0, 15], "astk_ES__u_strip_g_owner_7__u_owner.response_data", 60, 60 - b,
                                  lane="LE")]))
    return g


PLAN = "ab" * 32
EXTRA = {f"pvw_{c}__u_s{s}_b{b}": 0 for c in range(2) for s in range(32) for b in range(8)}


def netlist(extra=(0, 0, 0, 0), banks=((0, 0, 0), (0, 0, 1), (0, 0, 2), (0, 0, 3)), **edit):
    """command strip of the as-built die: controller -> CL relay (+ inserted stages) -> bank word relay (V below, command above) -> bank"""
    out = []
    for c in range(2):
        for g in range(2):
            cl, n = f"pvw_{c}__u_CL{g}_0_r0", extra[2 * c + g]
            prev = f"n_pvw_{c}__cmd_w"
            for i in range(2, 2 + n):
                out.append(f"  qkd_rlys_296 {cl}_x{i} (.ck(n_clk[0]), .a({{4'b0000, {prev}[3:0]}}), .b(n_{cl}_x{i}__o[7:0]));")
                prev = f"n_{cl}_x{i}__o"
            out.append(f"  qkd_rlys_296 {cl} (.a({prev}[7:0]), .b(n_pvw_{c}__w_CL{g}[7:0]), .ck(n_clk[0]));")
    for c, s, b in banks:
        k = f"pvw_{c}__u_s{s}_b{b}"
        out.append(f"  qkd_rlys_296 {k.replace('_b', 'b').replace('u_s', 'u_S')}_r0 (.a({{n_pvw_{c}__w_CL{s % 2}[3:0], n_vword{b}[3:0]}}), .b(n_{k}[7:0]), .ck(n_clk[0]));")
        out.append(f"  ot_qwen_tp8_pv_slice_lc_t #(.G(4), .RESET_PIN(1)) {k} (.bc(n_{k}[7:4]), .clk(n_clk[0]), .pv2(n_{k}[3:0]));")
    return "\n".join(out) + "\n"


def pads(d, r8t, e_min_pad=0, allow_empty=False, extra=(0, 0, 0, 0), banks=((0, 0, 0), (0, 0, 1), (0, 0, 2), (0, 0, 3)), **kw):
    return P.pads(d, r8t, e_min_pad, allow_empty, netlist(extra, banks), PLAN, **dict(dict(partial=True), **kw))


def table(groups):
    ms = [dict(id=r8.mkey(g, m), sink=g["sink"], sink_part=g["sink_part"], src_part=g["src_part"], sink_port=m["sink_port"],
               sink_bits=m["sink_bits"], source=m["source"], asbuilt=m["asbuilt_stages"], bound=m["bound_stages"], pad=0,
               landed=m["landed_stages"], lane=m["lane"]) for g in groups for m in g["members"]]
    return dict(schema=r8.SCHEMA, die="qwen_kvsys", members=ms)


def write(d, groups):
    d.mkdir(parents=True, exist_ok=True)
    (d / "bus_groups.json").write_text(json.dumps(dict(die="qwen_kvsys", landing=groups, replica=[])))
    sinks, names = {}, {}
    for g in groups:
        names[f"{g['sink_part']}.{g['sink']}"] = g["sink"]
        for m in g["members"]:
            leaf, port = m["source"].rsplit(".", 1)
            names[f"{g['src_part']}.{leaf}"] = leaf
            for a, b in m["sink_bits"]:
                for i in range(a, b + 1):
                    sinks[f"{g['sink']}.{m['sink_port']}[{i}]"] = ["pin", f"{leaf}.{port}[{i}]", m["landed_stages"], False]
    (d / "bind_sinks.json").write_text(json.dumps(sinks))
    (d / "bind_names.json").write_text(json.dumps(names))
    return d


def apply(groups, extra):
    g2 = copy.deepcopy(groups)
    by = {x["id"]: x["landed"] for x in extra["members"]}
    for g in g2:
        for m in g["members"]:
            k = r8.mkey(g, m)
            if k in by:
                m["landed_stages"] = by[k]
    return g2


def test_fail_pad_pass_mutant():
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        g = landing()
        s, _ = P.check(RC.Bound(str(write(t / "b0", g))), EXTRA)
        assert s["verdict"] == "FAIL" and s["bad"] > 0
        ex = pads(str(t / "b0"), table(g))
        # V-D-H targets: -(dv - dcmd - dh)
        pad_at = {x["sink"] + x["sink_port"]: x["pv_v_pad"] for x in ex["members"]}
        assert pad_at["pvw_0__u_s0_b0pv2"] == -(-20 - 3 - 4) and pad_at["pvw_0__u_s0_b3pv2"] == -(-50 - 3 + 6)
        assert pad_at["pvw_0__u_s0_b3pe2"] == 3 and "pvw_0__u_s0_b0pe2" not in pad_at   # pe2 lifted to the source max
        s, _ = P.check(RC.Bound(str(write(t / "b1", apply(g, ex)))), EXTRA)
        assert s["banks"] == 4 and s["bad"] == 0
        mut = copy.deepcopy(ex)
        mut["members"][0]["landed"] += 1
        s, h = P.check(RC.Bound(str(write(t / "b2", apply(g, mut)))), EXTRA)
        assert s["verdict"] == "FAIL" and s["bad"] == 1 and h == {"V:1": 1}


def test_v_after_command_fails_closed():
    with tempfile.TemporaryDirectory() as t:
        g = landing(dcmd=-60)          # command 60 stages short -> V would need a negative pad
        try:
            pads(str(write(Path(t) / "b", g)), table(g))
        except SystemExit as e:
            assert "needs" in str(e)
        else:
            raise AssertionError("negative pad not refused")


def test_e_min_pad_lifts_the_whole_source():
    """pads --e-min-pad M (class D 11-19): every pe2 member ends with a pad >= M, one e per source kept (check PASS)"""
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        g = landing()
        base = pads(str(write(t / "b0", g)), table(g))
        ex = pads(str(t / "b0"), table(g), 5)
        pe = {x["sink"]: x for x in ex["members"] if x["sink_port"] == "pe2"}
        assert len(pe) == 4 and min(x["landed"] - x["bound"] for x in pe.values()) == 5
        assert {k: x["pv_v_pad"] for k, x in pe.items()} == {f"pvw_0__u_s0_b{b}": 5 + b for b in range(4)}
        v = lambda tab: {x["id"]: x["landed"] for x in tab["members"] if x["sink_port"] == "pv2"}
        assert v(ex) == v(base)                                        # the V words do not move
        s, _ = P.check(RC.Bound(str(write(t / "b1", apply(g, ex)))), EXTRA)
        assert s["verdict"] == "FAIL" or s["bad"] == 0                 # 4 banks only: verdict needs 512, the rule has no bad row
        assert s["bad"] == 0


# FABLE-FIX-KV-PV class D 11-19

# C-PVV-PADS-NATIVE 11-29 (KV-LANDREACH): native-composite bank names, merged bit ranges, rows from the bind, core8n replay

def native(groups, split=None):
    """the same landing as a native bind names it: bank pvw_0__u_s0_b<b> -> native_composite_pv_S_0_pvg0_p<b//2>, port
    s<b%2>__<port>; split=(sink, port): that member's bits as two ranges (legacy: two members, native: one merged member)"""
    leg, nat = copy.deepcopy(groups), []
    for g in leg:
        if split and g["sink"] == split[0]:
            for m in list(g["members"]):
                if m["sink_port"] == split[1]:
                    a, b = m["sink_bits"][0]
                    m2 = copy.deepcopy(m)
                    m["sink_bits"], m2["sink_bits"] = [[a, (a + b) // 2]], [[(a + b) // 2 + 1, b]]
                    m["source_bits"], m2["source_bits"] = m["sink_bits"], m2["sink_bits"]
                    g["members"].insert(g["members"].index(m) + 1, m2)
    for g in copy.deepcopy(groups):
        if g["sink"].startswith("pvw_0__u_s0_b"):
            b = int(g["sink"].rsplit("b", 1)[1])
            g["sink"] = f"native_composite_pv_S_0_pvg0_p{b // 2}"
            for m in g["members"]:
                m["sink_port"] = f"s{b % 2}__{m['sink_port']}"
                if split and split == (f"pvw_0__u_s0_b{b}", m["sink_port"].split("__")[1]):
                    a, c = m["sink_bits"][0]
                    m["sink_bits"] = [[a, (a + c) // 2], [(a + c) // 2 + 1, c]]
        nat.append(g)
    return leg, nat


def test_legacy_name_map():
    m = dict(sink="native_composite_pv_N_3e_pvg1_p2", port="s1__pv2")
    assert P.legacy(m) == dict(sink="pvw_1__u_s11_b5", port="pv2")
    assert P.legacy(dict(sink="native_composite_pv_S_7_pvg2_p3", port="s0__pe2")) == dict(sink="pvw_0__u_s23_b6", port="pe2")
    assert P.legacy(dict(sink="pvw_0__u_ctl", port="in_t")) == dict(sink="pvw_0__u_ctl", port="in_t")


def test_native_bind_same_table_as_legacy():
    """a native bind (composite names, one merged member for two ranges) gives the legacy bind's table, from the bind's
    rows and from an R8 table alike; check is non-vacuous on it (4 banks) and PASSes once padded"""
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        leg, nat = native(landing(), split=("pvw_0__u_s0_b2", "pv2"))
        want = pads(str(write(t / "leg", leg)), table(leg))
        s, _ = P.check(RC.Bound(str(write(t / "nat", nat))), EXTRA)
        assert s["banks"] == 4 and s["members"] == 8 and s["bad"] > 0           # 4 V + 4 E (the split V is one merged member)
        got_tab = pads(str(t / "nat"), table(leg))
        got_bind = pads(str(t / "nat"), None)
        assert got_tab["members"] == want["members"] == got_bind["members"]
        assert sum(x["sink"] == "pvw_0__u_s0_b2" and x["sink_port"] == "pv2" for x in got_bind["members"]) == 2
        s, _ = P.check(RC.Bound(str(write(t / "leg1", apply(leg, want)))), EXTRA)
        assert s["banks"] == 4 and s["bad"] == 0


def test_partial_cover_and_empty_refused():  # noqa: E302
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        leg, nat = native(landing(), split=("pvw_0__u_s0_b2", "pv2"))
        tab = table(leg)
        tab["members"] = [x for x in tab["members"] if not (x["sink"] == "pvw_0__u_s0_b2" and x["sink_bits"] == [[64, 127]])]
        try:
            pads(str(write(t / "nat", nat)), tab)
        except SystemExit as e:
            assert "cover 64 of 128" in str(e)
        else:
            raise AssertionError("partial R8 cover not refused")
        empty = [g for g in nat if not g["sink"].startswith("native_composite_pv")]
        out = t / "o.json"
        try:
            P.main(["pads", str(write(t / "e", empty)), "-", str(out), "--from-bind"])
        except SystemExit as e:
            assert "banks 0" in str(e)
        else:
            raise AssertionError("empty from-bind table not refused")
        assert not out.exists()


CORE8N = os.environ.get("OT_PVV_CORE8N")      # the core8n pub tree; its postbind dir is <tree>_postbind_1128200824
TAB = "physical/die_plan/qwen_kvsys/plan_of_record/inputs/pv_v_pads_ffkpv.json"


def _core8n():
    import pytest
    if not CORE8N:
        pytest.skip("OT_PVV_CORE8N not set")
    B = RC.Bound(os.environ.get("OT_PVV_CORE8N_BIND", CORE8N + "_postbind_1128200824/_postbind/out"))
    return B, json.loads((Path(CORE8N) / TAB).read_text())


def _repad(B, T, old):
    """the bind's landed depths with table T in place of the table `old` it was bound with"""
    k = lambda x: (x["sink"], x["sink_port"], x["source"], x["lane"], *x["sink_bits"][0])
    o, n = {k(x): x["pv_v_pad"] for x in old["members"]}, {k(x): x["landed"] - x["bound"] for x in T["members"]}
    for gi, mi, g, m in B.M:
        lg = P.legacy(dict(sink=g["sink"], port=m["sink_port"]))
        ks = [(lg["sink"], lg["port"], m["source"], m.get("lane"), *r) for r in m.get("sink_bits", [])]
        d = {o[x] for x in ks if x in o}
        if d:
            (d,) = d
            new = {n[x] for x in ks if x in n}
            m["landed_stages"] = m.get("landed_stages", m["bound_stages"]) - d if not new else m["bound_stages"] + max(new)
    return B


def test_core8n_check_non_vacuous_and_table_reproduces():
    B, T = _core8n()
    rows = P.rule(B, EXTRA)   # this historic fixture pins the crossing-only R8 table
    assert len({r["sink"] for r in rows}) == 512 and len(rows) > 2000
    assert all(r["vdh"] == 0 for r in rows)
    _repad(B, dict(members=[]), T)                 # == the bind made without the table
    s, _ = P.check(B, EXTRA)
    assert s["verdict"] == "FAIL" and s["banks"] == 512 and s["bad"] > 0
    P.RC.Bound, keep = (lambda d: B), P.RC.Bound
    try:
        got = pads("core8n", None, e_min_pad=10)
        r8 = dict(members=[{k: v for k, v in dict(x, pad=x["pad"] - x["pv_v_pad"], landed=x["landed"] - x["pv_v_pad"]).items()
                            if k != "pv_v_pad"} for x in T["members"]])
        got_tab = pads("core8n", r8, e_min_pad=10)
    finally:
        P.RC.Bound = keep
    want = json.dumps(T["members"], indent=1)
    assert json.dumps(got["members"], indent=1) == want and json.dumps(got_tab["members"], indent=1) == want


def test_core8n_check_fails_on_a_wrong_member():
    B, T = _core8n()
    bad = copy.deepcopy(T)
    bad["members"][0]["landed"] += 1               # one wrong member (one stage late)
    _repad(B, bad, T)
    assert sum(r["vdh"] != 0 for r in P.rule(B, EXTRA)) == 1


if __name__ == "__main__":
    test_fail_pad_pass_mutant()
    test_v_after_command_fails_closed()
    print("2 passed")


# ---- EMPTY-GUARD-1125 (KV-PV-ESTRIP: pads on a native_composite bind wrote a 0-member table and a vacuous clean rebind) ----------------
def _composite_bind(d):
    # C-PVV-PADS-NATIVE: native_composite_pv_* banks are now mapped (legacy()); a bind with NO bank at all is the empty case
    g = [dict(sink="native_composite_pvx_N_0_pvg0_p0", sink_part="pv_N_0", src_part="pv_N_3",
              members=[mk("s0__pv2", [0, 127], "vport_WN_0.out_v_lo", 80, 43), mk("s0__bc", [0, 22], "pvw_1__u_ctl.cmd", 50, 53)])]
    return write(d, g)


def _met_bind(tmp_path):
    """a bind whose banks already meet the rule (the table's own pads applied): pads has nothing to add"""
    g = landing()
    pre = write(tmp_path / "pre", g)
    done = apply(g, pads(str(pre), table(g)))
    return write(tmp_path / "met", done), table(done)


def test_pads_refuses_a_bind_with_no_bank_members(tmp_path):
    import pytest
    d = _composite_bind(tmp_path / "b")
    r8t = tmp_path / "r8.json"; r8t.write_text(json.dumps(dict(members=[])))
    out = tmp_path / "out.json"
    with pytest.raises(SystemExit) as e:
        pads(str(d), json.loads(r8t.read_text()))
    assert "banks 0" in str(e.value)
    with pytest.raises(SystemExit):
        P.main(["pads", str(d), str(r8t), str(out)])
    assert not out.exists()                                     # nothing written
    assert P.check(RC.Bound(str(d)), EXTRA)[0]["verdict"] == "FAIL"


def test_pads_refuses_zero_member_table_unless_allowed(tmp_path):
    import pytest
    d, t = _met_bind(tmp_path)
    with pytest.raises(SystemExit) as e:
        pads(str(d), t)
    assert "0 members" in str(e.value)
    assert pads(str(d), t, allow_empty=True)["members"] == []


def test_empty_guard_mutants_are_killed(tmp_path):
    d_bad = _composite_bind(tmp_path / "bad")
    d_met, t_met = _met_bind(tmp_path)
    src = open(P.__file__).read()
    # (mutation, bind, table, message the real guard raises with)
    muts = [("    if not members(B, source=V_SRC, sink=BANK, port=r\"^pv2$\"):     # EMPTY-GUARD-1125", "    if False:     # EMPTY-GUARD-1125", d_bad, dict(members=[]), "banks 0"),
            ("    if not out and not any(x[\"landed\"] != x[\"asbuilt\"] for x in inner) and not allow_empty:", "    if False:", d_met, t_met, "0 members")]
    for k, (a, b, d, tab, needle) in enumerate(muts):
        assert src.count(a) == 1, a
        ns = {"__name__": f"pvv_mut{k}", "__file__": P.__file__}
        exec(compile(src.replace(a, b), P.__file__, "exec"), ns)
        for fn, expect in ((P.pads, True), (ns["pads"], False)):       # real guard raises with the needle, the mutant does not
            try:
                fn(str(d), tab, netlist=netlist(), plan_sha=PLAN, partial=True)
                msg = ""
            except SystemExit as e:
                msg = str(e)
            assert (needle in msg) == expect, f"mutant {k}: {fn.__module__} -> {msg[:80]!r}"


def test_intra_v_member_and_core_pipe(tmp_path):
    import pytest
    # Golden header delta +2, command delta +3. One half-word stays inside the
    # bank partition. Its as-built 11 flops are retained before a +1 core pipe.
    leaf = "native_composite_pv_S_0_pvg0_p0"
    ctl = "pvw_0__u_ctl"
    vp = "vport_A"
    D = write(tmp_path, [
        dict(sink=ctl, sink_part="hub", src_part="pv", members=[
            mk("in_t", [0, 0], vp + ".out_t", 4, 6),
            mk("in_valid", [0, 0], vp + ".out_valid", 4, 6)]),
        dict(sink=leaf, sink_part="pv", src_part="hub", members=[
            mk("s0__bc", [0, 0], ctl + ".cmd", 6, 9)])])
    (D / "bind_names.json").write_text(json.dumps({"hub.ctl": ctl, "pv.pair": leaf, "pv.vp": vp}))
    name = leaf + ".s0__pv2"
    sinks = {name + f"[{i}]": ["pin", vp + f".out_v_hi[{i}]", 11, False] for i in range(128)}
    sinks.update({leaf + ".s0__bc[0]": ["pin", ctl + ".cmd[0]", 9, False],
                  ctl + ".in_t[0]": ["pin", vp + ".out_t[0]", 6, False],
                  ctl + ".in_valid[0]": ["pin", vp + ".out_valid[0]", 6, False]})
    (D / "bind_sinks.json").write_text(json.dumps(sinks))
    (D / "bind_core_input_pipe.json").write_text(json.dumps({name: 1}))
    s, h = P.check(RC.Bound(D), EXTRA)
    assert h == {"V:-4": 1}
    assert s["coverage"]["intra_v_bits"] == 128
    assert s["coverage"]["intra_v_ports"] == 1
    assert not s["coverage"]["complete"]

    # Add four physical stages through an R8 INNER pad. Keep the core pipe.
    B = RC.Bound(D)
    B.bg_meta["internal"] = [dict(sink=leaf, sink_port="s0__pv2", sink_bits=[[0, 127]],
                                  source=vp + ".out_v_hi", asbuilt_stages=11, landed_stages=15)]
    for i in range(128):
        sinks[name + f"[{i}]"][2] = 15
    (D / "bind_sinks.json").write_text(json.dumps(sinks))
    assert P.check(B, EXTRA)[0]["bad"] == 0
    (D / "bind_core_input_pipe.json").write_text(json.dumps({name: 1, name + "[127]": 2}))
    assert P.check(B, EXTRA)[1] == {"V:1": 1}
    B.M = [t for t in B.M if t[3]["sink_port"] != "s0__bc"]
    with pytest.raises(SystemExit, match="missing crossing member"):
        P.check(B, EXTRA)


# ---- PV-V-RULE-2 12-25 (KV-PV): reference = source RTL, V words of a vport in the banks' own partition ------------------------------------------------
ALL = tuple((c, s, b) for c in range(2) for s in range(32) for b in range(8))
STRIP4 = (2, 1, 1, 0)                          # inserted stages of pvw_0.CL0, pvw_0.CL1, pvw_1.CL0, pvw_1.CL1


def test_inserted_stages_are_counted_on_the_command_bits_only():
    import pytest
    n = netlist(STRIP4, ALL)
    extra, groups = P.strip_extra(n)
    assert groups == {"pvw_0.CL0": 2, "pvw_0.CL1": 1, "pvw_1.CL0": 1, "pvw_1.CL1": 0} and len(extra) == 512
    assert all(extra[f"pvw_{c}__u_s{s}_b{b}"] == STRIP4[2 * c + s % 2] for c, s, b in ALL)
    # stages in the V half of the same relay word are not command stages
    v = n.replace("n_vword0[3:0]}", "n_pvw_0__u_VX_r0_x9__o[3:0]}") + "  qkd_rlys_36 pvw_0__u_VX_r0_x9 (.a(n_q[3:0]), .b(n_pvw_0__u_VX_r0_x9__o[3:0]));\n"
    assert P.strip_extra(v)[0] == extra
    for bad, says in ((n.replace("u_CL1", "u_QQ1"), "one strip group"), ("  x y (.a(b));\n", "banks 0"), (n.replace("n_pvw_0__w_CL0[3:0]", "n_pvw_0__w_CL0[$x]", 1), "not understood"),
                      (n.replace("n_pvw_0__w_CL0[3:0]", "{n_pvw_0__w_CL0[3:1], n_pvw_0__u_CL0_0_r0_x3__o[0]}", 1), "command paths")):
        with pytest.raises(SystemExit, match=says):
            P.strip_extra(bad)


def die(own=(10, 10, 10, 10), v=20):
    """512 banks; banks 0-3 of every stripe are fed over a lane, banks 4-7 by a vport of their own partition (stripes 0-3) or over a lane; -> (groups, own words)"""
    dcmd, dhdr = 7, {0: 5, 1: 9}
    g = [dict(sink=f"pvw_{c}__u_ctl", sink_part="hub", src_part="vp", members=[
        mk("in_t", [14 * i, 14 * i + 13], f"vport_{c}{i}.out_t", 30, 30 + dhdr[c]) for i in range(2)]) for c in range(2)]
    words = {}
    for c, s, b in ALL:
        leaf, k = f"native_composite_pv_{'NS'[c == 0]}_{s % 8}_pvg{s // 8}_p{b // 2}", f"s{b % 2}"
        part = f"pv_{c}_{s}"
        is_own = s < 4 and b >= 4
        ms = [mk(f"{k}__bc", [0, 3], f"pvw_{c}__u_ctl.cmd", 40, 40 + dcmd)]
        if is_own:
            words[leaf, f"{k}__pv2"] = (part, f"vport_{c}{s % 2}", own[2 * c + s % 2], dcmd + dhdr[c] + STRIP4[2 * c + s % 2])
        else:
            ms.append(mk(f"{k}__pv2", [0, 255], f"vport_{c}{s % 2}.out_v_lo", v, v + 1))
        g.append(dict(sink=leaf, sink_part=part, src_part="hub", members=ms))
    return g, words


def bind(d, groups, words, table=None, own_part=True):
    """bind folder of die(); a table is applied as bind.py does: lane words by id, INNER: rows as kept stages inside the partition"""
    by = {(P.legacy(dict(sink=x["sink"], port=x["sink_port"]))["sink"], x["lane"]): x["landed"] for x in (table or dict(members=[]))["members"] if not x["id"].startswith("INNER:")}
    inner = {x["id"]: x["landed"] for x in (table or dict(members=[]))["members"] if x["id"].startswith("INNER:")}
    g2 = copy.deepcopy(groups)
    for g in g2:
        for m in g["members"]:
            if m["sink_port"].endswith("pv2"):
                m["landed_stages"] = by.get((P.legacy(dict(sink=g["sink"], port=m["sink_port"]))["sink"], m["lane"]), m["landed_stages"])
    write(d, g2)
    sinks, names, internal = json.loads((d / "bind_sinks.json").read_text()), json.loads((d / "bind_names.json").read_text()), []
    for (leaf, port), (part, vp, asb, _) in words.items():
        n = inner.get(f"INNER:{part}:{leaf}.{port}<-{vp}@{asb}")
        names[f"{part}.{leaf}"] = leaf
        for i in range(256):
            sinks[f"{leaf}.{port}[{i}]"] = ["pin", f"{vp}w.out_v_lo[{i}]".replace("w.", "."), asb if n is None else n, False]
        if n is not None:
            internal.append(dict(sink=leaf, sink_port=port, sink_bits=[[0, 255]], source=f"{vp}.out_v_lo", asbuilt_stages=asb, landed_stages=n))
    (d / "bind_sinks.json").write_text(json.dumps(sinks))
    (d / "bind_names.json").write_text(json.dumps(names))
    j = json.loads((d / "bus_groups.json").read_text())
    (d / "bus_groups.json").write_text(json.dumps(dict(j, internal=internal)))
    (d / "bind_report.json").write_text(json.dumps(dict(plan_sha256=PLAN)))
    nl = d / "die.v"
    nl.write_text(netlist(STRIP4, ALL))
    (d / "asbuilt_sources.json").write_text(json.dumps(dict(base=str(d), sha256={"die.v": __import__("hashlib").sha256(nl.read_bytes()).hexdigest()})))
    return d


def own_die(tmp_path):
    """own words need one vport per partition; the synthetic die keeps the vport of an own word in the bank's partition by naming it per partition"""
    g, words = die()
    words = {k: (part, f"vport_{part[3:]}", asb, tgt) for k, (part, vp, asb, tgt) in words.items()}
    for (leaf, port), (part, vp, asb, tgt) in words.items():
        c = int(part[3])
        if not any(m["source"] == f"{vp}.out_t" for m in g[c]["members"]):
            g[c]["members"].append(mk("in_t", [100 + len(g[c]["members"]) * 14, 113 + len(g[c]["members"]) * 14], f"{vp}.out_t", 30, 30 + {0: 5, 1: 9}[c]))
    d = bind(tmp_path / "b0", g, words)
    names = json.loads((d / "bind_names.json").read_text())
    for part, vp in {(w[0], w[1]) for w in words.values()}:
        names = {k: v for k, v in names.items() if v != vp}
        names[f"{part}.{vp}"] = vp
    keep = json.dumps(names)

    def again(name, table):
        x = bind(tmp_path / name, g, words, table)
        (x / "bind_names.json").write_text(keep)
        return x
    (d / "bind_names.json").write_text(keep)
    return d, words, again


def test_own_vport_words_get_their_pad_and_the_check_passes(tmp_path, capsys):
    import pytest
    import pad_table_check as PTC
    d, words, again = own_die(tmp_path)
    out = tmp_path / "t.json"
    assert P.main(["check", str(d)]) == 1
    assert P.main(["pads", str(d), "-", str(out), "--from-bind"]) == 0
    t = json.loads(out.read_text())
    inner = {x["id"]: x for x in t["members"] if x["id"].startswith("INNER:")}
    assert {(x["sink"], x["sink_port"]): x["landed"] for x in inner.values()} == {k: w[2] + w[3] for k, w in words.items()} and len(inner) == 32
    x = next(iter(inner.values()))
    assert set(x) >= {"sink", "sink_port", "source", "sink_part", "asbuilt", "landed"} and "." not in x["source"]
    assert t["plan_binding"] == dict(plan_sha256=PLAN) and t["pv_rule"]["version"] == 2 and t["pv_rule"]["extra_stages"]["pvw_0.CL0"] == 2
    assert t["summary"]["banks"] == 512 and t["own_vport"]["rows"] == 32 and PTC.pv_rule_faults(t) == []
    ok = again("ok", t)
    rec = tmp_path / "chk.json"
    assert P.main(["check", str(ok), "--json", str(rec)]) == 0
    r = json.loads(rec.read_text())
    assert r["summary"]["coverage"]["complete"] is True and r["rule"]["version"] == 2 and r["plan_sha256"] == PLAN
    # without the new rows; one own word a cycle off; one lane word a cycle off
    assert P.main(["check", str(again("no", dict(t, members=[m for m in t["members"] if not m["id"].startswith("INNER:")])))]) == 1
    for i in (0, -1):
        m2 = copy.deepcopy(t["members"])
        m2[i]["landed"] += 1
        assert P.main(["check", str(again(f"off{i}", dict(t, members=m2)))]) == 1
    # a table of the older rule (no repeaters counted) on this netlist
    old = P.pads(str(d), None, netlist=netlist((0, 0, 0, 0), ALL), plan_sha=PLAN)
    assert P.main(["check", str(again("old", old))]) == 1
    capsys.readouterr()
    # another netlist than the bind's
    (d / "die.v").write_text(netlist((0, 0, 0, 0), ALL))
    with pytest.raises(SystemExit, match="not the netlist"):
        P.main(["check", str(d)])


def test_a_partition_with_vport_and_banks_but_no_own_word_fails(tmp_path):
    import pytest
    d, words, again = own_die(tmp_path)
    t = P.pads(str(d), None)
    ok = again("ok", t)
    names = json.loads((ok / "bind_names.json").read_text())
    (ok / "bind_names.json").write_text(json.dumps(dict(names, **{"pv_1_30.vport_new": "vport_new"})))
    s, _ = P.check(RC.Bound(str(ok)))
    assert s["bad"] == 0 and s["verdict"] == "FAIL" and s["coverage"]["own_vport_missing"] == ["pv_1_30"]
    (d / "bind_names.json").write_text(json.dumps(dict(names, **{"pv_1_30.vport_new": "vport_new"})))
    with pytest.raises(SystemExit, match="no V word of their own"):
        P.pads(str(d), None)


def test_pads_refuses_what_it_cannot_see(tmp_path):
    import pytest
    d, words, again = own_die(tmp_path)
    sinks = (d / "bind_sinks.json").read_text()
    (d / "bind_sinks.json").unlink()
    with pytest.raises(SystemExit, match="bind_sinks.json"):
        P.pads(str(d), None)
    assert P.check(RC.Bound(str(d)))[0]["verdict"] == "FAIL"
    j = json.loads(sinks)
    j = {k: v for k, v in j.items() if not k.startswith("native_composite_pv_S_1_pvg0_p3.s1__pv2")}
    (d / "bind_sinks.json").write_text(json.dumps(j))
    with pytest.raises(SystemExit, match="all 512 banks"):
        P.pads(str(d), None)
    (d / "bind_sinks.json").write_text(sinks)
    (d / "bind_report.json").unlink()
    with pytest.raises(SystemExit, match="must name its plan"):
        P.pads(str(d), None)
    (d / "asbuilt_sources.json").unlink()
    with pytest.raises(SystemExit, match="die netlist"):
        P.pads(str(d), None, plan_sha=PLAN)


def test_a_pad_longer_than_one_ring_is_reported(tmp_path, monkeypatch, capsys):
    d, words, again = own_die(tmp_path)
    monkeypatch.setattr(P, "RING_MAX", 15)
    out = tmp_path / "t.json"
    P.main(["pads", str(d), "-", str(out), "--from-bind"])
    long = json.loads(out.read_text())["summary"]["over_one_ring"]
    assert long and {x["pad"] for x in long} == {16, 17} and any(x["id"].startswith("INNER:") for x in long) and any(not x["id"].startswith("INNER:") for x in long)
    assert capsys.readouterr().out.count("longer than one ring") == len(long)


def test_the_core_input_pipe_is_not_padded_twice(tmp_path):
    d, words, again = own_die(tmp_path)
    (leaf, port), w = next(iter(words.items()))
    (d / "bind_core_input_pipe.json").write_text(json.dumps({f"{leaf}.{port}": 3}))
    t = P.pads(str(d), None)
    (x,) = [m for m in t["members"] if m["sink"] == leaf and m["sink_port"] == port]
    assert x["landed"] == w[2] + w[3] - 3
    ok = again("ok", t)
    (ok / "bind_core_input_pipe.json").write_text(json.dumps({f"{leaf}.{port}": 3}))
    assert P.check(RC.Bound(str(ok)))[0]["verdict"] == "PASS"


def test_a_core_input_pipe_on_a_lane_word_stops(tmp_path):
    import pytest
    d, words, again = own_die(tmp_path)
    (d / "bind_core_input_pipe.json").write_text(json.dumps({"native_composite_pv_S_0_pvg0_p0.s0__pv2": 3}))
    with pytest.raises(SystemExit, match="core input pipes: not supported"):
        P.pads(str(d), None)


def test_other_pv_tools_refuse_a_bind_without_banks(tmp_path):
    import pytest
    import kv_pv_col_pads as COL
    import kv_pvalign_tables as KT
    (tmp_path / "bind_sinks.json").write_text(json.dumps({"other.pv2[0]": ["pin", "a.b[0]", 1, False]}))
    with pytest.raises(SystemExit, match="banks 0"):
        KT.main(["x", str(tmp_path), str(tmp_path / "o.json")])
    write(tmp_path, [])
    with pytest.raises(SystemExit):
        COL.pads(str(tmp_path), dict(members=[]))
    assert not (tmp_path / "o.json").exists()


# ---- a declared cycle is counted once: station relay rows are in bus_groups, core input pipes are not ----------------------------------------------------
def _relay_bind(d, lane, in_groups, pipe):
    """one lane word: bus_groups depth = lane + in_groups (a station relay row), bind_sinks = lane, declared pipe on the pin = pipe"""
    d.mkdir(parents=True, exist_ok=True)
    leaf, ctl, vp = "native_composite_pv_S_0_pvg0_p0", "pvw_0__u_ctl", "vport_A"
    D = write(d, [
        dict(sink=ctl, sink_part="hub", src_part="pv", members=[mk("in_t", [0, 0], vp + ".out_t", 4, 6), mk("in_valid", [0, 0], vp + ".out_valid", 4, 6)]),
        dict(sink=leaf, sink_part="pv", src_part="hub", members=[mk("s0__bc", [0, 0], ctl + ".cmd", 6, 9),
                                                                mk("s0__pv2", [0, 127], vp + ".out_v_lo", 11, lane + in_groups)])])
    (D / "bind_names.json").write_text(json.dumps({"hub.ctl": ctl, "pv.pair": leaf, "hub.vp": vp}))
    name = leaf + ".s0__pv2"
    sinks = {name + f"[{i}]": ["pin", vp + f".out_v_lo[{i}]", lane, False] for i in range(128)}
    sinks.update({leaf + ".s0__bc[0]": ["pin", ctl + ".cmd[0]", 9, False], ctl + ".in_t[0]": ["pin", vp + ".out_t[0]", 6, False],
                  ctl + ".in_valid[0]": ["pin", vp + ".out_valid[0]", 6, False]})
    (D / "bind_sinks.json").write_text(json.dumps(sinks))
    (D / "bind_core_input_pipe.json").write_text(json.dumps({f"{name}[{i}]": pipe for i in range(128)} if pipe else {}))
    return RC.Bound(D)


def test_station_relay_in_bus_groups_is_counted_once(tmp_path):
    # V-D-H = (V landed - 11) - (9 - 6) - (6 - 4) - 0 inserted: aligned at 16
    s, h = P.check(_relay_bind(tmp_path / "green", 15, 1, 1), EXTRA)
    assert h == {} and s["coverage"]["pipe_bits_in_bus_groups"] == 128 and s["coverage"]["pipe_bits_added"] == 0
    # red: the relay row removed, the lane is one stage short
    s, h = P.check(_relay_bind(tmp_path / "norow", 15, 0, 0), EXTRA)
    assert h == {"V:-1": 1} and s["verdict"] == "FAIL"


def test_core_input_pipe_outside_bus_groups_is_still_added(tmp_path):
    s, h = P.check(_relay_bind(tmp_path / "a", 15, 0, 1), EXTRA)
    assert h == {} and s["coverage"]["pipe_bits_added"] == 128
    assert P.check(_relay_bind(tmp_path / "b", 16, 0, 1), EXTRA)[1] == {"V:1": 1}
    # both kinds on one pin: 1 in bus_groups and 1 more outside it
    s, h = P.check(_relay_bind(tmp_path / "c", 14, 1, 2), EXTRA)
    assert h == {} and s["coverage"]["pipe_bits_in_bus_groups"] == 128 == s["coverage"]["pipe_bits_added"]


def test_bus_groups_deeper_than_the_declared_pipe_stops(tmp_path):
    import pytest
    for lane, in_groups, pipe in ((14, 2, 1), (15, 1, 0), (16, -1, 1)):
        with pytest.raises(SystemExit, match="not a declared pipe"):
            P.check(_relay_bind(tmp_path / f"{lane}_{in_groups}_{pipe}", lane, in_groups, pipe), EXTRA)
