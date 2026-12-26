"""DIE-KV-14d: PV column equalisation pads -> the MAIN regen_constants kv_pv_trunk law is OK on the padded depths, and the
param hook's law agrees (fail closed before the pads).  Synthetic 2 x 32-column pair shaped like die-kv-13 bind5
(as-built staggered trunk 56..14 / 55..13, landed -10..+8, flag returns 5..78)."""
import json
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[3] / "tools/die_plan"))
import kv_pv_col_pads as P  # noqa: E402
import regen_constants as RC  # noqa: E402
import r8  # noqa: E402

TD, FD = 54, 58
DCMD = [7, 6, 3, 0, -1, -5, -8, -10]          # landed - as-built per trunk station (bind5 pvw_0 s0..s7)


def landing(lc=False):
    groups = []
    for k, side_off in ((0, 0), (1, 1)):
        pvw = f"pvw_{k}"
        flags = []
        for c in range(32):
            st, grp = c % 8, c // 8
            ca = 56 - 6 * st - side_off - (grp % 2)          # as-built cmd (s8.. one stage shorter, like bind5)
            cl = ca + DCMD[st] + (grp % 2)
            fa = 58 + 6 * st
            fl = max(5, 78 - 9 * st - 2 * grp)
            mk = lambda port, bits, src, sb, a, b: dict(sink_port=port, sink_bits=[bits], source=src, source_bits=[sb],
                                                        asbuilt_stages=a, bound_stages=b, landed_stages=b, lane="L1")
            groups.append(dict(sink=f"{pvw}__u_s{c}_j", sink_part=f"pv_{k}_{st}", src_part="hub_C",
                               members=[mk("join_go", [0, 0], f"{pvw}__u_ctl.cmd", [31, 31], ca, cl)]))
            for b in range(2):
                groups.append(dict(sink=f"{pvw}__u_s{c}_b{b}", sink_part=f"pv_{k}_{st}", src_part="hub_C",
                                   members=[mk("bc", [0, 22], f"{pvw}__u_ctl.cmd", [8, 30], ca, cl)]
                                   + ([mk("bcx", [0, 5], f"{pvw}__u_ctl.cmd", [25, 26], ca, cl)] if lc else [])))
            flags += [mk("col_valid", [c, c], f"{pvw}__u_s{c}_j.y_valid", [0, 0], fa, fl),
                      mk("col_fault", [c, c], f"{pvw}__u_s{c}_j.fault", [0, 0], fa, fl)]
        groups.append(dict(sink=f"{pvw}__u_ctl", sink_part="hub_C", src_part="pv", members=flags))
    return groups


def r8_table(groups):
    ms = []
    for g in groups:
        for m in g["members"]:
            ms.append(dict(id=r8.mkey(g, m), sink=g["sink"], sink_part=g["sink_part"], src_part=g["src_part"],
                           sink_port=m["sink_port"], sink_bits=m["sink_bits"], source=m["source"],
                           asbuilt=m["asbuilt_stages"], bound=m["bound_stages"], pad=0, landed=m["landed_stages"], lane="L1"))
    return dict(schema=r8.SCHEMA, die="qwen_kvsys", members=ms)


def write_bind(d, groups, applied=None):
    d.mkdir(parents=True, exist_ok=True)
    (d / "bus_groups.json").write_text(json.dumps(dict(die="qwen_kvsys", landing=groups, replica=[])))
    ch = [dict(inst=f"pvw_{k}__u_ctl", param=p, asbuilt=str(v), bound=(applied or {}).get(f"{p}.{k}", (applied or {}).get(p, v)))
          for k in (0, 1) for p, v in (("TRUNK_D", TD), ("FLAG_D", FD))]
    (d / "param_regen.json").write_text(json.dumps(dict(file="hook", changed=ch, record={})))


def tiles(tab):
    """the values the hook applies: FLAG_D per tile = law FLAG_D + k0 of its pair"""
    s, k0 = tab["summary"], tab["law"]["k0"]
    return {"TRUNK_D": s["TRUNK_D"], "FLAG_D.0": s["FLAG_D"] + k0["S"], "FLAG_D.1": s["FLAG_D"] + k0["N"]}


def law(d):
    o = RC.Out("qwen_kvsys", RC.Bound(d))
    RC.kv_pv_trunk(o)
    o.crosscheck()
    assert o.c["FLAG_D"]["status"] in ("OK", "WARN")          # the law number; the RTL carries it per tile (+ k0)
    bad = any(o.c[f"FLAG_D_pvw_{k}"]["status"] == "MISMATCH" for k in (0, 1))
    return o.c["TRUNK_D"], dict(o.c["FLAG_D"], status="MISMATCH" if bad else o.c["FLAG_D"]["status"])


def apply(groups, table):
    by = {m["id"]: m for m in table["members"]}
    for g in groups:
        for m in g["members"]:
            x = by.get(r8.mkey(g, m))
            if x:
                m["landed_stages"] = x["landed"]
    return groups


def test_unpadded_law_mismatch():
    with tempfile.TemporaryDirectory() as t:
        write_bind(Path(t), landing())
        tr, fl = law(t)
        assert tr["status"] == "MISMATCH" and fl["status"] == "MISMATCH"    # law != as-built 54/58 left in the RTL


def test_pads_make_law_exact_and_hook_agrees():
    with tempfile.TemporaryDirectory() as t:
        g = landing()
        write_bind(Path(t) / "b0", g)
        tab = P.pads(Path(t) / "b0", r8_table(g))
        s = tab["summary"]
        assert s["C"] == 8 and s["TRUNK_D"] == TD + 8
        assert all(m["pad"] >= 0 and m["landed"] == m["bound"] + m["pad"] for m in tab["members"])
        # padded bind with the hook-applied parameters: law OK (uniform) and equal to the RTL
        g2 = apply(landing(), tab)
        write_bind(Path(t) / "b1", g2, tiles(tab))
        tr, fl = law(Path(t) / "b1")
        assert (tr["status"], fl["status"]) == ("OK", "OK"), (tr, fl)
        assert (tr["value"], fl["value"]) == (s["TRUNK_D"], s["FLAG_D"])
        # minimality: the column with the largest command delta gets no command pad
        assert min(r["cmd_pad"] for r in tab["law"]["columns"].values()) == 0
        # re-running the generator on the padded bind owes nothing
        again = P.pads(Path(t) / "b1", r8_table(g2))
        assert again["summary"]["pad_flops"] == 0 and again["summary"]["FLAG_D"] == s["FLAG_D"]


def test_lc_bcx_takes_the_bc_pad():
    """DIE-KV-19 (b2): the lc bank tile's copy pins bcx come from the same command word -> same pad as bc, law unchanged."""
    with tempfile.TemporaryDirectory() as t:
        g0, g1 = landing(), landing(lc=True)
        write_bind(Path(t) / "t", g0)
        write_bind(Path(t) / "lc", g1)
        t0, t1 = P.pads(Path(t) / "t", r8_table(g0)), P.pads(Path(t) / "lc", r8_table(g1))
        assert t0["law"] == t1["law"]
        bc = {m["sink"]: m["pad"] for m in t1["members"] if m["sink_port"] == "bc"}
        bcx = {m["sink"]: m["pad"] for m in t1["members"] if m["sink_port"] == "bcx"}
        assert bcx and bcx == bc
        assert t1["summary"]["pad_flops_cmd"] - t0["summary"]["pad_flops_cmd"] == 6 * sum(bcx.values())


def _ctx(groups):
    cells, idx = [], {}

    def cell(path, module="leaf", params=None):
        if path not in idx:
            idx[path] = len(cells)
            cells.append(SimpleNamespace(path=path, module=module, ytype=module, params=params or {}))
        return idx[path]
    for k in (0, 1):
        cell(f"pvw_{k}__u_ctl", "ot_qwen_tp8_pv_wide_ctl_tbf_p", {"TRUNK_D": str(TD), "FLAG_D": str(FD)})
    sinks, bitcyc = {}, {}
    for g in groups:
        ci = cell(g["sink"])
        for m in g["members"]:
            sp, spn = m["source"].rsplit(".", 1)
            si = cell(sp)
            for i in range(m["sink_bits"][0][0], m["sink_bits"][0][1] + 1):
                key = (g["src_part"], g["sink_part"], si, spn, i)
                bitcyc[key] = m["bound_stages"]
                pad = m["landed_stages"] - m["bound_stages"]
                sinks[(ci, m["sink_port"], i)] = ("x", g["src_part"], si, spn, i, m["asbuilt_stages"], g["sink_part"]) + \
                    ((pad,) if pad else ())
    return SimpleNamespace(F=SimpleNamespace(cells=cells), sinks=sinks, bitcyc=bitcyc, param_defaults={})


def test_hook_law():
    import importlib.util
    spec = importlib.util.spec_from_file_location("hook", HERE / "kv_pv_col_regen.py")
    H = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(H)
    try:
        H.pv_trunk(_ctx(landing()))
        raise AssertionError("hook must fail closed on an unpadded bind")
    except ValueError as e:
        assert "not equalised" in str(e)
    with tempfile.TemporaryDirectory() as t:
        g = landing()
        write_bind(Path(t), g)
        tab = P.pads(Path(t), r8_table(g))
    params, rec = H.pv_trunk(_ctx(apply(landing(), tab)))
    assert params == {f"pvw_{k}__u_ctl": dict(TRUNK_D=tiles(tab)["TRUNK_D"], FLAG_D=tiles(tab)[f"FLAG_D.{k}"])
                      for k in (0, 1)}


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f()
            print("PASS", n)


def test_import_leaves_sys_path_unchanged():
    """DIE-KV-37-FACE: loading the module (as the bind param_regen hook does) must not prepend any tools dir to
    sys.path, or later lazy imports in the running bind resolve from another tree (eB3 dropped 49 face copies)."""
    import importlib.util
    import sys
    from pathlib import Path
    before = list(sys.path)
    f = Path(__file__).resolve().parent / "kv_pv_col_pads.py"
    spec = importlib.util.spec_from_file_location("kv_pv_col_pads_pathcheck", f)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    assert sys.path == before
    assert hasattr(m.RC, "Bound")


def test_min_pad_lifts_every_column_and_keeps_the_law():
    """--min-pad N (class D 11-19): C grows by N, the smallest command pad is N, the law stays exact and the hook agrees"""
    with tempfile.TemporaryDirectory() as t:
        g = landing()
        write_bind(Path(t) / "b0", g)
        base = P.pads(Path(t) / "b0", r8_table(g))
        tab = P.pads(Path(t) / "b0", r8_table(g), 7)
        s = tab["summary"]
        assert s["C"] == base["summary"]["C"] + 7 and s["TRUNK_D"] == base["summary"]["TRUNK_D"] + 7
        assert s["FLAG_D"] == base["summary"]["FLAG_D"] and tab["law"]["min_pad"] == 7 and "min_pad" not in base["law"]
        assert min(r["cmd_pad"] for r in tab["law"]["columns"].values()) == 7
        assert {k: r["cmd_pad"] - 7 for k, r in tab["law"]["columns"].items()} == \
            {k: r["cmd_pad"] for k, r in base["law"]["columns"].items()}
        g2 = apply(landing(), tab)
        write_bind(Path(t) / "b1", g2, tiles(tab))
        tr, fl = law(Path(t) / "b1")
        assert (tr["status"], fl["status"]) == ("OK", "OK") and (tr["value"], fl["value"]) == (s["TRUNK_D"], s["FLAG_D"])
        assert P.pads(Path(t) / "b1", r8_table(g2))["summary"]["pad_flops"] == 0      # the padded bind owes nothing at N = 0
        assert P.main([str(Path(t) / "b0"), _w(Path(t) / "r8.json", r8_table(g)), str(Path(t) / "o.json"), "--min-pad", "7"]) == 0
        assert json.loads((Path(t) / "o.json").read_text())["summary"]["C"] == s["C"]


def test_rtl_check_is_per_pair():
    """the bound RTL holds law FLAG_D + k0 on each tile: that passes, one law number on both tiles does not"""
    with tempfile.TemporaryDirectory() as t:
        g = landing()
        write_bind(Path(t) / "b0", g)
        tab = P.pads(Path(t) / "b0", r8_table(g))
        v = tiles(tab)
        assert tab["law"]["k0"]["S"] or tab["law"]["k0"]["N"]
        for name, flag, want in (("ok", (v["FLAG_D.0"], v["FLAG_D.1"]), {"OK"}),
                                 ("law", (tab["summary"]["FLAG_D"],) * 2, {"MISMATCH"})):
            d = Path(t) / name
            write_bind(d, apply(landing(), tab), v)
            (d / "rtl").mkdir()
            (d / "rtl" / "top.sv").write_text("".join(
                f"ot_qwen_tp8_pv_wide_ctl_tbfl #(.TRUNK_D({v['TRUNK_D']}), .FLAG_D({flag[k]})) pvw_{k}__u_ctl (.clk(clk));\n"
                for k in (0, 1)))
            o = RC.Out("qwen_kvsys", RC.Bound(d))
            RC.kv_pv_trunk(o)
            o.rtl_check(RC.RTL_CHECK["qwen_kvsys"])
            got = {o.c[f"FLAG_D_pvw_{k}"]["status"] for k in (0, 1) if tab["law"]["k0"]["SN"[k]]}
            assert got == want and o.c["FLAG_D"]["status"] == "OK", (name, o.c)
            assert all(o.c[f"FLAG_D_pvw_{k}"]["rtl_bound"]["instances"] == 1 for k in (0, 1))


def _w(f, obj):
    f.write_text(json.dumps(obj))
    return str(f)


# FABLE-FIX-KV-PV class D 11-19


def _hook():
    import importlib.util
    spec = importlib.util.spec_from_file_location("hook_inner", HERE / "kv_pv_col_regen.py")
    H = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(H)
    return H


def _stops(ctx):
    try:
        _hook().pv_trunk(ctx)
    except ValueError as e:
        return str(e)
    return ""


JPLAN = {"clock": {"core_link_pipe": {"modules": {P.JOIN: {"join_go": 3}}, "types": ["t_pipe"]}},
         "partition_types": {"t": {}, "t_pipe": {},
                             "t_row": {"relay_depth": [dict(inst=f"pv_u_g{n}_j", port="join_go", D=3) for n in range(4)]}}}


def _inner_ctx(groups, types, plan=JPLAN):
    """the bind context with a plan: column c of pair 1 in type types[c], every other cell in type t"""
    x = _ctx(groups)
    x.plan, x.parts, x.cpart = plan, {}, {}
    for ci, c in enumerate(x.F.cells):
        k = c.path[len("pvw_1__u_s"):].split("_")[0] if c.path.startswith("pvw_1__u_s") else ""
        x.cpart[ci] = f"part_{types.get(int(k), 't') if k else 't'}"
        x.parts[x.cpart[ci]] = dict(type=x.cpart[ci][5:])
    return x


def test_hook_counts_join_registers_inside_a_type():
    """kv3_pv_v1n (relay_depth) and kv3_pv_v12e (core_link_pipe), plan n30w7 12-25: join_go passes 3 registers inside the type, so the flags leave 3
    cycles later and their pad is 3 smaller.  The hook must accept exactly that table and stop on the one without it."""
    types = {1: "t_row", 9: "t_row", 15: "t_pipe"}
    with tempfile.TemporaryDirectory() as t:
        g = landing()
        write_bind(Path(t), g)
        tab = P.pads(Path(t), r8_table(g))
    less = json.loads(json.dumps(tab))
    n = 0
    for m in less["members"]:
        if m["sink"] == "pvw_1__u_ctl" and any(f"__u_s{c}_j." in m["source"] for c in types):
            assert m["pad"] >= 3, m
            m["pad"] -= 3
            m["landed"] -= 3
            n += 1
    assert n == 2 * len(types)
    right, plain = _inner_ctx(apply(landing(), less), types), _inner_ctx(apply(landing(), tab), types)
    params, _ = _hook().pv_trunk(right)
    assert params["pvw_1__u_ctl"] == dict(TRUNK_D=tiles(tab)["TRUNK_D"], FLAG_D=tiles(tab)["FLAG_D.1"])
    assert "not equalised" in _stops(plain)                                     # flags would arrive 3 cycles late
    assert "not equalised" in _stops(_inner_ctx(apply(landing(), less), {}))    # no such register: 3 cycles early
    del right.plan
    assert "not equalised" in _stops(right)                                     # a context without a plan keeps the old rule


def test_join_inner_refuses_unclear_rows():
    assert [P.join_inner(JPLAN, t) for t in ("t", "t_pipe", "t_row", "absent")] == [0, 3, 3, 0] and P.join_inner(None, "t") == 0
    both = json.loads(json.dumps(JPLAN))
    both["clock"]["core_link_pipe"]["types"].append("t_row")
    uneven = json.loads(json.dumps(JPLAN))
    uneven["partition_types"]["t_row"]["relay_depth"][2]["D"] = 2
    for p in (both, uneven):
        try:
            P.join_inner(p, "t_row")
            raise AssertionError("must refuse")
        except ValueError:
            pass
