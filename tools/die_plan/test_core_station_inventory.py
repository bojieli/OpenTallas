import hashlib
import pytest
from core_station_inventory import native_banks
from soft_cs_placement import prepare, emit

RTL='''module x(input clk,rst_n);\nreg [3:0] g_u_cst_ve_gd_s_0_u_q;\nalways @(posedge clk) g_u_cst_ve_gd_s_0_u_q <= 0;\nwire [3:0] alias_q = g_u_cst_ve_gd_s_0_u_q;\nreg g_u_cst_ve_gd_s_0_u_eq;\nalways @(posedge clk or negedge rst_n) g_u_cst_ve_gd_s_0_u_eq <= 0;\nendmodule'''

def plan():
    b=native_banks(RTL)[0]
    return {'outline_um':[100,100], 'clock':{'soft_reg_banks':[dict(id=b['id'],cell_glob=b['cell_glob'],source='nativeRTL:'+hashlib.sha256(RTL.encode()).hexdigest()+'#'+b['id'],bit_sites_um=[[2*i,0] for i in range(5)],bit_site_cell_um=[1,.27])]}}

def test_actual_payload_valid_not_alias():
    b=native_banks(RTL)[0]
    assert b['flops']==5 and b['resettable_flops']==1
    assert len(b['rtl_scalars'])==5

def test_no_procedural_driver_fails():
    with pytest.raises(ValueError,match='driver'): native_banks(RTL.replace('g_u_cst_ve_gd_s_0_u_q <=','something_else <='))

def test_wrong_clock_fails():
    with pytest.raises(ValueError,match='clock'): native_banks(RTL.replace('posedge clk','posedge foreign'))

def test_source_bound_exact_manifest():
    rows,globs=prepare(plan(),RTL)
    assert len(rows)==1 and globs=={'*g_u_cst_ve_gd_s_0_u_*'}
    out='\n'.join(emit(rows))
    assert out.index('foreach bank $banks')<out.index('foreach move $moves')
    assert 'actual mapped count' in out and 'exceeds footprint' in out

@pytest.mark.parametrize('mutant',['count','source','partial','broad'])
def test_bad_manifest_refuses(mutant):
    p=plan();r=p['clock']['soft_reg_banks'][0]
    if mutant=='count':r['bit_sites_um'].pop()
    elif mutant=='source':r['source']='nativeRTL:stale'
    elif mutant=='partial':r['cell_glob']='*g_u_cst_ve_gd_s_0_u_q'
    else:r['cell_glob']='*'
    text=RTL
    if mutant=='broad':text+='\nreg g_u_cst_y_gd_s_0_u_q; always @(posedge clk) g_u_cst_y_gd_s_0_u_q <= 0;'
    with pytest.raises(ValueError):prepare(p,text)

def test_absent_metadata_legacy_noop():
    assert prepare({},'irrelevant')==([],set()) and emit([])==[]

@pytest.mark.parametrize('mode',['ok','count','merged','nosite','footprint','offrow','overlap','edge'])
def test_actual_tcl_atomic_preflight(tmp_path,mode):
    import shutil, subprocess
    from soft_cs_placement import TCL
    if not shutil.which('tclsh'): pytest.skip('tclsh unavailable')
    setup=r'''
set ff_dbu 1000;set ff_sw 10;set ff_x0 0;set ff_y0 0;set ff_x1 100000;set ff_y1 100000;set ff_rh 270
set ff_orient [dict create 0 R0];set ff_explicit_occ {};set is_n 0;set writes 0
set is_fh [open /dev/null w]
proc master {m args} {switch $m {getName {return DFF} getWidth {return 1000} getHeight {return 270} isBlock {return 0}}}
proc wmaster {m args} {switch $m {getName {return DFFASR} getWidth {return 1300} getHeight {return 270} isBlock {return 0}}}
proc cellw {name m args} {global writes;switch $m {getName {return $name} getMaster {return wmaster} setLocation {incr writes} setPlacementStatus {} setOrient {}}}
proc cell {name m args} {global writes;switch $m {getName {return $name} getMaster {return master} setLocation {incr writes} setPlacementStatus {} setOrient {}}}
interp alias {} c0 {} CELL0 g_u_cst_ve_gd_s_0_u_q0
interp alias {} c1 {} cell g_u_cst_ve_gd_s_0_u_q1
proc block {m} {return {c0 c1}}
set ff_blk block
proc ff_hits_explicit {args} {return 0}
'''
    setup=setup.replace('CELL0','cellw' if mode in ('edge','footprint') else 'cell')
    if mode=='footprint':setup=setup.replace('{} cell g_u_cst_ve_gd_s_0_u_q1','{} cellw g_u_cst_ve_gd_s_0_u_q1')
    count=1 if mode=='count' else 3 if mode=='merged' else 2
    sites=['{0 0}','{2 0}','{4 0}'][:count]
    if mode=='offrow':sites[1]='{2 0.1}'
    if mode=='overlap':sites[1]='{0.5 0}'
    if mode=='nosite':sites[1]='{0.5 0}';setup=setup.replace('set ff_x1 100000','set ff_x1 1500')
    # SOFTCS-EDGE-1122: a wider master (async-reset valid) goes to a site with no bank site under its width;
    # footprint: two wider masters, one free edge -> refused; edge: q0 wider, swapped onto the edge site {1.2 0}
    if mode in ('edge','footprint'):sites=['{0 0}','{1.2 0}']
    width=1
    call='is_soft_cs_banks {{bank {*g_u_cst_ve_gd_s_0_u_*} {'+' '.join(sites)+'} '+str(width)+' .27}}'
    script=tmp_path/'probe.tcl';script.write_text(setup+TCL+'\nset rc [catch {'+call+'} msg]\nputs "RESULT $rc $writes $is_n $msg"\n')
    run=subprocess.run(['tclsh',str(script)],text=True,capture_output=True,check=True)
    # SOFTCS-LEGAL-1201: an off-row or overlapping planned site is legalised to the nearest free one
    if mode in ('ok','edge','merged','offrow','overlap'):
        assert 'RESULT 0 2 2' in run.stdout, run.stdout
        assert ('OT_SOFT_CS_MOVED 1 flops' in run.stdout) == (mode in ('offrow','overlap')), run.stdout
    else:
        assert 'RESULT 1 0 0' in run.stdout, run.stdout


def test_real_kit_entry_preserves_and_suppresses_centroid(tmp_path,monkeypatch):
    import json
    import kit_istations as KI
    # Native marker is an ordinary wire in real flattened leaf bodies.
    text=RTL.replace('endmodule','wire w_u_vp_g_ln_0_u_cst_hi_marker;\nendmodule')
    t=plan(); b=native_banks(text)[0]
    t['clock']['soft_reg_banks'][0]['source']='nativeRTL:'+hashlib.sha256(text.encode()).hexdigest()+'#'+b['id']
    t['internal_stations']=[dict(conn='core:u_lf.u_ve.u_m.a_val|core:u_lf.u_vs',launch='core:u_lf.u_ve.u_m.a_val',capture='u_lf.u_vs',bits=4,regs_um=[[10,10]])]
    p=tmp_path/'plan.json';p.write_text(json.dumps({'partition_types':{'test':t}}))
    bound=tmp_path/'bound.sv';bound.write_text(text)
    (tmp_path/'kit_rtl.json').write_text(json.dumps(dict(files=[str(bound)],bound_module='bound')))
    original=KI.core_pin_stations
    monkeypatch.setattr(KI,'core_pin_stations',lambda tn,t,txt,*a:txt+'\n// upstream harmless rewrite\n')
    KI.main([str(p),'test',str(tmp_path)])
    result=bound.read_text();tcl=(tmp_path/'istations.tcl').read_text()
    assert result.count('(* keep = 1 *)')==2
    assert 'is_soft_cs_banks {{' in tcl
    assert not any(line.startswith('is_place ') and 'cst:ve' in line for line in tcl.splitlines())


def test_h_tree_pipeline_ordinal_from_actual_native_stages():
    from core_station_inventory import inventory
    parts=[]
    for cls,indices in [('u_vp_g_hig_0_u_cst',[0]),('u_vp_g_ln_0_u_cst_hi',[0,1,2]),('u_vp_g_hog_0_u_cst',[0,1]),('u_vp_g_ln_0_u_cst_ho',[0,1])]:
        for j in indices:
            name=f'g_{cls}_gd_s_{j}_u_q'
            parts.append(f'reg {name}; always @(posedge clk) {name} <= 0;')
    rows=inventory('test',{},'\n'.join(parts))['banks']
    hi=next(b for b in rows if b['cls']=='hi' and b['lane']==0 and b['stage']==0)
    ho=next(b for b in rows if b['cls']=='ho' and b['group']==0 and b['stage']==0)
    assert (hi['pipeline_stage'],hi['total_depth'],hi['shared_stages'])==(1,4,1)
    assert (ho['pipeline_stage'],ho['total_depth'],ho['shared_stages'])==(2,4,2)


def test_body_sha_drift_same_bank_is_restamped():
    """SOFTCS-STAMP-1122 (OPUS-FIX-S81-LEAF-R10): the bound body changed elsewhere (s81 leaf t31: rebind moved the body sha)
    but the bank is the same actual class/stage with the same flops -> accepted and re-stamped to the placed body; a
    foreign bank id in the stamp still refuses."""
    p=plan();r=p["clock"]["soft_reg_banks"][0]
    text=RTL+"\n// unrelated body change\n"
    rows,_=prepare(p,text)
    sha=hashlib.sha256(text.encode()).hexdigest()
    assert rows[0]["source"]=="nativeRTL:"+sha+"#"+r["id"] and rows[0]["source_restamped_from"]==r["source"]
    assert p["clock"]["soft_reg_banks"][0]["source"]==r["source"]          # the plan row itself is not mutated
    r["source"]=r["source"].rpartition("#")[0]+"#g_other_bank"
    with pytest.raises(ValueError,match="stale source"):prepare(p,text)


def test_legacy_tcl_moves_a_flop_off_a_hard_core(tmp_path):
    import shutil, subprocess
    from soft_cs_placement import LEGACY_TCL
    if not shutil.which('tclsh'): pytest.skip('tclsh unavailable')
    setup=r'''
set ff_dbu 1000;set ff_sw 10;set ff_x0 0;set ff_y0 0;set ff_x1 100000;set ff_y1 100000;set ff_rh 270
set ff_orient [dict create 0 R0 270 MX 540 R0];set ff_explicit_occ {};set is_n 0;set at {}
set is_fh [open /dev/null w]
proc master {m args} {switch $m {getName {return DFF} getWidth {return 1000} getHeight {return 270} isBlock {return 0}}}
proc hmaster {m args} {switch $m {getName {return CORE} isBlock {return 1}}}
proc bb {m} {switch $m {xMin {return 0} yMin {return 0} xMax {return 5000} yMax {return 270}}}
proc cell {name m args} {global at;switch $m {getName {return $name} getMaster {return master} setLocation {lappend at $args} setPlacementStatus {} setOrient {}}}
proc hard {m args} {switch $m {getName {return core} getMaster {return hmaster} getBBox {return bb}}}
interp alias {} c0 {} cell g_u_cst_ve_gd_s_0_u_q0
proc block {m} {return {hard c0}}
set ff_blk block
proc ff_hits_explicit {args} {return 0}
'''
    call='is_soft_cs_banks {{bank {*g_u_cst_ve_gd_s_0_u_*} {{4.99 0}} 1 .27}}'
    script=tmp_path/'probe.tcl';script.write_text(setup+LEGACY_TCL+'\n'+call+'\nputs "AT $at"\n')
    run=subprocess.run(['tclsh',str(script)],text=True,capture_output=True,check=True)
    assert 'AT {5000 0}' in run.stdout and 'OT_SOFT_CS_MOVED 1 flops' in run.stdout, run.stdout
