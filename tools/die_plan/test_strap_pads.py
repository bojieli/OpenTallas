"""PAD-RING 12-25 (strap_pads.py): plan partition_types[T].strap_pads -> landing pads with a parent-tied depth.

The binds are the small ones of test_bind_pad_tail_split.py: the sink partition holds two hard cores 1000 um apart; d0_i[0:4] rides a
2-cycle lane and gets 3 pad stages, d1_i has none, and in the pipe form a leaf output reaches both cores through kept stages."""
import json
import re
import shutil
from collections import defaultdict
from types import SimpleNamespace

import pytest

import bind
import bound_r8_straps as BR
import kit_dly_ram as KR
import r8
import r8_strap_lec as LEC
import schema
import strap_pads as SP
import straps as STR
import test_bind_pad_tail_split as T

ROOT = T.HERE.parents[1]
SRAM = f"{KR.MACRO_DIR}/{KR.MACRO}_bb.v"
RING9 = {"bus": "d1_i", "form": "ring", "bits": [[0, 7]], "lead": 1, "trail": 2, "pad": 9}


# ---------------------------------------------------------------- rows -> sites, without a bind
def _binder(pads, rows, width=4, src=None):
    """type T with one instance per key of pads; leaf u input x[i] <- in-bus i_s bit i, pad per bit"""
    B = bind.Binder.__new__(bind.Binder)
    cells, B.members, B.sinks, B.bitpos, B.in_bus = [SimpleNamespace(path="far", ports={})], {}, {}, {}, {}
    for p, pv in pads.items():
        ci = len(cells)
        cells.append(SimpleNamespace(path=f"{p}_u", module="leaf", params={}, ports={"x": list(range(width))}))
        B.members[p] = [ci]
        B.in_bus[p] = [{"iname": "i_s", "width": width}]
        for i in range(width):
            port = (src or {}).get(i, "o")
            B.sinks[(ci, "x", i)] = ("x", "S", 0, port, i, 3, p) + ((pv[i],) if pv[i] else ())
            B.bitpos[("S", p, 0, port, i)] = (B.in_bus[p][0], i)
    B.F, B.types = SimpleNamespace(cells=cells), {"T": {"strap_pads": rows}}
    B.G = SimpleNamespace(dirs=defaultdict(lambda: {"x": "input"}))
    B.rel_of = lambda ci: "u"
    return B


def _sites(pads, rows, **kw):
    B = _binder(pads, rows, **kw)
    return (B, *SP.plan_sites(B, {"T": list(pads)}, bind.short_id))


ROW = {"bus": "i_s", "form": "ring"}


def test_groups_are_one_strap_per_source_and_depth():
    B, hit, hin, sites, readers = _sites({"a": [40, 40, 41, 40]}, [dict(ROW, lead=1, trail=2)], src={3: "o2"})
    s = sites["T"]
    assert [(k, v["bits"], v["base"], v["span"], v["counts"]) for k, v in s.items()] == [
        ("strap_r8pad_i_s_0", [0, 1], 7, 126, {"a": 33}), ("strap_r8pad_i_s_1", [2], 7, 126, {"a": 34}),
        ("strap_r8pad_i_s_2", [3], 7, 126, {"a": 33})]
    assert hit[(1, "x", 2)] == ("strap_r8pad_i_s_1", 7, 126, 34) and not hin
    assert readers[("T", "strap_r8pad_i_s_0")] == [(0, ("u", "x", 0)), (1, ("u", "x", 1))]


def test_two_instances_share_the_sites_with_their_own_counts():
    _B, hit, _hin, sites, _r = _sites({"a": [40] * 4, "b": [130] * 4}, [ROW])
    s = sites["T"]["strap_r8pad_i_s_0"]
    assert s["counts"] == {"a": 36, "b": 126} and s["pads"] == {"a": 40, "b": 130} and s["used"] == [36, 126]
    assert hit[(1, "x", 0)][3] == 36 and hit[(2, "x", 0)][3] == 126


def test_a_pad_without_table_value_needs_the_wanted_depth():
    with pytest.raises(ValueError, match="a ring needs a wanted depth"):
        _sites({"a": [0] * 4}, [ROW])
    B, hit, *_ = _sites({"a": [0, 0, 9, 9]}, [dict(ROW, pad=12)])
    assert hit[(1, "x", 0)][3] == 8 and B.sinks[(1, "x", 0)][7] == 12       # wanted depth where the table has none
    assert hit[(1, "x", 2)][3] == 5 and B.sinks[(1, "x", 2)][7] == 9        # the table wins where it has a pad


@pytest.mark.parametrize("msb,ok", [(6, True), (5, False), (3, False), (7, False)])
def test_a_ring_port_must_be_seven_bits(msb, ok):
    t = (f"module m (\n    input wire clk,\n    input wire [{msb}:0] strap_r8pad_i_s_0,\n    input wire a, output wire q);\n"
         "    ot_dp_dly_ram_cnt #(.W(1)) u_r8b_x_s0 (.clk(clk), .strap_cnt(strap_r8pad_i_s_0), .d(a), .q(q));  // strap_pads ring\nendmodule\n")
    assert LEC.structure_ok(t) is ok


def test_a_bit_that_owes_die_stages_is_refused():
    B = _binder({"a": [9] * 4}, [dict(ROW, bits=[[1, 2]])])
    B.die_bits = {(1, "x", 3): 2}                    # another bit: no matter
    assert SP.plan_sites(B, {"T": ["a"]}, bind.short_id)[0]
    B.die_bits = {(1, "x", 2): 2}
    with pytest.raises(ValueError, match=r"i_s\[2\] also owes die stages"):
        SP.plan_sites(B, {"T": ["a"]}, bind.short_id)


def test_the_older_strap_sites_leave_claimed_bits_alone():
    B = _binder({"a": [9] * 4, "b": [12] * 4}, [dict(ROW, bits=[[0, 1]])])
    B.errors = []
    B.r8_strap_sites({"T": ["a", "b"]})
    assert {k[2] for k in B.r8sp} == {0, 1, 2, 3}    # without the claim every bit is offered
    B.strap_pad_bits = SP.plan_sites(B, {"T": ["a", "b"]}, bind.short_id)[:2]
    B.r8_strap_sites({"T": ["a", "b"]})
    assert {k[2] for k in B.r8sp} == {2, 3} and [r["bits"] for r in B.r8_sites["T"].values()] == [[2, 3]] and not B.errors


@pytest.mark.parametrize("pad,row,msg", [
    (3, ROW, r"pad 3 is outside 4\.\.130"), (131, ROW, r"pad 131 is outside 4\.\.130"), (8, dict(ROW, form="registers"), r"outside 0\.\.7"),
    (9, dict(ROW, bits=[[0, 4]]), "outside the 4-bit bus"), (9, dict(ROW, bits=[[0, 2], [2, 3]]), "named twice"),
    (9, dict(ROW, bus="i_z"), "no in-bus i_z"), (9, dict(ROW, form="fifo"), "is not ring or registers"),
    (9, dict(ROW, form="registers", trail=1), "belongs to form ring"), (9, dict(ROW, form="registers", lead=1), r"outside 1\.\.8"),
    (2, dict(ROW, form="registers", lead=3), r"pad 2 is outside 3\.\.10"), (9, dict(ROW, depth=9), "unknown keys"),
    (9, {"form": "ring"}, "either bus or source"), (9, {"form": "ring", "source": "u.o"}, "no leaf output")])
def test_refused_rows(pad, row, msg):
    with pytest.raises(ValueError, match=msg):
        _sites({"a": [pad] * 4}, [row])


def test_long_pads_need_fixed_stages_beside_the_ring():
    assert _sites({"a": [140] * 4}, [dict(ROW, lead=6, trail=4)])[3]["T"]["strap_r8pad_i_s_0"]["counts"] == {"a": 126}


def test_two_rings_in_a_row_reach_the_long_pads():
    s = _sites({"a": [178] * 4, "b": [64] * 4}, [dict(ROW, fixed_ring=60)])[3]["T"]["strap_r8pad_i_s_0"]
    assert s["base"] == 64 and s["counts"] == {"a": 114, "b": 0}
    for pad, row in ((191, dict(ROW, fixed_ring=60)), (63, dict(ROW, fixed_ring=60)), (140, dict(ROW, fixed_ring=131)), (7, dict(ROW, form="registers", fixed_ring=4))):
        with pytest.raises(ValueError, match="is outside 64|fixed_ring"):
            _sites({"a": [pad] * 4}, [row])


def test_bits_named_by_two_rows_are_refused():
    with pytest.raises(ValueError, match="named by two rows"):
        _sites({"a": [9] * 4}, [dict(ROW, bits=[[0, 2]]), dict(ROW, bits=[[2, 3]])])


def test_other_readers_in_another_instance_are_refused():
    B = _binder({"a": [9] * 4, "b": [9] * 4}, [ROW])
    B.sinks[(2, "x", 1)] = ("const", 0)
    with pytest.raises(ValueError, match="other readers in another instance"):
        SP.plan_sites(B, {"T": ["a", "b"]}, bind.short_id)


def test_a_bit_that_also_ends_in_an_or_is_refused():
    B = _binder({"a": [9] * 4}, [ROW])
    B.F.cells[1].ports["y"] = [0]
    B.G.dirs[1] = {"x": "input", "y": "input"}
    B.sinks[(1, "y", 0)] = ("or", [B.sinks[(1, "x", 0)]])
    with pytest.raises(ValueError, match="or / and"):
        SP.plan_sites(B, {"T": ["a"]}, bind.short_id)


def test_schema_and_strap_widths():
    sub = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["strap_pads"]
    errs = []
    schema._check(dict(RING9), sub["items"], "$", errs) if hasattr(schema, "_check") else None
    assert not errs and set(sub["items"]["properties"]) == SP.KEYS
    assert r8.strap_pad_width({"strap_pads": [RING9]}) == 7
    assert r8.strap_pad_width({"strap_pads": [dict(RING9, form="registers")]}) == r8.strap_pad_width({}) == 4


# ---------------------------------------------------------------- whole small binds
def _run(tmp_path, monkeypatch, tag, rows, pipe=False, split=True, stages=3, cmds=("elab", "bind", "verify"), ts=None, rtl=None):
    monkeypatch.setenv("OT_HCPARAM_ALL", "0")
    f = T._plan_pipe(tmp_path, {"pipes": True} if split else None, tag=tag) if pipe else T._plan(tmp_path, split)
    p = json.loads(f.read_text())
    base = tmp_path / ("srcp" if pipe else "src")
    for s in ("rtl/common/ot_dp_dly_cnt.sv", SRAM):
        (base / s).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / s, base / s)
    if stages != 3:                              # more kept stages behind the leaf output
        v = (base / "spar.sv").read_text()
        extra = "".join(f"    wire [7:0] n{k}; mrly u_x{k} (.ck(ck), .a({'m2' if not k else f'n{k - 1}'}), .b(n{k}));\n" for k in range(stages - 3))
        if "u_x0" not in v:
            (base / "spar.sv").write_text(v.replace("    mrly u_r2 (.ck(ck), .a(m2),", extra + f"    mrly u_r2 (.ck(ck), .a(n{stages - 4}),"))
    if rows is not None:
        p["partition_types"]["ts"]["strap_pads"] = rows
    p["asbuilt"]["lint_split"] = True            # the lint reads the bind cells the bound type instantiates (straps, rings)
    p["partition_types"]["ts"].update(ts or {})
    g = tmp_path / f"plan_{tag}.json"
    g.write_text(json.dumps(p))
    return T._bind(g, tmp_path / tag, *cmds), tmp_path / tag


def _rtl(out):
    return (out / "rtl" / "bt_ts.sv").read_text()


def _depth(out, pat):
    return {k: v[2] for k, v in json.loads((out / "bind_sinks.json").read_text()).items() if re.search(pat, k)}


def _verdict(out):
    return json.loads((out / "verify_report.json").read_text())["verdict"]


@T.needs_yosys
def test_rows_of_another_type_or_none_change_nothing(tmp_path, monkeypatch):
    rc, a = _run(tmp_path, monkeypatch, "none", None)
    rc2, b = _run(tmp_path, monkeypatch, "empty", [])
    assert rc == rc2 == 0
    fa, fb = (T._files(o) for o in (a, b))
    rtl = [k for k in fa if k.startswith("rtl/")]
    assert rtl and all(fa[k] == fb[k] for k in rtl) and "strap_r8pad" not in _rtl(a)
    for k in ("bind_sinks.json", "bind_latency.json", "bus_groups.json"):
        assert fa[k] == fb[k]


@T.needs_yosys
def test_ring_bank_landed_depth_and_verify(tmp_path, monkeypatch):
    rc0, base = _run(tmp_path, monkeypatch, "base", None)
    rc, out = _run(tmp_path, monkeypatch, "ring", [RING9])
    assert rc0 == rc == 0 and _verdict(out) == "PASS"
    v = _rtl(out)
    assert "input wire [6:0] strap_r8pad_d1_i_0," in v
    assert re.search(r"ot_dp_dly #\(\.W\(8\), \.D\(1\)\) u_r8b_strap_r8pad_d1_i_0_f ", v)
    assert len(re.findall(r"ot_dp_dly_ram_cnt #\(\.W\(8\)\) ", v)) == 1
    # both cores read the word: one ring, and a kept 2-stage copy of its trail per (bit, core)
    tails = re.findall(r"ot_dp_dly_keep #\(\.W\(1\), \.D\(2\)\) u_(pd2_strap\w+) .*\.d\(r8b_strap_r8pad_d1_i_0_o\[(\d+)\]\).*core (\w+):", v)
    assert len(tails) == 16 and {(int(b), c) for _n, b, c in tails} == {(b, c) for b in range(8) for c in ("u_s0", "u_s1")}
    d0, d1 = _depth(base, r"u_s[01]\.d1\["), _depth(out, r"u_s[01]\.d1\[")
    assert d0 and {k: x - d0[k] for k, x in d1.items()} == dict.fromkeys(d0, 9)          # landed depth = old depth + the wanted pad
    man = json.loads((out / "bind_parent_id_straps.json").read_text())["instances"]["S"]["strap_r8pad_d1_i_0"]
    assert man == dict(width=7, value=2, kind="r8pad_strap")                              # 9 = 1 + 2 + 4 + 2
    lst = (out / "bind.f").read_text()
    assert "ot_dp_dly_ram_cnt.sv" in lst and f"{KR.MACRO}_bb.v" in lst


@T.needs_yosys
def test_a_new_depth_changes_only_the_tie_value(tmp_path, monkeypatch):
    out = [_run(tmp_path, monkeypatch, f"d{d}", [dict(RING9, pad=d)]) for d in (9, 133)]
    assert [rc for rc, _o in out] == [0, 0] and [_verdict(o) for _rc, o in out] == ["PASS", "PASS"]
    a, b = (T._files(o) for _rc, o in out)
    diff = {k for k in a if k.startswith("rtl/") and a[k] != b[k]}
    assert diff == {"rtl/bind_tiny_lanes_bound_top.sv"}                                    # the type's RTL is the same file
    assert [json.loads(x["bind_parent_id_straps.json"])["instances"]["S"]["strap_r8pad_d1_i_0"]["value"] for x in (a, b)] == [2, 126]


@T.needs_yosys
def test_two_rings_bind_verify_and_receipt(tmp_path, monkeypatch):
    rc0, base = _run(tmp_path, monkeypatch, "base", None)
    rc, out = _run(tmp_path, monkeypatch, "two", [dict(RING9, fixed_ring=60, pad=178)])
    v = _rtl(out)
    assert rc0 == rc == 0 and _verdict(out) == "PASS" and v.count("    ot_dp_dly_ram_cnt #(.W(8)) ") == 2 and ".strap_cnt(7'd56)" in v
    d0, d1 = _depth(base, r"u_s[01]\.d1\["), _depth(out, r"u_s[01]\.d1\[")
    assert {k: x - d0[k] for k, x in d1.items()} == dict.fromkeys(d0, 178) and LEC.structure_ok(v)
    f = out / "rtl" / "bt_ts.sv"
    f.write_text(v.replace(".strap_cnt(7'd56)", ".strap_cnt(7'd57)"))                      # a wrong constant depth fails too
    assert T._bind(tmp_path / "plan_two.json", out, "verify") != 0 or _verdict(out) != "PASS"


@T.needs_yosys
def test_a_wrong_tie_turns_the_audit_and_the_trace_red(tmp_path, monkeypatch):
    rc, out = _run(tmp_path, monkeypatch, "wrong", [RING9])
    assert rc == 0
    top = next((out / "rtl").glob("*_bound_top.sv"))
    txt = top.read_text()
    want = {"S": {"strap_r8pad_d1_i_0": (7, 2)}}
    assert STR.audit_count_strap_values(txt, want, prefix="strap_r8pad_")["verdict"] == "PASS"
    bad = txt.replace(".strap_r8pad_d1_i_0(7'b0000010)", ".strap_r8pad_d1_i_0(7'b0000011)")
    assert bad != txt and STR.audit_count_strap_values(bad, want, prefix="strap_r8pad_")["verdict"] == "FAIL"
    top.write_text(bad)
    assert T._bind(tmp_path / "plan_wrong.json", out, "verify") != 0 or _verdict(out) != "PASS"


@T.needs_yosys
def test_register_form_and_no_tail_split(tmp_path, monkeypatch):
    rc, out = _run(tmp_path, monkeypatch, "regs", [{"bus": "d0_i", "form": "registers"}], split=False)
    assert rc == 0 and _verdict(out) == "PASS"
    v = _rtl(out)
    assert "ot_dp_dly_cnt #(.W(5), .DMAX(7)) u_r8b_strap_r8pad_d0_i_0 " in v and "ot_dp_dly_ram_cnt" not in v + (out / "bind.f").read_text()
    assert "input wire [3:0] strap_r8pad_d0_i_0," in v
    assert set(_depth(out, r"u_s[01]\.d0\[").values()) == {5}


@T.needs_yosys
@pytest.mark.parametrize("row,msg", [({"bus": "d0_i", "form": "ring"}, r"pad 3 is outside 4\.\.130"),
                                     ({"bus": "d1_i", "form": "ring", "bits": [[0, 10]]}, "a ring needs a wanted depth")])
def test_a_refused_row_stops_the_bind(tmp_path, monkeypatch, capsys, row, msg):
    rc, _out = _run(tmp_path, monkeypatch, "bad", [row], cmds=("elab", "bind"))
    assert rc != 0 and re.search(msg, "".join(capsys.readouterr()))


@T.needs_yosys
def test_source_row_replaces_the_kept_stages_behind_a_leaf_output(tmp_path, monkeypatch):
    rc0, base = _run(tmp_path, monkeypatch, "pbase", None, pipe=True, stages=12)
    rc, out = _run(tmp_path, monkeypatch, "pring", [{"source": "u_m.o", "form": "ring", "trail": 2}], pipe=True, stages=12)
    assert rc0 == rc == 0 and _verdict(out) == "PASS"
    v = _rtl(out)
    assert "d12_u_m_o" in _rtl(base) and "d12_u_m_o" not in v                             # the old pipe is gone, not only unused
    assert len(re.findall(r"ot_dp_dly_ram_cnt #\(\.W\(8\)\) ", v)) == 1 and v.count(".D(2)) u_pd2_strap_r8pad_u_m_o_0_") == 16
    assert _depth(out, r"\.d1\[") == _depth(base, r"\.d1\[")
    man = json.loads((out / "bind_parent_id_straps.json").read_text())["instances"]["S"]
    assert man == {"strap_r8pad_u_m_o_0": dict(width=7, value=6, kind="r8pad_strap")}      # 12 = 2 + 4 + 6


@T.needs_yosys
def test_strap_receipt_checks_the_ring_ties(tmp_path, monkeypatch):
    rc, out = _run(tmp_path, monkeypatch, "lec", [RING9])
    v = _rtl(out)
    assert rc == 0 and LEC.structure_ok(v)
    assert not LEC.structure_ok(v.replace("endmodule", "wire z = strap_r8pad_d1_i_0[0];\nendmodule"))
    s = json.loads((out / "bind_report.json").read_text())["r8_strap_sites"]["list"]["ts"]
    pick = {k: dict(base=x["base"], pad=x["pads"]["S"]) for k, x in s.items()}
    assert LEC.ring_ties(pick, list(s), {"strap_r8pad_d1_i_0": 2}) == []
    assert LEC.ring_ties(pick, list(s), {"strap_r8pad_d1_i_0": 3})
    assert LEC.ring_ties({"strap_r8pad_d1_i_0": dict(base=7, pad=134)}, list(s), {"strap_r8pad_d1_i_0": 127})      # not a delay of the ring


# ---------------------------------------------------------------- a lane's pad at the sender (out_bus)
OUT = {"out_bus": "ys_o", "form": "ring", "lead": 1, "trail": 1}


def _run_out(tmp_path, monkeypatch, tag, row, cycles, cmds=("elab", "bind", "verify"), dst=None):
    """type ta has two instances: lane a1s (A1.ys_o) at `cycles` and a0s (A0.ys_o) at 40; their pads at the sender when row is given"""
    monkeypatch.setenv("OT_HCPARAM_ALL", "0")
    p = json.loads(T._plan(tmp_path, True).read_text())
    for f in ("rtl/common/ot_dp_dly_cnt.sv", SRAM):
        (tmp_path / "src" / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / f, tmp_path / "src" / f)
    for lane, c in (("a1s", cycles), ("a0s", 40)):
        p["latency"]["lanes"][lane]["cycles"] = c
    p["asbuilt"]["lint_split"] = True
    if row is not None:
        p["partition_types"]["ta"]["strap_pads"] = row if isinstance(row, list) else [row]
    if dst:
        p["partition_types"]["ts"].update(dst)
    g = tmp_path / f"plan_{tag}.json"
    g.write_text(json.dumps(p))
    return T._bind(g, tmp_path / tag, *cmds), tmp_path / tag, "a1s"


def _sender(out, inst):
    """the bound module of a partition instance (instances with other widths are split variants of the type)"""
    top = next((out / "rtl").glob("*_bound_top.sv")).read_text()
    return (out / "rtl" / (re.search(rf"^\s*(\w+) (?:#\(.*?\) )?{inst} \(", top, re.M)[1] + ".sv")).read_text()


def _lat(out, lane):
    d = json.loads((out / "bind_latency.json").read_text())
    return next(x for x in d["buses"] if x["lane"] == lane)


@T.needs_yosys
def test_out_ring_moves_the_lane_pad_to_the_sender(tmp_path, monkeypatch):
    rc0, base, lane = _run_out(tmp_path, monkeypatch, "obase", None, 30)
    rc, out, _ = _run_out(tmp_path, monkeypatch, "oring", OUT, 30)
    assert rc0 == rc == 0 and _verdict(base) == _verdict(out) == "PASS"
    snd, rcv = _sender(out, "A1"), _rtl(out)
    lpad = re.findall(r"ot_dp_dly #\(\.W\(\d+\), \.D\((\d+)\)\) u_lpad_(\w+) ", _rtl(base))
    assert sorted(lpad) == [("28", "d1_i"), ("38", "d0_i")] and "u_lpad_" not in rcv       # the receiver's pads are gone
    man = json.loads((out / "bind_parent_id_straps.json").read_text())["instances"]
    assert {i: v["strap_r8pad_out_ys_o"] for i, v in man.items() if "strap_r8pad_out_ys_o" in v} == {      # one type, 6 = lead + trail + 4
        "A0": dict(width=7, value=32, kind="r8pad_strap"), "A1": dict(width=7, value=22, kind="r8pad_strap")}
    assert re.search(r"u_bout_ys_o \(.*\.d\(r8b_strap_r8pad_out_ys_o\)", snd) and "input wire [6:0] strap_r8pad_out_ys_o" in snd
    a, b = _lat(base, lane), _lat(out, lane)
    assert a["bound_stages"] == b["bound_stages"] == b["plan_cycles"] == 30               # the lane total is the table's in both forms
    assert _depth(out, r"u_s[01]\.d1\[") == _depth(base, r"u_s[01]\.d1\[")


@T.needs_yosys
def test_out_ring_new_total_is_a_new_tie_and_the_lane_check_reads_it(tmp_path, monkeypatch):
    import lane_asbuilt_latency as LAL
    (r1, a, lane), (r2, b, _) = (_run_out(tmp_path, monkeypatch, f"o{c}", OUT, c) for c in (30, 47))
    assert r1 == r2 == 0
    fa, fb = T._files(a), T._files(b)
    code = lambda v: re.sub(rb"//[^\n]*", b"", v)      # noqa: E731  the port comments name the lane's cycles
    # the senders keep their hardware; bt_ts aligns d0 to the new arrival of d1 at one cell (land_align), which is its own pad
    assert {k for k in fa if k.startswith("rtl/") and code(fa[k]) != code(fb[k])} == {"rtl/bind_tiny_lanes_bound_top.sv", "rtl/bt_ts.sv"}
    top = next((b / "rtl").glob("*_bound_top.sv")).read_text()
    ties = LAL.lane_pad_ties(top)
    part = "A1"
    snd = _sender(b, "A1")
    v = {k: t[1] for k, t in ties.items()}[part, "strap_r8pad_out_ys_o"]
    assert v == 39 and LAL.ModuleIndex(snd, ties).out_ring("ys_o", part) == 45 and LAL.ModuleIndex(snd, ties).out_ring("ys_o", "A0") == 38
    assert LAL.ModuleIndex(snd, {**ties, (part, "strap_r8pad_out_ys_o"): (7, v + 1)}).out_ring("ys_o", part) == v + 7   # a wrong tie shows
    with pytest.raises(ValueError, match="parent tie"):
        LAL.ModuleIndex(snd, {}).out_ring("ys_o", part)
    assert LAL.ModuleIndex(snd.replace("ot_dp_dly_ram_cnt #", "ot_other #"), ties).out_rings["ys_o"][1] is None


@T.needs_yosys
def test_out_ring_with_a_fixed_ring(tmp_path, monkeypatch):
    import lane_asbuilt_latency as LAL
    rc, out, lane = _run_out(tmp_path, monkeypatch, "otwo", dict(OUT, fixed_ring=20), 150)
    assert rc == 0 and _verdict(out) == "PASS" and _lat(out, lane)["bound_stages"] == 150
    top = next((out / "rtl").glob("*_bound_top.sv")).read_text()
    assert LAL.ModuleIndex(_sender(out, "A1"), LAL.lane_pad_ties(top)).out_ring("ys_o", "A1") == 148


@T.needs_yosys
def test_out_ring_wrong_tie_fails_verify(tmp_path, monkeypatch):
    rc, out, _lane = _run_out(tmp_path, monkeypatch, "owrong", OUT, 30)
    top = next((out / "rtl").glob("*_bound_top.sv"))
    txt = top.read_text()
    m = re.search(r"\.strap_r8pad_out_ys_o\(7'b([01]{7})\)", txt)
    assert rc == 0 and m
    top.write_text(txt.replace(m[0], m[0].replace(m[1], format(int(m[1], 2) + 1, "07b"))))
    assert T._bind(tmp_path / "plan_owrong.json", out, "verify") != 0 or _verdict(out) != "PASS"


@T.needs_yosys
@pytest.mark.parametrize("cycles,row,msg", [(7, OUT, "are left for the sender"), (300, OUT, "are left for the sender"),
                                           (30, dict(OUT, pad=9), "not allowed"), (30, dict(OUT, bits=[[0, 1]]), "takes form registers"),
                                           (30, dict(OUT, out_bus="zz_o"), "needs exactly one plan lane")])
def test_out_ring_refused_rows(tmp_path, monkeypatch, capsys, cycles, row, msg):
    rc, _out, _l = _run_out(tmp_path, monkeypatch, "obad", row, cycles, cmds=("elab", "bind"))
    assert rc != 0 and msg in "".join(capsys.readouterr())


def _annot(cycles, rows, **dst):
    B = SimpleNamespace(parts={"a": {"type": "S"}, "b": {"type": "R"}}, types={"S": {"strap_pads": rows}, "R": dst})
    L = dict(oname="o_x", iname="i_x", lane="L1", dst="b", width=15, cycles=cycles, ft=[], clock_landing_cycles=3)
    B.out_bus = {"a": [L]}
    return L, SP.annotate_out(B, bind.lane_pad)


def test_receiver_stations_stay_at_the_receiver():
    row = {"out_bus": "o_x", "form": "ring"}
    L, out = _annot(40, [row])
    assert out[("a", "o_x")][0] == 35 and bind.lane_pad(L) == 0 and bind.bound_lane_depth(L) == 40
    ist = [dict(conn="bus:i_x", regs_um=[[0, 0]] * 4), dict(conn="bus:i_x", regs_um=[[0, 0]] * 9, core="u"), dict(conn="bus:i_y", regs_um=[[0, 0]] * 7)]
    L, out = _annot(40, [row], internal_stations=ist)
    assert out[("a", "o_x")][0] == 31 and bind.lane_pad(L) == 4 and bind.bound_lane_depth(L) == 40
    assert _annot(40, [])[1] == {} and "internal_source_ring_cycles" not in _annot(40, [])[0]


# ---------------------------------------------------------------- kit: one macro place per ring
def _kit_text(rows):
    recs = {f"strap_r8pad_{SP.stem(r)}_0": dict(kind="strap_pad", form="ring", bus=SP.stem(r), bits=list(range(w)), width=w, base=4 + r["trail"],
                                                 lead=0, trail=r["trail"], span=126) for r, w in rows}
    decl, body = [], []
    for site, rec in recs.items():
        d, b, nb = SP.bank_rtl(site, rec)
        decl += d
        body += b + [f"    core #(.N({rec['width']})) u_ca (.clk(clk), .a({nb}), .y());"]
    return "module top_bound (input wire clk);\n" + "\n".join(decl + body) + "\nendmodule\n"


def test_kit_places_every_ring_macro(tmp_path):
    row = {"bus": "i_s", "form": "ring", "trail": 1}
    f = tmp_path / "top_bound.sv"
    f.write_text(_kit_text([(row, 300)]))
    t = {"outline_um": [1200.0, 900.0], "hard_cores": [{"inst": "ca", "origin_um": [20.0, 20.0], "outline_um": [300.0, 200.0]}]}
    pins = [("i_s", b, "M5", 600.0, 900.0, "N") for b in range(300)]
    assert KR.plan_kit([f], t, pins) == {}                                                  # no row, no change
    t["strap_pads"] = [row]
    planned = KR.plan_kit([f], t, pins)
    ch = planned[f.name][1]
    assert [c["physical_inst"] for c in ch] == [f"u_bound.u_r8b_strap_r8pad_i_s_0_s{k}.g_b[0].u_m" for k in (0, 1)]
    assert [m[0] for m in KR.macros_of(ch)] == [c["physical_inst"] for c in ch]
    st = tmp_path / "rtl"
    st.mkdir()
    shutil.copyfile(f, st / f.name)
    KR.apply_kit(st, planned)
    assert (st / f.name).read_text() == f.read_text()                                       # the bound RTL is not touched
    t["strap_pads"] = [dict(row, sites_um=[[400.0, 300.0], [400.0, 400.0]])]
    assert [c["origin_um"] for c in KR.plan_kit([f], t, pins)[f.name][1]] == [[400.0, 300.0], [400.0, 400.0]]
    for sites, msg in (([[400.0, 300.0]], "fewer sites_um"), ([[30.0, 30.0], [400.0, 300.0]], "outside the type or on a macro"),
                       ([[400.0, 300.0], [400.0, 400.0], [400.0, 500.0]], "without a macro")):
        t["strap_pads"] = [dict(row, sites_um=sites)]
        with pytest.raises(KR.LkError, match=msg):
            KR.plan_kit([f], t, pins)


def test_kit_places_both_rings_of_a_long_pad(tmp_path):
    rec = dict(kind="strap_pad", form="ring", bus="i_s", bits=list(range(8)), width=8, base=64, lead=0, trail=0, fixed_ring=60, span=126)
    d, b, nb = SP.bank_rtl("strap_r8pad_i_s_0", rec)
    f = tmp_path / "top_bound.sv"
    f.write_text("module top_bound (input wire clk);\n" + "\n".join(d + b) + f"\n    core #(.N(8)) u_ca (.clk(clk), .a({nb}), .y());\nendmodule\n")
    t = {"outline_um": [1200.0, 900.0], "hard_cores": [{"inst": "ca", "origin_um": [20.0, 20.0], "outline_um": [300.0, 200.0]}],
         "strap_pads": [{"bus": "i_s", "form": "ring", "fixed_ring": 60, "sites_um": [[400.0, 300.0], [400.0, 400.0]]}]}
    ch = KR.plan_kit([f], t, [("i_s", k, "M5", 600.0, 900.0, "N") for k in range(8)])[f.name][1]
    assert [(c["physical_inst"], c["origin_um"]) for c in ch] == [(f"u_bound.u_r8b_strap_r8pad_i_s_0_{k}0.g_b[0].u_m", o)
                                                                 for k, o in (("x", [400.0, 300.0]), ("s", [400.0, 400.0]))]


def test_kit_refuses_a_ring_it_cannot_place(tmp_path):
    f = tmp_path / "top_bound.sv"
    f.write_text(_kit_text([({"bus": "i_s", "form": "ring", "trail": 1}, 8)]))
    t = {"outline_um": [90.0, 90.0], "hard_cores": [], "strap_pads": [{"bus": "i_s", "form": "ring", "trail": 1}]}
    with pytest.raises(KR.LkError):
        KR.plan_kit([f], t, [])


def test_bound_straps_reach_the_kit_with_their_width():
    assert BR.declared is not None and SP.RING_SPAN.bit_length() == 7


# ---------------------------------------------------------------- QC gap registers 12-25: span, and out_bus rows with bits
GAP = {"out_bus": "ys_o", "form": "registers", "bits": [[1, 2]], "span": 2}


def test_register_span():
    assert SP.base_span({"bus": "i_s", "form": "registers"}) == (0, 7) and SP.base_span({"bus": "i_s", "form": "registers", "span": 31}) == (0, 31)
    for bad in (0, 32, True, "7"):
        with pytest.raises(ValueError, match="span"):
            SP.base_span({"bus": "i_s", "form": "registers", "span": bad})
    with pytest.raises(ValueError, match="span"):
        SP.base_span({"bus": "i_s", "form": "ring", "span": 8})
    B, hit, _hin, sites, _r = _sites({"a": [20, 20, 3, 3], "b": [4, 4, 3, 3]}, [{"bus": "i_s", "form": "registers", "span": 20}])
    (big, small) = (sites["T"][f"strap_r8pad_i_s_{n}"] for n in (0, 1))
    assert big["counts"] == {"a": 20, "b": 4} and small["counts"] == {"a": 3, "b": 3}
    B.strap_pad_sites = sites
    assert B.r8_pad_width("T", "strap_r8pad_i_s_0") == 5
    assert ".DMAX(20), .CW(5)" in SP.bank_rtl("s", big)[1][0] and "CW" not in SP.bank_rtl("s", dict(big, span=15))[1][0]
    with pytest.raises(ValueError, match="outside 0..19"):
        _sites({"a": [20, 20, 3, 3]}, [{"bus": "i_s", "form": "registers", "span": 19}])


@T.needs_yosys
def test_long_register_bank_binds_and_verifies(tmp_path, monkeypatch):
    rc, out = _run(tmp_path, monkeypatch, "span", [{"bus": "d0_i", "form": "registers", "span": 20}], split=False)
    assert rc == 0 and _verdict(out) == "PASS"
    assert "input wire [4:0] strap_r8pad_d0_i_0," in _rtl(out) and ".DMAX(20), .CW(5)" in _rtl(out)


def test_register_bank_with_fixed_front():
    _B, _hit, _hin, sites, _r = _sites({"a": [43] * 4, "b": [49] * 4}, [{"bus": "i_s", "form": "registers", "lead": 36, "span": 15}])
    rec = sites["T"]["strap_r8pad_i_s_0"]
    assert rec["base"] == 36 and rec["counts"] == {"a": 7, "b": 13}
    _d, body, _w = SP.bank_rtl("s", rec)
    assert ".D(36)) u_r8b_s_f " in body[0] and ".DMAX(15)) u_r8b_s " in body[1] and ".d(r8b_s_i)" in body[1]
    with pytest.raises(ValueError, match="lead is not possible"):
        SP.base_span(dict(GAP, lead=1))


@T.needs_yosys
def test_fixed_front_binds_and_verifies(tmp_path, monkeypatch):
    rc, out = _run(tmp_path, monkeypatch, "lead", [{"bus": "d0_i", "form": "registers", "lead": 2, "span": 9}], split=False)
    assert rc == 0 and _verdict(out) == "PASS" and re.search(r"ot_dp_dly #\(\.W\(\d+\), \.D\(2\)\) u_r8b_strap_r8pad_d0_i_0_f ", _rtl(out))


@T.needs_yosys
def test_out_bits_are_hardware_with_a_zero_tie(tmp_path, monkeypatch):
    rc0, base, lane = _run_out(tmp_path, monkeypatch, "gbase", None, 30)
    rc, out, _ = _run_out(tmp_path, monkeypatch, "gap", GAP, 30)
    assert rc0 == rc == 0 and _verdict(out) == "PASS"
    v = _sender(out, "A1")
    assert re.search(r"ot_dp_dly_cnt #\(\.W\(2\), \.DMAX\(2\)\) u_r8b_strap_r8pad_out_ys_o_0 .*\.d\(\{obp_ys_o\[2\], obp_ys_o\[1\]\}\)", v), v[-3000:]
    assert re.search(r"assign obq_ys_o = \{.*r8b_strap_r8pad_out_ys_o_0\[1\], r8b_strap_r8pad_out_ys_o_0\[0\], obp_ys_o\[0\]\};", v)
    assert _lat(out, lane) == _lat(base, lane)                       # tie 0: the lane accounting does not move
    top = next((out / "rtl").glob("*_bound_top.sv"))
    m = re.search(r"\.strap_r8pad_out_ys_o_0\(4'b0000\)", top.read_text())
    assert m
    top.write_text(top.read_text().replace(m[0], m[0].replace("0000", "0001")))
    assert T._bind(tmp_path / "plan_gap.json", out, "verify") != 0 or _verdict(out) != "PASS"


@T.needs_yosys
def test_out_bits_take_the_rows_pad(tmp_path, monkeypatch):
    """QC peer-slot bit 12-25: one bit of an output bus 2 clocks later; every instance is tied to the row's pad and nothing else moves"""
    rc0, base, lane = _run_out(tmp_path, monkeypatch, "gbase", GAP, 30)
    rc, out, _ = _run_out(tmp_path, monkeypatch, "gpad", dict(GAP, pad=2), 30)
    assert rc0 == rc == 0 and _verdict(out) == "PASS" and _lat(out, lane) == _lat(base, lane)
    assert _sender(out, "A1") == _sender(base, "A1")                  # the hardware does not depend on the pad
    top = next((out / "rtl").glob("*_bound_top.sv"))
    ties = re.findall(r"\.strap_r8pad_out_ys_o_0\((4'b\d+)\)", top.read_text())
    assert ties and set(ties) == {"4'b0010"}
    top.write_text(top.read_text().replace("strap_r8pad_out_ys_o_0(4'b0010)", "strap_r8pad_out_ys_o_0(4'b0000)"))
    assert T._bind(tmp_path / "plan_gpad.json", out, "verify") != 0 or _verdict(out) != "PASS"


@T.needs_yosys
@pytest.mark.parametrize("row,msg", [(dict(GAP, pad=3), "outside 0..2"), (dict(GAP, bits=[[0, 999]]), "outside the"),
                                     (dict(GAP, out_bus="zz_o"), "must exist once"), ([OUT, GAP], "a row for the whole bus and one with bits"),
                                     ([GAP, dict(GAP, bits=[[2, 3]])], "a bit is named by two rows"), (dict(GAP, lead=1), "lead is not possible")])
def test_out_bits_refused_rows(tmp_path, monkeypatch, capsys, row, msg):
    rc, _out, _l = _run_out(tmp_path, monkeypatch, "gbad", row, 30, cmds=("elab", "bind"))
    assert rc != 0 and msg in "".join(capsys.readouterr())
