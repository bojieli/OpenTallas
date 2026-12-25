import copy
from types import SimpleNamespace
import pytest
import start_provider_plan as SP


def fixture():
    pin=dict(name='cland_tstart_in',xy_um=[100,0])
    p=SimpleNamespace(ptype=lambda n:dict(clock=dict(landing_contract=dict(pins=[pin]))),to_die=lambda n,q:q,
       clock=dict(landing_network=dict(start_tree=dict(uses=[dict(part='real',pin='cland_tstart_in',net='pst_r')]))))
    nodes=[dict(id='a',region='st:a',rect_um=[0,0,4,1],clock_node='ba',clock_node_xy_um=[0,0],clock_port='ca',flops=3,parent=None,root=True),
           dict(id='b',region='st:b',rect_um=[50,0,54,1],clock_node='bb',clock_node_xy_um=[50,0],clock_port='cb',flops=3,parent='st:a',root=False)]
    def edge(**kw):return dict(max_hop_um=405,source_registered=True,capture_registered=True,**kw)
    edges=[edge(src_stage='a',dst_stage='b',src_rect_um=nodes[0]['rect_um'],dst_rect_um=nodes[1]['rect_um']),
           edge(src_stage='b',part='real',pin='cland_tstart_in',net='pst_r',src_rect_um=nodes[1]['rect_um'],dst_rect_um=[100,0,100,0])]
    return p,dict(form='emitted_start_stage_rows',nodes=nodes,edges=edges)


def test_complete_physical_provider_checks_actual_row_envelope():
    p,c=fixture();r=SP.check(p,c)
    assert not r['errors'] and r['stages']==2 and r['edges']==2 and r['max_hop_um']==55


@pytest.mark.parametrize('mutant',['gap','missing','boundary','fake_rect','wrong_parent','unregistered','reach_waiver'])
def test_provider_contract_fails_actual_geometry_and_graph_mutants(mutant):
    p,c=fixture()
    if mutant=='gap':c['nodes'][1]['rect_um'][:]=[450,0,454,1]
    if mutant=='missing':c['edges'].pop(0)
    if mutant=='boundary':c['edges'][-1]['net']='pst_wrong'
    if mutant=='fake_rect':c['edges'][-1]['dst_rect_um']=[55,0,55,0]
    if mutant=='wrong_parent':c['nodes'][1]['parent']='st:b'
    if mutant=='unregistered':c['edges'][0]['source_registered']=False
    if mutant=='reach_waiver':c['edges'][0]['max_hop_um']=500
    assert SP.check(p,c)['errors']


def relay_fixture():
    """a -> b at 460 um, carried by one REACH relay (R-REACH-1): a -> b#rl1 -> b"""
    p,c=fixture()
    c['nodes'][1]['rect_um'][:]=[460,0,464,1]
    c['edges'][0]['dst_rect_um']=c['nodes'][1]['rect_um'];c['edges'][-1]['src_rect_um']=c['nodes'][1]['rect_um']
    p.ptype=lambda n:dict(clock=dict(landing_contract=dict(pins=[dict(name='cland_tstart_in',xy_um=[500,0])])))
    c['edges'][-1]['dst_rect_um']=[500,0,500,0]
    rl=dict(id='b_rl1',region='st:b#rl1',kind='relay',relay_for='st:b',rect_um=[230,0,231.08,0.27],clock_node='bb',
            clock_node_xy_um=[229,0],clock_port='t_st_b_rl1__clk',flops=1,parent='st:a',root=False)
    c['nodes'].append(rl);c['nodes'][1].update(fed_by='st:b#rl1',relay_cycles=1)
    e0=c['edges'][0]
    c['edges'][0]=dict(e0,dst_stage='b_rl1',dst_rect_um=rl['rect_um'])
    c['edges'].insert(1,dict(e0,src_stage='b_rl1',src_rect_um=rl['rect_um']))
    return p,c


def test_relay_chain_carries_long_parent_edge():
    p,c=relay_fixture();r=SP.check(p,c)
    assert not r['errors'] and r['relays']==1 and r['max_hop_um']<=405
    p,c=relay_fixture();c['nodes'].pop();c['nodes'][1].pop('fed_by');c['nodes'][1].pop('relay_cycles')
    c['edges'][0]=dict(c['edges'][0],dst_stage='b',dst_rect_um=c['nodes'][1]['rect_um']);c['edges'].pop(1)
    assert any('exceeds405' in e for e in SP.check(p,c)['errors'])      # without the relay the hop fails


@pytest.mark.parametrize('mutant',['cycles','relay_for','orphan','no_fed_by','relay_root'])
def test_relay_chain_mutants_fail(mutant):
    p,c=relay_fixture()
    if mutant=='cycles':c['nodes'][1]['relay_cycles']=2
    if mutant=='relay_for':c['nodes'][2]['relay_for']='st:a'
    if mutant=='orphan':c['nodes'].append(dict(c['nodes'][2],id='x_rl1',region='st:x#rl1'))
    if mutant=='no_fed_by':c['nodes'][1].pop('fed_by')
    if mutant=='relay_root':c['nodes'][2]['root']=True
    assert SP.check(p,c)['errors']


def test_rehome_feeds_each_stage_from_the_nearest_declared_raw_export(monkeypatch):
    p, c = fixture()
    uses = p.clock['landing_network']['start_tree']['uses']
    uses.append(dict(part='old', pin='rst_start_raw_9', net='wr_old__rst_start_raw_9'))
    p.parts = {'near': dict(type='T'), 'old': dict(type='T')}
    raw = dict(clock=dict(landing_network=dict(start_tree=dict(uses=uses, open=[]))))
    monkeypatch.setattr(SP.S, 'Plan', lambda *a: p)
    monkeypatch.setattr(SP, 'declared_raw_exports', lambda P: [('near', 'rst_start_raw_0', [60, 0, 60, 0], 7),
                                                               ('old', 'rst_start_raw_9', [900, 0, 900, 0], 3)])
    stages = dict(root_settle=88, stages=[dict(id='a', root=True, rect_um=[0, 0, 4, 1]),
                                          dict(id='b', root=False, rect_um=[50, 0, 54, 1])])
    out, doc, rep = SP.rehome_reset(raw, stages)
    st = out['clock']['landing_network']['start_tree']
    assert [s['reset_source']['part'] for s in doc['stages']] == ['near', 'near']
    assert {(u['part'], u['pin']) for u in st['uses']} == {('real', 'cland_tstart_in'), ('near', 'rst_start_raw_0')}
    assert st['open'] == [dict(part='old', pin='rst_start_raw_9')]
    assert rep['exports_used'] == 1 and rep['over_reach'] == 0 and rep['max_hop_um'] <= 405
    assert rep['settle_guard_ok'] and rep['raw_release_span'] == 0 and not rep['phase_timing_qualified']
    assert 'reset_source' not in stages['stages'][0] and len(raw['clock']['landing_network']['start_tree']['uses']) == 2


def test_relay_over_reach_covers_output_and_reset_edges(monkeypatch):
    p, c = fixture()
    p.ptype = lambda n: dict(clock=dict(landing_contract=dict(pins=[dict(name='cland_tstart_in', xy_um=[900, 0]),
                                                                     dict(name='rst_start_raw_0', xy_um=[700, 0])])))
    c['edges'][-1]['dst_rect_um'] = [900, 0, 900, 0]
    c['edges'].append(dict(signal='reset', part='real', pin='rst_start_raw_0', net='wr', dst_stage='b',
                           src_rect_um=[700, 0, 700, 0], dst_rect_um=c['nodes'][1]['rect_um'], max_hop_um=405,
                           source_registered=True, capture_registered=True))
    p.clock['landing_network']['start_tree']['uses'].append(dict(part='real', pin='rst_start_raw_0', net='wr'))
    p.clock['landing_network']['start_tree']['provider'] = c
    assert SP.check(p, c)['errors']
    monkeypatch.setattr(SP.S, 'Plan', lambda *a: p)
    raw = dict(clock=dict(landing_network=p.clock['landing_network']))
    side = dict(count_aligned=dict(regions={'st:a': dict(pad=0), 'st:b': dict(pad=0), 'real': dict(pad=0)}))
    out, s2, rep = SP.relay_over_reach(raw, side, move=False)
    assert rep['provider_check']['errors'] == 0, rep['provider_check']
    assert rep['output_relays'] >= 2 and rep['reset_relays'] >= 1 and rep['stage_relays'] == 0
    assert s2['count_aligned']['regions']['real']['pad'] == rep['output_relays'] == rep['start_cycles_added_max_part']
    assert side['count_aligned']['regions']['real']['pad'] == 0 and rep['count_align_rebind_required']


def test_output_stage_is_moved_toward_its_pin_instead_of_relayed(monkeypatch):
    p, c = fixture()
    p.ptype = lambda n: dict(clock=dict(landing_contract=dict(pins=[dict(name='cland_tstart_in', xy_um=[600, 0])])))
    c['edges'][-1]['dst_rect_um'] = [600, 0, 600, 0]
    p.clock['landing_network']['start_tree']['provider'] = c
    monkeypatch.setattr(SP.S, 'Plan', lambda *a: p)
    side = dict(count_aligned=dict(regions={'st:a': dict(pad=0), 'st:b': dict(pad=0), 'real': dict(pad=0)}))
    out, s2, rep = SP.relay_over_reach(dict(clock=dict(landing_network=p.clock['landing_network'])), side)
    assert rep['moved_leaf_stages'] == 1 and rep['output_relays'] == rep['stage_relays'] == 0
    assert rep['provider_check']['errors'] == 0 and s2 == side and rep['start_cycles_added_max_part'] == 0


# --- #779 follow-up: output-stage moves and relay chains reserve the real cells, not 1.08 um per flop ---
import start_cell_geom as G
import reach_relay_plan as R2


def _spy(monkeypatch, widths):
    real = R2.free_rect
    monkeypatch.setattr(R2, 'free_rect', lambda cxy, taken, ok, n=1, width=None: (widths.append((n, width)), real(cxy, taken, ok, n, width))[1])


def _moved(monkeypatch):
    p, c = fixture()
    p.ptype = lambda n: dict(clock=dict(landing_contract=dict(pins=[dict(name='cland_tstart_in', xy_um=[600, 0])])))
    c['edges'][-1]['dst_rect_um'] = [600, 0, 600, 0]
    p.clock['landing_network']['start_tree']['provider'] = c
    monkeypatch.setattr(SP.S, 'Plan', lambda *a: p)
    side = dict(count_aligned=dict(regions={'st:a': dict(pad=0), 'st:b': dict(pad=0), 'real': dict(pad=0)}))
    return SP.relay_over_reach(dict(clock=dict(landing_network=p.clock['landing_network'])), side)


@pytest.mark.parametrize('model', ['real', 'legacy'])
def test_moved_output_stage_reserves_the_model_width(monkeypatch, model):
    saved = G.model()
    G.set_model(model)
    try:
        widths = []
        _spy(monkeypatch, widths)
        out, s2, rep = _moved(monkeypatch)
        assert rep['moved_leaf_stages'] == 1 and widths
        assert all(w == pytest.approx(G.row_width_um(n)) for n, w in widths)
        if model == 'real':
            assert all(w > n * 1.08 + 1e-6 for n, w in widths)
    finally:
        G.set_model(saved)


@pytest.mark.parametrize('model', ['real', 'legacy'])
def test_relay_chain_rows_reserve_the_model_width(monkeypatch, model):
    saved = G.model()
    G.set_model(model)
    try:
        widths = []
        _spy(monkeypatch, widths)
        p, c = fixture()
        p.ptype = lambda n: dict(clock=dict(landing_contract=dict(pins=[dict(name='cland_tstart_in', xy_um=[900, 0])])))
        c['edges'][-1]['dst_rect_um'] = [900, 0, 900, 0]
        p.clock['landing_network']['start_tree']['provider'] = c
        monkeypatch.setattr(SP.S, 'Plan', lambda *a: p)
        raw = dict(clock=dict(landing_network=p.clock['landing_network']))
        side = dict(count_aligned=dict(regions={'st:a': dict(pad=0), 'st:b': dict(pad=0), 'real': dict(pad=0)}))
        SP.relay_over_reach(raw, side, move=False)
        assert widths and all(w == pytest.approx(G.row_width_um(n)) for n, w in widths)
    finally:
        G.set_model(saved)
