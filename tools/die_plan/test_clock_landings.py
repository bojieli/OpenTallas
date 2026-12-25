import copy
import pytest
from clock_landings import Landings, LandingError, requirements


def vehicle():
    def pin(name, direction):
        return dict(name=name, dir=direction, width=1, face="E", window_um=[1, 2], layers=["M8"])
    p = dict(partitions=[dict(name="a", type="A", origin_um=[0, 0]),
                         dict(name="b", type="B", origin_um=[10, 0])],
             partition_types={"A": dict(module="a_mod", outline_um=[10, 10], buses=[pin("fclk_out_x", "out")]),
                              "B": dict(module="b_mod", outline_um=[10, 10], buses=[pin("y", "in"), pin("fclk_in_y", "in"),
                                  pin("landing_ready_y", "out"), pin("landing_fault_y", "out")])},
             ports=[dict(id="P", width=4, kind="data", src=dict(part="a", bus="x"), dst=dict(part="b", bus="y"))])
    t = dict(regions=[dict(tag="r0", box_um=[0, 0, 10, 10]), dict(tag="r1", box_um=[10, 0, 20, 10])],
             ports=[dict(port="P", width=4, src="a", dst="b", src_region="r0", dst_region="r1", lane="L")])
    return p, t


def test_real_receiver_and_forwarded_clock_are_emitted():
    p, t = vehicle(); c = Landings(p, t)
    a = "module a_mod (\n input wire clk,\n output wire [4:0] x\n);\n assign x = 0;\nendmodule\n"
    b = "module b_mod (\n input wire clk,\n input wire [4:0] y // whole bundle\n);\n wire rst_n, rst_n_t0, rr_parent, run;\n ot_dp_rgate u_rrl_0 (.clk(clk), .d(rr_parent), .run(run), .q(rst_n_t0));\n wire [4:0] y_q;\n assign y_q = y;\nendmodule\n"
    aa = c.type_rtl("A", a); bb = c.type_rtl("B", b)
    assert "assign fclk_out_x = clk;" in aa
    assert "ot_dp_clk_landing #(.W(5)) u_cland_y" in bb
    assert ".d(y), .q(cland_y)" in bb
    assert "assign y_q = cland_y;" in bb
    assert "input wire [4:0] y," in bb
    assert ".rst_n(cland_reset_y)" in bb
    assert "ot_dp_rrelay u_cland_rst_y (.clk(clk), .d(rr_parent), .q(cland_reset_y))" in bb
    top = "module die_bound_top (rst_n, clk_core);\n input wire rst_n;\n input wire clk_core;\n    a_mod a (\n        .clk(clk_core)\n    );\n    b_mod b (\n        .clk(clk_core)\n    );\nendmodule\n"
    tt = c.top_rtl(top)
    assert ".fclk_in_y(clock_landing_fwd_a__x)" in tt
    assert ".fclk_out_x(clock_landing_fwd_a__x)" in tt
    assert ".clk(clk_region_r1)" in tt
    assert ".landing_fault_y(clock_landing_fault[0])" in tt
    assert c.manifest()["implemented"] is True
    assert c.manifest()["physical_qualified"] is False
    assert c.manifest()["lane_added_cycles"] == {"L": 3}


def test_missing_physical_pin_rejects_metadata_only_landing():
    p, t = vehicle(); p["partition_types"]["B"]["buses"].pop()
    with pytest.raises(LandingError, match="declare placed scalar out pin landing_fault_y"):
        Landings(p, t)


def test_repeated_type_with_different_masks_requires_explicit_split():
    p, t = vehicle(); p["partitions"].append(dict(name="b2", type="B", origin_um=[10, 0]))
    with pytest.raises(LandingError, match="TYPE_SPLIT"):
        Landings(p, t)
    r = requirements(p, t)
    assert r["type_count_after"] == 3
    assert len(r["split_types"]["B"]) == 2


def test_stale_width_or_region_cannot_emit():
    p, t = vehicle(); t["ports"][0]["width"] = 5
    with pytest.raises(LandingError, match="stale"):
        Landings(p, t)
    p, t = vehicle(); t["ports"][0]["dst_region"] = "r2"
    with pytest.raises(LandingError, match="region conflict"):
        Landings(p, t)


def test_inventory_does_not_claim_hardware_or_physical_pass():
    p, t = vehicle(); c = Landings(p, t)
    assert c.manifest()["implemented"] is False
    r = requirements(p, t)
    assert r["required_new_scalar_pins"] == 4
    assert r["added_live_data_storage_flops"] == 25


def test_registered_monitor_replaces_long_die_status_vectors():
    p,t=vehicle()
    def pin(n,d):return dict(name=n,dir=d,width=1,face="E",window_um=[1,2],layers=["M4"])
    for ty in p["partition_types"].values():
        ty["buses"] += [pin("cland_up_ready","out"),pin("cland_up_fault","out")]
    p["partition_types"]["A"]["buses"] += [pin("cland_dn_ready_0","in"),pin("cland_dn_fault_0","in"),pin("fclk_in_cland_dn_0","in")]
    p["partition_types"]["B"]["buses"].append(pin("fclk_out_cland_up","out"))
    tree=dict(root=[1,1],n_clock_taps=1,relays=[dict(q="rst_n_t0",d="rst_root_n",xy=[2,1])])
    t["collector"]=dict(root="a",parts={"a":dict(parent=None,active=True),"b":dict(parent="a",active=True)},
        edges=[dict(src="b",dst="a",dst_index=0,seam=True)],types={
            "A":dict(mask=dict(active=True,up_seam=False),tree=tree,local_sources=[],children=[
                dict(index=0,tap=0,seam=True,ready="cland_dn_ready_0",fault="cland_dn_fault_0",xy_um=[2,1])]),
            "B":dict(mask=dict(active=True,up_seam=True),tree=tree,children=[],local_sources=[
                dict(name="y",tap=0,ready="landing_ready_y",fault="landing_fault_y",xy_um=[10,1.5])])})
    c=Landings(p,t)
    a="module a_mod (\n input wire clk,\n output wire [4:0] x\n);\n wire rst_root_n; wire rr_t0;\n assign x=0;\nendmodule\n"
    b="module b_mod (\n input wire clk,\n input wire [4:0] y\n);\n wire rst_root_n, rst_n_t0;\n ot_dp_rgate u_rrl_0 (.clk(clk),.d(rst_root_n),.run(run),.q(rst_n_t0));\n wire [4:0] y_q; assign y_q=y;\nendmodule\n"
    aa=c.type_rtl("A",a);bb=c.type_rtl("B",b)
    assert "ot_dp_clk_landing #(.W(2)) u_cland_monitor_0" in aa
    # QC-SEAMS 12-05: opt-in falling-edge monitor write; "rise" / type scope keep the monitor ring text
    for rh, wneg in ((dict(monitor_write_edge="fall"), True), (dict(monitor_write_edge="rise"), False),
                     (dict(monitor_write_edge="fall", monitor_edge_types=["B"]), False)):
        p["clock"] = dict(p.get("clock") or {}, ring_hold=dict(sender_ps=-85, **rh))
        got = Landings(p, t).type_rtl("A", a)
        assert ("ot_dp_clk_landing #(.W(2), .WNEG(1)) u_cland_monitor_0" in got) == wneg
        assert ("ot_dp_clk_landing #(.W(2)) u_cland_monitor_0" in got) == (not wneg)
    p["clock"].pop("ring_hold")
    assert Landings(p, t).type_rtl("A", a) == aa
    # A terminal START-gated tap has no rr_t0 copy until a boot monitor needs it.
    terminal=a.replace("wire rr_t0;", "wire rst_n_t0;\n ot_dp_rgate u_rrl_0 (.clk(clk),.d(rst_root_n),.run(run),.q(rst_n_t0));")
    terminal_out=Landings(p,t).type_rtl("A",terminal)
    assert terminal_out.count("wire cland_reset_rst_n_t0;")==1
    assert terminal_out.count("ot_dp_rrelay u_cland_reset_rst_n_t0")==1
    assert ".rst_n(cland_reset_rst_n_t0)" in terminal_out
    boot=a.replace("wire rr_t0;", "wire rst_n_t0;\n ot_dp_rrelay u_rrl_0 (.clk(clk),.d(rst_root_n),.q(rst_n_t0));")
    boot_out=Landings(p,t).type_rtl("A",boot)
    assert "cland_reset_rst_n_t0" not in boot_out
    assert ".rst_n(rst_n_t0)" in boot_out
    assert "ot_dp_landing_collect" in aa
    assert "output wire landing_fault_y" not in bb
    assert "wire landing_ready_y, landing_fault_y;" in bb
    top="module die_bound_top (rst_n, clk_core);\n    a_mod a (\n        .clk(clk_core)\n    );\n    b_mod b (\n        .clk(clk_core)\n    );\nendmodule\n"
    out=c.top_rtl(top)
    assert "output wire clock_landing_ready;" in out
    assert "output wire [0:0] clock_landing_ready;" not in out
    assert ".cland_dn_ready_0(cland_ready_b)" in out
    assert ".cland_up_ready(clock_landing_ready)" in out
    renamed=top.replace("a_mod a (","a_mod__A a (").replace("b_mod b (","b_mod__B b (")
    assert ".cland_dn_ready_0(cland_ready_b)" in c.top_rtl(renamed,{"A":"a_mod__A","B":"b_mod__B"})
    with pytest.raises(LandingError):c.top_rtl(renamed,{"A":"a_mod__A"})


def test_actual_observer_port_transform():
    from clock_landings import gate_observer, LandingError
    spec=dict(module="qfd_sys_face_lctx3_wrapped",instance_suffix="u_sys_face",fault_port="obs_fault",ready_port="seq_cfg_image_ready")
    text="    qfd_sys_face_lctx3_wrapped native_u_sys_face (\n        .obs_fault((a | b)),\n        .seq_cfg_image_ready(c[0])\n    );\n"
    out=gate_observer(text,spec)
    assert ".obs_fault((((a | b)) | cland_up_fault))" in out
    assert ".seq_cfg_image_ready(((c[0]) & cland_up_ready))" in out
    with pytest.raises(LandingError):gate_observer(text.replace(".obs_fault", ".wrong"),spec)


def test_native_observer_uses_exact_emitted_identity(monkeypatch):
    import sys
    from types import SimpleNamespace as N
    from clock_landings import LandingError
    monkeypatch.setitem(sys.modules,'bind',N(short_id=lambda s,n:s))
    c=Landings.__new__(Landings)
    c.collector=dict(observer=dict(part='glue',module='qfd_sys_face_lctx3_wrapped',instance_suffix='u_sys_face',fault_port='obs_fault',ready_port='seq_cfg_image_ready'))
    leaf=N(path='sys_face',module='qfd_sys_face_lctx3_wrapped',ports=dict(obs_fault=[1],seq_cfg_image_ready=[2]))
    b=N(members=dict(glue=[0]),F=N(cells=[leaf]),G=N(dirs=[dict(obs_fault='input',seq_cfg_image_ready='input')]),rel_of=lambda ci:'sys_face')
    c.validate_observer(b)
    assert c.observer_source['path']=='sys_face'
    assert c.observer_source['emitted_instance']=='u_sys_face'
    b.rel_of=lambda ci:'wrong_face'
    with pytest.raises(LandingError):c.validate_observer(b)


def dataflow_vehicle(observer_open=False):
    """a -> b data crossing, b -> a return crossing; a is the observer (glue), b's tree bus is z."""
    def pin(n, d):
        return dict(name=n, dir=d, width=1, face="E", window_um=[1, 2], layers=["M4"])
    p, t = vehicle()
    p["partition_types"]["A"]["buses"] = [pin("fclk_out_x", "out"), pin("cland_up_ready_x", "out"), pin("cland_up_fault_x", "out"),
                                          pin("w", "in"), pin("fclk_in_w", "in"), pin("cland_dn_ready_w", "in"), pin("cland_dn_fault_w", "in")]
    p["partition_types"]["B"]["buses"] = [pin("y", "in"), pin("fclk_in_y", "in"), pin("cland_dn_ready_y", "in"), pin("cland_dn_fault_y", "in"),
                                          pin("fclk_out_z", "out"), pin("cland_up_ready_z", "out"), pin("cland_up_fault_z", "out")]
    p["ports"].append(dict(id="Q", width=3, kind="data", src=dict(part="b", bus="z"), dst=dict(part="a", bus="w")))
    t["ports"].append(dict(port="Q", width=3, src="b", dst="a", src_region="r1", dst_region="r0", lane="M"))
    obs = dict(part="a", module="OPEN" if observer_open else "obs_mod", instance_suffix="u_obs", fault_port="f_in", ready_port="r_in")
    t["collector"] = dict(root="a", monitor="dataflow", observer=obs,
        parts={"a": dict(parent=None, active=True), "b": dict(parent="a", active=True)},
        types={"A": dict(mask=dict(inputs=["w"], outputs=["x"], active=True, observer=True, monitor="dataflow", tree_bus=None),
                         tree=None, local_registered_depth=1, collector_root_xy=[5, 5], children=[], local_sources=[]),
               "B": dict(mask=dict(inputs=["y"], outputs=["z"], active=True, observer=False, monitor="dataflow", tree_bus="z"),
                         tree=None, local_registered_depth=3, collector_root_xy=[10, 1.5], children=[], local_sources=[])},
        edges=[], tree_bus={"A": None, "B": "z"})
    a = ("module a_mod (\n input wire clk,\n input wire [3:0] w,\n output wire [4:0] x\n);\n wire rst_n, rst_n_t0, rr_parent, run;\n"
         " ot_dp_rgate u_rrl_0 (.clk(clk), .d(rr_parent), .run(run), .q(rst_n_t0));\n assign x = {1'b0, w};\n"
         "    obs_mod native_u_obs (\n        .f_in(1'b0),\n        .r_in(run)\n    );\nendmodule\n")
    b = ("module b_mod (\n input wire clk,\n input wire [4:0] y,\n output wire [3:0] z\n);\n wire rst_n, rst_n_t0, rr_parent, run;\n"
         " ot_dp_rgate u_rrl_0 (.clk(clk), .d(rr_parent), .run(run), .q(rst_n_t0));\n assign z = y[3:0];\nendmodule\n")
    return p, t, a, b


def test_dataflow_monitor_rides_the_data_ring():
    p, t, a, b = dataflow_vehicle(); c = Landings(p, t)
    bb = c.type_rtl("B", b)
    # ring W+2 = data+epoch (5) + {fault, ready}
    assert "ot_dp_clk_landing #(.W(7)) u_cland_y (" in bb
    assert ".d({cland_dn_fault_y, cland_dn_ready_y, y}), .q(cland_ring_y)" in bb
    assert "assign cland_y = cland_ring_y[4:0];" in bb
    assert "assign z = cland_y[3:0];" in bb
    assert "wire cland_ok_y = cland_ring_y[5] && landing_ready_y && !landing_fault_y;" in bb
    assert "wire cland_bad_y = landing_fault_y || (landing_ready_y && cland_ring_y[6]);" in bb
    # depth 3 on the tree bus: two shared stages + the dedicated output register
    assert "ot_dp_landing_collect #(.N(1)) u_cland_agg_1" in bb
    assert ".ready_i({cland_ok_y})" in bb
    assert "u_cland_agg_2" in bb and "u_cland_agg_3" not in bb
    assert ".ready_i({cland_agg_r2}),\n        .fault_i({cland_agg_f2}), .ready_o(cland_up_ready_z), .fault_o(cland_up_fault_z)" in bb
    assert "output wire cland_up_ready_z" in bb and "input wire cland_dn_ready_y" in bb
    assert "output wire landing_ready_y" not in bb
    m = c.reset_placements["B"]["monitor"]
    assert m["depth"] == 3 and m["outputs"] == [dict(bus="z", carries="aggregate", registered_depth=3)]
    assert m["data_cycles_added"] == 0


def test_dataflow_observer_gets_registered_aggregate_and_local_outputs():
    p, t, a, b = dataflow_vehicle(); c = Landings(p, t)
    aa = c.type_rtl("A", a)
    # x is not a tree bus: it carries the LOCAL status through its own dedicated register
    assert ".ready_i({landing_ready_w}),\n        .fault_i({landing_fault_w}), .ready_o(cland_up_ready_x)" in aa
    assert ".ready_i({cland_ok_w}),\n        .fault_i({cland_bad_w}), .ready_o(cland_up_ready), .fault_o(cland_up_fault)" in aa
    assert ".f_in(((1'b0) | cland_up_fault))" in aa
    assert ".r_in(((run) & cland_up_ready))" in aa
    assert "output wire cland_up_ready," not in aa


def test_local_status_depth_relays_only_the_local_status_output():
    """DIE-HEAD-36 (OWNER (A) 10-29): a long source-band -> local-status-pin path gets local_status_depth-1 status
    relays before its dedicated output register; the aggregate/observer path and the data ring are unchanged."""
    p, t, a, b = dataflow_vehicle()
    base = Landings(p, t).type_rtl("A", a)
    t["collector"]["types"]["A"]["local_status_depth"] = 1
    assert Landings(p, t).type_rtl("A", a) == base          # explicit 1 == default (byte-identical)
    t["collector"]["types"]["A"]["local_status_depth"] = {"x": 3}
    c = Landings(p, t); aa = c.type_rtl("A", a)
    assert "ot_dp_landing_collect #(.N(1)) u_cland_loc_x_1 (" in aa
    assert ".ready_i({landing_ready_w}),\n        .fault_i({landing_fault_w}), .ready_o(cland_loc_r_x_1)" in aa
    assert ".ready_i({cland_loc_r_x_1}),\n        .fault_i({cland_loc_f_x_1}), .ready_o(cland_loc_r_x_2)" in aa
    assert ".ready_i({cland_loc_r_x_2}),\n        .fault_i({cland_loc_f_x_2}), .ready_o(cland_up_ready_x)" in aa
    assert "u_cland_loc_x_3" not in aa
    # observer aggregate untouched
    assert ".ready_i({cland_ok_w}),\n        .fault_i({cland_bad_w}), .ready_o(cland_up_ready), .fault_o(cland_up_fault)" in aa
    m = c.reset_placements["A"]["monitor"]
    assert m["outputs"] == [dict(bus="x", carries="local", registered_depth=3)] and m["data_cycles_added"] == 0
    assert m["flops"] == 2 * len(m["stages"]) and "u_cland_loc_x_2" in m["stages"]
    # a tree bus / unknown bus / non-integer depth fails closed
    for tn, bad in (("B", {"z": 2}), ("A", {"q": 2}), ("A", 0), ("A", "2")):
        t["collector"]["types"][tn]["local_status_depth"] = bad
        with pytest.raises(LandingError):
            Landings(p, t).type_rtl(tn, b if tn == "B" else a)
        t["collector"]["types"][tn]["local_status_depth"] = 1


def test_dataflow_top_wires_status_beside_each_crossing():
    p, t, a, b = dataflow_vehicle(); c = Landings(p, t)
    c.type_rtl("A", a); c.type_rtl("B", b)
    top = "module die_bound_top (rst_n, clk_core);\n    a_mod a (\n        .clk(clk_core)\n    );\n    b_mod b (\n        .clk(clk_core)\n    );\nendmodule\n"
    tt = c.top_rtl(top)
    assert "wire cland_mon_a__x_ready, cland_mon_a__x_fault;" in tt
    assert ".cland_up_ready_x(cland_mon_a__x_ready)" in tt
    assert ".cland_dn_ready_y(cland_mon_a__x_ready)" in tt
    assert ".cland_dn_fault_w(cland_mon_b__z_fault)" in tt
    assert "clock_landing_ready" not in tt          # no die-top status IO
    assert c.manifest()["implemented"] is True


def test_dataflow_requires_declared_monitor_pins_and_real_observer():
    p, t, a, b = dataflow_vehicle()
    p["partition_types"]["B"]["buses"] = [x for x in p["partition_types"]["B"]["buses"] if x["name"] != "cland_up_fault_z"]
    with pytest.raises(LandingError, match="cland_up_fault_z"):
        Landings(p, t)
    p, t, a, b = dataflow_vehicle(observer_open=True); c = Landings(p, t)
    c.type_rtl("B", b)
    with pytest.raises(LandingError, match="OPEN"):
        c.type_rtl("A", a)
    p, t, a, b = dataflow_vehicle(); t["collector"]["types"]["B"]["mask"]["tree_bus"] = "nope"
    with pytest.raises(LandingError, match="tree bus"):
        Landings(p, t)


def test_dataflow_landing_place_emits_bands_and_status_points_only():
    from types import SimpleNamespace as N
    import landing_place as LP
    c = dict(monitor="dataflow", collector_tree=None, collector_root_node="cland_up_ready_z",
             bands={"y": dict(instance="u_cland_y", rect_um=[1, 2, 3, 4])},
             collector_local_sources=[dict(name="y", ready="landing_ready_y", fault="landing_fault_y", xy_um=[9, 1])],
             pins=[dict(name="cland_up_ready_z", dir="out", xy_um=[9.0, 1.5]), dict(name="cland_up_fault_z", dir="out", xy_um=[9.0, 2.0]),
                   dict(name="cland_dn_ready_y", dir="in", xy_um=[9.0, 3.0])])
    out = LP.tcl(N(types={"B": dict(clock=dict(landing_contract=c))}), "B")
    head = out.split("# Generated caller")[0]
    assert "{u_cland_y {1.00000 2.00000 3.00000 4.00000} ring:y}" in head
    assert "{cland_up_ready_z 9.00000 1.50000}" in head and "{cland_up_fault_z 9.00000 2.00000}" in head
    assert "cland_dn_ready_y" not in head and "collector:" not in head and "u_cland_rst_" not in head


def test_ring_form_is_a_per_row_choice_and_default_is_unchanged():
    # MESO-COUNT-1 may swap in a count-aligned ring: module/params/extra pins come from the sidecar row
    b = "module b_mod (\n input wire clk,\n input wire [4:0] y // whole bundle\n);\n wire rst_n, rst_n_t0, rr_parent, run;\n ot_dp_rgate u_rrl_0 (.clk(clk), .d(rr_parent), .run(run), .q(rst_n_t0));\n wire [4:0] y_q;\n assign y_q = y;\nendmodule\n"
    p, t = vehicle()
    assert "ot_dp_clk_landing #(.W(5)) u_cland_y (" in Landings(p, t).type_rtl("B", b)
    p, t = vehicle()
    t["ports"][0].update(ring_module="ot_dp_clk_landing_ca", ring_params=dict(DEPTH=4, K=3), ring_ports=dict(t_rst_n="rr_parent"))
    c = Landings(p, t)
    bb = c.type_rtl("B", b)
    assert "ot_dp_clk_landing_ca #(.W(5), .DEPTH(4), .K(3)) u_cland_y (" in bb
    assert ".rst_n(cland_reset_y), .t_rst_n(rr_parent), .d(y)" in bb
    assert c.rows[0]["ring_offset"] == 3
    for bad in (dict(ring_module="ot_meso_fifo"), dict(ring_params=dict(W=9)), dict(ring_ports=dict(clk="x")),
                dict(ring_ports=dict(t_rst_n="a); evil(")),):
        p, t = vehicle(); t["ports"][0].update(bad)
        with pytest.raises(LandingError):
            Landings(p, t)


def test_replicas_of_one_type_must_agree_on_ring_form():
    p, t = vehicle()
    p["partitions"].append(dict(name="b2", type="B", origin_um=[20, 0]))
    p["ports"].append(dict(id="Q", width=4, kind="data", src=dict(part="a", bus="x"), dst=dict(part="b2", bus="y")))
    t["regions"].append(dict(tag="r2", box_um=[20, 0, 30, 10]))
    t["ports"].append(dict(port="Q", width=4, src="a", dst="b2", src_region="r0", dst_region="r2", lane="L",
                           ring_module="ot_dp_clk_landing_ca"))
    with pytest.raises(LandingError, match="TYPE_SPLIT"):
        Landings(p, t)


def region_vehicle():
    """DIE-HEAD-3: dataflow_vehicle + partition c in a's clock region r0 with NO landed port; its tree bus u feeds
    a.v inside the region, so its status rides same-region ctl pins (compose monitor="region")."""
    def pin(n, d):
        return dict(name=n, dir=d, width=1, face="E", window_um=[1, 2], layers=["M4"])
    p, t, a, b = dataflow_vehicle()
    t["regions"][0]["box_um"] = [0, 0, 10, 20]
    p["partitions"].append(dict(name="c", type="C", origin_um=[0, 10]))
    p["partition_types"]["C"] = dict(module="c_mod", outline_um=[10, 10], buses=[pin("cland_up_ready_u", "out"), pin("cland_up_fault_u", "out")])
    p["partition_types"]["A"]["buses"] += [pin("cland_dn_ready_v", "in"), pin("cland_dn_fault_v", "in")]
    p["ports"].append(dict(id="R", width=2, kind="data", src=dict(part="c", bus="u"), dst=dict(part="a", bus="v")))
    for k in ("ready", "fault"):
        p["ports"].append(dict(id=f"cland_mon_{k}__R", width=1, kind="ctl", src=dict(part="c", bus=f"cland_up_{k}_u"),
                               dst=dict(part="a", bus=f"cland_dn_{k}_v")))
    col = t["collector"]; col["monitor"] = "region"
    for m in col["types"].values():
        m["mask"].update(monitor="region", intra_inputs=[], intra_outputs=[])
    col["types"]["A"]["mask"]["intra_inputs"] = ["v"]
    col["types"]["C"] = dict(mask=dict(inputs=[], outputs=[], active=True, observer=False, monitor="region", tree_bus="u",
                                       intra_inputs=[], intra_outputs=["u"]),
                             tree=None, local_registered_depth=1, collector_root_xy=[5, 5], children=[], local_sources=[])
    col["parts"]["c"] = dict(parent="a", active=True)
    c = ("module c_mod (\n input wire clk,\n output wire [1:0] u\n);\n wire rst_n, rst_n_t0, rr_parent, run;\n"
         " ot_dp_rgate u_rrl_0 (.clk(clk), .d(rr_parent), .run(run), .q(rst_n_t0));\n assign u = 2'b0;\nendmodule\n")
    return p, t, a, b, c


def test_region_monitor_binds_same_region_status_pins():
    p, t, a, b, c = region_vehicle(); L = Landings(p, t)
    cc = L.type_rtl("C", c)
    assert "output wire cland_up_ready_u" in cc and "u_cland_rst_monitor (.clk(clk), .d(rr_parent), .q(cland_reset_monitor))" in cc
    assert ".clk(clk), .rst_n(cland_reset_monitor), .ready_i({1'b1}),\n        .fault_i({1'b0}), .ready_o(cland_up_ready_u)" in cc
    aa = L.type_rtl("A", a)
    assert "input wire cland_dn_ready_v" in aa
    # DIE-S81-29: each same-region status pin is captured by its own face flop; the reduction reads the flop q
    assert "ot_dp_landing_face u_cland_face_ready_v (.clk(clk), .d(cland_dn_ready_v), .q(cland_dn_fq_ready_v));" in aa
    assert "ot_dp_landing_face u_cland_face_fault_v (.clk(clk), .d(cland_dn_fault_v), .q(cland_dn_fq_fault_v));" in aa
    assert aa.count("(cland_dn_ready_v)") == 1 and aa.count("(cland_dn_fault_v)") == 1
    assert ".ready_i({cland_ok_w, cland_dn_fq_ready_v}),\n        .fault_i({cland_bad_w, cland_dn_fq_fault_v}), .ready_o(cland_up_ready), .fault_o(cland_up_fault)" in aa
    mon = L.reset_placements["A"]["monitor"]
    assert mon["status_face_flops"] == 2 and mon["status_cycles_added"] == 1 and mon["data_cycles_added"] == 0
    assert "status_faces" not in L.reset_placements["C"]["monitor"]       # no same-region input: unchanged record
    L.type_rtl("B", b)
    top = ("module die_bound_top (rst_n, clk_core);\n    a_mod a (\n        .clk(clk_core)\n    );\n    b_mod b (\n        .clk(clk_core)\n    );\n"
           "    c_mod c (\n        .clk(clk_core)\n    );\nendmodule\n")
    tt = L.top_rtl(top)
    assert "wire cland_mon_c__u_ready, cland_mon_c__u_fault;" in tt
    assert ".cland_up_ready_u(cland_mon_c__u_ready)" in tt and ".cland_dn_fault_v(cland_mon_c__u_fault)" in tt
    assert "fclk_in_v" not in tt and "u_cland_v" not in aa          # same region: no ring, no forwarded clock
    assert L.manifest()["implemented"] is True and L.reset_placements["C"]["monitor"]["mode"] == "region"
    # composed form: the status ports live in clock.landing_network.edges, not in ports
    p, t, a, b, c = region_vehicle()
    mon = [x for x in p["ports"] if x["id"].startswith("cland_mon_")]
    p["ports"] = [x for x in p["ports"] if x not in mon]; p["clock"] = dict(landing_network=dict(edges=mon))
    assert Landings(p, t).intra_links == [("R", "c", "u", "a", "v")]


def test_region_monitor_fails_closed():
    p, t, a, b, c = region_vehicle(); t["collector"]["types"]["A"]["mask"]["intra_inputs"] = []
    with pytest.raises(LandingError, match="region monitor pins"):
        Landings(p, t)
    p, t, a, b, c = region_vehicle(); p["ports"] = [x for x in p["ports"] if x["id"] != "cland_mon_fault__R"]
    with pytest.raises(LandingError, match="ready/fault pair"):
        Landings(p, t)
    p, t, a, b, c = region_vehicle(); t["collector"]["monitor"] = "dataflow"   # plain dataflow keeps its strict rules
    with pytest.raises(LandingError):
        Landings(p, t)
def ca_vehicle(k=-2, depth=4, edge_fall=False):
    """MESO-INTEG-1 count-aligned form: the same a -> b crossing with the bind's K/DEPTH/latency and start tree."""
    p, t = vehicle()
    def pin(name, direction):
        return dict(name=name, dir=direction, width=1, face="E", window_um=[1, 2], layers=["M8"])
    p["partition_types"]["A"]["buses"].append(pin("cland_fstart_out_x", "out"))
    p["partition_types"]["B"]["buses"].append(pin("cland_fstart_in_y", "in"))
    t["count_aligned"] = dict(schema="opentallas.count_align_bind.v1", period_ps=833.0, root="r0", pad=0,
                              root_settle_cycles=40,
                              ports={"P": dict(K=k, depth=depth, sched_lat=2, tree=True)},
                              regions={"r0": dict(parent=None, tree_port=None, edge_fall=False, pad=0),
                                       "r1": dict(parent="r0", tree_port="P", edge_fall=edge_fall, pad=0)})
    return p, t


A_BODY = ("module a_mod (\n input wire clk,\n output wire [4:0] x\n);\n wire rr_parent, rst_n_t0;\n"
          " ot_dp_rrelay u_rrl_0 (.clk(clk), .d(rr_parent), .q(rst_n_t0));\n assign x = 0;\nendmodule\n")
B_BODY = ("module b_mod (\n input wire clk,\n input wire [4:0] y // whole bundle\n);\n wire rst_n, rst_n_t0, rr_parent, run;\n"
          " ot_dp_rgate u_rrl_0 (.clk(clk), .d(rr_parent), .run(run), .q(rst_n_t0));\n wire [4:0] y_q;\n assign y_q = y;\nendmodule\n")


def test_count_aligned_form_emits_ca_ring_origin_and_start_pins():
    p, t = ca_vehicle(edge_fall=True); c = Landings(p, t)
    aa = c.type_rtl("A", A_BODY); bb = c.type_rtl("B", B_BODY)
    assert ("ot_dp_landing_root #(.SETTLE(40)) u_cland_origin (.clk(clk), .rst_raw_n(rst_n_t0), .start(cland_start), "
            ".start_d(cland_start_d));") in aa and "    wire cland_start_d;" in aa
    assert "assign cland_fstart_out_x = cland_start;" in aa and "output wire cland_fstart_out_x" in aa
    assert "ot_dp_clk_landing_ca #(.W(5), .DEPTH(4), .K(-2)) u_cland_y" in bb
    assert ".t_rst_n(cland_fstart_in_y), .clk(clk), .rst_n(cland_start), .d(y), .q(cland_y)" in bb
    assert ("ot_dp_landing_origin #(.PAD(0), .EDGE_FALL(1)) u_cland_origin (" in bb
            and ".p_start(cland_fstart_in_y), .start(cland_start));" in bb and ".rst_raw_n(cland_reset_y)" in bb)
    assert ".ready(landing_ready_y), .fault(landing_fault_y));" in bb   # status still observed, never dropped
    assert "ot_dp_clk_landing #(" not in bb                            # old ring not emitted in this form
    top = ("module die_bound_top (rst_n, clk_core);\n input wire rst_n;\n input wire clk_core;\n    a_mod a (\n"
           "        .clk(clk_core)\n    );\n    b_mod b (\n        .clk(clk_core)\n    );\nendmodule\n")
    tt = c.top_rtl(top)
    assert ".cland_fstart_out_x(clock_landing_start_a__x)" in tt and ".cland_fstart_in_y(clock_landing_start_a__x)" in tt
    assert ".landing_fault_y(clock_landing_fault[0])" in tt
    m = c.manifest()
    assert m["lane_added_cycles"] == {"L": 2} and m["count_aligned"] is True
    assert requirements(p, t)["lane_added_cycles"] == {"L": 2}


def test_count_aligned_form_old_ring_stays_default():
    p, t = vehicle(); c = Landings(p, t)
    assert c.rows[0]["module"] == "ot_dp_clk_landing" and c.rows[0]["added_cycles"] == 3 and not c.ca


def test_count_aligned_form_requires_bind_pins_and_type_uniform_parameters():
    p, t = ca_vehicle(); p["partition_types"]["B"]["buses"].pop()
    with pytest.raises(LandingError, match="cland_fstart_in_y"):
        Landings(p, t)
    p, t = ca_vehicle(); t["count_aligned"]["ports"] = {}
    with pytest.raises(LandingError, match="no K/DEPTH/latency"):
        Landings(p, t)
    # two copies of type B whose crossings need different K -> TYPE_SPLIT, never a silent first-copy wrapper
    p, t = ca_vehicle()
    p["partitions"].append(dict(name="c", type="B", origin_um=[20, 0]))
    p["ports"].append(dict(id="Q", width=4, kind="data", src=dict(part="a", bus="x"), dst=dict(part="c", bus="y")))
    t["regions"].append(dict(tag="r2", box_um=[20, 0, 30, 10]))
    t["ports"].append(dict(port="Q", width=4, src="a", dst="c", src_region="r0", dst_region="r2", lane="L2"))
    t["count_aligned"]["ports"]["Q"] = dict(K=-1, depth=4, sched_lat=3, tree=True)
    t["count_aligned"]["regions"]["r2"] = dict(parent="r0", tree_port="Q", edge_fall=False, pad=0)
    with pytest.raises(LandingError, match="count-aligned landing TYPE_SPLIT"):
        Landings(p, t)


def test_count_aligned_network_prices_per_crossing():
    from clock_landings import network_lane_cycles
    p, t = vehicle()
    p["lanes"] = [dict(id="L", ports=["P"])]
    p["clock"] = dict(landing_network=dict(data_cycles_per_crossing="count_aligned", count_aligned_cycles={"P": 4},
                      edges=[dict(id="cland_clk__P", kind="clock", src=dict(part="a", bus="fclk_out_x"),
                                  dst=dict(part="b", bus="fclk_in_y"))]))
    assert network_lane_cycles(p) == {"L": 4}
    del p["clock"]["landing_network"]["count_aligned_cycles"]
    with pytest.raises(LandingError, match="count_aligned_cycles"):
        network_lane_cycles(p)


def ca_relay_vehicle(parts=True):
    """DIE-KV-3/CAORIGIN: region r1 holds b (origin, tree port P lands there) and c (relay, crossing Q a -> c)"""
    p, t = ca_vehicle()
    def pin(name, direction):
        return dict(name=name, dir=direction, width=1, face="E", window_um=[1, 2], layers=["M8"])
    p["partitions"].append(dict(name="c", type="C", origin_um=[10, 5]))
    p["partition_types"]["B"]["outline_um"] = [10, 5]
    p["partition_types"]["C"] = dict(module="c_mod", outline_um=[10, 5], buses=[pin("z", "in"), pin("fclk_in_z", "in"),
        pin("landing_ready_z", "out"), pin("landing_fault_z", "out"), pin("cland_fstart_in_z", "in"),
        pin("cland_rstart_in", "in")])
    p["partition_types"]["B"]["buses"].append(pin("cland_rstart_out", "out"))
    p["partition_types"]["A"]["buses"] += [pin("fclk_out_w", "out"), pin("cland_fstart_out_w", "out")]
    p["ports"].append(dict(id="Q", width=4, kind="data", src=dict(part="a", bus="w"), dst=dict(part="c", bus="z")))
    t["ports"].append(dict(port="Q", width=4, src="a", dst="c", src_region="r0", dst_region="r1", lane="LQ"))
    ca = t["count_aligned"]
    ca["ports"]["Q"] = dict(K=-1, depth=4, sched_lat=3, tree=False)
    ca["regions"]["r0"]["origin_part"] = "a"; ca["regions"]["r1"]["origin_part"] = "b"
    if parts:
        ca["relay_stages"] = 2
        ca["parts"] = dict(a=dict(region="r0", role="origin", src=None, stages=0),
                           b=dict(region="r1", role="origin", src=None, stages=0),
                           c=dict(region="r1", role="relay", src="b", stages=2))
    return p, t


C_BODY = ("module c_mod (\n input wire clk,\n input wire [4:0] z // whole bundle\n);\n wire rst_n, rst_n_t0, rr_parent, run;\n"
          " ot_dp_rgate u_rrl_0 (.clk(clk), .d(rr_parent), .run(run), .q(rst_n_t0));\n wire [4:0] z_q;\n assign z_q = z;\nendmodule\n")


def test_count_aligned_relay_emits_one_origin_and_timed_start_relay():
    p, t = ca_relay_vehicle(); c = Landings(p, t)
    bb = c.type_rtl("B", B_BODY); cc = c.type_rtl("C", C_BODY)
    assert "u_cland_origin" in bb and "output wire cland_rstart_out" in bb
    assert "ot_dp_landing_relay u_cland_rstart_tx (.clk(clk), .rst_raw_n(cland_reset_y), .d(cland_start), .q(cland_rstart_out));" in bb
    assert "u_cland_origin" not in cc and "input wire cland_rstart_in" in cc
    assert "ot_dp_landing_relay u_cland_rstart_rx (.clk(clk), .rst_raw_n(cland_reset_z), .d(cland_rstart_in), .q(cland_start));" in cc
    assert "ot_dp_clk_landing_ca #(.W(5), .DEPTH(4), .K(-1)) u_cland_z" in cc and ".rst_n(cland_start)" in cc
    top = ("module die_bound_top (rst_n, clk_core);\n input wire rst_n;\n input wire clk_core;\n    a_mod a (\n"
           "        .clk(clk_core)\n    );\n    b_mod b (\n        .clk(clk_core)\n    );\n    c_mod c (\n"
           "        .clk(clk_core)\n    );\nendmodule\n")
    tt = c.top_rtl(top)
    assert "wire clock_landing_rstart_b;" in tt
    assert ".cland_rstart_out(clock_landing_rstart_b)" in tt and ".cland_rstart_in(clock_landing_rstart_b)" in tt
    assert c.ca_part_role["c"]["role"] == "relay" and c.ca_part_role["b"]["relay_tx"]


def test_count_aligned_multi_partition_region_without_relay_roles_fails_closed():
    p, t = ca_relay_vehicle(parts=False)
    with pytest.raises(LandingError, match="one partition per region"):
        Landings(p, t)
    p, t = ca_relay_vehicle(); p["partition_types"]["C"]["buses"].pop()
    with pytest.raises(LandingError, match="cland_rstart_in"):
        Landings(p, t)
    p, t = ca_relay_vehicle(); t["count_aligned"]["parts"]["c"]["stages"] = 3
    with pytest.raises(LandingError, match="relay role"):
        Landings(p, t)


def test_plan_relay_pins_and_registered_ctl_ports():
    import clock_landing_plan as CP
    p, t = ca_relay_vehicle()
    assert (CP._ca_relay(t, "a"), CP._ca_relay(t, "b"), CP._ca_relay(t, "c")) == (None, "tx", "rx")
    raw = dict(ports=[]); CP._ca_relay_ports(raw, t)
    assert raw["ports"] == [dict(id="cland_relay__c", src=dict(part="b", bus="cland_rstart_out"),
                                 dst=dict(part="c", bus="cland_rstart_in"), width=1, kind="ctl", epoch=False)]
    ty = dict(outline_um=[10, 5], buses=[dict(name="y", face="W", window_um=[1, 2])])
    CP._ca_relay_pins(ty, t, "b", {"y": dict(port="P")}, set())
    assert ty["buses"][-1]["name"] == "cland_rstart_out" and ty["buses"][-1]["kind"] == "ctl"
    p, t = ca_relay_vehicle(parts=False)
    raw = dict(ports=[]); CP._ca_relay_ports(raw, t)
    assert raw["ports"] == [] and CP._ca_relay(t, "b") is None        # no bind roles: nothing added (old form)


def test_receiver_uses_collector_geometry_when_bus_is_declaration_only():
    p, t, a, b = dataflow_vehicle()
    reference = Landings(p, t).type_rtl("B", b)
    pin = next(v for v in p["partition_types"]["B"]["buses"] if v["name"] == "y")
    saved = dict(pin)
    pin.pop("face"); pin.pop("window_um")
    t["collector"]["types"]["B"]["bus_geometry"] = {"y": saved}
    assert Landings(p, t).type_rtl("B", b) == reference
    del t["collector"]["types"]["B"]["bus_geometry"]
    with pytest.raises(LandingError, match="receiver face geometry not found"):
        Landings(p, t).type_rtl("B", b)


def test_native_top_regions_include_early_core_clock_inputs():
    p, t, _a, _b = dataflow_vehicle()
    c = Landings(p, t)
    top = ("module die_top (\n    input  wire clk,\n    input wire rst_n\n);\n"
           "    a_mod a (\n        .clk(clk),\n        .clk_t3(clk),\n        .clk_c0(clk)\n    );\n"
           "    b_mod b (\n        .clk(clk),\n        .clk_c4(clk)\n    );\nendmodule\n")
    out = c.top_rtl(top)
    assert ".clk_c0(clk_region_r0)" in out
    assert ".clk_c4(clk_region_r1)" in out
    assert ".clk_t3(clk_region_r0)" in out
    assert "input  wire clk," not in out
    assert "(clk)" not in out
    # A clock-looking name outside the generated grid/core families stays rejected.
    with pytest.raises(LandingError, match="still drives a partition pin"):
        Landings(p, t).top_rtl(top.replace(".clk_c0(clk)", ".clk_phy(clk)"))


def test_forwarded_clock_rtl_source_follows_landing_contract():
    """DIE-HEAD-9 FACE (c): fclk_out_* is assigned from the contract's source_clock_port (default clk)."""
    p, t = vehicle()
    p["partition_types"]["A"]["clock"] = dict(landing_contract=dict(pins=[dict(
        name="fclk_out_x", dir="out", kind="clock", layer="M8", xy_um=[9.0, 1.5], epoch=False,
        source_clock_port="clk_t3")]))
    c = Landings(p, t)
    a = "module a_mod (\n input wire clk,\n input wire clk_t3,\n output wire [4:0] x\n);\n assign x = 0;\nendmodule\n"
    assert "assign fclk_out_x = clk_t3;" in c.type_rtl("A", a)
    with pytest.raises(LandingError, match="source_clock_port clk_t3"):
        c.type_rtl("A", a.replace(" input wire clk_t3,\n", ""))


def test_start_relay_without_landed_input_copies_raw_tap_before_start_gate():
    c=Landings.__new__(Landings);c.reset_placements={}
    extra=[]
    body="ot_dp_rgate u_rrl_4 (.clk(clk), .d(rst_rl_3), .run(run), .q(rst_n_t0));"
    rtl="\n".join(c._origin_rtl('T', {'role':('relay','origin',2)}, {}, body, extra))
    assert "ot_dp_rrelay u_cland_origin_rst (.clk(clk), .d(rst_rl_3), .q(cland_origin_reset));" in rtl
    assert ".rst_raw_n(cland_origin_reset)" in rtl
    assert ".rst_raw_n(rst_n_t0)" not in rtl
    assert extra==['    input wire cland_rstart_in']


def test_start_relay_without_landed_input_reuses_an_ungated_tap():
    c=Landings.__new__(Landings);c.reset_placements={}
    body="ot_dp_rrelay u_rrl_4 (.clk(clk), .d(rst_rl_3), .q(rst_n_t0));"
    rtl="\n".join(c._origin_rtl('T', {'role':('relay','origin',2)}, {}, body, []))
    assert ".rst_raw_n(rst_n_t0)" in rtl
    assert "u_cland_origin_rst" not in rtl


def test_root_and_start_pin_share_one_raw_relay():
    from clock_landings import START_PIN_IN
    c=Landings.__new__(Landings);c.reset_placements={};c.tstart=None
    body="ot_dp_rgate u_rrl_4 (.clk(clk), .d(rst_rl_3), .run(run), .q(rst_n_t0));"
    rtl="\n".join(c._origin_rtl('T', {'role':('strap',(START_PIN_IN,),1,64,True)}, {}, body, []))
    assert rtl.count('ot_dp_rrelay u_cland_origin_rst')==1


def test_independent_start_count_frames_preserve_physical_clock_groups():
    p,t=ca_relay_vehicle()
    ca=t['count_aligned']
    ca['regions']['r1c']=dict(ca['regions']['r1'],origin_part='c',tree_port='Q')
    ca['parts']['c']=dict(region='r1c',role='origin',src=None,stages=0)
    ca['ports']['Q']['tree']=True
    ca['frame_clock_regions']={'r0':'r0','r1':'r1','r1c':'r1'}
    c=Landings(p,t,require_geometry=False)
    assert c.region['b']==c.region['c']=='r1'
    assert c.ca_part_role['c']['role']=='child'
    assert not c.ca_type['B']['relay_tx']
    assert not c.ca_type['C']['relay_tx']
    ca['frame_clock_regions']['r1c']='r0'
    with pytest.raises(LandingError,match='count frame clock mismatch'):
        Landings(p,t,require_geometry=False)


def test_explicit_origin_start_face_role_matches_emitted_instance():
    from clock_landings import START_PIN_IN
    c=Landings.__new__(Landings);c.ca=True;c.dataflow=False
    c.by_type={'T':{'inputs':[]}}
    c.ca_type={'T':{'role':('strap',(START_PIN_IN,),1,74,False)}}
    assert c.land_slots('T')['buses']=={START_PIN_IN:{'form':'origin_start','origin':'u_cland_origin'}}
    c.ca_type['T']['role']=('strap',('d',START_PIN_IN),1,74,False)
    assert c.land_slots('T')['buses'][START_PIN_IN]['origin']=='u_cland_origin_t1'
    c.ca_type['T']['role']=('root',74)
    assert c.land_slots('T') is None


def test_parameter_form_root_binds_every_master_port_nested_check():
    """DIE-HEAD-31 (COORD 14:3x): the parameter-form root origin bound .start_d too (same class as start_stage_emit's
    u_st_b0.start_d); main port_bind_gate.nested_check on the emitted type RTL finds 0 unbound root ports."""
    import port_bind_gate as PBG
    from pathlib import Path
    p, t = ca_vehicle(edge_fall=True); c = Landings(p, t)
    aa = c.type_rtl("A", A_BODY)
    rtl = (Path(__file__).resolve().parents[2] / "rtl" / "common" / "ot_dp_clk_landing_ca.sv").read_text()
    lib = rtl + "\n" + (Path(__file__).resolve().parents[2] / "rtl" / "common" / "ot_dp_clk_landing.sv").read_text()
    r = PBG.nested_check({"a.sv": aa}, [lib])
    assert not [u for u in r["examples"].get("unbound", []) if "u_cland_origin" in u], r
    old = aa.replace(", .start_d(cland_start_d)", "")
    r = PBG.nested_check({"a.sv": old}, [lib])
    assert "a_mod.u_cland_origin (ot_dp_landing_root).start_d" in r["examples"].get("unbound", []), r


def test_hard_wrapper_landing_reset_is_a_clk_pin_register():
    """AUTOBUILD-PIPE-5 10-31 (KV kv3_phy): a hard wrapper's delivered rst_n is the raw arst_n port; the landing ring
    takes it through one local ot_dp_rrelay on clk (HARD_DEPTH 1), so no landing/origin D cone sees the async port."""
    p, t = vehicle()
    def pin(n, d):
        return dict(name=n, dir=d, width=1, face="E", window_um=[1, 2], layers=["M4"])
    for ty in p["partition_types"].values():
        ty["buses"] += [pin("cland_up_ready", "out"), pin("cland_up_fault", "out")]
    p["partition_types"]["A"]["buses"] += [pin("cland_dn_ready_0", "in"), pin("cland_dn_fault_0", "in"),
                                           pin("fclk_in_cland_dn_0", "in")]
    p["partition_types"]["B"]["buses"].append(pin("fclk_out_cland_up", "out"))
    tree = dict(root=[1, 1], n_clock_taps=1, relays=[dict(q="rst_n_t0", d="rst_root_n", xy=[2, 1])])
    t["collector"] = dict(root="a", parts={"a": dict(parent=None, active=True), "b": dict(parent="a", active=True)},
        edges=[dict(src="b", dst="a", dst_index=0, seam=True)], types={
            "A": dict(mask=dict(active=True, up_seam=False), tree=tree, local_sources=[], children=[
                dict(index=0, tap=0, seam=True, ready="cland_dn_ready_0", fault="cland_dn_fault_0", xy_um=[2, 1])]),
            "B": dict(mask=dict(active=True, up_seam=True), tree=dict(hard=True, root=[10, 1.5], relays=[], n_clock_taps=0, leaf_node="rst_root_n"),
                 children=[], local_sources=[
                dict(name="y", tap=0, ready="landing_ready_y", fault="landing_fault_y", xy_um=[10, 1.5])])})
    c = Landings(p, t)
    b = ("module b_mod (\n input wire clk,\n input wire arst_n,\n input wire [4:0] y\n);\n"
         "    wire rst_n = arst_n;  // delivered reset to the native hard partition\n"
         " wire [4:0] y_q; assign y_q=y;\nendmodule\n")
    bb = c.type_rtl("B", b)
    assert "ot_dp_rrelay u_cland_rst_y (.clk(clk), .d(rst_n), .q(cland_reset_y));" in bb
    import re
    ring = re.search(r"u_cland_y \((.*?)\);", bb, re.S).group(1)      # the landing ring itself
    assert ".rst_n(cland_reset_y)" in ring and ".rst_n(rst_n)" not in ring
    rp = c.reset_placements["B"]["y"]
    assert rp["hard_wrapper"] and rp["extra_control_flops"] == 1 and rp["net"] == "cland_reset_y"
    with pytest.raises(LandingError):            # a hard wrapper without its delivered reset fails closed
        Landings(p, t).type_rtl("B", b.replace("    wire rst_n = arst_n;", "    wire rst_n;"))


def _relay_monitor_vehicle(form):
    """test_registered_monitor_replaces_long_die_status_vectors' collector vehicle + one R-REACH-1 relay on b -> a"""
    p, t = vehicle()
    def pin(n, d): return dict(name=n, dir=d, width=1, face="E", window_um=[1, 2], layers=["M4"])
    for ty in p["partition_types"].values():
        ty["buses"] += [pin("cland_up_ready", "out"), pin("cland_up_fault", "out")]
    p["partition_types"]["A"]["buses"] += [pin("cland_dn_ready_0", "in"), pin("cland_dn_fault_0", "in"), pin("fclk_in_cland_dn_0", "in")]
    p["partition_types"]["B"]["buses"].append(pin("fclk_out_cland_up", "out"))
    tree = dict(root=[1, 1], n_clock_taps=1, relays=[dict(q="rst_n_t0", d="rst_root_n", xy=[2, 1])])
    seam = form == "fwd_clock_relay"
    t["collector"] = dict(root="a", parts={"a": dict(parent=None, active=True), "b": dict(parent="a", active=True)},
        edges=[dict(src="b", dst="a", dst_index=0, seam=seam)], types={
            "A": dict(mask=dict(active=True, up_seam=False), tree=tree, local_sources=[], children=[
                dict(index=0, tap=0, seam=seam, ready="cland_dn_ready_0", fault="cland_dn_fault_0", xy_um=[2, 1])]),
            "B": dict(mask=dict(active=True, up_seam=seam), tree=tree, children=[], local_sources=[
                dict(name="y", tap=0, ready="landing_ready_y", fault="landing_fault_y", xy_um=[10, 1.5])])})
    rl = [dict(id="rl_b_1", kind=form, xy_um=[5.0, 1.0])]
    p["clock"] = dict(landing_network=dict(edges=[
        dict(id=f"cland_mon_{k}__b", relays=copy.deepcopy(rl), relay_group="cland_mon__b")
        for k in (("ready", "fault", "clk") if seam else ("ready", "fault"))]))
    return p, t


@pytest.mark.parametrize("form", ["fwd_clock_relay", "die_clock_relay"])
def test_monitor_relays_emitted_between_child_and_parent(form):
    p, t = _relay_monitor_vehicle(form)
    c = Landings(p, t)
    top = "module die_bound_top (rst_n, clk_core);\n    a_mod a (\n        .clk(clk_core)\n    );\n    b_mod b (\n        .clk(clk_core)\n    );\nendmodule\n"
    out = c.top_rtl(top)
    if form == "fwd_clock_relay":
        assert ("ot_die_mon_relay_fwd u_cland_rl1_b (.clk(cland_clock_b), .ready_i(cland_ready_b), .fault_i(cland_fault_b), "
                ".ready_o(cland_rl1_b_ready), .fault_o(cland_rl1_b_fault), .clk_o(cland_rl1_b_clock));") in out
        assert ".fclk_in_cland_dn_0(cland_rl1_b_clock)" in out and "module ot_die_mon_relay_fwd" in out
    else:
        assert ("ot_die_mon_relay u_cland_rl1_b (.clk(clk_region_r0), .ready_i(cland_ready_b), .fault_i(cland_fault_b), "
                ".ready_o(cland_rl1_b_ready), .fault_o(cland_rl1_b_fault));") in out
    assert ".cland_dn_ready_0(cland_rl1_b_ready)" in out and ".cland_dn_fault_0(cland_rl1_b_fault)" in out
    assert ".cland_dn_ready_0(cland_ready_b)" not in out and ".cland_up_ready(cland_ready_b)" in out
    assert c.monitor_relay_sites == [dict(instance="u_cland_rl1_b", child="b", parent="a", form=form, xy_um=[5.0, 1.0],
                                          relay="rl_b_1")]


@pytest.mark.parametrize("bad", ["form_vs_seam", "split_sites", "half_bundle"])
def test_monitor_relay_bundle_guards(bad):
    p, t = _relay_monitor_vehicle("fwd_clock_relay")
    ed = p["clock"]["landing_network"]["edges"]
    if bad == "form_vs_seam":
        p, t = _relay_monitor_vehicle("die_clock_relay"); t["collector"]["edges"][0]["seam"] = True
    if bad == "split_sites":
        ed[1]["relays"][0]["xy_um"] = [6.0, 1.0]
    if bad == "half_bundle":
        ed.pop()
    top = "module die_bound_top (rst_n, clk_core);\n    a_mod a (\n        .clk(clk_core)\n    );\n    b_mod b (\n        .clk(clk_core)\n    );\nendmodule\n"
    with pytest.raises(LandingError):
        Landings(p, t).top_rtl(top)


def _tx_vehicle(tx_xy):
    p, t = ca_relay_vehicle(); c = Landings(p, t)
    key = "B"
    c.types[key]["pins"] = [dict(name="cland_rstart_out", dir="out", xy_um=tx_xy)]
    c.reset_placements["b"] = {"P": dict(xy_um=[24.8, 1763.1]), "Q": dict(xy_um=[600.0, 900.0])}
    return c, key


def test_tx_raw_uses_nearest_copy_not_first_in_dict_order():
    """FABLE-TYPES-QC-WEST A: first copy 1.43 mm from the tx flop, second 20 um away -> the second is used, no relay"""
    c, key = _tx_vehicle([607.0, 915.8]); rl = []
    raw = c._tx_raw("b", key, "raw_far", {"P": "raw_far", "Q": "raw_near"}, rl)
    assert raw == "raw_near" and rl == []
    rec = c.reset_placements["b"]["count_origin"]["tx_raw"]
    assert rec["relay"] is False and rec["dist_um"] < 600 and rec["first_copy"] == "raw_far"


def test_tx_raw_adds_midpoint_relay_over_600um_and_unknown_sites_are_unchanged():
    c, key = _tx_vehicle([607.0, 915.8]); rl = []
    raw = c._tx_raw("b", key, "raw_far", {"P": "raw_far"}, rl)
    rec = c.reset_placements["b"]["count_origin"]["tx_raw"]
    # 1429.5 um: C-TXRAW-REACH chain of ceil(1429.5 / 405) - 1 = 3 stages (one midpoint relay left a 714.8 um hop)
    assert raw == "cland_reset_tx" and any("ot_dp_rrelay u_cland_rst_tx_s1 (.clk(clk), .d(raw_far)" in x for x in rl)
    assert any("ot_dp_rrelay u_cland_rst_tx (.clk(clk), .d(cland_reset_tx_s2)" in x for x in rl)
    assert rec["relay"] and rec["relay_stages"] == 3 and rec["hop_um"] <= 405.0
    c2, key = _tx_vehicle(None); rl2 = []
    c2.types[key]["pins"] = []
    c2.types[key]["buses"] = [b for b in c2.types[key]["buses"] if b["name"] != "cland_rstart_out"]
    assert c2._tx_raw("b", key, "raw_x", {"P": "raw_x"}, rl2) == "raw_x" and rl2 == []


def test_tx_raw_relays_between_405_and_600um():
    """C-TXRAW-REACH: a nearest raw copy 405-600 um from the tx flop gets the midpoint relay (QC slw_sc_v3 576.7 um was direct)"""
    c, key = _tx_vehicle([607.0, 915.8]); rl = []
    c.reset_placements["b"] = {"P": dict(xy_um=[60.0, 940.0])}           # 547 + 24.2 = 571.2 um
    raw = c._tx_raw("b", key, "raw_w", {"P": "raw_w"}, rl)
    rec = c.reset_placements["b"]["count_origin"]["tx_raw"]
    assert 405 < rec["dist_um"] < 600 and rec["relay"] and raw == "cland_reset_tx"
    assert any("ot_dp_rrelay u_cland_rst_tx (.clk(clk), .d(raw_w)" in x for x in rl)
    assert c.TX_RAW_RELAY_UM == 405.0
    c3, key = _tx_vehicle([607.0, 915.8]); rl3 = []
    c3.reset_placements["b"] = {"P": dict(xy_um=[300.0, 900.0])}         # 307 + 15.8 um: in reach, unchanged
    assert c3._tx_raw("b", key, "raw_n", {"P": "raw_n"}, rl3) == "raw_n" and rl3 == []


def test_tx_raw_never_blocks_and_chains_long_runs_into_reach(capsys):
    # was: one midpoint relay + a WARN over 800 um; C-TXRAW-REACH chain keeps every hop <= 405 um, so no WARN, never a refusal
    c, key = _tx_vehicle([4000.0, 915.8]); rl = []
    raw = c._tx_raw("b", key, "raw_far", {"P": "raw_far"}, rl)
    rec = c.reset_placements["b"]["count_origin"]["tx_raw"]
    assert raw == "cland_reset_tx" and "warn" not in rec and rec["hop_um"] <= 405.0
    assert rec["relay_stages"] == sum("ot_dp_rrelay" in x for x in rl) >= 10
    assert "WARN clock_landings" not in capsys.readouterr().err


def ca_relay2_vehicle():
    """FABLE-FIX-KV-PV-CUT: region r1 = b (origin, the middle piece of a 3-way type split) + c and d (relay pieces on
    either side); b carries a second tx pin cland_rstart_out_1 and the plan's cland_relay__d edge leaves it"""
    p, t = ca_relay_vehicle()
    def pin(name, direction):
        return dict(name=name, dir=direction, width=1, face="E", window_um=[1, 2], layers=["M8"])
    p["partitions"].append(dict(name="d", type="C", origin_um=[12, 2]))
    p["partition_types"]["B"]["buses"].append(pin("cland_rstart_out_1", "out"))
    p["partition_types"]["A"]["buses"] += [pin("fclk_out_v", "out"), pin("cland_fstart_out_v", "out")]
    p["ports"].append(dict(id="R", width=4, kind="data", src=dict(part="a", bus="v"), dst=dict(part="d", bus="z")))
    t["ports"].append(dict(port="R", width=4, src="a", dst="d", src_region="r0", dst_region="r1", lane="LR"))
    t["count_aligned"]["ports"]["R"] = dict(K=-1, depth=4, sched_lat=3, tree=False)
    t["count_aligned"]["parts"]["d"] = dict(region="r1", role="relay", src="b", stages=2)
    relay = lambda part, bus: dict(id="cland_relay__" + part, src=dict(part="b", bus=bus),
                                   dst=dict(part=part, bus="cland_rstart_in"), kind="ctl", width=1, epoch=False)
    p["clock"] = dict(landing_network=dict(edges=[relay("c", "cland_rstart_out"), relay("d", "cland_rstart_out_1")]))
    return p, t


RELAY2_TOP = ("module die_bound_top (rst_n, clk_core);\n input wire rst_n;\n input wire clk_core;\n    a_mod a (\n"
              "        .clk(clk_core)\n    );\n    b_mod b (\n        .clk(clk_core)\n    );\n    c_mod c (\n"
              "        .clk(clk_core)\n    );\n    c_mod d (\n        .clk(clk_core)\n    );\nendmodule\n")


def test_count_aligned_relay_second_tx_pin_has_its_own_flop_and_net():
    import re
    from clock_landings import relay_tx_extra, relay_tx_pins
    p, t = ca_relay2_vehicle(); c = Landings(p, t)
    assert relay_tx_extra(p["partition_types"]["B"]) == [("cland_rstart_out_1", "_1")]
    assert relay_tx_extra(p["partition_types"]["C"]) == [] and relay_tx_extra(None) == []
    assert relay_tx_pins(p) == {"c": "cland_rstart_out", "d": "cland_rstart_out_1"}
    bb = c.type_rtl("B", B_BODY)
    # both tx flops sample the same origin start: either relay piece starts tx + rx = 2 counts after the origin
    assert "ot_dp_landing_relay u_cland_rstart_tx (.clk(clk), .rst_raw_n(cland_reset_y), .d(cland_start), .q(cland_rstart_out));" in bb
    assert "output wire cland_rstart_out_1" in bb
    assert "ot_dp_landing_relay u_cland_rstart_tx_1 (.clk(clk), .rst_raw_n(cland_reset_y), .d(cland_start), .q(cland_rstart_out_1));" in bb
    tt = c.top_rtl(RELAY2_TOP)
    assert "wire clock_landing_rstart_b;" in tt and "wire clock_landing_rstart_b_1;" in tt
    inst = {m.group(1): m.group(2) for m in re.finditer(r"(?ms)^    \w+ (\w) \(\n(.*?)\n    \);", tt)}
    assert ".cland_rstart_out(clock_landing_rstart_b)" in inst["b"] and ".cland_rstart_out_1(clock_landing_rstart_b_1)" in inst["b"]
    assert ".cland_rstart_in(clock_landing_rstart_b)" in inst["c"] and "rstart_b_1" not in inst["c"]
    assert ".cland_rstart_in(clock_landing_rstart_b_1)" in inst["d"]
    assert c.ca_part_role["d"]["role"] == "relay" and t["count_aligned"]["parts"]["d"]["stages"] == 2


def test_count_aligned_relay_edge_on_an_undeclared_tx_pin_fails_closed():
    p, t = ca_relay2_vehicle()
    p["clock"]["landing_network"]["edges"][1]["src"]["bus"] = "cland_rstart_out_2"
    c = Landings(p, t)
    with pytest.raises(LandingError, match="not a declared start-relay tx pin"):
        c.top_rtl(RELAY2_TOP)


def test_one_tx_pin_form_is_unchanged_by_the_second_pin_support():
    p, t = ca_relay_vehicle(); c = Landings(p, t)
    bb = c.type_rtl("B", B_BODY)
    assert "cland_rstart_out_" not in bb and "u_cland_rstart_tx_" not in bb
    top = RELAY2_TOP.replace("    c_mod d (\n        .clk(clk_core)\n    );\n", "")
    tt = c.top_rtl(top)
    assert "clock_landing_rstart_b_" not in tt and tt.count("wire clock_landing_rstart_b;") == 1


def test_relay_tx_stages_emit_a_chain_and_need_the_matching_bind_role():
    """RELAY-TX-STAGES (FABLE-FIX-QC 11-19): partition_types[origin type].landing_relay_tx_stages = 2 puts two relay stages between
    the origin start and the tx flop; the bind role of the region's relays must then say stages 4 (2 + 2), else the compose stops."""
    p, t = ca_relay_vehicle()
    p["partition_types"]["B"]["landing_relay_tx_stages"] = 2
    with pytest.raises(LandingError, match=r"relay\(b, 4\)"):
        Landings(p, t)
    t["count_aligned"]["parts"]["c"]["stages"] = 4
    bb = Landings(p, t).type_rtl("B", B_BODY)
    assert "ot_dp_landing_relay u_cland_rstart_tx_p0 (.clk(clk), .rst_raw_n(cland_reset_y), .d(cland_start), .q(cland_rstart_p0));" in bb
    assert "ot_dp_landing_relay u_cland_rstart_tx_p1 (.clk(clk), .rst_raw_n(cland_reset_y), .d(cland_rstart_p0), .q(cland_rstart_p1));" in bb
    assert "ot_dp_landing_relay u_cland_rstart_tx (.clk(clk), .rst_raw_n(cland_reset_y), .d(cland_rstart_p1), .q(cland_rstart_out));" in bb
    p["partition_types"]["B"]["landing_relay_tx_stages"] = "2"
    with pytest.raises(LandingError, match="landing_relay_tx_stages"):
        Landings(p, t)


def test_relay_tx_stage_reset_is_local_to_its_plan_site():
    """r713 (SONNET-FIX-QC 11-19): a tx stage with a plan relay site takes the raw copy nearest that site; over 405 um a midpoint
    reset relay is added; a stage without a site keeps the tx raw."""
    p, t = ca_relay_vehicle()
    p["partition_types"]["B"]["landing_relay_tx_stages"] = 2
    t["count_aligned"]["parts"]["c"]["stages"] = 4
    c = Landings(p, t)
    c.types["B"]["relay_sites"] = {"u_cland_rstart_tx_p0/q": [30.0, 1700.0], "u_cland_rstart_tx_p1/q": [900.0, 900.0]}
    c.reset_placements["b"] = {"P": dict(xy_um=[24.8, 1763.1]), "Q": dict(xy_um=[600.0, 900.0])}
    rl = []
    r0 = c._tx_raw("b", "B", "P", {"P": "raw_a", "Q": "raw_b"}, rl, sfx="_p0", at=[30.0, 1700.0], limit=405.0)
    r1 = c._tx_raw("b", "B", "P", {"P": "raw_a", "Q": "raw_b"}, rl, sfx="_p1", at=[900.0, 900.0], limit=405.0)
    assert r0 == "raw_a" and r1 == "raw_b" and rl == []
    r2 = c._tx_raw("b", "B", "P", {"P": "raw_a"}, rl, sfx="_p1", at=[900.0, 900.0], limit=405.0)
    # 1738.3 um from raw_a: C-TXRAW-REACH chain u_cland_rst_tx_p1_s1 .. _s3 -> u_cland_rst_tx_p1 (4 stages, hop 347.7 um)
    assert r2 == "cland_reset_tx_p1" and any("u_cland_rst_tx_p1_s1 (.clk(clk), .d(raw_a)" in x for x in rl)
    assert any("u_cland_rst_tx_p1 (.clk(clk), .d(cland_reset_tx_p1_s3)" in x for x in rl)
    assert c.reset_placements["b"]["count_origin"]["tx_raw_p1"]["relay_stages"] == 4


def test_relay_rx_pin_plain_makes_the_first_rx_stage_a_bare_pin_flop():
    """RX-PIN-PLAIN (HEAD-WEST 11-24): landing_relay_rx_pin_plain turns u_cland_rstart_rx_p0 into ot_dp_rrelay (no raw reset,
    so cland_rstart_in loads one flop D only); later stages and the rx flop keep their raw resets; stage count unchanged."""
    p, t = ca_relay_vehicle()
    p["partition_types"]["C"]["landing_relay_rx_stages"] = 2
    t["count_aligned"]["parts"]["c"]["stages"] = 4
    ref = Landings(p, t).type_rtl("C", C_BODY)
    p["partition_types"]["C"]["landing_relay_rx_pin_plain"] = True
    cc = Landings(p, t).type_rtl("C", C_BODY)
    assert "ot_dp_rrelay u_cland_rstart_rx_p0 (.clk(clk), .d(cland_rstart_in), .q(cland_rstart_rx_p0));" in cc
    assert "ot_dp_landing_relay u_cland_rstart_rx_p0" not in cc and "ot_dp_landing_relay u_cland_rstart_rx_p0" in ref
    assert ".d(cland_rstart_rx_p0), .q(cland_rstart_rx_p1));" in cc and ".d(cland_rstart_rx_p1), .q(cland_start));" in cc
    assert cc.count("cland_rstart_in") == ref.count("cland_rstart_in")
    p["partition_types"]["C"]["landing_relay_rx_pin_plain"] = "yes"
    with pytest.raises(LandingError, match="must be a boolean"):
        Landings(p, t).type_rtl("C", C_BODY)
    p["partition_types"]["C"]["landing_relay_rx_pin_plain"] = True
    p["partition_types"]["C"]["landing_relay_rx_stages"] = 0
    t["count_aligned"]["parts"]["c"]["stages"] = 2
    with pytest.raises(LandingError, match="needs landing_relay_rx_stages"):
        Landings(p, t).type_rtl("C", C_BODY)


def test_bind_inst_id_matches_the_bind_instance_name():
    # FLOW-STRIPBODY-R2 11-22: the landing pass must find split pieces (s_7N_C__strip_S) under the name bind.emit_top writes
    import bind
    from clock_landings import bind_inst_id
    for pn in ("s_7N_C__strip_S", "s_7N_C", "hub__Eo_0", "1x", "a.b__c"):
        assert bind_inst_id(pn) == bind.sv_id(pn)


def test_relay_rx_stages_emit_a_chain_before_the_rx_flop():
    """RELAY-RX-STAGES (FABLE-FIX-HEAD-LEP0N 11-22): partition_types[relay type].landing_relay_rx_stages = 2 puts two kept relay
    stages between cland_rstart_in and the rx flop; the bind role of that relay must say stages 4, else the compose stops."""
    p, t = ca_relay_vehicle()
    base = Landings(p, t).type_rtl("C", C_BODY)
    p["partition_types"]["C"]["landing_relay_rx_stages"] = 2
    with pytest.raises(LandingError, match=r"relay\(b, 4\)"):
        Landings(p, t)
    t["count_aligned"]["parts"]["c"]["stages"] = 4
    cc = Landings(p, t).type_rtl("C", C_BODY)
    assert "ot_dp_landing_relay u_cland_rstart_rx_p0 (" in cc and ".d(cland_rstart_in), .q(cland_rstart_rx_p0));" in cc
    assert ".d(cland_rstart_rx_p0), .q(cland_rstart_rx_p1));" in cc
    assert ".d(cland_rstart_rx_p1), .q(cland_start));" in cc and ".d(cland_rstart_in), .q(cland_start));" not in cc
    assert "u_cland_rstart_rx_p0" not in base


@pytest.mark.parametrize("plain", [False, True])
def test_land_slots_relay_rx_stages_declare_the_first_rx_stage_origin(plain):
    """FACEDECL (HEAD-TOOLS-FACEGUARD 11-25): with RELAY-RX-STAGES the pin cland_rstart_in is sampled only by u_cland_rstart_rx_p0,
    so land_slots names that stage as the typed origin and declares no copies/stages (they sample the last stage, not the pin)."""
    p, t = ca_relay_vehicle()
    p["partition_types"]["C"]["landing_relay_start_copy"] = True
    base = Landings(p, t).land_slots("C")["buses"]["cland_rstart_in"]
    assert base == {"form": "origin_start", "origin": "u_cland_rstart_rx", "copies": base.get("copies", [])} or base["origin"] == "u_cland_rstart_rx"
    p["partition_types"]["C"]["landing_relay_rx_stages"] = 2
    t["count_aligned"]["parts"]["c"]["stages"] = 4
    if plain:
        p["partition_types"]["C"]["landing_relay_rx_pin_plain"] = True
    got = Landings(p, t).land_slots("C")["buses"]["cland_rstart_in"]
    assert got == {"form": "origin_start", "origin": "u_cland_rstart_rx_p0"}


def test_tx_raw_stage_count_is_ceil_over_reach_minus_one():
    """C-TXRAW-REACH chain: ceil(d / 405) - 1 stages, so every hop is <= 405 um"""
    import clock_landings as CL
    got = [CL.tx_raw_stages(d, 405.0) for d in (0.0, 405.0, 405.1, 600.0, 810.0, 810.1, 888.8, 934.8, 1215.0, 1215.1, 1474.0)]
    assert got == [0, 0, 1, 1, 1, 2, 2, 2, 2, 3, 3]
    for d in (405.1, 810.1, 934.8, 1474.0, 2000.0):
        assert d / (CL.tx_raw_stages(d, 405.0) + 1) <= 405.0


def test_tx_raw_chain_over_810um_keeps_every_hop_in_reach():
    """QC-R3-D2PIN r002g: st_a tx_raw 934.8 um had one midpoint relay (hop 467.4 > 405); now 2 stages, hop 311.6"""
    c, key = _tx_vehicle([607.0, 915.8]); rl = []
    c.reset_placements["b"] = {"P": dict(xy_um=[0.0, 588.0])}             # 607 + 327.8 = 934.8 um
    raw = c._tx_raw("b", key, "raw_w", {"P": "raw_w"}, rl)
    rec = c.reset_placements["b"]["count_origin"]["tx_raw"]
    assert rec["dist_um"] == 934.8 and rec["relay_stages"] == 2 and rec["hop_um"] == 311.6 and raw == "cland_reset_tx"
    assert "    ot_dp_rrelay u_cland_rst_tx_s1 (.clk(clk), .d(raw_w), .q(cland_reset_tx_s1));" in rl
    assert "    ot_dp_rrelay u_cland_rst_tx (.clk(clk), .d(cland_reset_tx_s1), .q(cland_reset_tx));" in rl
    assert sum("ot_dp_rrelay" in x for x in rl) == 2
    xs = [[0.0, 588.0]] + rec["relay_chain_xy_um"] + [[607.0, 915.8]]
    hops = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(xs, xs[1:])]
    assert max(hops) <= 405.0 and abs(sum(hops) - 934.8) < 0.01
    # one stage between 405 and 810 um is unchanged (same names, midpoint)
    c2, key = _tx_vehicle([607.0, 915.8]); rl2 = []
    c2.reset_placements["b"] = {"P": dict(xy_um=[60.0, 940.0])}
    c2._tx_raw("b", key, "raw_w", {"P": "raw_w"}, rl2)
    r2 = c2.reset_placements["b"]["count_origin"]["tx_raw"]
    assert r2["relay_stages"] == 1 and sum("ot_dp_rrelay" in x for x in rl2) == 1 and r2["relay_xy_um"] == [333.5, 927.9]


def test_rolestrap_start_pin_declares_origin_and_sampled_relay_independently():
    from clock_landings import START_PIN_IN
    c = Landings.__new__(Landings)
    c.ca, c.dataflow = True, False
    c.by_type = {'T': {'inputs': []}}
    c.types = {'T': {'landing_relay_rx_pin_plain': True, 'landing_relay_rx_stages': 1}}
    for pins, instance in [((START_PIN_IN,), 'u_cland_origin'), (('data', START_PIN_IN), 'u_cland_origin_t1')]:
        c.ca_type = {'T': {'role': ('rolestrap', ('strap', pins, 1, 74, False), 1)}}
        buses = c.land_slots('T')['buses']
        assert buses[START_PIN_IN] == {'form': 'origin_start', 'origin': instance}
        assert buses['cland_rstart_in'] == {'form': 'origin_start', 'origin': 'u_cland_rstart_rx_p0'}
    c.ca_type = {'T': {'role': ('rolestrap', ('strap', ('data',), 1, 74, False), 1)}}
    assert START_PIN_IN not in c.land_slots('T')['buses']


def test_writer_share_declares_distinct_physical_successors_only():
    land = Landings.__new__(Landings)
    land.ca, land.tstart = True, None
    land.ca_type = {"T": {"role": ("relay",)}}
    branches = {bus: {"stages": [{"xy_um": [0, 0], "raw_reset": "r0"},
                                  {"xy_um": [x, 0], "raw_reset": "r1"},
                                  {"xy_um": [x, 1], "raw_reset": "r2"}]}
                for bus, x in (("a", 7), ("b", 7), ("c", 8), ("d", 9))}
    branches["d"]["stages"][0]["raw_reset"] = "separate"
    cfg = {"branches": branches, "share_trunk": True}
    land.by_type = {"T": {"outputs": list(branches)}}
    land.types = {"T": {"landing_relay_start_copy": True, "clock": {"landing_writer_start": cfg}}}
    spec = land.land_slots("T")["buses"]["cland_rstart_in"]
    assert spec["stage_fanout"] == {"u_cland_writer_start_a_0": [
        "u_cland_writer_start_a_1", "u_cland_writer_start_c_1"]}
    assert spec["stages"] == ["u_cland_writer_start_a_0", "u_cland_writer_start_d_0"]
    cfg["share_trunk"] = False
    assert "stage_fanout" not in land.land_slots("T")["buses"]["cland_rstart_in"]
