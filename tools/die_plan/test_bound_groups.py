from copy import deepcopy
from types import SimpleNamespace as N
import sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parent))
import bound_groups as G


def vehicle():
    items=[dict(inst='u_'+k+'0',module=k,reset_pin='rst_n') for k in ('exp','head','lrly','rcp','rsq')]
    cells=[N(module=x['module'],ports={'rst_n':[99]},dirs={'rst_n':'input'}) for x in items]
    hc=dict(inst='u_lane0',bound_group=dict(kind='exact_post_bind_group',reset_pin='rst_n',members=items))
    target=dict(pin='rst_n',tap=10)
    tree=dict(relays=[dict(q='rst_n_t3',depth=4),dict(q='rst_n_t10',depth=4)],tap_roles={3:'mission',10:'mission'})
    rel=lambda i:items[i]['inst']
    return cells,list(range(5)),rel,target,hc,tree,3


def test_explicit_group_reset_projects_every_exact_member_and_rejects_mutants():
    v=vehicle();assert G.reset_members(*v)==[(i,'rst_n') for i in range(5)]
    for mutation in ('missing','wrong_module','depth','start_role','duplicate','noninput'):
        a=list(deepcopy(v));a[2]=v[2]
        if mutation=='missing':a[1]=a[1][:-1]
        if mutation=='wrong_module':a[0][0].module='different'
        if mutation=='depth':a[5]['relays'][1]['depth']=5
        if mutation=='start_role':a[5]['tap_roles'][10]='bootstrap'
        if mutation=='duplicate':a[4]['bound_group']['members'][1]=a[4]['bound_group']['members'][0]
        if mutation=='noninput':a[0][0].dirs['rst_n']='output'
        with pytest.raises(G.BoundGroupError):G.reset_members(*a)


def test_cut_preserves_actual_scheduled_reset_and_committed_core_code():
    import qc_su_lane_cut as C
    from test_qc_su_lane_cut import fixture
    old=fixture();core,_,_=C.cut(old,0)
    source=old.replace('.rst_n(rst_n)','.rst_n(rst_n_t10)').replace('    wire [7:0] x_q;','    wire rst_n_t10;\n    wire [7:0] x_q;')
    new,frame,r=C.cut(source,0)
    assert G._code(core)==G._code(new)
    assert '.rst_n(rst_n_t10)' in frame and r['reset_source']=='rst_n_t10' and r['input_bits']==8
    bad=source.replace('.rst_n(rst_n_t10)','.rst_n(rst_n_t11)',1)
    with pytest.raises(ValueError,match='one exact delivered reset'):C.cut(bad,0)


def test_original_leaf_identity_keeps_real_group_hierarchy():
    t=dict(hard_cores=[dict(inst='u_lane0',bound_group=dict(members=[dict(inst='u_head0')]))])
    assert G.scope_for_member(t,'u_head0')=='u_lane0.'
    assert G.scope_for_member(t,'u_other')==''
    t['hard_cores'].append(dict(inst='u_othergroup',bound_group=dict(members=[dict(inst='u_head0')])))
    with pytest.raises(G.BoundGroupError,match='multiple'):G.scope_for_member(t,'u_head0')


def test_planned_reset_materialization_lockstep_and_wrong_tap_mutant(tmp_path):
    import shutil
    import subprocess
    import qc_su_lane_cut as C
    from test_qc_su_lane_cut import fixture
    if not shutil.which('iverilog'):
        pytest.skip('iverilog unavailable')
    # The source-of-truth vehicle contains the already planned registered reset
    # and START delivery. The cut must connect the actual core reset pin to it.
    source=fixture().replace('module original(input wire clk, input wire rst_n,',
                             'module original(input wire clk, input wire rst_n,')
    source=source.replace('    wire [7:0] x_q;', '''    reg [9:0] reset_pipe=0;
    always @(posedge clk) reset_pipe<={reset_pipe[8:0],rst_n};
    wire rst_n_t9=reset_pipe[8];
    wire rst_n_t10=reset_pipe[9];
    reg start_q=0;
    always @(posedge clk) start_q<=rst_n_t10;
    wire [7:0] x_q;''').replace('.rst_n(rst_n)', '.rst_n(rst_n_t10)')
    core,frame,receipt=C.cut(source,0)
    assert receipt['reset_source']=='rst_n_t10'
    assert '.rst_n(rst_n_t10)' in frame
    leaf='''module leaf(input clk,rst_n,input [7:0] x,output reg [7:0] y=0);
    always @(posedge clk) if(!rst_n) y<=0; else y<={x[6:0],x[7]}^8'h49;
    endmodule
    '''
    tb='''module tb;
    reg clk=0,rst_n=0;reg[7:0] x=0;wire[7:0] a,b;
    original ref0(clk,rst_n,x,a);grouped dut(clk,rst_n,x,b);
    always #5 clk=~clk;
    integer i;
    initial begin
      repeat(3) @(negedge clk);rst_n=1;
      for(i=0;i<128;i=i+1) begin
        x=i;@(negedge clk);
        if(a!==b) $fatal(1,"planned reset cut differs at %0d",i);
        if(ref0.start_q!==dut.start_q) $fatal(1,"START delivery differs");
      end
      $display("RESET LOCKSTEP PASS128");$finish;
    end endmodule
    '''
    def run(body,name):
        p=tmp_path/(name+'.sv');exe=tmp_path/name
        p.write_text(leaf+source+body.replace('module original(', 'module grouped(')+core+tb)
        subprocess.run(['iverilog','-g2012','-s','tb','-o',str(exe),str(p)],check=True,capture_output=True,text=True)
        return subprocess.run(['vvp',str(exe)],capture_output=True,text=True)
    good=run(frame,'planned')
    assert good.returncode==0 and 'RESET LOCKSTEP PASS128' in good.stdout
    bad=run(frame.replace('.rst_n(rst_n_t10)', '.rst_n(rst_n_t9)'), 'wrongtap')
    assert bad.returncode!=0 and 'planned reset cut differs' in bad.stdout


def test_register_masters_records_successor_head_source_only(tmp_path):
    import qc_su_lane_cut as C
    from test_qc_su_lane_cut import fixture
    src=fixture().replace('leaf u_u_head0 (','qfd_dv_lane_h_safe2 #(.MEMORY_ALIGNMENT(3), .MEMORY_READ_EXTRA(0)) u_u_head0 (')
    assert 'qfd_dv_lane_h_safe2' in src
    rep,_,_=C.cut(src,0,memory_read_extra=9)
    b=N(base=str(tmp_path),extra_lib=[])
    with pytest.raises(G.BoundGroupError):
        G.register_masters(b,src,rep)             # successor master has no source: refused, not silently unread
    (tmp_path/'rtl/physical').mkdir(parents=True)
    f=tmp_path/'rtl/physical/qfd_dv_lane_h_su_mem9.sv'
    f.write_text('module qfd_dv_lane_h_su_mem9(); endmodule\n')
    G.register_masters(b,src,rep);G.register_masters(b,src,rep)
    assert b.extra_lib==[str(f)]                  # the new master, once; the unchanged as-built leaves not added
    b2=N(base=str(tmp_path),extra_lib=[])
    rep0,_,_=C.cut(src,0)
    G.register_masters(b2,src,rep0)
    assert b2.extra_lib==[]                       # no memory_read_extra: nothing new, default unchanged


def test_input_abi_loader_selects_exact_partition_and_explicit_module_retarget(tmp_path):
    import hashlib,json
    from test_qc_su_lane_cut import abi_vehicle
    _,abi=abi_vehicle(); old='qfd_qc_su_lane_w_l0'; new=old+'_m44s1'
    (tmp_path/'ref.sv').write_text(abi['reference_rtl'])
    group=abi['aliases'][0];group.update(type='type0',partition='partition0')
    (tmp_path/'aliases.json').write_text(json.dumps(dict(schema='opentallas.qc.explicit_group_input_aliases.v1',groups=[group])))
    spec=dict(reference_rtl='ref.sv',reference_sha256=abi['reference_sha256'],aliases_file='aliases.json',
              source_type='type0',source_partition='partition0',reference_module=old,retarget_module=new)
    out=G.input_abi_contract(tmp_path,'type0',new,spec)
    assert out['reference_rtl']==abi['reference_rtl'] and out['aliases']==[group]
    for mutation in ('partition','type','retarget'):
        bad=deepcopy(spec)
        if mutation=='partition':bad['source_partition']='other'
        if mutation=='type':bad['source_type']='other'
        if mutation=='retarget':bad['retarget_module']='other'
        with pytest.raises(G.BoundGroupError):G.input_abi_contract(tmp_path,'type0',new,bad)


def test_segmented_group_registers_only_exact_native_dependency_and_fails_closed(tmp_path):
    import qc_su_lane_cut as C
    from test_qc_su_lane_cut import fixture
    src=fixture().replace('leaf u_u_head0 (','qfd_dv_lane_h_safe2 #(.MEMORY_ALIGNMENT(3), .MEMORY_READ_EXTRA(0)) u_u_head0 (')
    grouped,_,_=C.cut(src,0,memory_read_extra=44,segmented_memory_delay=1)
    head=tmp_path/'rtl/physical/qfd_dv_lane_h_su_mem9.sv'
    head.parent.mkdir(parents=True);head.write_text('module qfd_dv_lane_h_su_mem9(); endmodule\n')
    native=tmp_path/'physical/asap7_memory_macros_v2/ot_sram_1r1w_32x64_m1/ot_sram_1r1w_32x64_m1.v'
    b=N(base=str(tmp_path),extra_lib=[])
    with pytest.raises(G.BoundGroupError,match='ot_sram_1r1w_32x64_m1'):
        G.register_masters(b,src,grouped,segmented_memory_delay=1)
    assert b.extra_lib==[]
    native.parent.mkdir(parents=True);native.write_text('module ot_sram_1r1w_32x64_m1(); endmodule\n')
    G.register_masters(b,src,grouped,segmented_memory_delay=1)
    G.register_masters(b,src,grouped,segmented_memory_delay=1)
    assert b.extra_lib==[str(head),str(native)]
    # Even when the head was already present in the as-built module inventory,
    # its newly selected opt-in native SRAM dependency is still necessary.
    b2=N(base=str(tmp_path),extra_lib=[])
    source_mem9=src.replace('qfd_dv_lane_h_safe2', 'qfd_dv_lane_h_su_mem9')
    G.register_masters(b2,source_mem9,grouped,segmented_memory_delay=1)
    assert b2.extra_lib==[str(native)]
    ordinary,_,_=C.cut(src,0,memory_read_extra=9)
    with pytest.raises(G.BoundGroupError,match='exact enabled mem9 head'):
        G.register_masters(N(base=str(tmp_path),extra_lib=[]),src,ordinary,segmented_memory_delay=1)
    with pytest.raises(G.BoundGroupError,match='explicit 0 or 1'):
        G.register_masters(N(base=str(tmp_path),extra_lib=[]),src,grouped,segmented_memory_delay=2)


def test_materialize_keeps_committed_module_across_landing_pad_rename(tmp_path, monkeypatch):
    """P-SU-LANE-COMMITTED-STALE: a refreshed R8 pin (landing pads outside the lane) must not fail EMIT with
    'grouped source differs'; the committed module is kept and only the frame hookup is rewired."""
    import qc_su_lane_cut as C
    from test_qc_su_lane_cut import landing_pad_vehicle
    source, reference = landing_pad_vehicle()
    (tmp_path/'rtl/physical').mkdir(parents=True)
    (tmp_path/'rtl/physical/qfd_qc_su_lane_w_l0.sv').write_text(reference)
    members=[dict(inst='u_'+k+'0',module='leaf',reset_pin='rst_n') for k in ('exp','head','lrly','rcp','rsq')]
    hc=dict(inst='u_lane0',module='qfd_qc_su_lane_w_l0',
            bound_group=dict(kind='exact_post_bind_group',reset_pin='rst_n',members=members,memory_alignment=None))
    tree=dict(core_resets=[dict(inst='u_lane0',tap=10)],relays=[dict(q='rst_n_t10',depth=4),dict(q='rst_n_t3',depth=4)])
    monkeypatch.setitem(sys.modules,'reset_tree',N(for_type=lambda P,t:tree,leaf_tap=lambda P,t:3))
    planned=source.replace('.rst_n(rst_n)','.rst_n(rst_n_t10)').replace('    wire [7:0] x_q;','    wire rst_n_t10;\n    wire [7:0] x_q;')
    out=tmp_path/'bind';out.mkdir();frame=out/'t.sv';frame.write_text(planned)
    binder=N(types={'t':dict(hard_cores=[hc])},base=str(tmp_path),extra_lib=[],plan={},wavefront_plan=lambda:{})
    products=G.materialize(binder,'t',frame)
    assert [p.name for p in products]==['qfd_qc_su_lane_w_l0.sv']
    assert G._code(products[0].read_text())==G._code(reference)
    rec=binder.bound_group_records['t'][0]
    assert rec['input_abi']=='landing_pad' and rec['input_abi_changed_bits']==8
    assert 'pd1_x_q_0[0]' in frame.read_text().split('u_lane0 (')[1]
    # any non-pad difference still fails closed
    stale=reference.replace('.x(w_u_rsq0_y)','.x(w_u_exp0_y)')
    assert stale!=reference
    (tmp_path/'rtl/physical/qfd_qc_su_lane_w_l0.sv').write_text(stale)
    frame.write_text(planned);products[0].unlink();del binder.bound_group_records
    with pytest.raises((G.BoundGroupError,ValueError)):G.materialize(binder,'t',frame)


def _sync_vehicle(tmp_path, monkeypatch, reference_synced, plan_value):
    import qc_su_lane_cut as C
    from test_qc_su_lane_cut import fixture
    source=fixture().replace('    leaf u_u_lrly0 (','    qfd_dv_s5_lrly u_u_lrly0 (').replace('.rst_n(rst_n)','.rst_n(rst_n_t10)').replace('    wire [7:0] x_q;','    wire rst_n_t10;\n    wire [7:0] x_q;')
    reference=C.cut(source,0,'qfd_qc_su_lane_w_l0',sync_landing=int(reference_synced))[0]
    (tmp_path/'rtl/physical').mkdir(parents=True)
    (tmp_path/'rtl/physical/qfd_qc_su_lane_w_l0.sv').write_text(reference)
    (tmp_path/'rtl/physical/ot_qc_su_qfd_dv_s5_lrly.sv').write_text('// the successor master of the core-specific leaf (register_masters needs its source)\n')
    members=[dict(inst='u_'+k+'0',module='qfd_dv_s5_lrly' if k=='lrly' else 'leaf',reset_pin='rst_n') for k in ('exp','head','lrly','rcp','rsq')]
    bg=dict(kind='exact_post_bind_group',reset_pin='rst_n',members=members,memory_alignment=None)
    if plan_value is not None:
        bg['sync_landing']=plan_value
    hc=dict(inst='u_lane0',module='qfd_qc_su_lane_w_l0',bound_group=bg)
    tree=dict(core_resets=[dict(inst='u_lane0',tap=10)],relays=[dict(q='rst_n_t10',depth=4),dict(q='rst_n_t3',depth=4)])
    monkeypatch.setitem(sys.modules,'reset_tree',N(for_type=lambda P,t:tree,leaf_tap=lambda P,t:3))
    out=tmp_path/'bind';out.mkdir();frame=out/'t.sv';frame.write_text(source)
    return N(types={'t':dict(hard_cores=[hc])},base=str(tmp_path),extra_lib=[],plan={},wavefront_plan=lambda:{}),frame


@pytest.mark.parametrize('synced',[True,False])
def test_materialize_follows_the_committed_landing_when_the_plan_row_is_absent(tmp_path,monkeypatch,synced):
    binder,frame=_sync_vehicle(tmp_path,monkeypatch,synced,None)
    products=G.materialize(binder,'t',frame)
    assert ('ot_qc_su_qfd_dv_s5_lrly u_u_lrly0' in products[0].read_text())==synced


@pytest.mark.parametrize('committed,plan',[(True,0),(False,1),(True,2)])
def test_materialize_enforces_an_explicit_sync_landing_row(tmp_path,monkeypatch,committed,plan):
    binder,frame=_sync_vehicle(tmp_path,monkeypatch,committed,plan)
    with pytest.raises((G.BoundGroupError,ValueError)):G.materialize(binder,'t',frame)


def test_materialize_accepts_an_explicit_sync_landing_row_that_matches(tmp_path,monkeypatch):
    binder,frame=_sync_vehicle(tmp_path,monkeypatch,True,1)
    assert G.materialize(binder,'t',frame)
