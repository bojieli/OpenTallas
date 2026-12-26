from types import SimpleNamespace
import sys
import pytest
import landing_route


def fixture(monkeypatch, edges, uses=()):
    monkeypatch.setitem(sys.modules,'landing_contract',SimpleNamespace(check=lambda p:dict(errors=[])))
    types = {'src':{'clock':{'landing_contract':{'pins':[
        dict(name='fwd',dir='out',kind='clock',layer='M7',xy_um=[2,2])]} }},
        'dst':{'clock':{'landing_contract':{'pins':[
        dict(name='rx',dir='in',kind='clock',layer='M7',xy_um=[3,3]),
        dict(name='start',dir='in',kind='ctl',layer='M7',xy_um=[4,4])]} }}}
    return SimpleNamespace(types=types,parts={'a':{'type':'src'},'b':{'type':'dst'},
        'c':{'type':'dst'},'d':{'type':'src'}},clock={'landing_network':{'edges':edges,
        'start_tree':{'uses':list(uses)}}})


def edge(name,src,dst):
    return dict(id=name,src=dict(part=src,bus='fwd'),dst=dict(part=dst,bus='rx'))


def test_one_real_source_fanout_is_one_electrical_net(monkeypatch):
    p=fixture(monkeypatch,[edge('two','a','b'),edge('one','a','c')])
    n=landing_route.network(p)
    assert n['wires']==['landing_one']
    assert n['bindings']['a']['fwd']==n['bindings']['b']['rx']==n['bindings']['c']['rx']


def test_two_real_sources_cannot_be_shortened_together(monkeypatch):
    p=fixture(monkeypatch,[edge('one','a','b'),edge('two','d','b')])
    with pytest.raises(ValueError,match='2 drivers'):
        landing_route.network(p)


def test_start_boundary_is_explicit_provisional_not_tied(monkeypatch):
    p=fixture(monkeypatch,[edge('one','a','b')],[dict(part='b',pin='start',net='pst_b')])
    n=landing_route.network(p)
    assert n['provisional']==['pst_b'] and 'pst_b' not in n['wires']
    assert n['bindings']['b']['start']=='pst_b'


def test_start_boundary_cannot_replace_existing_receiver(monkeypatch):
    p=fixture(monkeypatch,[edge('one','a','b')],[dict(part='b',pin='rx',net='pst_b')])
    with pytest.raises(ValueError,match='conflicts'):
        landing_route.network(p)


def test_unknown_physical_endpoint_fails(monkeypatch):
    e=edge('one','a','b');e['dst']['bus']='missing'
    with pytest.raises(ValueError,match='unknown physical'):
        landing_route.network(fixture(monkeypatch,[e]))


def test_route_optin_connects_exact_scalar_pins_and_exposes_boundary(monkeypatch):
    import die_trial as DT
    p=fixture(monkeypatch,[edge('one','a','b')],[dict(part='b',pin='start',net='pst_b')])
    p.name='t';p.ports={}
    monkeypatch.setattr(DT,'standin_module_names',lambda p:{tn:'m_'+tn for tn in p.types})
    default,_=DT.route_netlist(p,{tn:{} for tn in p.types})
    assert 'landing_' not in default and 'pst_b' not in default
    active,_=DT.route_netlist(p,{tn:{} for tn in p.types},landing_infra=True)
    assert 'input pst_b;' in active and '.start(pst_b)' in active
    assert '.fwd(landing_one)' in active and '.rx(landing_one)' in active
    assert "1'b" not in active


def test_abstract_optin_has_exact_physical_pin_rectangle(monkeypatch):
    """the die trial's pin box is the one landing_contract.io_tcl places: snapped to the track, same width and height"""
    import re
    import die_trial as DT
    import landing_contract as LC
    p=fixture(monkeypatch,[])
    monkeypatch.setitem(sys.modules,'landing_contract',LC)
    p.layers={'M7':dict(dir='V',pitch_um=.064,offset_um=.032),'M6':dict(dir='H',pitch_um=.064,offset_um=.032)}
    p.types['src']['clock']['landing_contract']['pins'].append(dict(name='st',dir='in',kind='ctl',layer='M6',xy_um=[5,5.01]))
    p.layer_budget={'partition_signal_max':'M7'}
    p.types['src'].update(outline_um=[100,100],module='m')
    monkeypatch.setattr(DT.gen_phys,'type_pins',lambda p,t:[])
    monkeypatch.setattr(DT.gen_phys,'tap_pins',lambda p,t:[])
    default,_=DT.abstract_lef(p,'src')
    active,_=DT.abstract_lef(p,'src',landing_infra=True)
    assert 'PIN fwd' not in default
    assert 'PIN fwd' in active and 'DIRECTION OUTPUT' in active
    assert 'RECT 2.0000 1.7840 2.0320 2.2160' in active          # x 2.000 -> track 2.016, 32 nm wide
    placed={m[1]:(m[2],*map(float,m.groups()[2:])) for m in re.finditer(
        r'-pin_name \{(\w+)\} -layer (\w+) -location \{(\S+) (\S+)\} -pin_size \{(\S+) (\S+)\}',LC.io_tcl(p,'src'))}
    drawn={m[1]:(m[2],*map(float,m.groups()[2:])) for m in re.finditer(
        r'PIN (\w+)\n(?:(?!END).*\n)*? *LAYER (\w+) ;\n *RECT (\S+) (\S+) (\S+) (\S+) ;',active) if m[1] in placed}
    assert set(placed)==set(drawn)=={'fwd','st'}
    for n,(layer,x,y,w,h) in placed.items():
        assert drawn[n][0]==layer and drawn[n][1:]==pytest.approx((x-w/2,y-h/2,x+w/2,y+h/2),abs=1e-4)


def test_real_start_launch_is_output_boundary_not_an_input_driver(monkeypatch):
    import die_trial as DT
    p=fixture(monkeypatch,[],[dict(part='a',pin='fwd',net='rs_a'),
                            dict(part='b',pin='start',net='pst_b')])
    p.name='t';p.ports={}
    monkeypatch.setattr(DT,'standin_module_names',lambda p:{tn:'m_'+tn for tn in p.types})
    n=landing_route.network(p)
    assert n['boundary_outputs']==['rs_a'] and n['boundary_inputs']==['pst_b']
    v,_=DT.route_netlist(p,{tn:{} for tn in p.types},landing_infra=True)
    assert 'output rs_a;' in v and 'input rs_a;' not in v and '.fwd(rs_a)' in v


def test_real_child_and_virtual_start_fanout_share_single_output_connection(monkeypatch):
    import die_trial as DT
    p=fixture(monkeypatch,[edge('real_child','a','b')],
              [dict(part='a',pin='fwd',net='rs_a'),dict(part='c',pin='start',net='pst_c')])
    p.name='t';p.ports={}
    monkeypatch.setattr(DT,'standin_module_names',lambda p:{tn:'m_'+tn for tn in p.types})
    n=landing_route.network(p)
    assert n['boundary_aliases']=={'rs_a':'landing_real_child'}
    assert n['bindings']['a']=={'fwd':'landing_real_child'}
    v,_=DT.route_netlist(p,{tn:{} for tn in p.types},landing_infra=True)
    assert 'assign rs_a = landing_real_child;' in v and 'output rs_a;' in v
    assert v.count('.fwd(landing_real_child)')==1 and '.fwd(rs_a)' not in v
    assert 'input rs_a;' not in v


def test_monitor_route_uses_segments_and_exact_fixed_access_sites(monkeypatch):
    import die_trial as DT
    import sta_landing_top

    sites = [
        dict(id=f'rl_a_{index}', kind='fwd_clock_relay', xy_um=[x, 6.345])
        for index, x in enumerate((40.0, 80.0), 1)
    ]
    edges = [
        dict(id=f'cland_mon_{bus}__a', src=dict(part='a', bus=bus), dst=dict(part='b', bus=bus),
             kind='clock' if bus == 'clk' else 'ctl', relay_group='cland_mon__a', relays=sites)
        for bus in ('ready', 'fault', 'clk')
    ]
    plan = fixture(monkeypatch, edges)
    for typ, direction in (('src', 'out'), ('dst', 'in')):
        pins = plan.types[typ]['clock']['landing_contract']['pins']
        pins.extend(dict(name=bus, dir=direction) for bus in ('ready', 'fault', 'clk'))

    network = landing_route.network(plan)
    relays = network['monitor_relays']
    assert network['edges'] == 3
    assert len(network['wires']) == 9
    for bus in ('ready', 'fault', 'clk'):
        assert network['bindings']['a'][bus] == relays['u_cland_rl1_a']['bindings'][f'{bus}_i']
        assert relays['u_cland_rl1_a']['bindings'][f'{bus}_o'] == relays['u_cland_rl2_a']['bindings'][f'{bus}_i']
        assert relays['u_cland_rl2_a']['bindings'][f'{bus}_o'] == network['bindings']['b'][bus]
        assert network['bindings']['a'][bus] != network['bindings']['b'][bus]

    plan.name = 'example'
    plan.ports = {}
    monkeypatch.setattr(DT, 'standin_module_names', lambda p: {tn: 'm_' + tn for tn in p.types})
    routed, _ = DT.route_netlist(plan, {tn: {} for tn in plan.types}, landing_infra=True)
    assert routed.count('ot_landing_monitor_fwd_route u_cland_rl') == 2
    first = relays['u_cland_rl1_a']
    assert landing_route.monitor_route_origin(first) == pytest.approx((37.84, 6.21))
    lef = landing_route.monitor_route_lef({first['form']})
    assert 'SIZE 4.3200 BY 0.2700' in lef
    assert all(f'PIN {bus}_{suffix}' in lef for bus in ('ready', 'fault', 'clk') for suffix in ('i', 'o'))
    with pytest.raises(ValueError, match='actual mapped and clocked relay cells'):
        sta_landing_top.apply('', network, None)


def provider_fixture(monkeypatch):
    uses = [dict(part='b', pin='cland_tstart_in', net='pst_b'),
            dict(part='a', pin='rst_start_raw_0', net='wr_a__rst_start_raw_0')]
    p = fixture(monkeypatch, [edge('one', 'a', 'b')], uses)
    p.types['src']['clock']['landing_contract']['pins'].append(
        dict(name='rst_start_raw_0', dir='out', kind='ctl', layer='M7', xy_um=[10, 0]))
    p.types['dst']['clock']['landing_contract']['pins'].append(
        dict(name='cland_tstart_in', dir='in', kind='ctl', layer='M7', xy_um=[120, 0]))
    p.ptype = lambda n: p.types[p.parts[n]['type']]
    p.to_die = lambda n, q: q
    import start_provider_plan as SP
    stage = dict(region='st:h', node_cell='b0', node_xy_um=[20, 0], clock_port='t_st_h__clk', module='m', flops=8,
                 parent=None, root=True, id='h', rect_um=[20, 0, 28.64, 0.27],
                 reset_source=dict(part='a', port='rst_start_raw_0'))
    kid = dict(stage, id='h_0', region='st:h0', parent='st:h', root=False, flops=4, rect_um=[60, 0, 64.32, 0.27])
    raw = dict(clock=dict(landing_network=p.clock['landing_network']))
    doc = dict(schema='ot_start_stages/1', stages=[stage, kid], die_inputs=[],
               die_outputs=[dict(port='st:h0->b', dst_part='b', net='pst_b', stage='h_0')])
    monkeypatch.setattr(SP.S, 'Plan', lambda r: p)
    out = SP.materialize(raw, doc)
    return p, out['clock']['landing_network']['start_tree']['provider']


def test_emitted_start_provider_turns_every_boundary_into_an_internal_net(monkeypatch):
    import die_trial as DT
    p, provider = provider_fixture(monkeypatch)
    p.name = 't'; p.ports = {}
    monkeypatch.setattr(DT, 'standin_module_names', lambda p: {tn: 'm_' + tn for tn in p.types})
    p.clock['landing_network']['start_tree']['provider'] = provider
    n = landing_route.network(p)
    assert n['provisional'] == [] and n['boundary_inputs'] == [] and n['start_edges'] == 4
    a = n['start_anchors']
    assert a['u_st_h']['bindings']['rst_i'] == a['u_st_h_0']['bindings']['rst_i'] == n['bindings']['a']['rst_start_raw_0']
    assert a['u_st_h']['bindings']['start_o'] == a['u_st_h_0']['bindings']['start_i']
    assert a['u_st_h_0']['bindings']['start_o'] == n['bindings']['b']['cland_tstart_in']
    v, _ = DT.route_netlist(p, {tn: {} for tn in p.types}, landing_infra=True)
    assert 'input pst_b' not in v and v.count('ot_landing_start_route_') == 2
    lef = landing_route.start_route_lef(a.values())
    assert 'MACRO ot_landing_start_route_160s' in lef and 'MACRO ot_landing_start_route_80s' in lef


@pytest.mark.parametrize('mutant', ['drop_use_edge', 'drop_reset', 'reach'])
def test_incomplete_start_provider_is_refused(monkeypatch, mutant):
    p, provider = provider_fixture(monkeypatch)
    if mutant == 'drop_use_edge':
        provider['edges'] = [e for e in provider['edges'] if e.get('pin') != 'cland_tstart_in']
    if mutant == 'drop_reset':
        provider['edges'] = [e for e in provider['edges'] if e.get('signal') != 'reset']
    if mutant == 'reach':
        provider['nodes'][1]['rect_um'][:] = [600, 0, 604.32, 0.27]
    p.clock['landing_network']['start_tree']['provider'] = provider
    with pytest.raises(ValueError, match='valid START provider'):
        landing_route.network(p)


def test_route_netlist_refuses_a_start_stage_pin_on_a_net_it_does_not_have(monkeypatch):
    """S81 form (12-22): a stage reset may name a net of the die reset wavefront.  Without --reset-infra that net does
    not exist in the netlist; the stage's rst_i would float on an undeclared wire.  Refused by name."""
    import die_trial as DT
    p, provider = provider_fixture(monkeypatch)
    p.name = 't'; p.ports = {}
    monkeypatch.setattr(DT, 'standin_module_names', lambda p: {tn: 'm_' + tn for tn in p.types})
    p.clock['landing_network']['start_tree']['provider'] = provider
    real = landing_route.network

    def with_wavefront_feed(P, *a, **k):
        n = real(P, *a, **k)
        n['start_anchors']['u_st_h_0']['bindings']['rst_i'] = 'rstw_a_rst_o_0'
        return n
    monkeypatch.setattr(landing_route, 'network', with_wavefront_feed)
    with pytest.raises(ValueError, match='START stage pins name a net the netlist does not have.*rstw_a_rst_o_0'):
        DT.route_netlist(p, {tn: {} for tn in p.types}, landing_infra=True)
    monkeypatch.setattr(landing_route, 'network', real)
    DT.route_netlist(p, {tn: {} for tn in p.types}, landing_infra=True)      # the declared form still builds
