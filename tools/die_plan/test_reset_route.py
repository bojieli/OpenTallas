"""Static native reset target must agree with the existing wavefront source."""
import copy,json,re,sys
from pathlib import Path
import pytest
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import schema as S,reset_tree as RT,reset_route as RR,die_trial as DT

def plan():
 raw=json.loads((HERE/'examples/tiny_plan.json').read_text())
 raw.setdefault('reset',{}).update(release='wavefront')
 return S.Plan(raw)

def test_native_sources_and_one_raw_load():
 p=plan();w=RT.wf_plan(p);n=RR.network(p)
 assert n['raw_loads']==[dict(part=w['root'],pin='arst_n')]
 assert sum(b['arst_n']=='rst_n' for b in n['bindings'].values())==1
 assert len(n['edges'])==len(p.parts)-1
 for part,r in w['parts'].items():
  if r['parent'] is None:continue
  parent,pin=r['source'].rsplit('.',1)
  assert n['bindings'][part]['arst_n']==n['bindings'][parent][pin]
 assert n['max_release_cycles']==w['max_release']

def test_abstract_native_outputs_and_route_are_consistent():
 p=plan();n=RR.network(p);bits={}
 for tn in p.types:
  before,stats=DT.abstract_lef(p,tn)
  after,_=DT.abstract_lef(p,tn,reset_infra=True)
  bits[tn]={}
  for bus,bit,*_ in DT.gen_phys.type_pins(p,tn):bits[tn][bus]=max(bits[tn].get(bus,0),bit+1)
  for pin in RR.scalar_pins(p,tn):
   assert f"PIN {pin['name']}" not in before
   assert f"PIN {pin['name']}\n    DIRECTION OUTPUT ;\n    USE SIGNAL" in after
 off,_=DT.route_netlist(p,bits,channel_nets=False)
 on,_=DT.route_netlist(p,bits,channel_nets=False,reset_infra=True)
 assert off.count('.arst_n(rst_n)')==len(p.parts)
 assert on.count('.arst_n(rst_n)')==1
 for part,b in n['bindings'].items():
  for pin,wire in b.items():assert f'.{pin}({wire})' in on

def test_refuse_non_wavefront_or_unreachable(monkeypatch):
 p=plan();p.reset['release']='pipelined'
 with pytest.raises(ValueError,match='wavefront'):RR.network(p)
 p=plan();original=RT.wf_plan
 def bad(P):
  w=copy.deepcopy(original(P));w['unreachable']=['unwired'];return w
 monkeypatch.setattr(RT,'wf_plan',bad)
 with pytest.raises(ValueError,match='unreachable'):RR.network(p)


def provider_fixture():
 p=plan();w=RT.wf_plan(p);n=RR.network(p)
 part=next(part for part in p.parts if RR.scalar_pins(p,p.parts[part]['type']))
 pin=RR.scalar_pins(p,p.parts[part]['type'])[0]
 x,y=p.to_die(part,pin['xy_um'])
 source=dict(port='rst_raw_n',part=part,pin=pin['name'],net=n['bindings'][part][pin['name']],
             xy_um=[x,y],source_part_release_cycles=w['parts'][part]['release'])
 root=dict(id='root',region='st:h',rect_um=[x+10,y,x+14,y+.54],clock_node='b0',
           clock_node_xy_um=[x+10,y],clock_port='t_st_root__clk',flops=8,parent=None,root=True)
 provider=dict(form='emitted_start_stage_rows',nodes=[root],edges=[])
 return p,source,provider


def test_virtual_provider_uses_one_actual_local_registered_reset():
 import landing_contract as LC
 p,s,c=provider_fixture()
 assert RR.check_provider_root(p,s,c)['errors']==[]
 st=dict(form=LC.START_FORM,uses=[],open=[],provider=c,reset_source=s)
 p.clock['landing_network']=dict(start_tree=st)
 errors=[]
 summary,_=LC._start_tree_check(p,st,{tn:{} for tn in p.types},{},errors,None)
 assert errors==[] and summary['local_root_reset']['part']==s['part']
 assert summary['local_root_reset']['physical_qualified'] is False


@pytest.mark.parametrize('mutant',['raw_pad','wrong_net','wrong_xy','wrong_release','long_hop','no_provider'])
def test_virtual_root_source_and_reach_mutants_fail(mutant):
 p,s,c=provider_fixture()
 if mutant=='raw_pad':s['pin']='arst_n'
 if mutant=='wrong_net':s['net']='rst_n'
 if mutant=='wrong_xy':s['xy_um'][0]+=1
 if mutant=='wrong_release':s['source_part_release_cycles']+=1
 if mutant=='long_hop':c['nodes'][0]['rect_um'][0]+=500;c['nodes'][0]['rect_um'][2]+=500
 if mutant=='no_provider':c=None
 assert RR.check_provider_root(p,s,c)['errors']


def test_declared_die_reset_relays_are_in_the_route_target(monkeypatch):
 p=plan();w=copy.deepcopy(RT.wf_plan(p));child=next(n for n,r in w['parts'].items() if r['parent'] is not None)
 w['parts'][child]['die_relays']=2;p.reset['die_relays']={child:dict(sites_um=[[100.0,100.0],[300.0,100.0]])}
 monkeypatch.setattr(RT,'wf_plan',lambda P:w)
 n=RR.network(p);r=n['die_relays'];a,b=(r[f'u_rstw_rl_{child}_{i}']['bindings'] for i in (1,2))
 parent,pin=w['parts'][child]['source'].rsplit('.',1)
 assert a['d']==n['bindings'][parent][pin] and a['q']==b['d'] and n['bindings'][child]['arst_n']==b['q']
 bits={tn:{} for tn in p.types}
 for tn in p.types:
  for bus,bit,*_ in DT.gen_phys.type_pins(p,tn):bits[tn][bus]=max(bits[tn].get(bus,0),bit+1)
 v,_=DT.route_netlist(p,bits,reset_infra=True)
 assert v.count('ot_reset_relay_route u_rstw_rl_')==2 and 'MACRO ot_reset_relay_route' in RR.relay_lef()
 p.reset['die_relays'][child]['sites_um'].pop()
 with pytest.raises(ValueError,match='sites'):RR.network(p)


def test_start_broadcast_is_wired_like_the_die_top():
 raw=json.loads((HERE/'examples/tiny_plan.json').read_text());raw.setdefault('reset',{}).update(release='wavefront',start='broadcast')
 p=S.Plan(raw);n=RR.network(p);_,sin,souts=RT.wf_die_start(p)
 for part,net in sin.items():
  if net!='start':assert n['bindings'][part]['start_i']==net
 for part,d in souts.items():
  for pin,wire in d.items():
   assert n['bindings'][part][pin]==wire
   assert f"PIN {pin}\n    DIRECTION OUTPUT" in DT.abstract_lef(p,p.parts[part]['type'],reset_infra=True)[0]
 assert souts and n['bindings'][n['root']]['start_i']=='start'==n['die_start']      # the die START input is routed (was left open)
 assert sin[n['root']]=='start'


def test_route_netlist_has_the_die_start_input_on_the_root():
 raw=json.loads((HERE/'examples/tiny_plan.json').read_text());raw.setdefault('reset',{}).update(release='wavefront',start='broadcast')
 p=S.Plan(raw);n=RR.network(p);bits={}
 for tn in p.types:
  bits[tn]={}
  for bus,bit,*_ in DT.gen_phys.type_pins(p,tn):bits[tn][bus]=max(bits[tn].get(bus,0),bit+1)
 v,_=DT.route_netlist(p,bits,reset_infra=True)
 assert '  input start;' in v and re.search(r'module \w+_route \(rst_n, start',v)
 root=DT.sv(n['root'])
 assert re.search(r'\b'+root+r' \([^;]*\.start_i\(start\)',v)
 assert v.count('.start_i(start)')==1
 x,y,L=DT.gen_phys.die_start_pin(p);rx,ry,rL=next(q[2:]+(q[1],) for q in DT.gen_phys.die_root_pins(p) if q[0]=='rst_n')[0:3]
 assert L==rL and (x,y)!=(rx,ry)


def test_reset_spine_pins_take_their_connections_from_the_bound_top():
 import abut_netlist as AN
 p=plan();a,b=sorted(p.parts)[:2];ta,tb=p.parts[a]['type'],p.parts[b]['type'];assert ta!=tb
 p.types[ta]['reset_spine_pins']=[dict(name='rs_x_rst_n',width=1,layer='M7',sites_um=[[10.0,8.64]])]
 p.types[tb]['reset_spine_pins']=[dict(name='ri_x_rst_n',width=2,layer='M7',sites_um=[[10.0,8.64],[27.0,8.64]])]
 assert 'PIN ri_x_rst_n[1]\n    DIRECTION INPUT' in DT.abstract_lef(p,tb,reset_infra=True)[0]
 insts={q for q in p.parts if p.parts[q]['type'] in (ta,tb)}
 conns=['.rs_x_rst_n(x)' if q==a else ".ri_x_rst_n({1'b0, x})" if q==b else '' for q in sorted(p.parts)]
 text='module t (); wire x; '+' '.join(f'M {DT.sv(q)} ({c});' for q,c in zip(sorted(p.parts),conns))+' endmodule'
 out,wires,open_=DT.reset_spine_nets(p,AN.Top(text))
 assert out[a]['rs_x_rst_n'][0]==out[b]['ri_x_rst_n'][0] and out[b]['ri_x_rst_n'][1].startswith('rsp_open_')
 total=sum((1 if p.parts[q]['type']==ta else 2) for q in insts)
 assert open_==total-2 and out[b]['ri_x_rst_n'][1] in wires
 assert DT.reset_spine_nets(p,None)==({},[],total)


@pytest.mark.parametrize('root',['pa','pm1','pm2','pb'])
def test_every_die_with_start_broadcast_binds_its_root_start_i_to_the_die_input(root):
 """QC-shaped (root_part a soft partition that is not the plan's first, release wavefront, start broadcast): HEAD sp5, QC sl_W0_sc."""
 raw=json.loads((HERE/'examples/tiny_plan.json').read_text())
 raw.setdefault('reset',{}).update(release='wavefront',start='broadcast',root_part=root)
 try:p=S.Plan(raw);n=RR.network(p)
 except ValueError as e:pytest.skip('root not valid in the tiny plan: '+str(e)[:60])
 assert n['root']==root
 if p.parts[root]['type'] in RT.wf_plan(p)['types']:
  assert n['bindings'][root]['start_i']=='start'==n['die_start']
 assert sum(b.get('start_i')=='start' for b in n['bindings'].values())<=1


def _tiny_start_plan():
 raw=json.loads((HERE/'examples/tiny_plan.json').read_text());raw.setdefault('reset',{}).update(release='wavefront',start='broadcast')
 p=S.Plan(raw);bits={}
 for tn in p.types:
  bits[tn]={}
  for bus,bit,*_ in DT.gen_phys.type_pins(p,tn):bits[tn][bus]=max(bits[tn].get(bus,0),bit+1)
 return p,bits


def _grt_tcl(p,bits,start_pin):
 import tempfile
 v,_=DT.route_netlist(p,bits,reset_infra=True)
 out=Path(tempfile.mkdtemp());(out/'route.v').write_text(v)
 return v,DT.grt_tcl(p,out,0.0,[],[],[],reset_start_pin=start_pin)


def test_grt_tcl_places_the_die_start_pin_exactly_beside_rst_n():
 p,bits=_tiny_start_plan();v,t=_grt_tcl(p,bits,'start')
 lines={l.split()[2]:l for l in t.splitlines() if l.startswith('place_pin')}
 assert lines['rst_n']=='place_pin -pin_name rst_n -layer M8 -location {1736.6400 434.1200} -pin_size {0.32 0.04}'
 assert lines['start']=='place_pin -pin_name start -layer M8 -location {1745.2800 434.1200} -pin_size {0.32 0.04}'
 assert 'place_pin -pin_name start' not in _grt_tcl(p,bits,None)[1]


def test_grt_tcl_place_pin_names_are_exactly_rst_n_with_and_without_the_start_pin():
 p,bits=_tiny_start_plan()
 names=lambda t:{l.split()[2] for l in t.splitlines() if l.startswith('place_pin')}
 assert names(_grt_tcl(p,bits,'start')[1])=={'rst_n','start'}
 assert names(_grt_tcl(p,bits,None)[1])=={'rst_n'}      # no start net: never `place_pin -pin_name None`


def test_die_start_pin_is_off_the_die_pg_stripes_and_17_28_um_from_the_root():
 import math
 p,_=_tiny_start_plan();x,y,L=DT.gen_phys.die_start_pin(p);rx,ry=p.clock['spine']['root_um']
 g=next(g for g in p.die['pg']['grid'] if g['layer']==L)
 step=g['pitch_um']/len(g['nets']);dist=lambda c:min((c-g['offset_um'])%step,step-(c-g['offset_um'])%step)
 assert dist(ry)<g['width_um']/2+0.5          # the unsnapped spine root is ON a stripe: without pg_free the pin would sit on PG
 assert dist(y)>=g['width_um']/2+0.5 and y==434.12
 assert math.isclose(x-rx,17.28,abs_tol=1e-9) and L=='M8'


def test_die_start_port_needs_both_the_network_and_the_declaration():
 assert DT.die_start_port({'die_start':'start'},'module m (rst_n, start);\n  input rst_n;\n  input start;\n')=='start'
 assert DT.die_start_port({'die_start':'start'},'module m (rst_n);\n  input rst_n;\n') is None
 assert DT.die_start_port({},'  input start;\n') is None and DT.die_start_port(None,'  input start;\n') is None


def test_a_root_whose_type_carries_no_start_gets_no_start_binding_or_port(monkeypatch):
 p,bits=_tiny_start_plan();root=RT.wf_plan(p)['root'];orig=RT.wf_plan
 def wf(P,*a,**k):
  W=dict(orig(P,*a,**k));W['types']={t:v for t,v in W['types'].items() if t!=P.parts[root]['type']};return W
 monkeypatch.setattr(RT,'wf_plan',wf)
 n=RR.network(p)
 assert 'start_i' not in n['bindings'][root] and 'die_start' not in n
 assert '  input start;' not in DT.route_netlist(p,bits,reset_infra=True)[0]


def _write_kit(tmp_path,reset_infra):
 raw=json.loads((HERE/'examples/tiny_plan.json').read_text());raw.setdefault('reset',{}).update(release='wavefront',start='broadcast')
 pp=tmp_path/'plan.json';pp.write_text(json.dumps(raw));out=tmp_path/('kit_%s'%reset_infra)
 DT.write_kit(str(pp),out,reset_infra=reset_infra)
 g=(out/'grt/grt.tcl').read_text();rv=(out/'grt/route.v').read_text()
 return {l.split()[2] for l in g.splitlines() if l.startswith('place_pin')},rv


def test_write_kit_wires_the_die_start_pin_and_port_only_with_reset_infra(tmp_path):
 names,rv=_write_kit(tmp_path,True)
 assert names=={'rst_n','start'} and '  input start;' in rv
 names,rv=_write_kit(tmp_path,False)
 assert names=={'rst_n'} and 'input start;' not in rv
