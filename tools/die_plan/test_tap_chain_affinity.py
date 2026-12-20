"""Actual Tcl execution: preserve gated/hard clocks, capacity and short reach."""
from pathlib import Path
import pytest

tkinter = pytest.importorskip("tkinter", reason="tkinter (Tcl bridge) not installed on this host")
import pytest

HELPER = Path(__file__).with_name('tap_chain_affinity.tcl')


def fixture(x0=0, x1=20, cap=4, radius=200, scalar=False):
    t=tkinter.Tcl();state={};nets={'tap0':'clk','tap1':'clk_t1','gated':'icg_GCLK'};insts={}
    for i,(stage,x,net,hard) in enumerate([(0,x0,'tap0',False),(1,x1,'tap0',False),(2,10,'gated',False),(3,10,'tap0',True)]):
        it=f'it{i}';inst=f'inst{i}';master=f'master{i}'
        state[it]=net;name=(f'u_bound.u_pd23_owner_data_225.r\\[{stage}\\]$_DFF_P_' if scalar else f'u_bound.u_d3_test.r\\[{stage}\\]\\[7\\]$_DFF_P_')
        insts[inst]={'name':name, 'xy':(x,0),'master':master,'hard':hard}
        def iterm(method,*args,it=it,inst=inst):
            if method=='getNet':return state[it]
            if method=='getInst':return inst
            if method=='isInputSignal':return 1
            if method=='isOutputSignal':return 0
            if method=='disconnect':state[it]='NULL';return ''
            if method=='connect':state[it]=args[0];return ''
            raise ValueError(method)
        def instance(method,*args,inst=inst):
            a=insts[inst]
            return {'getName':a['name'],'getLocation':a['xy'],'getMaster':a['master']}[method]
        def mast(method,*args,inst=inst):
            return int(insts[inst]['hard']) if method=='isBlock' else 'DFFHQNx1_ASAP7_75t_R'
        t.createcommand(it,iterm);t.createcommand(inst,instance);t.createcommand(master,mast)
    for net,name in nets.items():
        def ncmd(method,*args,net=net,name=name):
            if method=='getName':return name
            if method=='getITerms':return tuple(it for it,n in state.items() if n==net)
            raise ValueError(method)
        t.createcommand(net,ncmd)
    t.eval('namespace eval sta {};namespace eval ord {}')
    t.createcommand('all_registers',lambda *args:tuple(state));t.createcommand('sta::sta_to_db_pin',lambda p:p)
    t.createcommand('ord::get_db_tech',lambda:'tech');t.createcommand('tech',lambda *args:1)
    t.setvar('ct_taps',(('clk','tap0',0,0),('clk_t1','tap1',20,0)))
    t.setvar('env(OT_TAP_MAX_SINKS)',cap);t.setvar('env(OT_TAP_CHAIN_RADIUS_UM)',radius);t.setvar('env(OT_TAP_CHAIN_MAX_GROUP)',min(24,max(2,cap)))
    # Production files are sourced from an ORFS proc, not the global scope.
    t.eval('proc load_helper {file} {source $file}')
    t.call('load_helper',str(HELPER));t.call('::ot_tap_chain::capture','tap0')
    state['it1']='tap1'  # ordinary nearest-tap split between capture and affinity
    return t,state,insts


def test_bit_chain_joins_without_crossing_gate_or_hard_clock():
    t,state,_=fixture();t.call('::ot_tap_chain::apply')
    assert state['it0']==state['it1']
    assert state['it2']=='gated' and state['it3']=='tap0'
    assert int(t.getvar('::ot_tap_chain::moved'))==1


def test_capacity_is_not_exceeded():
    t,state,_=fixture(cap=2);state['filler']='tap1';t.createcommand('filler',lambda method:1 if method=='isInputSignal' else 0);before=dict(state);t.call('::ot_tap_chain::apply')
    assert state==before


def test_long_chain_does_not_grow_a_long_clock_branch():
    t,state,_=fixture(x1=600,radius=100);t.setvar('ct_taps',(('clk','tap0',0,0),('clk_t1','tap1',600,0)))
    before=dict(state);t.call('::ot_tap_chain::apply');assert state==before


def test_eligible_pin_that_moves_behind_a_gate_is_refused():
    t,state,_=fixture();state['it1']='gated'
    with pytest.raises(tkinter.TclError,match='declared source family'):t.call('::ot_tap_chain::apply')


def test_master_replacement_is_refused():
    t,state,insts=fixture();insts['inst1']['hard']=True
    with pytest.raises(tkinter.TclError,match='master changed'):t.call('::ot_tap_chain::apply')


def test_plan_exports_are_opt_in_and_cannot_expand_radius_or_capacity():
    import sys
    sys.path.insert(0,str(Path(__file__).parent))
    from gen_phys import tap_chain_affinity_exports
    assert tap_chain_affinity_exports({'clock':{}})==[]
    lines=tap_chain_affinity_exports({'clock':{'tap_radius_um':200,'tap_max_sinks':1200,'tap_chain_affinity':{'radius_um':180,'max_group':128}}})
    assert 'export OT_TAP_CHAIN_AFFINITY = 1' in lines and 'export OT_TAP_CHAIN_MAX_GROUP = 128' in lines
    for spec in [{'radius_um':201},{'max_group':1201}]:
        with pytest.raises(ValueError):tap_chain_affinity_exports({'clock':{'tap_radius_um':200,'tap_max_sinks':1200,'tap_chain_affinity':spec}})


def test_scalar_generated_delay_is_grouped_by_full_bit_prefix():
    t,state,_=fixture(scalar=True);t.call('::ot_tap_chain::apply')
    assert state['it0']==state['it1'] and state['it2']=='gated' and state['it3']=='tap0'


def test_identity_change_is_refused():
    t,state,insts=fixture();insts['inst1']['name']+='_renamed'
    with pytest.raises(tkinter.TclError,match='identity changed'):t.call('::ot_tap_chain::apply')


def test_terminal_identity_matches_exact_bit_or_scalar_prefix():
    t,_,_=fixture()
    for name,expected in [('u_bound.u_d68_test.q[452]$_DFF_P_', ('u_bound.u_d68_test.r','terminal','452')), ('u_bound.u_pd23_owner_data_225.q$_DFF_P_', ('u_bound.u_pd23_owner_data_225.r','terminal','scalar'))]:
        assert tuple(t.call('::ot_tap_chain::identity',name))==expected
    assert not t.call('::ot_tap_chain::identity','u_bound.u_d68_test.q[2][3]$_DFF_P_')

@pytest.mark.parametrize('scalar',[False,True])
def test_terminal_register_is_joined_with_its_real_preceding_chain(scalar):
    t,state,insts=fixture(scalar=scalar)
    insts['inst1']['name']=('u_bound.u_pd23_owner_data_225.q$_DFF_P_' if scalar else 'u_bound.u_d3_test.q\\[7\\]$_DFF_P_')
    insts['inst2']['name']='unrelated_gate';insts['inst3']['name']='unrelated_hard'
    state['it1']='tap0';t.call('::ot_tap_chain::capture','tap0');state['it1']='tap1'
    t.call('::ot_tap_chain::apply')
    assert state['it0']==state['it1'] and state['it2']=='gated'


def test_terminal_cannot_skip_preceding_stage_behind_gated_source():
    t,state,insts=fixture()
    insts['inst1']['name']='u_bound.u_d3_test.q[7]$_DFF_P_'
    insts['inst3']['name']='unrelated_hard'
    state['it1']='tap0';t.call('::ot_tap_chain::capture','tap0');state['it1']='tap1'
    before=dict(state);t.call('::ot_tap_chain::apply');assert state==before


def test_existing_coherent_run_is_indivisible_when_whole_join_is_impossible():
    t,state,insts=fixture(cap=6,radius=100)
    state['it1']='tap0';state['it2']='tap0';insts['inst2']['xy']=(500,0)
    t.call('::ot_tap_chain::capture','tap0');state['it1']='tap1';state['it2']='tap1'
    t.setvar('ct_taps',(('clk','tap0',0,0),('clk_t1','tap1',500,0)))
    before=dict(state);t.call('::ot_tap_chain::apply');assert state==before

@pytest.mark.parametrize('pair',['crh','crl','twl','twh'])
def test_literal_two_relay_family_keeps_bits_separate_and_joins_only_actual_source(pair):
    t,state,insts=fixture()
    for i in [0,1]:insts[f'inst{i}']['name']=f'u_bound.u_u_suvm_u_vm8q_u_{pair}{i+1}.q[87]$_DFF_P_'
    state['it1']='tap0';t.call('::ot_tap_chain::capture','tap0');state['it1']='tap1'
    t.call('::ot_tap_chain::apply');assert state['it0']==state['it1'] and state['it2']=='gated'
    ident=tuple(t.call('::ot_tap_chain::identity',f'u_bound.u_u_suvm_u_vm8q_u_{pair}1.q[88]$_DFF_P_'))
    assert ident[2]=='88'
    assert not t.call('::ot_tap_chain::identity',f'u_bound.u_u_suvm_u_vm8q_u_{pair}3.q[87]$_DFF_P_')


def test_v4n_ts_export_only_for_explicit_matching_type():
    import sys
    sys.path.insert(0, str(HELPER.parent))
    import gen_phys

    spec = {}
    row = {"clock": {"tap_chain_affinity": spec}}
    export = "export OT_TAP_CHAIN_V4N_TS = 1"
    assert export not in gen_phys.tap_chain_affinity_exports(row, "kv3_pv_v4n")
    spec["v4n_ts_relays"] = True
    assert export in gen_phys.tap_chain_affinity_exports(row, "kv3_pv_v4n")
    for other in (None, "kv3_pv_v4ne"):
        with pytest.raises(ValueError, match="requires kv3_pv_v4n"):
            gen_phys.tap_chain_affinity_exports(row, other)
    for invalid in (1, "true", None):
        spec["v4n_ts_relays"] = invalid
        with pytest.raises(ValueError, match="boolean"):
            gen_phys.tap_chain_affinity_exports(row, "kv3_pv_v4n")


@pytest.mark.parametrize("strip,width", [("g0_j_ts0_0", 1024), ("g2_j_ts0_1", 512)])
def test_v4n_ts_relay_identity(monkeypatch, strip, width):
    monkeypatch.setenv("OT_TAP_CHAIN_V4N_TS", "0")
    t, _, _ = fixture()
    prefix = f"u_bound.u_y_xd_pv_u_{strip}"
    def ident(name):
        return t.call("::ot_tap_chain::identity", name)
    name = prefix + "_0.q[510]$_DFF_P_"
    assert not ident(name)
    t.setvar("env(OT_TAP_CHAIN_V4N_TS)", "1")
    monkeypatch.setenv("DESIGN_NAME", "kv3_pv_v4ne")
    t.setvar("env(DESIGN_NAME)", "kv3_pv_v4ne")
    assert not ident(name)
    t.setvar("env(DESIGN_NAME)", "kv3_pv_v4n")
    for stage in (0, 1):
        for bit in (0, 510, width - 1):
            raw = rf"{prefix}_{stage}.q\[{bit}\]$_DFF_P_"
            assert tuple(map(str, ident(raw))) == (prefix, str(stage), str(bit))
    for wrong in (name.replace(strip, "g2_j_ts0_0"), name.replace("[510]", f"[{width}]"),
                  name.replace("_0.q", "_2.q"), name.replace("_P_", "_PN0_"),
                  "other." + name, name + "_dup"):
        assert not ident(wrong)


@pytest.mark.parametrize("cap,radius,bit,joined", [(4, 200, 510, True), (4, 100, 510, False),
                                                    (2, 200, 510, False), (4, 200, 511, False)])
def test_v4n_ts_relay_preserves_reach_capacity_bit_and_clock_source(monkeypatch, cap, radius, bit, joined):
    monkeypatch.setenv("OT_TAP_CHAIN_V4N_TS", "1")
    monkeypatch.setenv("DESIGN_NAME", "kv3_pv_v4n")
    t, state, insts = fixture(x1=151, cap=cap, radius=radius)
    t.setvar("ct_taps", (("clk", "tap0", 0, 0), ("clk_t1", "tap1", 151, 0)))
    for i in range(4):
        insts[f"inst{i}"]["name"] = f"u_bound.u_y_xd_pv_u_g2_j_ts0_1_{i%2}.q[{bit if i==1 else 510}]$_DFF_P_"
    state["it1"] = "tap0"
    t.call("::ot_tap_chain::capture", "tap0")
    state["it1"] = "tap1"
    if cap == 2:
        state["filler"] = "tap1"
        t.createcommand("filler", lambda method: int(method == "isInputSignal"))
    t.call("::ot_tap_chain::apply")
    assert (state["it0"] == state["it1"]) is joined
    assert state["it2"] == "gated" and state["it3"] == "tap0"
