"""Opt-in bound native reset context cannot invent a singleton root or relay topology."""
import copy
import json
import os
from pathlib import Path
from types import SimpleNamespace

import pytest
import gen_phys as G
import gen_rtl
import pin_entry_delay as PED
import reset_tree as R
from test_sdc_lint import TINY, _errs, _kit


def tree(entry='relayed'):
    return dict(type='t', entry=entry, sync_stages=2, root=[8.64, 8.64], start=False,
                relays=[dict(name='u_rrl_0', d='rst_root_n', q='rst_n_t0', xy=[17.28, 17.28],
                             depth=1, tap=0, kind='tap')], taps=['clk'], own_depth=1, depth=1,
                n_tree=1, n_pad=0, max_hop_um=17.28, reach_um=405, outs=[], core_resets=[], relay_driver=False)


def fixture(tmp_path, entry='relayed', mutate=lambda s:s, start=False, entry_fall=False, entry_delay=None):
    t = tree(entry)
    if entry_fall:t.update(pin_entry_fall=True, pin_entry_added_flops=1+int(start))
    if start:t.update(start=True,start_in=[8.64,10.8],start_role='mission',tap_roles={'0':'mission'},start_tap=None)
    if entry_delay:
        reset_count, start_count = entry_delay
        delay = dict(cell=PED.CELL, reset=reset_count, start=start_count,
                     reset_sites_um=[[10 + k, 10] for k in range(reset_count)],
                     start_sites_um=[[10 + k, 12] for k in range(start_count)], max_hop_um=2)
        t["pin_entry_delay"] = delay
    text = ('module top(input clk, arst_n);\n bound u_bound(.clk(clk), .arst_n(arst_n));\nendmodule\n'
            'module bound(input clk, arst_n);\n' + '\n'.join(R.rtl_lines(t)) + '\nendmodule\n' + gen_rtl.CELLS
            + (gen_rtl.ENTRY_FALL_CELLS if entry_fall else '') + (PED.CELL_RTL if entry_delay else ''))
    f = tmp_path/'native.sv'; f.write_text(mutate(text))
    p = SimpleNamespace(types={'t':dict(module='top', outline_um=[100,100],
                                      clock=dict(landing_contract=dict(collector_tree=t)))})
    return p, f


def test_receiver_uses_exact_tree_entry_and_coordinates(tmp_path):
    p,f=fixture(tmp_path); c=G.install_bound_native_reset(p,'t',[f])
    assert c['entry_path']=='u_bound.u_rst_in'
    assert not G.root_async_reset(p,'t')
    assert R.for_type(p,'t')==tree()
    assert R.in_pin(p,'t')==(8.64,8.64)
    text=R.tcl_text(R.for_type(p,'t'),native_paths=c['native_paths'])
    assert 'u_bound[./]u_rst_in[./]*' in text and '*u_rst_root[./]*' not in text
    assert len(c['native_paths'])==2


def test_declared_falling_entry_with_start_and_canonical_cell(tmp_path):
    p, f = fixture(tmp_path, start=True, entry_fall=True)
    c = G.install_bound_native_reset(p, 't', [f])
    assert c["entry_path"] == "u_bound.u_rst_in"
    assert c["native_paths"]["u_run_in"] == "u_bound.u_run_in"
    assert "ot_dp_rrelay_fn" in c["verified_cell_classes"]


@pytest.mark.parametrize("mutation, error", [
    (lambda s: s.replace("ot_dp_rrelay_fn u_rst_in", "ot_dp_rrelay u_rst_in"), "wrong-module"),
    (lambda s: s.replace("always @(negedge clk) pre <= d", "always @(posedge clk) pre <= d"),
     "canonical stage/gate behavior"),
])
def test_falling_entry_rejects_wrong_cell_and_edge(tmp_path, mutation, error):
    p, f = fixture(tmp_path, mutate=mutation, entry_fall=True)
    with pytest.raises(gen_rtl.GenError, match=error):
        G.install_bound_native_reset(p, 't', [f])


@pytest.mark.parametrize("reset_count,start_count", [(7, 0), (7, 3), (0, 3)])
def test_declared_pin_entry_delays_are_audited_and_placed(tmp_path, reset_count, start_count):
    p, f = fixture(tmp_path, start=bool(start_count), entry_delay=(reset_count, start_count))
    c = G.install_bound_native_reset(p, "t", [f])
    assert c["entry_path"] == "u_bound.u_rst_in"
    assert "ot_dp_rrelay_delay" in c["verified_cell_classes"]
    assert R.release_clocks(c["tree"]) == R.release_clocks(tree())
    tcl = R.tcl_text(c["tree"], native_paths=c["native_paths"])
    assert ("ot_pin_entry_delay_place u_rst_in 7" in tcl) == bool(reset_count)
    assert ("ot_pin_entry_delay_place u_run_in 3" in tcl) == bool(start_count)


@pytest.mark.parametrize("old,new,error", [
    (".N(7)", ".N(6)", "expected explicit delay count 7"),
    (" #(.N(7)) u_rst_in", " u_rst_in", "expected explicit delay count 7"),
    (".d(arst_n)", ".d(rst_root_n)", "clock/data/reset topology differs"),
    (".d(arst_n)", ".d(arst_n), .d(arst_n)", "clock/data/reset topology differs"),
    ("always @(posedge clk) q<=p[N];", "always @(negedge clk) q<=p[N];", "canonical stage/gate behavior"),
])
def test_delayed_entry_rejects_wrong_count_wiring_or_phase(tmp_path, old, new, error):
    p, f = fixture(tmp_path, entry_delay=(7, 0), mutate=lambda text: text.replace(old, new))
    with pytest.raises(gen_rtl.GenError, match=error):
        G.install_bound_native_reset(p, "t", [f])


def test_positive_nested_root_has_exact_two_bit_exception(tmp_path):
    p,f=fixture(tmp_path,'sync');G.install_bound_native_reset(p,'t',[f])
    assert G.root_async_reset(p,'t')
    line=G.root_reset_false_path(p,'t')
    assert '^u_bound[./]u_rst_root[./]p\\[[01]\\]' in line
    text,ctx=_kit(TINY);ctx.update(root_async_reset=True,root_reset_hier='u_bound.u_rst_root')
    assert _errs(text+line+'\n',ctx)==[]
    assert _errs(text+line.replace('u_bound','wrong')+'\n',ctx)
    assert _errs(text+line.replace('/RESETN','/D')+'\n',ctx)


def test_default_exception_and_context_unchanged():
    assert G.root_reset_false_path(SimpleNamespace(),'unused')==G.ROOT_RESET_FALSE_PATH
    text,ctx=_kit(TINY);ctx['root_async_reset']=True
    assert _errs(text+G.ROOT_RESET_FALSE_PATH+'\n',ctx)==[]
    assert 'root_reset_hier' not in ctx


def extra_node(text):
    i=text.index('\nendmodule',text.index('module bound'))
    return text[:i]+'\n ot_dp_rrelay u_rrl_999(.clk(clk),.d(rst_root_n),.q(extra));'+text[i:]


@pytest.mark.parametrize('mutation',[
    lambda s:s.replace('u_rrl_0 (','missing_relay ('),
    lambda s:s.replace('ot_dp_rrelay u_rrl_0','ot_dp_rgate u_rrl_0'),
    lambda s:s.replace('.d(rst_root_n), .q(rst_n_t0)','.d(wrong), .q(rst_n_t0)'),
    lambda s:s.replace('bound u_bound(.clk(clk), .arst_n(arst_n));','bound u_bound(.clk(clk), .arst_n(arst_n));\n bound duplicate(.clk(clk), .arst_n(arst_n));'),
    extra_node,
])
def test_missing_wrong_duplicate_or_topology_fail_closed(tmp_path,mutation):
    p,f=fixture(tmp_path,mutate=mutation)
    with pytest.raises(gen_rtl.GenError):
        G.install_bound_native_reset(p,'t',[f])
    assert R.bound_native_contract(p,'t') is None


def test_wrong_entry_and_bad_geometry_fail_closed(tmp_path):
    p,f=fixture(tmp_path);p.types['t']['clock']['landing_contract']['collector_tree']['entry']='sync'
    with pytest.raises(Exception,match='missing/duplicate/wrong-module'):
        G.install_bound_native_reset(p,'t',[f])
    p,f=fixture(tmp_path);p.types['t']['clock']['landing_contract']['collector_tree']['root']=[101,8]
    with pytest.raises(Exception,match='coordinate outside outline'):
        G.install_bound_native_reset(p,'t',[f])


def test_changed_root_cell_cannot_gain_exception(tmp_path):
    p,f=fixture(tmp_path,'sync',lambda s:s.replace("p <= 2'b0", "p <= 2'b1"))
    with pytest.raises(Exception,match='canonical stage/gate behavior'):
        G.install_bound_native_reset(p,'t',[f])


def test_actual_frozen_thirteen_source_receiver():
    path=os.getenv('OT_NATIVE_RESET_FIXTURE')
    if not path:pytest.skip('actual frozen native fixture is supplied explicitly')
    b=Path(path);t=json.loads((b/'type_overlay.json').read_text());p=SimpleNamespace(types={'slw_stm_v3':t})
    files=list(b.glob('*.sv'))+list(b.glob('*.v'));assert len(files)==13
    c=G.install_bound_native_reset(p,'slw_stm_v3',files)
    assert c['entry_path']=='u_bound.u_rst_in' and len(c['tree']['relays'])==167
    assert len(c['native_paths'])==260 and not G.root_async_reset(p,'slw_stm_v3')
    assert R.start_in_pin(p,'slw_stm_v3')==(308.896,369.376)
    text=R.tcl_text(R.for_type(p,'slw_stm_v3'),native_paths=c['native_paths'])
    assert 'u_bound[./]u_rrl_166[./]*' in text and '*u_rst_root[./]*' not in text
    assert c['verified_cell_classes']==['ot_dp_rgate','ot_dp_rrelay']


def test_same_name_receiver_bypass_cannot_gain_native_contract(tmp_path):
    p,f=fixture(tmp_path)
    source=f.read_text();start=source.index('module ot_dp_rrelay ');end=source.index('endmodule',start)
    body=source[start:end];assert 'q <= d' in body
    f.write_text(source[:start]+body.replace('q <= d','q <= ~d')+source[end:])
    with pytest.raises(gen_rtl.GenError,match='canonical stage/gate behavior'):
        G.install_bound_native_reset(p,'t',[f])


def test_same_name_gate_mutant_cannot_gain_native_contract(tmp_path):
    p,f=fixture(tmp_path,start=True)
    source=f.read_text();start=source.index('module ot_dp_rgate ');end=source.index('endmodule',start)
    body=source[start:end];assert 'run' in body
    f.write_text(source[:start]+body.replace('d & run','d | run')+source[end:])
    assert f.read_text()!=source
    with pytest.raises(gen_rtl.GenError,match='canonical stage/gate behavior'):
        G.install_bound_native_reset(p,'t',[f])


def test_same_name_one_stage_root_is_rejected(tmp_path):
    p,f=fixture(tmp_path,'sync')
    source=f.read_text();start=source.index('module ot_dp_rsync_s2 ');end=source.index('endmodule',start)
    body=source[start:end].replace('reg [1:0] p','reg [0:0] p').replace('sync_rst_n = p[1]','sync_rst_n = p[0]')
    f.write_text(source[:start]+body+source[end:])
    assert f.read_text()!=source
    with pytest.raises(gen_rtl.GenError,match='canonical stage/gate behavior'):
        G.install_bound_native_reset(p,'t',[f])


def test_declared_depth_mismatch_fails_closed(tmp_path):
    p,f=fixture(tmp_path);p.types['t']['clock']['landing_contract']['collector_tree']['relays'][0]['depth']=2
    with pytest.raises(gen_rtl.GenError,match='declared depth differs'):
        G.install_bound_native_reset(p,'t',[f])


def test_captured_source_and_staged_identity_fail_closed(tmp_path):
    import bound_reset_contract as B
    p,f=fixture(tmp_path)
    record=B.emitted(f,'t',tree())
    assert B.source(f,'t',tmp_path,tmp_path)['tree_sha256']==B.digest(tree())
    c=G.install_bound_native_reset(p,'t',[f],source_contract=record)
    B.stage(tmp_path,record,c)
    assert B.kit([f],'t')['native_paths']==c['native_paths']
    (tmp_path/'reset_tree.tcl').write_text('wrong placement')
    with pytest.raises(ValueError,match='placement sidecar differs'):B.kit([f],'t')
    f.write_text(f.read_text()+'\n// changed source\n')
    with pytest.raises(ValueError,match='source RTL identity differs'):B.source(f,'t',tmp_path,tmp_path)
    record['tree']['relays'][0]['d']='different'
    with pytest.raises(ValueError,match='tree content differs'):B.validate(record,'t')


def test_wrapper_tied_reset_and_recomputed_tree_rejected(tmp_path):
    import bound_reset_contract as B
    p,f=fixture(tmp_path)
    rec=B.emitted(f,'t',tree())
    p.types['t']['clock']['landing_contract']['collector_tree']['relays'][0]['xy']=[30,30]
    with pytest.raises(gen_rtl.GenError,match='differs from captured'):G.install_bound_native_reset(p,'t',[f],source_contract=rec)
    p,f=fixture(tmp_path,mutate=lambda s:s.replace('.arst_n(arst_n)',".arst_n(1'b1)"))
    with pytest.raises(gen_rtl.GenError,match='exact passthrough'):G.install_bound_native_reset(p,'t',[f])


def test_refusal_reports_exact_solve_on_locally_short_tree(tmp_path, monkeypatch, capsys):
    import bound_reset_contract as B
    p, f = fixture(tmp_path)
    captured = tree()
    rec = B.emitted(f, "t", captured)
    p.types["t"]["clock"]["landing_contract"]["collector_tree"]["relays"][0]["xy"] = [30, 30]
    solved = copy.deepcopy(captured)
    solved["reach_um"] = 300
    solved["depth"] += 1
    solved["relays"][0]["d"] = "different_parent"
    monkeypatch.setattr(R, "for_type", lambda *args: solved)
    with pytest.raises(gen_rtl.GenError, match="physical collector_tree differs from captured bound reset identity"):
        G.install_bound_native_reset(p, "t", [f], source_contract=rec)
    detail = json.loads(capsys.readouterr().out.split("gen phys: RESET_IDENTITY ")[-1])
    assert detail["captured"]["sha256"] == B.digest(captured)
    assert detail["solved"]["sha256"] == B.digest(solved)
    assert detail["captured"]["max_hop_um"] == detail["solved"]["max_hop_um"] == 17.28
    assert detail["changed"] == ["depth", "reach_um", "relays"]
    assert detail["first_changed_relay"]["solved"]["d"] == "different_parent"

    def broken_solve(*args):
        raise R.ResetError("missing ancestor site")
    monkeypatch.setattr(R, "for_type", broken_solve)
    with pytest.raises(gen_rtl.GenError, match="differs from captured"):
        G.install_bound_native_reset(p, "t", [f], source_contract=rec)
    detail = json.loads(capsys.readouterr().out.split("gen phys: RESET_IDENTITY ")[-1])
    assert detail["solve_error"] == "ResetError: missing ancestor site"
    assert "solved" not in detail


def test_stale_published_tree_accepted_only_when_solve_is_the_captured_tree(tmp_path,monkeypatch):
    # the plan's collector_tree is an older snapshot; the RTL receipt equals the current solve (TYPE-SAFE-3 11-06 class)
    import bound_reset_contract as B
    p,f=fixture(tmp_path)
    rec=B.emitted(f,'t',tree())
    p.types['t']['clock']['landing_contract']['collector_tree']['relays'][0]['xy']=[30,30]
    monkeypatch.setattr(R,'for_type',lambda P,tn,reach=None:tree())
    c=G.install_bound_native_reset(p,'t',[f],source_contract=rec)
    assert c['tree']['relays'][0]['xy']==[17.28,17.28]
    assert p.types['t']['clock']['landing_contract']['collector_tree']['relays'][0]['xy']==[17.28,17.28]
    # mutant: the solve differs from the receipt (bind from another plan): still stops
    p,f=fixture(tmp_path)
    rec=B.emitted(f,'t',tree())
    p.types['t']['clock']['landing_contract']['collector_tree']['relays'][0]['xy']=[30,30]
    moved=tree();moved['relays'][0]['xy']=[30,30]
    monkeypatch.setattr(R,'for_type',lambda P,tn,reach=None:moved)
    with pytest.raises(gen_rtl.GenError,match='differs from captured'):G.install_bound_native_reset(p,'t',[f],source_contract=rec)


def test_reset_identity_ignores_only_physical_inst():
    a=tree();a['core_resets']=[dict(inst='c',pin='rst_n',tap=0)]
    b=tree();b['core_resets']=[dict(inst='c',pin='rst_n',tap=0,physical_inst='u_bound.u_c')]
    assert G._bound_reset_identity(a)==G._bound_reset_identity(b)
    b['core_resets'][0]['tap']=1
    assert G._bound_reset_identity(a)!=G._bound_reset_identity(b)
    assert G._bound_reset_identity(None) is None


def test_out_copy_negedge_and_native_core_reset_preserved(tmp_path):
    import bound_reset_contract as B
    t=tree();t.update(relay_lockup='negedge',outs=[[25,25]],n_clock_taps=1,
                     core_resets=[dict(inst='native_core',port='rst_n',tap=0)])
    t['relays'].append(dict(name='u_rrl_1',d='rst_root_n',q='rst_n_t1',xy=[25,25],depth=1,tap=1,kind='tap'))
    t['taps'].append('rst_o_0')
    t.update(depth=2,own_depth=2)
    for relay in t['relays']:relay.update(d='rst_rl_2',depth=2)
    t['relays'].insert(0,dict(name='u_rrl_2',d='rst_root_n',q='rst_rl_2',xy=[12,12],depth=1,tap=None,kind='tree'))
    text=('module top(input clk, arst_n, output rst_o_0);\n'
          'bound u_bound(.clk(clk),.arst_n(arst_n),.rst_o_0(rst_o_0));\nendmodule\n'
          'module bound(input clk, arst_n, output rst_o_0);\n'+'\n'.join(R.rtl_lines(t))+
          '\nendmodule\n'+gen_rtl.CELLS+gen_rtl.LOCKUP_CELLS)
    f=tmp_path/'bound.sv';f.write_text(text)
    p=SimpleNamespace(types={'t':dict(outline_um=[100,100],clock=dict(landing_contract=dict(collector_tree=t)))})
    c=G.install_bound_native_reset(p,'t',[f])
    nodes={n['name']:n for n in c['physical_nodes']}
    assert nodes['u_rrl_1']['q']=='rst_o_0' and nodes['u_rrl_1_t']['q']=='rst_n_t1'
    assert 'ot_dp_rrelay_nl' in c['verified_cell_classes']
    result=R.tcl_text(t,native_paths=c['native_paths'],native_nodes=c['physical_nodes'])
    assert 'disconnect' not in result and 'native_core' not in result
    f.write_text(text.replace('ot_dp_rrelay_nl u_rrl_2','ot_dp_rrelay u_rrl_2'))
    with pytest.raises(gen_rtl.GenError,match='wrong-module'):G.install_bound_native_reset(p,'t',[f])


def test_reviewed_sites_keep_ids_and_bound_hops(tmp_path):
    import bound_reset_contract as B
    p,f=fixture(tmp_path);t=tree()
    image=tmp_path/'review.png';image.write_bytes(b'actual test image')
    overlay=dict(schema='opentallas.bound_reset_placement.v1',source_tree_sha256=B.digest(t),
                 sites={'u_rrl_0':[20,20]},review=dict(verdict='PASS',image=str(image),findings='sites reviewed'))
    landing=p.types['t']['clock']['landing_contract'];landing['bound_reset_placement']=overlay
    c=G.install_bound_native_reset(p,'t',[f]);assert c['physical_nodes'][0]['xy']==[20,20]
    assert c['tree']==t
    rec=B.emitted(f,'t',t);B.stage(tmp_path,rec,c)
    del landing['bound_reset_placement']
    inherited=G.install_bound_native_reset(p,'t',[f])
    assert inherited['physical_nodes'][0]['xy']==[20,20]
    landing['bound_reset_placement']=overlay
    for key,value,match in [('source_tree_sha256','wrong','exact captured tree'),('sites',{'u_rrl_999':[20,20]},'unknown native')]:
        before=overlay[key];overlay[key]=value
        with pytest.raises(gen_rtl.GenError,match=match):G.install_bound_native_reset(p,'t',[f])
        overlay[key]=before
    overlay['review']['verdict']='FAIL'
    with pytest.raises(gen_rtl.GenError,match='PASS image review'):G.install_bound_native_reset(p,'t',[f])
    overlay['review']['verdict']='PASS'
    p.types['t']['outline_um']=[1000,1000];overlay['sites']={'u_rrl_0':[500,500]}
    with pytest.raises(gen_rtl.GenError,match='beyond captured reach'):G.install_bound_native_reset(p,'t',[f])


def test_cropped_native_reset_requires_exact_reviewed_replacement(tmp_path):
    import bound_reset_contract as B

    plan, rtl = fixture(tmp_path)
    typ = plan.types['t']
    landing = typ['clock']['landing_contract']
    captured = B.emitted(rtl, 't', landing['collector_tree'])
    typ['outline_um'] = [15, 15]
    image = tmp_path / 'review.png'
    image.write_bytes(b'test source review')
    overlay = dict(schema='opentallas.bound_reset_placement.v1',
                   source_tree_sha256=captured['tree_sha256'],
                   sites={'u_rrl_0': [12, 12]},
                   review=dict(verdict='PASS', image=str(image), findings='source seats reviewed'))

    def install():
        return G.install_bound_native_reset(plan, 't', [rtl], source_contract=captured)

    with pytest.raises(gen_rtl.GenError, match='u_rrl_0 coordinate outside outline'):
        install()
    landing['bound_reset_placement'] = overlay
    result = install()
    assert result['tree'] == captured['tree']
    assert result['physical_nodes'][0]['xy'] == [12, 12]
    overlay['sites']['u_rrl_0'] = [16, 12]
    with pytest.raises(gen_rtl.GenError, match='resite outside outline: u_rrl_0'):
        install()
    overlay['sites']['u_rrl_0'] = [12, 12]
    overlay['review']['verdict'] = 'FAIL'
    with pytest.raises(gen_rtl.GenError, match='PASS image review'):
        install()
    overlay['review']['verdict'] = 'PASS'
    overlay['source_tree_sha256'] = 'stale'
    with pytest.raises(gen_rtl.GenError, match='u_rrl_0 coordinate outside outline'):
        install()


# KV-PLAN-2 11-09 (kv3_hub_C): the root type's PLL lock qualifier is verified exactly, not refused.
LOCK=dict(inst='u_pll',pin='locked',stable=16,stages=16+R.LOCKQ_EXTRA)
PLL=('\n wire [0:0] w_pll_locked;\n pll_stub u_pll(.locked(w_pll_locked));\n wire '+R.LOCK_SRC+';\n assign '
     +R.LOCK_SRC+' = w_pll_locked[0];')


def lock_fixture(tmp_path,mutate=lambda s:s,lock=LOCK):
    def m(s):
        t=s.replace('module bound(input clk, arst_n);\n','module bound(input clk, arst_n);'+PLL+'\n')
        return mutate(t+'\nmodule pll_stub(output [0:0] locked);\n assign locked = 1\'b1;\nendmodule\n')
    t=tree('sync');t['lock']=dict(lock)
    text=('module top(input clk, arst_n);\n bound u_bound(.clk(clk), .arst_n(arst_n));\nendmodule\n'
          'module bound(input clk, arst_n);\n'+'\n'.join(R.rtl_lines(t))+'\nendmodule\n'+gen_rtl.CELLS)
    f=tmp_path/'native.sv';f.write_text(m(text))
    p=SimpleNamespace(types={'t':dict(module='top',outline_um=[100,100],
                                      clock=dict(landing_contract=dict(collector_tree=t)))})
    return p,f


def test_root_lock_qualifier_verified(tmp_path):
    p,f=lock_fixture(tmp_path);assert 'u_rst_lockq' in f.read_text()
    c=G.install_bound_native_reset(p,'t',[f])
    assert c['entry_path']=='u_bound.u_rst_root' and 'u_rst_lockq' not in c['native_paths']
    assert c['lock_qualifier']['path']=='u_bound.u_rst_lockq' and c['lock_qualifier']['stable']==16
    assert 'ot_dp_lockq' in c['verified_cell_classes']


@pytest.mark.parametrize('mutation,match',[
    (lambda s:s.replace('#(.STABLE(16)) u_rst_lockq','#(.STABLE(2)) u_rst_lockq'),'STABLE differs'),
    (lambda s:s.replace('.locked('+R.LOCK_SRC+')',".locked(1'b1)"),'topology differs'),
    (lambda s:s.replace('assign '+R.LOCK_SRC+' = w_pll_locked[0];','assign '+R.LOCK_SRC+" = 1'b1;"),'exactly one plain driver'),
    (lambda s:s.replace('u_pll(.locked(w_pll_locked))','u_pll(.other(w_pll_locked))'),'leaf output'),
    (lambda s:s.replace('.d(rst_por_n)','.d(arst_n)'),'topology differs'),
    (lambda s:s.replace('u_rst_lockq (','u_rst_lockq_x ('),'missing/duplicate/wrong-module'),
    (lambda s:s.replace('q <= q | stable','q <= stable'),'canonical stage/gate behavior'),
])
def test_root_lock_qualifier_mutants_fail_closed(tmp_path,mutation,match):
    p,f=lock_fixture(tmp_path,mutation)
    with pytest.raises(gen_rtl.GenError,match=match):
        G.install_bound_native_reset(p,'t',[f])


def test_root_lock_declaration_and_relayed_lock_fail_closed(tmp_path):
    p,f=lock_fixture(tmp_path,lock=dict(LOCK,stages=5))
    with pytest.raises(gen_rtl.GenError,match='declaration is incomplete'):
        G.install_bound_native_reset(p,'t',[f])
    p,f=fixture(tmp_path);p.types['t']['clock']['landing_contract']['collector_tree']['lock']=dict(LOCK)
    with pytest.raises(gen_rtl.GenError,match='requires a sync entry'):
        G.install_bound_native_reset(p,'t',[f])


# KV-OWN-HG: START tree with a wavefront OUT whose raw relay is the FLOW-6 private reader-START pair.
def out_fixture(tmp_path, pair=True, mutate=lambda s: s):
    import re as _re
    t = tree('relayed')
    t.update(start=True, start_in=[8.64, 10.8], start_role='mission', tap_roles={'0': 'mission', '1': 'mission'},
             start_tap=None, taps=['clk', 'clk'], n_reset_consumers=1, outs=[[17.28, 25.92]],
             relays=[dict(name='u_rrl_0', d='rst_root_n', q='rst_n_t0', xy=[17.28, 17.28], depth=1, tap=0, kind='tap'),
                     dict(name='u_rrl_1', d='rst_root_n', q='rst_n_t1', xy=[17.28, 25.92], depth=1, tap=1, kind='tap')])
    body = '\n'.join(R.rtl_lines(t))
    assert 'ot_dp_rrelay u_rrl_1 (.clk(clk), .d(rst_root_n), .q(rr_t1));' in body
    if pair:
        body = body.replace('ot_dp_rrelay u_rrl_1 (.clk(clk), .d(rst_root_n), .q(rr_t1));',
                            'wire rr_t1_reader_raw;\n    ot_dp_head_raw_export_pair u_rrl_1 (.clk(clk), .d(rst_root_n), '
                            '.q(rr_t1), .export_q(rr_t1_reader_raw));')
    src = (Path(G.__file__).resolve().parent.parent.parent / 'rtl' / 'common' / 'ot_dp_clk_landing_ca.sv').read_text()
    cell = _re.search(r'module ot_dp_head_raw_export_pair\b.*?endmodule', src, _re.S).group(0)
    text = ('module top(input clk, arst_n, start_i, output rst_o_0, start_o_0);\n'
            ' bound u_bound(.clk(clk), .arst_n(arst_n), .start_i(start_i), .rst_o_0(rst_o_0), .start_o_0(start_o_0));\nendmodule\n'
            'module bound(input clk, arst_n, start_i, output wire rst_o_0, output wire start_o_0);\n' + body +
            '\nendmodule\n' + gen_rtl.CELLS + '\n' + cell + '\n')
    f = tmp_path / 'native.sv'; f.write_text(mutate(text))
    p = SimpleNamespace(types={'t': dict(module='top', outline_um=[100, 100],
                                       clock=dict(landing_contract=dict(collector_tree=t)))})
    return p, f


def test_out_raw_relay_may_be_canonical_private_export_pair(tmp_path):
    p, f = out_fixture(tmp_path)
    c = G.install_bound_native_reset(p, 't', [f])
    assert 'u_rrl_1' in c['native_paths'] and 'ot_dp_head_raw_export_pair' in c['verified_cell_classes']


def test_out_plain_relay_still_passes(tmp_path):
    p, f = out_fixture(tmp_path, pair=False)
    G.install_bound_native_reset(p, 't', [f])


@pytest.mark.parametrize('mutation', [
    lambda s: s.replace('export_q <= d;', 'export_q <= q;'),                       # late copy: not the canonical cell
    lambda s: s.replace('.export_q(rr_t1_reader_raw)', '.export_q(other_raw)'),    # wrong export net
    lambda s: s.replace('assign rst_o_0 = rr_t1;', 'assign rst_o_0 = rst_n_t1;'),   # out is not the raw tap
    lambda s: s.replace('assign start_o_0 = rn_rr_t1;', 'assign start_o_0 = run_root;'),
    lambda s: s.replace('.d(rst_root_n), .q(rr_t1), .export_q', '.d(wrong), .q(rr_t1), .export_q'),
])
def test_out_pair_negatives_fail_closed(tmp_path, mutation):
    p, f = out_fixture(tmp_path, mutate=mutation)
    with pytest.raises(gen_rtl.GenError):
        G.install_bound_native_reset(p, 't', [f])


def test_pair_on_consumer_tap_relay_is_rejected(tmp_path):
    p, f = out_fixture(tmp_path, pair=False, mutate=lambda s: s.replace(
        'ot_dp_rgate u_rrl_0 (', 'ot_dp_head_raw_export_pair u_rrl_0 (').replace('.run(rn_rst_root_n), ', '', 1))
    with pytest.raises(gen_rtl.GenError):
        G.install_bound_native_reset(p, 't', [f])


def test_embedded_export_pair_cell_equals_repo_cell():
    import re as _re
    src = (Path(G.__file__).resolve().parent.parent.parent / 'rtl' / 'common' / 'ot_dp_clk_landing_ca.sv').read_text()
    repo = _re.search(r'module ot_dp_head_raw_export_pair\b.*?endmodule', src, _re.S).group(0)
    assert _re.sub(r'\s+', '', repo) == _re.sub(r'\s+', '', G.HEAD_RAW_EXPORT_PAIR_CELL)


def test_export_pair_definition_absent_is_resolved_but_present_mutant_fails(tmp_path):
    import re as _re
    p, f = out_fixture(tmp_path)
    s = f.read_text()
    f.write_text(_re.sub(r'module ot_dp_head_raw_export_pair\b.*?endmodule', '', s, flags=_re.S))
    G.install_bound_native_reset(p, 't', [f])
    p, f = out_fixture(tmp_path, mutate=lambda s: s.replace('export_q <= d;', 'export_q <= q;'))
    with pytest.raises(gen_rtl.GenError):
        G.install_bound_native_reset(p, 't', [f])


def test_indexed_native_reset_refuses_duplicate_local_relay(tmp_path):
    def duplicate(text):
        line = next(line for line in text.splitlines() if "ot_dp_rrelay u_rrl_0 (" in line)
        return text.replace(line, line + "\n" + line)

    plan, rtl = fixture(tmp_path, mutate=duplicate)
    with pytest.raises(gen_rtl.GenError, match="ambiguous instance"):
        G.install_bound_native_reset(plan, "t", [rtl])


def test_indexed_native_reset_excludes_disconnected_module(tmp_path):
    unused = ("\nmodule unused(input clk, arst_n);\n"
              "  bound duplicate_parent(.clk(clk), .arst_n(arst_n));\n"
              "  ot_dp_rrelay u_rst_in(.clk(clk), .d(arst_n), .q(unused_rst));\n"
              "endmodule\n")
    plan, rtl = fixture(tmp_path, mutate=lambda text: text + unused)
    assert G.install_bound_native_reset(plan, "t", [rtl])["native_paths"] == {
        "u_rst_in": "u_bound.u_rst_in", "u_rrl_0": "u_bound.u_rrl_0",
    }


def test_indexed_native_reset_refuses_cyclic_wrapper(tmp_path):
    def recursive(text):
        boundary = text.index("\nendmodule", text.index("module bound("))
        return text[:boundary] + "\n bound u_self(.clk(clk), .arst_n(arst_n));" + text[boundary:]

    plan, rtl = fixture(tmp_path, mutate=recursive)
    plan.types["t"]["module"] = "bound"
    with pytest.raises(gen_rtl.GenError, match="wrapper hierarchy contains a cycle"):
        G.install_bound_native_reset(plan, "t", [rtl])


def test_distinct_collector_and_native_trees_are_both_preserved(tmp_path, monkeypatch):
    import bound_reset_contract as B
    p, f = fixture(tmp_path)
    receipt = B.emitted(f, "t", tree())
    t = p.types["t"]
    collector = t["clock"]["landing_contract"]["collector_tree"]
    collector["relays"][0]["xy"] = [30, 30]
    B.pin_native_tree(t, "t", receipt)
    def unexpected_solve(*args):
        pytest.fail("explicit native identity must be verified directly")
    monkeypatch.setattr(R, "for_type", unexpected_solve)
    out = G.install_bound_native_reset(p, "t", [f], source_contract=receipt)
    assert out["native_paths"]["u_rst_in"] == "u_bound.u_rst_in"
    assert t["clock"]["landing_contract"]["collector_tree"]["relays"][0]["xy"] == [30, 30]
