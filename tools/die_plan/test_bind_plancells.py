from pathlib import Path
import sys
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bind_plancells import PlanCells
import reset_tree


def test_split_type_plan_cell_uses_base_reset_cluster(monkeypatch):
    base, variant = "pc", "pc__v1"
    wavefront = SimpleNamespace(types={base: {}})
    binder = SimpleNamespace(
        plan={"partition_types": {base: {}}},
        types={base: {}, variant: {"split_of": base}},
        wavefront_plan=lambda: wavefront,
        errors=[],
    )
    cells = PlanCells.__new__(PlanCells)
    cells.B = binder
    cells.ptype0 = {"pc_instance": base}
    cells.T = {base: {"cells": {"logic": {"module": "test_cell", "conns": {"rst_n": ["rst_n"]}}}}}
    cells.iface = {"test_cell": SimpleNamespace(ports={"rst_n": ("input", None)})}
    cells.busdrv = {}
    cells.celldrv = {base: {}}
    cells.efs_cfg = None
    cells.stats = {"cells_emitted": 0}
    cells.width = lambda *args: 1
    cells._atoms = lambda *args: [("net", "rst_n")]

    def lookup(plan, type_name):
        assert plan is wavefront
        assert type_name == base
        return {"logic": 7}

    monkeypatch.setattr(reset_tree, "leaf_cluster_inst_taps", lookup)
    body = []
    cells.emit("pc_instance", variant, {}, {}, {}, {}, [], body, [])
    assert ".rst_n(rst_n_t7)" in body[-1]
    assert not binder.errors


def test_plan_cell_types_follow_r8_and_landing_clones():
    """KV-R8-LANELOSS 11-23: an R8 / param-class clone (param_base_type only) must inherit its base type plan cells.
    A2g: kv3_pc_v3__r82626e324 had none, so pc_EN_7 lost u_efault and its lane L495 o_efault_pc_Q_N_fault went empty."""
    from bind_plancells import plan_cell_types
    doc = {"pc_v3": {"cells": {"u_efault": {}}}, "pc": {"cells": {"u_id": {}}}, "gone": {"cells": {}}}
    pts = {
        "pc_v3__r8aaaaaaaa": {"param_base_type": "pc_v3"},                   # R8 clone, base no longer a plan type
        "pc__clbbbbbbbb": {"landing_base_type": "pc"},                       # landing cohort (old alias)
        "pc__clbbbbbbbb__r8cccccccc": {"param_base_type": "pc__clbbbbbbbb", "landing_base_type": "pc"},
        "pc__cldddddddd__r8eeeeeeee": {"param_base_type": "pc__cldddddddd"},  # chain through a missing cohort: no row
        "hg__r8ffffffff": {"param_base_type": "hg__clgggggggg"},
        "hg__clgggggggg": {"landing_base_type": "pc"},                       # chain through a plan-type cohort
        "other": {},
    }
    T = plan_cell_types(doc, pts)
    assert T["pc_v3__r8aaaaaaaa"] is doc["pc_v3"]
    assert T["pc__clbbbbbbbb"] is doc["pc"]
    assert T["pc__clbbbbbbbb__r8cccccccc"] is doc["pc"]
    assert T["hg__r8ffffffff"] is doc["pc"]
    assert "pc__cldddddddd__r8eeeeeeee" not in T and "other" not in T and "gone" not in T


def test_plan_cell_types_without_clones_is_the_file():
    from bind_plancells import plan_cell_types
    doc = {"a": {"cells": {}}, "b": {"cells": {}}}
    assert plan_cell_types(doc, {"a": {}}) is doc


def test_plan_cell_types_cycle_terminates():
    from bind_plancells import plan_cell_types
    pts = {"x": {"param_base_type": "y"}, "y": {"param_base_type": "x"}}
    doc = {"z": {}}
    assert plan_cell_types(doc, pts) is doc


def _guard_cells(T):
    """a PlanCells over a two-partition plan: pc_a (base pc_v3), pc_b (R8 clone of pc_v3, param_base_type only)"""
    doc = {"pc_v3": {"cells": {"u_efault": {"module": "ot_dp_efault",
                                            "conns": {"fault": [{"bus": "o_efault"}], "eq": [{"bus": "i_x"}]}}},
                     "bus_drivers": [{"bus": "o_id", "drivers": [{"net": "clk"}]}]}}
    buses = [{"name": "o_efault", "dir": "out", "width": 1}, {"name": "o_id", "dir": "out", "width": 1},
             {"name": "o_data", "dir": "out", "width": 8}, {"name": "i_x", "dir": "in", "width": 1}]
    pts = {"pc_v3": {"buses": buses}, "pc_v3__r8aaaaaaaa": {"buses": buses, "param_base_type": "pc_v3"}}
    binder = SimpleNamespace(plan={"partition_types": pts, "partitions": [{"name": "pc_a", "type": "pc_v3"},
                                                                          {"name": "pc_b", "type": "pc_v3__r8aaaaaaaa"}]},
                             parts={"pc_a": {"type": "pc_v3"}, "pc_b": {"type": "pc_v3__r8aaaaaaaa"}}, errors=[])
    cells = PlanCells.__new__(PlanCells)
    cells.B, cells.doc = binder, {"types": doc}
    cells.T = T(doc, pts)
    cells.ptype0 = {p["name"]: p["type"] for p in binder.plan["partitions"]}
    cells.bus_dir = {tn: {b["name"]: b["dir"] for b in t["buses"]} for tn, t in pts.items()}
    cells.iface = {"ot_dp_efault": SimpleNamespace(ports={"fault": ("output", None), "eq": ("input", None)})}
    cells.busdrv = {tn: {b: {0: None} for b in ("o_efault", "o_id")} for tn in cells.T}
    return cells


def test_r8_clone_plan_cell_buses_are_reserved():
    """fails on the pre-fix bind (KV-R8-LANELOSS): the clone partition pc_b had no plan cells, its buses unreserved"""
    from bind_plancells import plan_cell_types
    cells = _guard_cells(plan_cell_types)
    assert {("pc_b", "o_efault"), ("pc_b", "o_id"), ("pc_a", "o_efault")} <= cells.reserved_buses()


def test_plan_cell_lane_with_zero_bits_is_a_bind_error():
    """the guard: a lane whose source bus plan cells drive (via the clone lineage) and that got 0 bits is an ERROR,
    whatever lost the cells; a lane on an as-built bus or an IN-port reference is not flagged"""
    prefix = lambda doc, pts: {tn: r for tn, r in doc.items() if tn in pts}      # the pre-fix alias (no R8 clones)
    cells = _guard_cells(prefix)
    unused = [{"id": "L495", "src": "pc_b", "oname": "o_efault"}, {"id": "L496", "src": "pc_b", "oname": "o_id"},
              {"id": "L9", "src": "pc_b", "oname": "o_data"}, {"id": "L8", "src": "pc_a", "oname": "o_data"}]
    errs = cells.empty_lane_errors(unused)
    assert [e.split()[1] for e in errs] == ["L495:", "L496:"]
    assert all(e.startswith("PLAN_CELL_LANE_EMPTY") and "pc_v3" in e for e in errs)
    assert cells.empty_lane_errors([{"id": "L7", "src": "pc_a", "oname": "i_x"}]) == []


def _icpt_cells(rows, conns=None):
    """PV-ELASTIC 12-06: a PlanCells with one front cell and intercepts[] rows, no binder run"""
    from collections import defaultdict
    binder = SimpleNamespace(plan={"partition_types": {"pv": {}}}, types={"pv": {}}, wavefront_plan=lambda: None, errors=[])
    cells = PlanCells.__new__(PlanCells)
    cells.B = binder
    cells.ptype0 = {"pv_N_7": "pv"}
    cells.T = {"pv": {"cells": {"el0": {"module": "front", "params": {}, "conns": dict({"clk": [{"net": "clk"}]}, **(conns or {}))}},
                      "intercepts": rows}}
    w = {"clk": 1, "pv2": 256, "o_pv2": 256, "bank_fault": 1, "sf": 1, "pvt2": 4}
    cells.iface = {"front": SimpleNamespace(ports={"clk": ("input", None), "pv2": ("input", None), "pvt2": ("input", None),
                                                   "bank_fault": ("input", None), "o_pv2": ("output", None), "sf": ("output", None)})}
    cells.width = lambda m, port, params: w.get(port)
    cells.busdrv, cells.celldrv, cells.efs_cfg = {}, {"pv": {}}, None
    cells.stats = defaultdict(int)
    cells.icpt, cells.icpt_used = cells._intercept_tables(), defaultdict(set)
    return cells, binder


def test_intercept_input_and_output_pin_of_a_hard_core():
    rows = [{"inst": "pvg1_p0", "port": "s0__pv2", "cell": "el0", "in": "pv2", "out": "o_pv2"},
            {"inst": "pvg1_p0", "port": "s0__fault", "cell": "el0", "in": "bank_fault", "out": "sf"}]
    cells, binder = _icpt_cells(rows)
    decl, body = [], []
    cells.emit("pv_N_7", "pv", {}, {}, {}, {}, decl, body, [])
    cell = body[-1]
    assert ".pv2(ic_el0__pv2)" in cell and ".bank_fault(ic_el0__bank_fault)" in cell and ".o_pv2(pc_el0__o_pv2)" in cell
    assert any(d.startswith("    wire [255:0] ic_el0__pv2;") for d in decl)
    assert "PLAN_CELL_REF" in binder.errors[0] and "pvt2" in binder.errors[0] and len(binder.errors) == 1   # an input nobody drives stays an error
    binder.errors.clear()
    assert cells.intercept("pv_N_7", ("pvg1.p0", "pvg1_p0"), "s0__pv2", "input", "{a, b}", 256, body) == "pc_el0__o_pv2"
    assert body[-1].startswith("    assign ic_el0__pv2 = {a, b};")
    assert cells.intercept("pv_N_7", ("pvg1_p0",), "s0__fault", "output", "w_pvg1_p0_s0_fault", 1, body) == "ic_el0__bank_fault"
    assert body[-1].startswith("    assign w_pvg1_p0_s0_fault = pc_el0__sf;")
    assert cells.intercept("pv_N_7", ("pvg1_p0",), "s0__pe2", "input", "x", 32, body) == "x"      # not intercepted: as built
    assert cells.intercept("hub_C", ("pvg1_p0",), "s0__pv2", "input", "x", 256, body) == "x"      # other partition: as built
    cells.intercept_check("pv_N_7")
    assert binder.errors == [] and cells.stats["intercepts"] == 2


def test_intercept_fails_closed():
    row = {"inst": "pvg1_p0", "port": "s0__pv2", "cell": "el0", "in": "pv2", "out": "o_pv2"}
    cells, binder = _icpt_cells([row])
    assert cells.intercept("pv_N_7", ("pvg1_p0",), "s0__pv2", "input", "x", 128, []) == "x"       # width mismatch: pin stays as built
    assert "widths" in binder.errors[-1]
    cells, binder = _icpt_cells([row])
    cells.intercept_check("pv_N_7")                                                                # leaf pin never met
    assert "not found in the partition" in binder.errors[-1]
    for rows, conns, why in (([row, dict(row)], None, "intercepted twice"), ([dict(row, cell="nope")], None, "unknown plan cell"),
                             ([row], {"pv2": [{"bus": "i_x", "bits": [0, 255]}]}, "has conns and an intercept"),
                             ([dict(row, **{"in": "o_pv2"})], None, None)):
        cells, binder = _icpt_cells(rows, conns)
        if why is None:
            cells.intercept("pv_N_7", ("pvg1_p0",), "s0__pv2", "input", "x", 256, [])
            why = "must be an input"
        assert any(why in e for e in binder.errors), (why, binder.errors)


def test_no_intercepts_key_is_inert():
    cells, binder = _icpt_cells([])
    del cells.T["pv"]["intercepts"]
    cells.icpt = cells._intercept_tables()
    assert cells.icpt == {} and cells.intercept("pv_N_7", ("a",), "p", "input", "x", 1, []) == "x"
    cells.intercept_check("pv_N_7")
    assert binder.errors == []


def _rider_bind(tmp_path, mode):
    import json
    from shutil import copytree
    from test_bind import EX, run

    base = tmp_path / "src"
    copytree(EX, base)
    plan_file = base / "die_plan_lanes.json"
    plan = json.loads(plan_file.read_text())
    plan["asbuilt"]["plan_cells"] = "riders.json"
    replacement = (base / "leaves.sv").read_text()
    replacement += """
module lf_b_valid(input wire clk, input wire [7:0] i, input wire [3:0] id,
                  output reg [7:0] o, output reg flt, output reg valid);
    always @(posedge clk) begin o <= i ^ {id, id}; flt <= &i; valid <= |i; end
endmodule
module front(input wire [7:0] data, input wire tag, output wire [7:0] y);
    assign y = data ^ {8{tag}};
endmodule
"""
    if mode == "partial":
        replacement = replacement.replace("input wire tag", "input wire [1:0] tag")
    if mode.startswith("pv_"):
        replacement += """
module lf_b_pv(input wire clk, input wire [7:0] i, input wire [3:0] id,
               output reg [7:0] o, output reg flt, output reg [1:0] valid);
    always @(posedge clk) begin o <= i ^ {id, id}; flt <= &i; valid <= {&i, |i}; end
endmodule
module qkd_pv_el_front(input wire [7:0] data, input wire [1:0] pvt2, pet2,
                       input wire bank_fault, output wire [7:0] y, output wire sf);
    assign y = data ^ {4{pvt2 ^ pet2}};
    assign sf = bank_fault;
endmodule
"""
        from shutil import copyfile

        tagjoin = "qkd_pv_el_tagjoin.sv"
        rtl = Path(__file__).resolve().parents[2] / "rtl/qwen_sys/kv_pv_elastic_20261206"
        copyfile(rtl / tagjoin, base / tagjoin)
        plan["asbuilt"]["rtl_roots"].append(tagjoin)
    (base / "leaves.sv").write_text(replacement)
    plan["asbuilt"]["substitute_inst"] = [{"inst": r"p[01]\.u_b", "module": "lf_b_pv" if mode.startswith("pv_") else "lf_b_valid"}]
    if mode == "on":
        plan["ports"] = [p for p in plan["ports"] if p["id"] != "a0s__0"]
        plan["lanes"] = [l for l in plan["lanes"] if l["id"] != "a0s"]
        next(p for p in plan["ports"] if p["id"] == "a1s__0")["width"] = 16
        for tn, name in (("ta", "ys_o"), ("ts", "d1_i")):
            next(b for b in plan["partition_types"][tn]["buses"] if b["name"] == name)["width"] = 16
    if mode.startswith("split") or mode == "pv_split":
        from copy import deepcopy

        hop = next(p for p in plan["ports"] if p["id"] == "a0s__0")
        hop["width"] = 4
        extra = deepcopy(hop)
        extra["id"] = "a0s_copy__0"
        extra["src"]["bus"] = "ys_copy_o"
        extra["dst"]["bus"] = "d0_copy_i"
        plan["ports"].append(extra)
        plan["lanes"].append({"id": "a0s_copy", "ports": [extra["id"]]})
        plan["latency"]["lanes"]["a0s_copy"] = {
            "cycles": 3 if mode == "split_unequal" else 2, "stations": 0, "boundary": 2}
        for tn, old, new in (("ta", "ys_o", "ys_copy_o"), ("ts", "d0_i", "d0_copy_i")):
            buses = plan["partition_types"][tn]["buses"]
            bus = next(b for b in buses if b["name"] == old)
            bus["width"] = 4
            buses.append(dict(bus, name=new))
    if mode == "descriptor":
        die = base / "die.v"
        die.write_text(die.read_text().replace(".d0(y0)", ".d0({y0_r1[7:4], y0[3:0]})"))
    row = {"cells": {}}
    if mode != "off":
        row["cells"]["front0"] = {"module": "front"}
        row["intercepts"] = [{"inst": "core", "port": "d0", "cell": "front0", "in": "data", "out": "y"}]
        if mode == "empty":
            row["riders"] = []
        elif mode != "absent":
            data_bits = [0, 7]
            if mode == "path":
                die = base / "die.v"
                die.write_text(die.read_text().replace(".d0(y0)", ".d0({y0[7:4], y1[3:0]})"))
            row["riders"] = [{"data": {"inst": "core", "port": "d0", "bits": data_bits},
                              "source": {"port": "missing" if mode == "reference" else "valid",
                                         "bits": [0, 1] if mode == "width" else [0, 0]},
                              "sink": {"cell": "front0", "port": "tag", "bits": [0, 0]}}]
        if mode in ("split_equal", "split_unequal"):
            rider = row["riders"][0]
            rider["split"] = True
            rider["source"] = {"port": "valid", "group_width": 8}
        plan["partition_types"]["ts"]["relay_depth"] = [
            {"inst": "core", "port": "d0", "side": "sink", "D": 2}]
    if mode.startswith("pv_"):
        from copy import deepcopy

        row["cells"]["front0"]["module"] = "qkd_pv_el_front"
        row["intercepts"].append({"inst": "core", "port": "flt", "cell": "front0",
                                  "in": "bank_fault", "out": "sf"})
        rider = row["riders"][0]
        rider["source"] = {"port": "valid", "group_width": 8}
        rider["sink"] = {"cell": "front0", "port": "pvt2", "bits": [0, 1]}
        if mode != "pv_default":
            rider["split"] = mode != "pv_off"
        etag = deepcopy(rider)
        etag["sink"]["port"] = "pet2"
        row["riders"].append(etag)
    (base / "riders.json").write_text(json.dumps({"types": {"ts": row}}))
    plan_file.write_text(json.dumps(plan))
    out = tmp_path / "out"
    rc = run(plan_file, out, "elab", "bind")
    return out, rc


def test_rider_crosses_feedthrough_and_relay_to_intercept(tmp_path):
    import json
    import pytest
    from test_bind import HAVE_YOSYS

    if not HAVE_YOSYS:
        pytest.skip("no Yosys or docker")
    out, rc = _rider_bind(tmp_path, "on")
    rep = json.loads((out / "bind_report.json").read_text())
    assert rc == 0 and rep["n_errors"] == 0, rep["errors"]
    ft = (out / "rtl/bt_tf.sv").read_text()
    assert "input  wire [9:0] y_i" in ft and "ot_dp_st #(.W(9))" in ft
    source = "\n".join(f.read_text() for f in (out / "rtl").glob("bt_ta*.sv"))
    assert ".valid(" in source
    target = (out / "rtl/bt_ts.sv").read_text()
    assert ".tag(rider_core_d0_0)" in target and ".d0(pc_front0__y)" in target
    assert target.count("ot_dp_dly #(.W(9), .D(1))") == 2
    lanes = json.loads((out / "bind_latency.json").read_text())["buses"]
    lane = next(x for x in lanes if x["lane"] == "a0y")
    assert lane["width"] == 9 and lane["bound_stages"] == 3


def test_rider_uses_bound_depth_when_asbuilt_descriptors_differ(tmp_path):
    import json
    import pytest
    from test_bind import HAVE_YOSYS

    if not HAVE_YOSYS:
        pytest.skip("no Yosys or docker")
    out, rc = _rider_bind(tmp_path, "descriptor")
    report = json.loads((out / "bind_report.json").read_text())
    assert rc == 0 and report["n_errors"] == 0, report["errors"]
    lanes = json.loads((out / "bind_latency.json").read_text())["buses"]
    lane = next(x for x in lanes if x["lane"] == "a0s")
    assert lane["asbuilt_stages"] == [0, 1]
    assert ".tag(rider_core_d0_0)" in (out / "rtl/bt_ts.sv").read_text()


def test_split_rider_carries_both_copies_and_ands_them(tmp_path):
    import json
    import pytest
    from test_bind import HAVE_YOSYS

    if not HAVE_YOSYS:
        pytest.skip("no Yosys or docker")
    out, rc = _rider_bind(tmp_path, "split_equal")
    report = json.loads((out / "bind_report.json").read_text())
    assert rc == 0 and report["n_errors"] == 0, report["errors"]
    lanes = json.loads((out / "bind_latency.json").read_text())["buses"]
    assert {x["lane"]: x["rider_bits"] for x in lanes if "rider_bits" in x} == {
        "a0s": 1, "a0s_copy": 1}
    target = (out / "rtl/bt_ts.sv").read_text()
    assert "{d0_copy_i_q[4]" in target or ", d0_copy_i_q[4]" in target
    assert "{d0_i_q[4]" in target or ", d0_i_q[4]" in target
    assert ".tag(rider_core_d0_0 & rider_core_d0_1)" in target


def test_split_rider_unequal_depth_is_hard_with_latency_advisory(tmp_path, monkeypatch):
    import json
    import pytest
    from test_bind import HAVE_YOSYS

    if not HAVE_YOSYS:
        pytest.skip("no Yosys or docker")
    monkeypatch.delenv("OT_LATENCY_STRICT", raising=False)
    out, rc = _rider_bind(tmp_path, "split_unequal")
    report = json.loads((out / "bind_report.json").read_text())
    assert rc != 0
    assert any(e.startswith("PLAN_RIDER_SPLIT_DEPTH ") and "[4, 5]" in e
               for e in report["errors"]), report["errors"]


def test_rider_errors_are_named(tmp_path):
    import json
    import pytest
    from test_bind import HAVE_YOSYS

    if not HAVE_YOSYS:
        pytest.skip("no Yosys or docker")
    for mode, kind in (("reference", "REF"), ("width", "WIDTH"), ("partial", "WIDTH"), ("path", "PATH"),
                       ("split_off", "PATH")):
        out, rc = _rider_bind(tmp_path / mode, mode)
        assert rc != 0
        errs = json.loads((out / "bind_report.json").read_text())["errors"]
        assert any(e.startswith(f"PLAN_RIDER_{kind} ") for e in errs), errs
        if mode == "partial":
            assert any(e.startswith("PLAN_CELL_REF ") and "front0.tag" in e for e in errs), errs


def test_absent_and_empty_riders_bind_identically(tmp_path):
    import pytest
    from test_bind import HAVE_YOSYS

    if not HAVE_YOSYS:
        pytest.skip("no Yosys or docker")
    a, _ = _rider_bind(tmp_path / "one", "absent")
    b, _ = _rider_bind(tmp_path / "two", "empty")
    assert {f.name: f.read_bytes() for f in (a / "rtl").glob("*.sv")} == {
        f.name: f.read_bytes() for f in (b / "rtl").glob("*.sv")}
    assert (a / "bind_latency.json").read_bytes() == (b / "bind_latency.json").read_bytes()


def test_pv_split_riders_join_valid_pairs_and_combine_faults(tmp_path):
    import json
    import pytest
    from test_bind import HAVE_YOSYS

    if not HAVE_YOSYS:
        pytest.skip("no Yosys or docker")
    out, rc = _rider_bind(tmp_path, "pv_split")
    report = json.loads((out / "bind_report.json").read_text())
    assert rc == 0 and report["n_errors"] == 0, report["errors"]
    target = (out / "rtl/bt_ts.sv").read_text()
    assert target.count("qkd_pv_el_tagjoin #(.N(2))") == 2
    for port, tags in (("pvt2", "{rider_core_d0_3, rider_core_d0_2, rider_core_d0_1, rider_core_d0_0}"),
                       ("pet2", "{rider_core_d0_7, rider_core_d0_6, rider_core_d0_5, rider_core_d0_4}")):
        stem = f"rider_join_front0_{port}_0"
        assert f"u_{stem} (.tags({tags}), .tag({stem}_tag), .bad({stem}_bad))" in target
        assert f".{port}({stem}_tag[1:0])" in target
    assert ".bank_fault(ic_front0__bank_fault | rider_join_front0_pet2_0_bad | rider_join_front0_pvt2_0_bad)" in target
    assert "assign ic_front0__bank_fault =" in target
    assert ".flt(pc_front0__sf)" in target
    assert any(Path(f).name == "qkd_pv_el_tagjoin.sv" for f in report["extra_lib"])
    assert "qkd_pv_el_tagjoin.sv" in (out / "bind.f").read_text()
    receipt = json.loads((out / "native_topology.d/ts.json").read_text())
    assert any(Path(f).name == "qkd_pv_el_tagjoin.sv" for f in receipt["bind_f"])


def test_pv_front_without_split_pieces_binds_identically(tmp_path):
    import pytest
    from test_bind import HAVE_YOSYS

    if not HAVE_YOSYS:
        pytest.skip("no Yosys or docker")
    default, default_rc = _rider_bind(tmp_path / "default", "pv_default")
    off, off_rc = _rider_bind(tmp_path / "off", "pv_off")
    opted_in, opted_in_rc = _rider_bind(tmp_path / "opted-in", "pv_single")
    assert (default_rc, off_rc, opted_in_rc) == (0, 0, 0)
    rtl = {f.name: f.read_bytes() for f in (default / "rtl").glob("*.sv")}
    for out in (off, opted_in):
        assert rtl == {f.name: f.read_bytes() for f in (out / "rtl").glob("*.sv")}
        assert (default / "bind_latency.json").read_bytes() == (out / "bind_latency.json").read_bytes()
        assert "qkd_pv_el_tagjoin.sv" not in (out / "bind.f").read_text()
    assert b".bank_fault(ic_front0__bank_fault)" in rtl["bt_ts.sv"]
