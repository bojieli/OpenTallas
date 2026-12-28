import pytest
from types import SimpleNamespace as N
from collections import defaultdict
from clock_landing_verify import Verification


def vehicle(mutant=None,reset_tree=None):
    cells=[];counter=iter(range(100,10000));drv=defaultdict(list)
    def cell(path,module,inputs,outs,ytype=None):
        ports={**inputs,**{p:[next(counter) for _ in range(n)] for p,n in outs.items()}}
        c=N(path=path,module=module,ports=ports,kind='glue' if ytype else 'leaf',ytype=ytype,params={'K':-1 if path=='b2.u_cland_y2' else -2,'DEPTH':4})
        cells.append(c)
        for p in outs:
            for bit,n in enumerate(ports[p]):drv[n].append((len(cells)-1,p,bit))
        return c
    def boolean(name,typ,a,b=None):return cell(name,typ,{'A':[a],**({'B':[b]} if b is not None else {})},{'Y':1},typ).ports['Y'][0]
    aclk,bclk,rst=1,2,3
    ar=cell('a.u_rst_in','ot_dp_rrelay',{'clk':[aclk],'d':[rst]},{'q':1}).ports['q'][0]
    br=cell('b.u_rst_in','ot_dp_rrelay',{'clk':[bclk],'d':[rst]},{'q':1}).ports['q'][0]
    bt=cell('b.u_rrl_0','ot_dp_rrelay',{'clk':[bclk],'d':[br]},{'q':1}).ports['q'][0]
    if mutant and mutant.startswith('ca'):
        # MESO-INTEG-1 count-aligned form: root origin in a, child origin in b on the tree bus y, CA ring
        at=cell('a.u_rrl_0','ot_dp_rrelay',{'clk':[aclk],'d':[ar]},{'q':1}).ports['q'][0]
        ao=cell('a.u_cland_origin','ot_dp_landing_root',{'clk':[aclk],'rst_raw_n':[at if mutant!='ca_root_reset' else ar]},{'start':1}).ports['start'][0]
        bo=cell('b.u_cland_origin','ot_dp_landing_origin',{'clk':[bclk],'rst_raw_n':[bt],'p_start':[ao if mutant!='ca_pstart' else bt]},{'start':1}).ports['start'][0]
        ring=cell('b.u_cland_y','ot_dp_clk_landing_ca' if mutant!='ca_oldring' else 'ot_dp_clk_landing',
                  {'clk':[bclk],'fclk':[aclk],'t_rst_n':[ao],'rst_n':[bo if mutant!='ca_ring_raw' else bt],'d':[8,9]},{'q':2,'ready':1,'fault':1})
    else:
        ring=cell('b.u_cland_y','ot_dp_clk_landing',{'clk':[bclk],'fclk':[aclk],'rst_n':[bt],'d':[8,9]},{'q':2,'ready':1,'fault':1})
    if mutant and mutant.startswith('car'):
        # DIE-KV-3/CAORIGIN: b2 shares region h1 with b (origin, tree port p); b2's start is relayed b -> b2
        b2r=cell('b2.u_rst_in','ot_dp_rrelay',{'clk':[bclk],'d':[rst]},{'q':1}).ports['q'][0]
        b2t=cell('b2.u_rrl_0','ot_dp_rrelay',{'clk':[bclk],'d':[b2r]},{'q':1}).ports['q'][0]
        txr=bt
        if mutant in ('car_tx_relay','car_tx_relay_bad'):   # FABLE-TYPES-QC-WEST A: tx raw through one ot_dp_rrelay u_cland_rst_tx
            txr=cell('b.u_cland_rst_tx','ot_dp_rrelay',{'clk':[bclk],'d':[bt if mutant=='car_tx_relay' else rst]},{'q':1}).ports['q'][0]
        if mutant in ('car_tx_chain','car_tx_chain_bad','car_tx_chain_foreign'):
            # C-TXRAW-REACH: raw copy -> u_cland_rst_tx_s1 -> u_cland_rst_tx_s2 -> u_cland_rst_tx -> tx flop
            s1=cell('b.u_cland_rst_tx_s1' if mutant!='car_tx_chain_foreign' else 'b.u_other_rr','ot_dp_rrelay',
                    {'clk':[bclk],'d':[bt if mutant!='car_tx_chain_bad' else rst]},{'q':1}).ports['q'][0]
            s2=cell('b.u_cland_rst_tx_s2','ot_dp_rrelay',{'clk':[bclk],'d':[s1]},{'q':1}).ports['q'][0]
            txr=cell('b.u_cland_rst_tx','ot_dp_rrelay',{'clk':[bclk],'d':[s2]},{'q':1}).ports['q'][0]
        tx=cell('b.u_cland_rstart_tx','ot_dp_landing_relay',{'clk':[bclk],'rst_raw_n':[txr],'d':[bo]},{'q':1}).ports['q'][0]
        rx=cell('b2.u_cland_rstart_rx','ot_dp_landing_relay',{'clk':[bclk],'rst_raw_n':[b2t],'d':[tx if mutant!='car_skip_tx' else bo]},{'q':1}).ports['q'][0]
        cell('b2.u_cland_y2','ot_dp_clk_landing_ca',{'clk':[bclk],'fclk':[aclk],'t_rst_n':[ao],'rst_n':[rx if mutant!='car_ring_origin' else bo],'d':[10,11]},{'q':2,'ready':1,'fault':1})
    if mutant and mutant.startswith('ca_rfan'):
        # RING-RSTFAN-1: the origin's raw reset is a kept same-D copy u_cland_rfan_<bus>_<k> of the ring reset relay
        name='b.u_cland_rfan_z_1' if mutant=='ca_rfan_other_bus' else 'b.u_cland_rfan_y_1'
        cp=cell(name,'ot_dp_rrelay',{'clk':[bclk],'d':[rst if mutant=='ca_rfan_wrong_d' else br]},{'q':1}).ports['q'][0]
        next(c for c in cells if c.path=='b.u_cland_origin').ports['rst_raw_n']=[cp]
    if mutant=='fclk':ring.ports['fclk']=[bclk]
    if mutant=='reset_depth':ring.ports['rst_n']=[br]
    bc=cell('b.u_cland_collect_rst_n_t0','ot_dp_landing_collect',{'clk':[bclk],'rst_n':[bt],'ready_i':ring.ports['ready'],'fault_i':ring.ports['fault']},{'ready_o':1,'fault_o':1})
    bu=cell('b.u_cland_collect_rst_root_n','ot_dp_landing_collect',{'clk':[bclk],'rst_n':[br],'ready_i':bc.ports['ready_o'],'fault_i':bc.ports['fault_o']},{'ready_o':1,'fault_o':1})
    st,mclk=bu.ports['ready_o']+bu.ports['fault_o'],bclk
    if mutant and mutant.startswith('monrelay'):
        # R-REACH-1: the child status and its forwarded clock pass one planned top-level relay
        rl=cell('u_cland_rl1_b','ot_die_mon_relay_fwd',{'clk':[bclk if mutant!='monrelay_bad_clk' else aclk],
                'ready_i':bu.ports['ready_o'],'fault_i':bu.ports['fault_o']},{'ready_o':1,'fault_o':1,'clk_o':1})
        if mutant!='monrelay_bypassed':st,mclk=rl.ports['ready_o']+rl.ports['fault_o'],rl.ports['clk_o'][0]
        if mutant=='monrelay_swapped':   # relay ready_i <- child fault, fault_i <- child ready
            rl.ports['ready_i'],rl.ports['fault_i']=rl.ports['fault_i'],rl.ports['ready_i']
    if mutant and mutant.startswith('samerelay'):
        # same-region edge: one ot_die_mon_relay on the PARENT's region clock, then the parent's status face flops
        rl=cell('u_cland_rl1_b','ot_die_mon_relay',{'clk':[aclk if mutant!='samerelay_bad_clk' else bclk],
                'ready_i':bu.ports['ready_o'],'fault_i':bu.ports['fault_o']},{'ready_o':1,'fault_o':1})
        fq=[cell(f'a.u_cland_face_{k}_0','ot_dp_landing_face',{'clk':[aclk],'d':rl.ports[k+'_o']},{'q':1}).ports['q'][0]
            for k in ('ready','fault')]
    if mutant and mutant.startswith('samerelay'):
        r,f=fq
    else:
        mr=cell('a.u_cland_monitor_0','ot_dp_clk_landing',{'clk':[aclk],'fclk':[mclk],'rst_n':[ar],'d':st},{'q':2,'ready':1,'fault':1})
        r=boolean('a.and0','$logic_and',mr.ports['q'][0],mr.ports['ready'][0]);nf=boolean('a.not0','$logic_not',mr.ports['fault'][0]);r=boolean('a.and1','$logic_and',r,nf)
        f=boolean('a.or0','$logic_or',mr.ports['q'][1],mr.ports['fault'][0])
    ri,fi=[r],[f]
    if mutant and mutant.startswith('tie'):
        # QC-VERIFY-CHILD: type A has a second seam child port that instance a does not use (no edge)
        def use(name,value,rr,ff):
            return (boolean(name+'_o','$logic_or',boolean(name+'_n','$logic_not',value),rr),boolean(name+'_a','$logic_and',value,ff))
        r0,f0=use('a.use0','1',r,f)
        m1=cell('a.u_cland_monitor_1','ot_dp_clk_landing',{'clk':[aclk],'fclk':['0' if mutant!='tie_clock' else bclk],'rst_n':[ar],
                'd':['1' if mutant!='tie_ready' else '0','0']},{'q':2,'ready':1,'fault':1})
        r1=boolean('a.c1_and0','$logic_and',m1.ports['q'][0],m1.ports['ready'][0])
        r1=boolean('a.c1_and1','$logic_and',r1,boolean('a.c1_not','$logic_not',m1.ports['fault'][0]))
        f1=boolean('a.c1_or','$logic_or',m1.ports['q'][1],m1.ports['fault'][0])
        r1,f1=use('a.use1','0' if mutant!='tie_use' else '1',r1,f1)
        ri,fi=[r1,r0],[f1,f0]
    au=cell('a.u_cland_collect_rst_root_n','ot_dp_landing_collect',{'clk':[aclk],'rst_n':[ar],'ready_i':ri,'fault_i':fi},{'ready_o':1,'fault_o':1})
    if mutant=='status':au.ports['ready_i']=[f]
    rdy=au.ports['ready_o'][0]
    if mutant and mutant.startswith('relay') and mutant!='relay_missing':
        # ROW-18: reset-less face flop on the observer part's clock between the root collector and the observer AND
        rdy=cell('a.u_cland_up_ready_rly','ot_dp_landing_face',{'clk':[aclk if mutant!='relay_bad_clk' else bclk],
                 'd':[rdy if mutant!='relay_bad_d' else au.ports['fault_o'][0]]},{'q':1}).ports['q'][0]
        if mutant=='relay_bypassed':rdy=au.ports['ready_o'][0]
    ogf=boolean('a.obs_or','$or',8,au.ports['fault_o'][0]);ogr=boolean('a.obs_and','$and' if mutant!='observer' else '$or',9,rdy)
    obs=cell('a.u_sys_face','qfd_sys_face_lctx3_wrapped',{'obs_fault':[ogf],'seq_cfg_image_ready':[ogr]}, {})
    if mutant=='extra_start_reg':cell('b.u_cland_ws_z','ot_meso_wen_ff',{}, {'q':1})
    if mutant=='extra':cell('b.u_cland_unpriced','ot_dp_clk_landing',{}, {'q':1})
    tree=dict(root=[0,0],sync_stages=2,relays=[dict(name='u_rrl_0',q='rst_n_t0',d='rst_root_n',xy=[1,0])])
    A=dict(mask=dict(active=True),tree=tree,collector_root_node='rst_root_n',local_sources=[],children=[dict(part='b',node='rst_root_n',index=0,seam=True)])
    B=dict(mask=dict(active=True),tree=tree,collector_root_node='rst_root_n',local_sources=[dict(name='y',tap=0)],children=[])
    if mutant=='no_local_source':B['local_sources']=[]   # stale sidecar (DIE-S81-88 13:18 t52 x2 bus)
    if mutant=='representative_child':A['children'][0]['part']='representative_only'
    if mutant=='different_status_tap':
        bt1=cell('b.u_rrl_1','ot_dp_rrelay',{'clk':[bclk],'d':[br]},{'q':1}).ports['q'][0]
        tree['relays'].append(dict(name='u_rrl_1',q='rst_n_t1',d='rst_root_n',xy=[2,0]))
        B['local_sources'][0]['tap']=1;bc.path='b.u_cland_collect_rst_n_t1';bc.ports['rst_n']=[bt1]
    raw=dict(partitions=[dict(name='a',type='A',origin_um=[0,0]),dict(name='b',type='B',origin_um=[10,0])],partition_types=dict(A=dict(outline_um=[10,10]),B=dict(outline_um=[10,10],buses=[dict(name='y',face='W',window_um=[0,2])])),ports=[dict(id='p',src=dict(part='a',bus='x'),dst=dict(part='b',bus='y'))])
    table=dict(ports=[dict(port='p',src='a',dst='b',width=1)],regions=[dict(tag='h0',parts=['a']),dict(tag='h1',parts=['b'])],collector=dict(root='a',edges=[dict(src='b',dst='a',dst_index=0,seam=True)],types=dict(A=A,B=B),observer=dict(part='a',module=obs.module,instance_suffix='u_sys_face',fault_port='obs_fault',ready_port='seq_cfg_image_ready',
                                                                   **({'ready_relay':True} if mutant and mutant.startswith('relay') and mutant!='relay_unspecified' else {}))))
    if mutant and mutant.startswith('ca'):
        table['count_aligned']=dict(root='h0',ports={'p':dict(K=-2,depth=4,sched_lat=2,tree=True)},
                                    regions={'h0':dict(parent=None,tree_port=None,edge_fall=False,pad=0),
                                             'h1':dict(parent='h0',tree_port='p',edge_fall=False,pad=0)})
    if mutant and mutant.startswith('car'):
        raw['partitions'].append(dict(name='b2',type='B2',origin_um=[10,10]))
        raw['partition_types']['B2']=dict(outline_um=[10,10],buses=[dict(name='y2',face='W',window_um=[0,2])])
        raw['ports'].append(dict(id='p2',src=dict(part='a',bus='x2'),dst=dict(part='b2',bus='y2')))
        table['ports'].append(dict(port='p2',src='a',dst='b2',width=1))
        table['regions'][1]['parts']=['b','b2']
        table['collector']['types']['B2']=dict(mask=dict(active=False),tree=tree,local_sources=[dict(name='y2',tap=0)],children=[])
        if mutant.startswith('car_inactive'):
            # TOK-QC-4: the relay partition's type is an inactive landing type (collector tree None, QC slw_hc3)
            table['collector']['types']['B2']['tree']=None
        ca=table['count_aligned'];ca['ports']['p2']=dict(K=-1,depth=4,sched_lat=3,tree=False)
        ca['regions']['h0']['origin_part']='a';ca['regions']['h1']['origin_part']='b'
        if mutant!='car_no_parts':
            ca['parts']=dict(a=dict(region='h0',role='origin',src=None,stages=0),b=dict(region='h1',role='origin',src=None,stages=0),
                             b2=dict(region='h1',role='relay',src='b',stages=2))
    if mutant=='ca_wrong_count':ring.params['K']=-1
    if mutant=='ca_wrong_depth':ring.params['DEPTH']=8
    if mutant=='wrong_child':table['collector']['edges'][0]['src']='a'
    if mutant and mutant.startswith('tie'):
        A['children'].append(dict(part='b',node='rst_root_n',index=1,seam=True))
        tc=[dict(index=0,seam=True),dict(index=1,seam=True)]
        if mutant!='tie_undeclared':raw['partition_types']['A']['clock']=dict(landing_contract=dict(tieable_children=tc))
    if mutant=='tie_dropped_edge':table['collector']['edges']=[]
    if mutant and mutant.startswith('samerelay'):
        A['children'][0]['seam']=False;table['collector']['edges'][0]['seam']=False
        kind='fwd_clock_relay' if mutant=='samerelay_wrong_form' else 'region_relay'
        raw['clock']=dict(landing_network=dict(edges=[dict(id=f'cland_mon_{k}__b',relays=[dict(kind=kind,xy_um=[1,1])])
                                                      for k in (('ready','fault','clk') if mutant=='samerelay_wrong_form' else ('ready','fault'))]))
    if mutant=='two_parents':table['collector']['edges'].append(dict(src='b',dst='a',dst_index=1,seam=True))
    if mutant=='two_edges_one_port':table['collector']['edges'].append(dict(src='a',dst='a',dst_index=0,seam=True))
    if mutant=='root_parent':table['collector']['edges'].append(dict(src='a',dst='b',dst_index=0,seam=True))
    if mutant and mutant.startswith('monrelay') and mutant!='monrelay_unplanned':
        raw['clock']=dict(landing_network=dict(edges=[dict(id=f'cland_mon_{k}__b',relays=[dict(kind='fwd_clock_relay',xy_um=[1,1])])
                                                      for k in ('ready','fault','clk')]))
    if mutant in ('count_regions','bad_region_count'):
        table['regions'][0].update(parts=2 if mutant=='bad_region_count' else 1,box_um=[0,0,10,10])
        table['regions'][1].update(parts=1,box_um=[10,0,20,10])
    if mutant=='unknown_region_schema':table['regions'][0]['parts']='1'
    if mutant and mutant.startswith('cast'):
        # DIE-HEAD-11 START-TREE compose slice: h1's start arrives on a start port (dedicated pin), not on crossing p
        ca=table['count_aligned'];ca['ports']['p']['tree']=False
        oc=next(c for c in cells if c.path=='b.u_cland_origin')
        src='st:h' if mutant.startswith('cast_stage') else 'h0'
        ca['regions']['h1'].update(parent=src,tree_port=f'start:{src}->h1')
        ca['start_ports']={f'start:{src}->h1':dict(src=src,dst='h1',src_part=None if src=='st:h' else 'a',dst_part='b')}
        if mutant in ('cast_stage','cast_stage_wrong'):
            ca['regions']['st:h']=dict(parent='h0',tree_port='start:h0->st:h',edge_fall=False,pad=0)
            ca['start_ports']['start:h0->st:h']=dict(src='h0',dst='st:h',src_part='a',dst_part=None)
            oc.ports['p_start']=[77]        # die-top start-stage port pst_h1
        if mutant=='cast_pstart':oc.ports['p_start']=[bt]
        if mutant=='cast_stage_wrong':oc.ports['p_start']=[ao]
    if mutant and mutant.startswith('outcopy'):
        # DIE-S81-27 wavefront out: rst_n_t0 is the tap of out relay u_rrl_0 (n_reset_consumers 0, one out);
        # u_rrl_0 drives rst_o_0, the tap net is driven by the same-d copy u_rrl_0_t
        if mutant!='outcopy_not_out':tree.update(n_reset_consumers=0,outs=[[1,0]])
        btc=next(c for c in cells if c.path=='b.u_rrl_0');btc.path='b.u_rrl_0_t'
        if mutant=='outcopy_wrong_d':btc.ports['d']=[rst]
    F=N(cells=cells);G=N(drv=drv,top_in={aclk:('clk_region_h0',0),bclk:('clk_region_h1',0),rst:('rst_n',0),77:('pst_h1',0)})
    live=None
    if mutant in ('spare_capacity','epoch_truncated','spare_epoch_truncated'):
        live={'p':1}
        if mutant!='epoch_truncated':
            table['ports'][0]['width']=8;raw['ports'][0]['width']=8
        if mutant!='spare_capacity':ring.ports['d']=ring.ports['d'][:-1];ring.ports['q']=ring.ports['q'][:-1]
    v=Verification(F,G,raw,table,{},live_widths=live,reset_tree=reset_tree)
    for port in obs.ports:v.observer_input(obs,port,0)
    return v.report()


def test_actual_landed_status_graph():assert vehicle()['errors']==[]


def test_wrong_source_clock_fails():assert any('fclk' in s for s in vehicle('fclk')['errors'])


def test_wrong_raw_reset_depth_fails():assert any('reset-parent/depth' in s for s in vehicle('reset_depth')['errors'])


def test_fault_as_ready_fails():assert any('ready_i' in s for s in vehicle('status')['errors'])


def test_wrong_real_observer_gate_fails():assert any('observer' in s for s in vehicle('observer')['errors'])


def test_unpriced_extra_ring_fails():assert any('unpriced' in s for s in vehicle('extra')['errors'])


def test_actual_count_regions_keep_exact_graph_checks():assert vehicle('count_regions')['errors']==[]

def test_region_count_mismatch_fails_closed():
    import pytest
    with pytest.raises(ValueError,match='actual parts'):vehicle('bad_region_count')


def test_unknown_region_parts_schema_fails_closed():
    import pytest
    with pytest.raises(ValueError,match='count or explicit list'):vehicle('unknown_region_schema')


def test_live_epoch_is_not_optional():assert any('payload/epoch' in x for x in vehicle('epoch_truncated')['errors'])

def test_allocated_spare_capacity_uses_authoritative_live_width():assert vehicle('spare_capacity')['errors']==[]

def test_spare_capacity_cannot_hide_truncated_epoch():assert any('payload/epoch' in x for x in vehicle('spare_epoch_truncated')['errors'])


def test_replica_child_uses_exact_top_edge():assert vehicle('representative_child')['errors']==[]


def test_ring_and_status_can_use_distinct_declared_taps():assert vehicle('different_status_tap')['errors']==[]

def test_wrong_child_edge_fails_actual_status_and_clock_checks():assert vehicle('wrong_child')['errors']


def test_unused_tieable_child_port_verified():assert vehicle('tie')['errors']==[]

@pytest.mark.parametrize('mutant',['tie_ready','tie_clock','tie_use'])
def test_unused_child_port_must_be_tied_neutral(mutant):assert vehicle(mutant)['errors']

def test_unused_child_port_must_be_declared_tieable():
    with pytest.raises(ValueError,match='does not declare it tieable'):vehicle('tie_undeclared')

def test_dropped_collector_edge_fails_although_the_port_is_tieable():
    try:errors=vehicle('tie_dropped_edge')['errors']
    except ValueError:return
    assert any('never reaches the root' in s for s in errors)

def test_planned_monitor_relay_verified():assert vehicle('monrelay')['errors']==[]

@pytest.mark.parametrize('mutant',['monrelay_bad_clk','monrelay_bypassed','monrelay_unplanned'])
def test_monitor_relay_mutants_fail(mutant):assert vehicle(mutant)['errors']

def test_relay_with_ready_and_fault_swapped_fails():
    errors=vehicle('monrelay_swapped')['errors']
    assert any('ready_i' in s for s in errors) and any('fault_i' in s for s in errors)

def test_same_region_relay_verified():assert vehicle('samerelay')['errors']==[]

def test_same_region_relay_on_the_wrong_region_clock_fails():
    assert any(s.startswith('u_cland_rl1_b.clk') for s in vehicle('samerelay_bad_clk')['errors'])

def test_relay_form_not_matching_the_seam_fails():
    assert any('same-region edge' in s for s in vehicle('samerelay_wrong_form')['errors'])

@pytest.mark.parametrize('mutant,text',[('two_parents','two parent edges'),('root_parent','has a parent edge')])
def test_collector_graph_faults_are_named(mutant,text):
    try:errors=vehicle(mutant)['errors']
    except ValueError:return pytest.fail('stopped before the graph report')
    assert any(text in s for s in errors),errors

def test_count_aligned_ring_and_start_tree_verified():assert vehicle('ca')['errors']==[]


def test_count_aligned_mutants_fail():
    for m,frag in (('ca_pstart','p_start'),('ca_ring_raw','u_cland_y.rst_n'),('ca_oldring','expected ot_dp_clk_landing_ca'),
                   ('ca_root_reset','reset')):
        errs=vehicle(m)['errors']
        assert any(frag in e for e in errs),(m,errs)


def test_count_aligned_intra_region_relay_verified():assert vehicle('car')['errors']==[]


def test_count_aligned_relay_mutants_fail():
    for m,frag in (('car_skip_tx','u_cland_rstart_rx.d'),('car_ring_origin','u_cland_y2.rst_n'),
                   ('car_no_parts','one landed partition required')):
        errs=vehicle(m)['errors']
        assert any(frag in e for e in errs),(m,errs)


def test_start_tree_start_port_origin_verified():
    assert vehicle('cast')['errors']==[] and vehicle('cast_stage')['errors']==[]


def test_start_tree_start_port_mutants_fail():
    assert any('p_start' in e for e in vehicle('cast_pstart')['errors'])
    assert any('p_start' in e for e in vehicle('cast_stage_wrong')['errors'])   # stage parent: pst port only


def _plan_tree(tn):
    return dict(root=[0,0],sync_stages=2,relays=[dict(name='u_rrl_0',q='rst_n_t0',d='rst_root_n',xy=[1,0])])


def test_relay_rx_in_inactive_type_uses_plan_reset_tree():
    """TOK-QC-4: a start relay rx in a type whose collector tree is None is checked on the type's plan reset tree."""
    assert vehicle('car_inactive',reset_tree=_plan_tree)['errors']==[]


def test_relay_rx_in_inactive_type_fails_closed():
    # no plan tree -> FAIL (not skip, not crash)
    errs=vehicle('car_inactive',reset_tree=lambda tn:None)['errors']
    assert any('no planned reset tree for type B2' in e for e in errs),errs
    def boom(tn):raise KeyError(tn)
    errs=vehicle('car_inactive',reset_tree=boom)['errors']
    assert any('plan reset tree unavailable' in e for e in errs) and any('no planned reset tree' in e for e in errs),errs
    # MUTANT: a plan tree whose rst_n_t0 relay name differs from the bound relay -> the rx raw reset contract fails
    bad=lambda tn:dict(root=[0,0],sync_stages=2,relays=[dict(name='u_rrl_9',q='rst_n_t0',d='rst_root_n',xy=[1,0])])
    errs=vehicle('car_inactive',reset_tree=bad)['errors']
    assert any('b2.u_cland_rstart_rx' in e and 'reset-parent/depth' in e for e in errs),errs


def test_count_aligned_actual_count_and_depth_are_checked():
    assert any(' K differs' in e for e in vehicle('ca_wrong_count')['errors'])
    assert any('DEPTH differs' in e for e in vehicle('ca_wrong_depth')['errors'])


def test_shared_type_depth_is_the_maximum_of_all_used_instances():
    from clock_landing_verify import planned_ring_depths
    raw=dict(partitions=[dict(name='a',type='T'),dict(name='b',type='T')],ports=[dict(id='p',dst=dict(bus='x')),dict(id='q',dst=dict(bus='x'))])
    table=dict(ports=[dict(port='p',dst='a'),dict(port='q',dst='b')],count_aligned=dict(ports={'p':dict(depth=4),'q':dict(depth=8)}))
    assert planned_ring_depths(raw,table)=={('T','x'):8}


def test_out_relay_tap_copy_is_the_planned_hop():
    """DIE-S81-32/BIND (S81 verify256: 444 CLOCK_LANDING errors): at a wavefront out tap the tap net is driven by
    <relay>_t (reset_tree 68e405472), same d and depth as the planned out relay; the raw reset contract accepts it."""
    assert vehicle('outcopy')['errors']==[]


def test_out_relay_tap_copy_mutants_fail():
    # a _t name at a tap that is not an out-relay tap, or a _t copy with the wrong parent -> FAIL
    assert any('b.u_cland_y' in e and 'reset-parent/depth' in e for e in vehicle('outcopy_not_out')['errors'])
    assert any('b.u_cland_y' in e and 'reset-parent/depth' in e for e in vehicle('outcopy_wrong_d')['errors'])


# QC-VERIFY-GAPS (QC s26 / baseline verify, 26,329 / 26,328 CLOCK_LANDING errors): the verifier did not model the
# as-built START transport rules of clock_landings: reader START chains (landing_reader_start), writer START chains
# (landing_writer_start, reuse_relay_origin), same-cycle local reset copies (landing_local_resets), relay-partition
# FSTART face flops (landing_relay_start_copy) and the strap K re-reference (count_align_bind.strap_ties).

def _reader_vehicle(mutant=None,reach=False):
    """the 'ca' vehicle with B's ring reset through a 1-stage reader START chain and B's origin on a local copy"""
    g=globals();orig=g['Verification']
    class Hook(orig):
        def __init__(self,F,G,raw,table,names,**kw):
            byname={c.path:c for c in F.cells};n=iter(range(20000,30000))
            def out(c,p):
                c.ports[p]=[next(n)];G.drv[c.ports[p][0]].append((F.cells.index(c),p,0));return c.ports[p][0]
            def cell(path,module,ins,outs):
                c=N(path=path,module=module,ports=dict(ins),kind='leaf',ytype=None,params={});F.cells.append(c)
                for p in outs:out(c,p)
                byname[path]=c;return c
            ring,bo,bt,br=byname['b.u_cland_y'],byname['b.u_cland_origin'],byname['b.u_rrl_0'],byname['b.u_rst_in']
            bclk=ring.ports['clk']
            sraw=bt.ports['q'] if mutant!='reader_raw' else br.ports['q']
            if mutant in ('export_pair','export_pair_bad'):
                # FLOW-6 / LANDING-WRAP-TOOL: the planned relay u_rrl_0 drives a port, so it is the raw-export pair and
                # the START stage takes its export_q (<= the same D); _bad: a pair one level up (D = the root entry)
                if mutant=='export_pair':
                    bt.module='ot_dp_head_raw_export_pair';sraw=[out(bt,'export_q')]
                else:
                    sraw=cell('b.u_rrl_x','ot_dp_head_raw_export_pair',{'clk':bclk,'d':br.ports['q']},['q','export_q']).ports['export_q']
            st=cell('b.u_cland_reader_start_y_0','ot_dp_landing_relay',
                    {'clk':bclk,'d':bo.ports['start'] if mutant!='reader_d' else bt.ports['q'],
                     'rst_raw_n':sraw},['q'])
            ring.ports['rst_n']=st.ports['q'] if mutant!='reader_skip' else bo.ports['start']
            lr=cell('b.u_cland_lrst_s0','ot_dp_rrelay',{'clk':bclk,'d':br.ports['q'] if mutant!='lrst_d' else bt.ports['q']},['q'])
            bo.ports['rst_raw_n']=lr.ports['q']
            raw['partition_types']['B']['clock']=dict(
                **({} if reach else dict(landing_reader_start=dict(depth=1,branches=dict(y=dict(stages=[dict(xy_um=[0,0],raw_reset='rst_n_t0')]))))),
                landing_local_resets=[dict(name='s0',raw='rst_root_n' if mutant!='lrst_depth' else 'rst_n_t0',
                                           xy_um=[0,0],consumers=['u_cland_origin'])])
            super().__init__(F,G,raw,table,names,**kw)
        def _reach_reader(self,pn):   # CLAND-RING-LOCALITY reach default for B (rule itself: test_cland_slew_reach)
            return reach and self.parts[pn]['type']=='B'
    g['Verification']=Hook
    try:return vehicle('ca',reset_tree=_plan_tree)
    finally:g['Verification']=orig


def test_reader_start_chain_and_local_reset_copy_verified():
    assert _reader_vehicle()['errors']==[]


def test_start_stage_on_raw_export_pair_verified():
    # LANDING-WRAP-TOOL 11-23: a START stage on the export_q of the planned relay turned raw-export pair (the relay's own
    # q keeps feeding the ring collector / origin copy) is the exact planned parent/depth; release() counts both outputs
    assert _reader_vehicle('export_pair')['errors']==[]
    errs=_reader_vehicle('export_pair_bad')['errors']
    assert any('u_cland_reader_start_y_0: raw reset' in e for e in errs),errs


def test_reach_default_reader_start_verified_on_ring_reset_and_mutants_fail():
    # CLAND-RING-LOCALITY: no landing_reader_start; one stage on the ring's own reset node, d = the start
    assert _reader_vehicle(reach=True)['errors']==[]
    for m,frag in (('reader_d','u_cland_reader_start_y_0.d'),('reader_raw','u_cland_reader_start_y_0: raw reset'),
                   ('reader_skip','u_cland_y.rst_n')):
        errs=_reader_vehicle(m,reach=True)['errors']
        assert any(frag in e for e in errs),(m,errs)


def test_reader_start_chain_and_local_reset_mutants_fail():
    for m,frag in (('reader_d','u_cland_reader_start_y_0.d'),('reader_raw','u_cland_reader_start_y_0: raw reset'),
                   ('reader_skip','u_cland_y.rst_n'),('lrst_d','u_cland_lrst_s0: local reset copy D'),
                   ('lrst_depth','depth')):
        errs=_reader_vehicle(m)['errors']
        assert any(frag in e for e in errs),(m,errs)


def _strap_unit(parts_role=None,relay_copy=False,writer=None,lrst=False,mut=None):
    """a strap-form sender a (origin a.u_cland_origin, or relay a.u_cland_rstart_rx) with FSTART face flop on bus x;
    -> (Verification without _check_all, the fstart cell path)"""
    from collections import defaultdict
    cells=[];drv=defaultdict(list);n=iter(range(100,10000))
    def cell(path,module,ins,outs):
        c=N(path=path,module=module,ports={**ins,**{p:[next(n)] for p in outs}},kind='leaf',ytype=None,params={})
        cells.append(c)
        for p in outs:drv[c.ports[p][0]].append((len(cells)-1,p,0))
        return c
    clk,rst=1,3
    ar=cell('a.u_rst_in','ot_dp_rrelay',{'clk':[clk],'d':[rst]},['q']);at=cell('a.u_rrl_0','ot_dp_rrelay',{'clk':[clk],'d':ar.ports['q']},['q'])
    if parts_role=='relay':
        o=cell('a.u_cland_rstart_rx','ot_dp_landing_relay',{'clk':[clk],'rst_raw_n':at.ports['q'],'d':[7]},['q'])
        start,start_d=o.ports['q'],[7]
    else:
        o=cell('a.u_cland_origin','ot_dp_landing_origin_s',{'clk':[clk],'rst_raw_n':at.ports['q']},['start','start_d'])
        start,start_d=o.ports['start'],o.ports['start_d']
    d=start if writer and writer.get('reuse_relay_origin') else start_d
    cfgw=None
    if writer:
        k=writer['depth']-int(bool(writer.get('reuse_relay_origin')))
        for i in range(k):
            s=cell(f'a.u_cland_writer_start_x_{i}','ot_dp_landing_relay',{'clk':[clk],'d':d,'rst_raw_n':at.ports['q'] if mut!='wraw' else ar.ports['q']},['q'])
            d=s.ports['q']
        cfgw=dict(writer,branches=dict(x=dict(stages=[dict(xy_um=[0,0],raw_reset='rst_n_t0')]*k)))
    raw_n=at.ports['q']
    clock={}
    if cfgw:clock['landing_writer_start']=cfgw
    if lrst:
        lr=cell('a.u_cland_lrst_f0','ot_dp_rrelay',{'clk':[clk],'d':ar.ports['q'] if mut!='lrst_extra' else at.ports['q']},['q'])
        raw_n=lr.ports['q']
        clock['landing_local_resets']=[dict(name='f0',raw='rst_root_n',xy_um=[0,0],consumers=['u_cland_fstart_x'])]
    cell('a.u_cland_fstart_x','ot_dp_landing_relay',{'clk':[clk],'d':d if mut!='wskip' else start_d,'rst_raw_n':raw_n},['q'])
    F=N(cells=cells);G=N(drv=drv,top_in={clk:('clk_region_h0',0),rst:('rst_n',0),7:('cland_rstart_in_net',0)},loads={})
    raw=dict(partitions=[dict(name='a',type='A',origin_um=[0,0])],ports=[],
             partition_types=dict(A=dict(outline_um=[10,10],clock=clock,**({'landing_relay_start_copy':True} if relay_copy else {}))))
    ca=dict(strap_form=True,ports={},regions={},**({'parts':dict(a=dict(role='relay',region='h0',src='z',stages=2))} if parts_role else {}))
    v=object.__new__(Verification)
    v.F,v.G,v.raw,v.table,v.names=F,G,raw,dict(count_aligned=ca,collector=dict(types=dict(A=dict(tree=None)))),{}
    v.errors,v.expected,v.memo,v.checks,v._fstart_checked=[],set(),{},0,set()
    v.byname={c.path:c for c in cells};v.parts={'a':raw['partitions'][0]};v.region={'a':'h0'}
    v.collector=v.table['collector'];v._plan_trees={};v._reset_tree_fn=_plan_tree;v.plan_path=None
    v._strap=dict(instances={},types={})
    return v


def test_writer_start_chain_and_fstart_local_copy_verified():
    v=_strap_unit(writer=dict(depth=2),lrst=True);v.fstart_net('a','x')
    assert v.errors==[] and {'a.u_cland_fstart_x','a.u_cland_writer_start_x_0','a.u_cland_writer_start_x_1'}<=v.expected
    for mut,frag in (('wraw','writer_start_x_0: raw reset'),('wskip','u_cland_fstart_x.d'),('lrst_extra','release')):
        v=_strap_unit(writer=dict(depth=2),lrst=True,mut=mut);v.fstart_net('a','x')
        assert any(frag in e for e in v.errors),(mut,v.errors)


def test_relay_start_copy_face_flop_verified():
    """a relay partition with landing_relay_start_copy forwards its own FSTART face flop (d = the rx D, raw = the rx
    raw reset; writer START reuse_relay_origin starts from the rx q)"""
    v=_strap_unit(parts_role='relay',relay_copy=True,writer=dict(depth=2,reuse_relay_origin=True))
    assert v.fstart_net('a','x')==('pin','a.u_cland_fstart_x','q',0)
    assert v.errors==[] and {'a.u_cland_fstart_x','a.u_cland_writer_start_x_0'}<=v.expected
    v=_strap_unit(parts_role='relay',relay_copy=False);v.fstart_net('a','x')
    assert 'a.u_cland_fstart_x' not in v.expected      # no copy declared: the face flop stays unpriced (FAIL in _check_all)


def test_strap_k_carries_reader_writer_wreg_and_qreg_adjustment():
    v=object.__new__(Verification)
    raw=dict(partitions=[dict(name='s',type='S'),dict(name='d',type='D')],
             partition_types=dict(S=dict(clock=dict(landing_writer_start=dict(depth=3,branches=dict(o=dict(stages=[]))))),
                                  D=dict(clock=dict(landing_reader_start=dict(depth=2,branches={}),
                                                    landing_ring_wreg=dict(buses=['i'],dsrep=1)))))
    v.raw=raw;v.parts={p['name']:p for p in raw['partitions']}
    pr=dict(src=dict(part='s',bus='o'),dst=dict(part='d',bus='i'))
    assert v.strap_k(dict(dst='d'),pr,dict(K=5))==5-2+3+1
    raw['partition_types']['S']['clock']={}
    assert v.strap_k(dict(dst='d'),pr,dict(K=5))==5-2+1


def _stale_collector_vehicle(plan_tree):
    """the plain vehicle with B's landing_contract collector tree copy naming another relay for rst_n_t0 than the
    bound wavefront tree (QC cbf_q01 after a tap re-bin): the as-built relays follow the wavefront tree"""
    g=globals();orig=g['Verification']
    class Hook(orig):
        def __init__(self,F,G,raw,table,names,**kw):
            stale=dict(root=[0,0],sync_stages=2,relays=[dict(name='u_rrl_7',q='rst_n_t0',d='rst_root_n',xy=[1,0])])
            table['collector']['types']['B']=dict(table['collector']['types']['B'],tree=stale)
            super().__init__(F,G,raw,table,names,**kw)
    g['Verification']=Hook
    try:return vehicle(reset_tree=plan_tree)
    finally:g['Verification']=orig


def test_stale_collector_tree_copy_checked_on_the_bound_wavefront_tree():
    assert _stale_collector_vehicle(_plan_tree)['errors']==[]
    # MUTANT: the bound tree names the other relay too -> the exact parent/depth contract fails as before
    bad=lambda tn:dict(root=[0,0],sync_stages=2,relays=[dict(name='u_rrl_9',q='rst_n_t0',d='rst_root_n',xy=[1,0])])
    errs=_stale_collector_vehicle(bad)['errors']
    assert any('b.u_cland_collect_rst_n_t0' in e and 'reset-parent/depth' in e for e in errs),errs


def test_reset_anchor_names_are_repicked_onto_the_bound_tree(monkeypatch):
    """RELAY-ANCHOR as built (bind.cmd_bind -> reset_anchor.resolve_plan): an anchored START raw name whose relay was
    renumbered is re-picked by depth + site on the verifier's own plan copy; the input plan is never edited"""
    tree=dict(root=[0,0],sync_stages=2,relays=[dict(name='u_rrl_9',q='rst_rl_9',d='rst_root_n',xy=[1.0,0.0],depth=1)])
    def raw(site):
        st=dict(xy_um=[0,0],raw_reset='rst_rl_5')
        return dict(partitions=[],ports=[],partition_types=dict(T=dict(clock=dict(
            landing_reader_start=dict(depth=1,branches=dict(i=dict(stages=[st]))),
            reset_tree_anchor=dict(tol_um=5,inputs={},relays=dict(rst_rl_5=dict(depth=1,xy=site)))))))
    import reset_tree as RT
    monkeypatch.setattr(RT,'rtl_lines',lambda t:[])     # no rst_o port relays in this one-relay tree
    v=object.__new__(Verification);v._reset_tree_fn=lambda tn:tree;v.plan_path=None;v.errors=[]
    r0=raw([1.0,0.0]);r1=v._anchored(r0)
    assert v.errors==[] and r1['partition_types']['T']['clock']['landing_reader_start']['branches']['i']['stages'][0]['raw_reset']=='rst_rl_9'
    assert r0['partition_types']['T']['clock']['landing_reader_start']['branches']['i']['stages'][0]['raw_reset']=='rst_rl_5'
    v.errors=[];v._anchored(raw([400.0,0.0]))
    assert any('RESET_ANCHOR' in e for e in v.errors),v.errors


def test_landing_without_local_source_row_refused_by_name():
    # CLAND-SIDECAR-LOCAL-1: was StopIteration (bind.py verify crashed); now a named refusal in the report
    errs=vehicle('no_local_source')['errors']
    assert any('CLAND_SIDECAR_LOCAL_SOURCE_MISSING' in e and 'bus y' in e for e in errs), errs


def test_tx_flop_raw_through_midpoint_relay_is_verified():assert vehicle('car_tx_relay')['errors']==[]


def test_tx_flop_relay_on_a_wrong_node_still_fails():assert any('nearest-copy tx form' in x for x in vehicle('car_tx_relay_bad')['errors'])


def test_ring_reset_fan_copy_verified():
    """RING-RSTFAN-1: the origin on a same-D copy of the ring reset relay walks the same planned parent/depth"""
    assert vehicle('ca_rfan')['errors']==[]
    for m in ('ca_rfan_wrong_d','ca_rfan_other_bus'):
        errs=vehicle(m)['errors']
        assert any('b.u_cland_origin' in e and 'reset-parent/depth' in e for e in errs),(m,errs)


def test_tx_flop_raw_through_relay_chain_is_verified():
    # C-TXRAW-REACH: ceil(d / 405) - 1 stage chain u_cland_rst_tx_s<i> .. u_cland_rst_tx from a planned ring raw copy
    assert vehicle('car_tx_chain')['errors']==[]


def test_tx_flop_relay_chain_on_a_wrong_node_or_foreign_stage_still_fails():
    assert any('nearest-copy tx form' in x for x in vehicle('car_tx_chain_bad')['errors'])
    assert any('nearest-copy tx form' in x for x in vehicle('car_tx_chain_foreign')['errors'])


def test_ready_relay_exact_flop_verifies():assert vehicle('relay')['errors']==[]


def test_ready_relay_wrong_d_fails():assert any('u_cland_up_ready_rly.d' in s for s in vehicle('relay_bad_d')['errors'])


def test_ready_relay_wrong_clock_fails():assert any('u_cland_up_ready_rly.clk' in s for s in vehicle('relay_bad_clk')['errors'])


def test_ready_relay_declared_but_absent_fails():
    e=vehicle('relay_missing')['errors'];assert any('missing infrastructure' in s and 'u_cland_up_ready_rly' in s for s in e)


def test_ready_relay_bypassed_by_the_and_fails():assert any('ready relay q absent' in s for s in vehicle('relay_bypassed')['errors'])


def test_ready_relay_in_netlist_but_not_declared_fails():
    e=vehicle('relay_unspecified')['errors'];assert any('registered monitor root absent' in s or 'unexpected/unpriced' in s for s in e)


def _raw_pad_copy_errors(parent_ok=True,name='u_rrl_0_r'):
    """A START stage planned on rr_t0, the raw pad copy of tap rst_n_t0 (u_rrl_0_r, same D as u_rrl_0)."""
    def cell(path,module,**ports):return N(path=path,module=module,ports=ports,kind='leaf',ytype=None,params={})
    tree=dict(root=[0,0],sync_stages=2,relays=[dict(name='u_rrl_0',q='rst_n_t0',d='rst_root_n',xy=[1,0])])
    cells=[cell('a.u_rst_in','ot_dp_rrelay',clk=[1],d=[2],q=[3]),
           cell('a.'+name,'ot_dp_rrelay',clk=[1],d=[3 if parent_ok else 2],q=[4]),
           cell('a.u_stage','ot_dp_landing_relay',clk=[1],rst_raw_n=[4])]
    v=Verification.__new__(Verification)
    v.F=N(cells=cells);v.G=N(drv={3:[(0,'q',0)],4:[(1,'q',0)]},top_in={});v.errors=[];v.memo={}
    v.parts={'a':dict(name='a',type='A')};v.raw=dict(partition_types=dict(A={}))
    v.reset_tree=lambda tn,wave=False:tree
    v.check_reset(cells[2],'a','rr_t0',port='rst_raw_n',wave=True)
    return v.errors

def test_stage_on_raw_pad_copy_name_verified():assert _raw_pad_copy_errors()==[]

def test_raw_pad_copy_with_wrong_parent_or_relay_fails():
    assert _raw_pad_copy_errors(parent_ok=False)
    assert _raw_pad_copy_errors(name='u_other_r')


def _role_errors(role='origin',mutant=None):
    """One role-strap partition a: origin + relay rx hardware and the three strap_ca_relay muxes."""
    def cell(path,module,ytype=None,**ports):
        return N(path=path,module=module,ports=ports,kind='glue' if ytype else 'leaf',ytype=ytype,params={})
    sel='1' if role=='relay' else '0'
    if mutant=='wrong_select':sel='0' if role=='relay' else '1'
    pin='0' if role=='origin' else 30
    pstart='0' if role=='relay' else 31
    if mutant=='pin_live':pin,pstart=(30,pstart) if role=='origin' else (pin,31)
    arms=lambda a,b:dict(A=[b if mutant=='swapped' else a],B=[a if mutant=='swapped' else b])
    cells=[cell('a.u_cland_origin','ot_dp_landing_origin_s',p_start=[pstart],rst_raw_n=[2],start=[10],start_d=[11]),
           cell('a.u_cland_rstart_rx','ot_dp_landing_relay',d=[pin],rst_raw_n=[3],q=[12]),
           cell('a.$ternary$1','$mux','$mux',S=[sel],Y=[20],**arms(10,12)),
           cell('a.$ternary$2','$mux','$mux',S=[sel],Y=[21],**arms(11,pin)),
           cell('a.$ternary$3','$mux','$mux',S=[sel],Y=[22],**arms(2,3))]
    unused=12 if role=='origin' else 10
    if mutant=='raw_unread':cells=cells[:4]
    if mutant=='open_outputs':cells[0].ports['start_d']=['x'];cells.append(cell('a.u_y','ot_dp_rrelay',d=[2],q=['x']))
    if mutant=='unused_mux':cells.append(cell('a.$ternary$9','$mux','$mux',S=[30],A=[unused],B=[3],Y=[41]))
    if mutant=='unused_read':cells.append(cell('a.u_x','ot_dp_landing_relay',d=[unused],q=[40]))
    drv={10:[(0,'start',0)],11:[(0,'start_d',0)],12:[(1,'q',0)],20:[(2,'Y',0)],21:[(3,'Y',0)],22:[(4,'Y',0)]}
    v=Verification.__new__(Verification)
    v.F=N(cells=cells);v.G=N(drv=drv,top_in={2:('r0',0),3:('r1',0),30:('pin',0),31:('tpin',0)})
    v.errors=[];v.memo={};v.expected=set();v.mux_sel={};v.checks=0;v.byname={c.path:c for c in cells}
    v.parts={'a':dict(name='a',type='A')};v.raw=dict(partition_types=dict(A=dict(landing_role_strap=True)))
    v.table=dict(count_aligned=dict(strap_form=True,parts=dict(a=dict(role=role))))
    v._role_muxes()
    return v,v.errors

@pytest.mark.parametrize('role',['origin','relay'])
def test_role_strap_mux_reads_the_tied_arm(role):
    v,errors=_role_errors(role)
    assert errors==[]
    assert v.term(20)==v.term(12 if role=='relay' else 10)

@pytest.mark.parametrize('role',['origin','relay'])
@pytest.mark.parametrize('mutant',['wrong_select','swapped','pin_live','unused_read','unused_mux'])
def test_role_strap_mutants_fail(role,mutant):assert _role_errors(role,mutant)[1]


def _lrst_errors(netlist_raw,planned='rst_rl_1'):
    """A planned local-reset raw far from its copy's site: the emitter takes the nearest relay of the same depth."""
    def cell(path,module,**ports):return N(path=path,module=module,ports=ports,kind='leaf',ytype=None,params={})
    rows=[dict(name='u_rrl_1',q='rst_rl_1',d='rst_root_n',xy=[900,0]),dict(name='u_rrl_2',q='rst_rl_2',d='rst_root_n',xy=[10,0]),
          dict(name='u_rrl_3',q='rst_rl_3',d='rst_root_n',xy=[50,0]),dict(name='u_rrl_4',q='rst_n_t0',d='rst_rl_2',xy=[20,0])]
    tree=dict(root=[0,0],sync_stages=2,relays=rows)
    nets={'rst_root_n':3,'rst_rl_1':4,'rst_rl_2':5,'rst_rl_3':6}
    cells=[cell('a.u_rst_in','ot_dp_rrelay',clk=[1],d=[2],q=[3])]+[cell('a.u_rrl_%d'%k,'ot_dp_rrelay',clk=[1],d=[3],q=[nets['rst_rl_%d'%k]]) for k in (1,2,3)]
    cells+=[cell('a.u_cland_lrst_s','ot_dp_rrelay',clk=[1],d=[nets[netlist_raw]],q=[7]),
            cell('a.u_stage','ot_dp_landing_relay',clk=[1],rst_raw_n=[7])]
    v=Verification.__new__(Verification)
    v.F=N(cells=cells);v.G=N(drv={c.ports['q'][0]:[(i,'q',0)] for i,c in enumerate(cells) if 'q' in c.ports},top_in={})
    v.errors=[];v.memo={};v.parts={'a':dict(name='a',type='A')};v.checks=0
    v.raw=dict(partition_types=dict(A=dict(clock=dict(landing_local_resets=[dict(name='s',raw=planned,xy_um=[0,0],consumers=['u_stage'])]))))
    v.reset_tree=lambda tn,wave=False:tree
    v.check_reset(cells[-1],'a','rst_n_t0',port='rst_raw_n',wave=True)
    return v.errors

def test_local_reset_raw_repick_verified():assert _lrst_errors('rst_rl_2')==[]

@pytest.mark.parametrize('net',['rst_rl_1','rst_rl_3'])
def test_local_reset_raw_other_than_the_pick_fails(net):assert _lrst_errors(net)


def test_up_seam_instance_with_a_same_region_edge_still_gets_its_clock_wire():
    from clock_landings import seam_clock_nets
    parts={q:dict(name=q,type=ty) for q,ty in (('a','U'),('b','U'),('c','S'),('d','U'))}
    collector=dict(edges=[dict(src='a',dst='c',seam=True),dict(src='b',dst='c',seam=False)],
                   parts={q:dict(active=q!='d') for q in parts},
                   types=dict(U=dict(mask=dict(up_seam=True)),S=dict(mask=dict(up_seam=False))))
    assert seam_clock_nets(collector,parts)==['a','b']

@pytest.mark.parametrize('role',['origin','relay'])
def test_role_strap_raw_select_that_nothing_reads_may_be_absent(role):assert _role_errors(role,'raw_unread')[1]==[]


def _plain_pin(module='ot_dp_rrelay',clk=1,d=30,present=True):
    st=N(path='a.u_cland_rstart_rx_p0',module=module,ports=dict(clk=[clk],d=[d],q=[50]),kind='leaf',ytype=None,params={})
    v=Verification.__new__(Verification)
    v.F=N(cells=[st]);v.G=N(drv={50:[(0,'q',0)]},top_in={1:('clk_region_r0',0),2:('clk_region_r1',0),30:('pin',0),31:('other',0)})
    v.errors=[];v.memo={};v.expected=set();v.mux_sel={};v.checks=0;v.byname={st.path:st} if present else {}
    v.region=dict(a='r0')
    q=v._plain_pin_stage('a',('top','pin',0))
    return q,v.errors

def test_plain_pin_stage_is_the_declared_relay_on_the_region_clock_from_the_pin():
    q,errors=_plain_pin()
    assert errors==[] and q is not None

@pytest.mark.parametrize('fault',[dict(module='ot_dp_landing_relay'),dict(clk=2),dict(d=31),dict(present=False)])
def test_plain_pin_stage_faults_fail(fault):assert _plain_pin(**fault)[1]
