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


def table(groups):
    ms = [dict(id=r8.mkey(g, m), sink=g["sink"], sink_part=g["sink_part"], src_part=g["src_part"], sink_port=m["sink_port"],
               sink_bits=m["sink_bits"], source=m["source"], asbuilt=m["asbuilt_stages"], bound=m["bound_stages"], pad=0,
               landed=m["landed_stages"], lane=m["lane"]) for g in groups for m in g["members"]]
    return dict(schema=r8.SCHEMA, die="qwen_kvsys", members=ms)


def write(d, groups):
    d.mkdir(parents=True, exist_ok=True)
    (d / "bus_groups.json").write_text(json.dumps(dict(die="qwen_kvsys", landing=groups, replica=[])))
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
        s, _ = P.check(RC.Bound(str(write(t / "b0", g))))
        assert s["verdict"] == "FAIL" and s["bad"] > 0
        ex = P.pads(str(t / "b0"), table(g))
        # V-D-H targets: -(dv - dcmd - dh)
        pads = {x["sink"] + x["sink_port"]: x["pv_v_pad"] for x in ex["members"]}
        assert pads["pvw_0__u_s0_b0pv2"] == -(-20 - 3 - 4) and pads["pvw_0__u_s0_b3pv2"] == -(-50 - 3 + 6)
        assert pads["pvw_0__u_s0_b3pe2"] == 3 and "pvw_0__u_s0_b0pe2" not in pads   # pe2 lifted to the source max
        s, _ = P.check(RC.Bound(str(write(t / "b1", apply(g, ex)))))
        assert s["banks"] == 4 and s["bad"] == 0
        mut = copy.deepcopy(ex)
        mut["members"][0]["landed"] += 1
        s, h = P.check(RC.Bound(str(write(t / "b2", apply(g, mut)))))
        assert s["verdict"] == "FAIL" and s["bad"] == 1 and h == {"V:1": 1}


def test_v_after_command_fails_closed():
    with tempfile.TemporaryDirectory() as t:
        g = landing(dcmd=-60)          # command 60 stages short -> V would need a negative pad
        try:
            P.pads(str(write(Path(t) / "b", g)), table(g))
        except SystemExit as e:
            assert "needs" in str(e)
        else:
            raise AssertionError("negative pad not refused")


def test_e_min_pad_lifts_the_whole_source():
    """pads --e-min-pad M (class D 11-19): every pe2 member ends with a pad >= M, one e per source kept (check PASS)"""
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        g = landing()
        base = P.pads(str(write(t / "b0", g)), table(g))
        ex = P.pads(str(t / "b0"), table(g), 5)
        pe = {x["sink"]: x for x in ex["members"] if x["sink_port"] == "pe2"}
        assert len(pe) == 4 and min(x["landed"] - x["bound"] for x in pe.values()) == 5
        assert {k: x["pv_v_pad"] for k, x in pe.items()} == {f"pvw_0__u_s0_b{b}": 5 + b for b in range(4)}
        v = lambda tab: {x["id"]: x["landed"] for x in tab["members"] if x["sink_port"] == "pv2"}
        assert v(ex) == v(base)                                        # the V words do not move
        s, _ = P.check(RC.Bound(str(write(t / "b1", apply(g, ex)))))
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
        want = P.pads(str(write(t / "leg", leg)), table(leg))
        s, _ = P.check(RC.Bound(str(write(t / "nat", nat))))
        assert s["banks"] == 4 and s["members"] == 8 and s["bad"] > 0           # 4 V + 4 E (the split V is one merged member)
        got_tab = P.pads(str(t / "nat"), table(leg))
        got_bind = P.pads(str(t / "nat"), None)
        assert got_tab["members"] == want["members"] == got_bind["members"]
        assert sum(x["sink"] == "pvw_0__u_s0_b2" and x["sink_port"] == "pv2" for x in got_bind["members"]) == 2
        s, _ = P.check(RC.Bound(str(write(t / "leg1", apply(leg, want)))))
        assert s["banks"] == 4 and s["bad"] == 0


def test_partial_cover_and_empty_refused():  # noqa: E302
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        leg, nat = native(landing(), split=("pvw_0__u_s0_b2", "pv2"))
        tab = table(leg)
        tab["members"] = [x for x in tab["members"] if not (x["sink"] == "pvw_0__u_s0_b2" and x["sink_bits"] == [[64, 127]])]
        try:
            P.pads(str(write(t / "nat", nat)), tab)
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
    rows = P.rule(B)   # this historic fixture pins the crossing-only R8 table
    assert len({r["sink"] for r in rows}) == 512 and len(rows) > 2000
    assert all(r["vdh"] == 0 for r in rows)
    _repad(B, dict(members=[]), T)                 # == the bind made without the table
    s, _ = P.check(B)
    assert s["verdict"] == "FAIL" and s["banks"] == 512 and s["bad"] > 0
    P.RC.Bound, keep = (lambda d: B), P.RC.Bound
    try:
        got = P.pads("core8n", None, e_min_pad=10)
        r8 = dict(members=[{k: v for k, v in dict(x, pad=x["pad"] - x["pv_v_pad"], landed=x["landed"] - x["pv_v_pad"]).items()
                            if k != "pv_v_pad"} for x in T["members"]])
        got_tab = P.pads("core8n", r8, e_min_pad=10)
    finally:
        P.RC.Bound = keep
    want = json.dumps(T["members"], indent=1)
    assert json.dumps(got["members"], indent=1) == want and json.dumps(got_tab["members"], indent=1) == want


def test_core8n_check_fails_on_a_wrong_member():
    B, T = _core8n()
    bad = copy.deepcopy(T)
    bad["members"][0]["landed"] += 1               # one wrong member (one stage late)
    _repad(B, bad, T)
    assert sum(r["vdh"] != 0 for r in P.rule(B)) == 1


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
    done = apply(g, P.pads(str(pre), table(g)))
    return write(tmp_path / "met", done), table(done)


def test_pads_refuses_a_bind_with_no_bank_members(tmp_path):
    import pytest
    d = _composite_bind(tmp_path / "b")
    r8t = tmp_path / "r8.json"; r8t.write_text(json.dumps(dict(members=[])))
    out = tmp_path / "out.json"
    with pytest.raises(SystemExit) as e:
        P.pads(str(d), json.loads(r8t.read_text()))
    assert "banks 0" in str(e.value)
    with pytest.raises(SystemExit):
        P.main(["pads", str(d), str(r8t), str(out)])
    assert not out.exists()                                     # nothing written
    assert P.check(RC.Bound(str(d)))[0]["verdict"] == "FAIL"


def test_pads_refuses_zero_member_table_unless_allowed(tmp_path):
    import pytest
    d, t = _met_bind(tmp_path)
    with pytest.raises(SystemExit) as e:
        P.pads(str(d), t)
    assert "0 members" in str(e.value)
    assert P.pads(str(d), t, allow_empty=True)["members"] == []


def test_empty_guard_mutants_are_killed(tmp_path):
    d_bad = _composite_bind(tmp_path / "bad")
    d_met, t_met = _met_bind(tmp_path)
    src = open(P.__file__).read()
    # (mutation, bind, table, message the real guard raises with)
    muts = [("    if not rows:     # EMPTY-GUARD-1125", "    if False:     # EMPTY-GUARD-1125", d_bad, dict(members=[]), "banks 0"),
            ("    if not out and not allow_empty:", "    if False:", d_met, t_met, "0 members")]
    for k, (a, b, d, tab, needle) in enumerate(muts):
        assert src.count(a) == 1, a
        ns = {"__name__": f"pvv_mut{k}", "__file__": P.__file__}
        exec(compile(src.replace(a, b), P.__file__, "exec"), ns)
        for fn, expect in ((P.pads, True), (ns["pads"], False)):       # real guard raises with the needle, the mutant does not
            try:
                fn(str(d), tab)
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
    s, h = P.check(RC.Bound(D))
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
    assert P.check(B)[0]["bad"] == 0
    (D / "bind_core_input_pipe.json").write_text(json.dumps({name: 1, name + "[127]": 2}))
    assert P.check(B)[1] == {"V:1": 1}
    B.M = [t for t in B.M if t[3]["sink_port"] != "s0__bc"]
    with pytest.raises(SystemExit, match="missing crossing member"):
        P.check(B)
