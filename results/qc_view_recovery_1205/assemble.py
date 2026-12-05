import json,os,shutil,hashlib,glob,datetime
S=os.path.dirname(os.path.abspath(__file__))
G=S+'/gitv/physical/die_plan/qwen_compute/qcviews_1111/views'
E='/home/ubuntu/signed-export-1114'
OUT=S+'/prov'; shutil.rmtree(OUT,ignore_errors=True)
C=json.load(open(S+'/cands.json'))
def sh(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def put(d,src,names=None):
    os.makedirs(d,exist_ok=True)
    for f in (names or os.listdir(src)):
        s=os.path.join(src,f)
        if os.path.isdir(s): shutil.copytree(s,os.path.join(d,f),dirs_exist_ok=True)
        else: t=os.path.join(d,f); shutil.copyfile(s,t); shutil.copystat(s,t); os.chmod(t,0o644)
def det(d,m,root):
    for f in ('detail_view.lef','detail_receipt.json'): shutil.copyfile(f'{S}/{root}/{m}/out/{f}',f'{d}/{f}')
    assert json.load(open(f'{d}/detail_receipt.json'))['out_sha256']==sh(f'{d}/detail_view.lef')
def set_ff(d,m,new,why):
    f=f'{d}/{m}_ff.lib'; old=sh(f); shutil.copyfile(new,f); n=sh(f)
    p=json.load(open(d+'/provenance.json')); p['export']['files_sha256'][m+'_ff.lib']=n
    p['ff_lib_regen']=dict(old_ff_sha256=old,new_ff_sha256=n,why=why); json.dump(p,open(d+'/provenance.json','w'),indent=1)
REC={}
for m in C:
    d=f'{OUT}/{m}'; how=''
    if m=='ot_coll_fold_slice' or m=='qfd_dv_s5_red2_leaf' or m.startswith('qfd_qc_su_lane_w'):
        put(d,f'{G}/{m}'); how='origin/main physical/die_plan/qwen_compute/qcviews_1111/views (11-08 export of the registered dir; FF = FF-LIB-REGEN b335c93437b)'
    elif m.startswith('qfd_tile_n'):
        put(d,f'{S}/arch/{m}'); shutil.copyfile(f'{G}/{m}/{m}_ff.lib',f'{d}/{m}_ff.lib'); shutil.copyfile(f'{G}/{m}/provenance.json',f'{d}/provenance.json')
        how='original registered kw43-views p1 dir (epyc8 HOST-ARCHIVE-1205/epyc2-lanes), FF lib + provenance from origin/main (FF-LIB-REGEN); detail_view re-exported from signed ODB = identical sha'
        assert sh(f'{d}/detail_view.lef')==sh(f'{S}/det1/{m}/out/detail_view.lef')
    elif m in ('qkd_hr_cdc_pc','qkd_hr_core_guard','qkd_hr_core_queue'):
        put(d,f'{S}/hubexp/{m}'); how='stock export_view on sha-verified signed record files (kit views libs/lef); lef+libs identical to the 11-08 export recorded in the die tree'
        for f in (m+'.lef',m+'_tt.lib',m+'_ff.lib'): assert sh(f'{d}/{f}')==sh(f'{S}/live/{m}/{f}')
    elif m=='qkd_hr_phy_adp':
        put(d,f'{S}/hubexp/{m}'); det(d,m,'det1'); how='stock export_view on signed record files + archived kit views; detail_view re-exported from signed ODB (bf 0)'
    elif m in ('qkd_hr_core_prompt','qkd_hr_ingest_eng'):
        put(d,f'{S}/live/{m}'); det(d,m,'det2'); how='KV-HR-PROVENANCE 11-24 copy of the registered export (provenance sha match); detail_view re-exported from signed ODB (bf 1) = the bytes bound in kvd23_hr_views_1118'
    elif m=='qfd_dv_s8x_vmr':
        put(d,f'{S}/hubexp/{m}'); det(d,m,'det1'); how='stock export_view on signed record dfecc3725a27 + origin/main ft_physical_1106/vmr libs (declared-FT, healthy FF); detail_view re-exported from signed ODB'
    elif m=='sta_cland_w1574_e_s26':
        put(d,f'{S}/hubexp/{m}'); how='stock export_view (with landing_evidence) on signed record ce143ee434f2 files; lef/libs identical to qcviews_1111/views_n4'
    elif m=='dsdv_gunit_l2':
        put(d,f'{S}/g1117'); how='S81 die tree gunit_qualified_restored1117 (11-08 export of the registered signoff; FF corner libs)'
        fs=json.load(open(d+'/provenance.json'))['export']['files_sha256']
        for f,h in fs.items(): assert sh(f'{d}/{f}')==h
    elif m.startswith('qfd_dv_s8_station_tail1'):
        put(d,f'{E}/qwen_compute/{m}/view'); set_ff(d,m,f'{S}/rg/{m}/out_ff.lib','signed-export view FF was nom 25C/0.70V (C-STALE-CHILD-FF-LIB form); regenerated from signed ODB+SPEF with results/ff_lib_regen_1124/regen.tcl; sibling TT clk->out reproduced 0.0000 ps')
        how='signed export view/ (11-16 export) with regenerated FF ETM'
    elif m=='dsdv_bksel_q':
        e=f'{E}/s81/dsdv_bksel_q__fx6_hei3_1116'
        put(d,e,[m+x for x in ('.lef','_tt.lib','_ff.lib','.core.json')]+['gates.json','provenance.json','pins.json','signoff.json'])
        set_ff(d,m,f'{S}/rg/{m}/out_ff.lib','signed-export FF was nom 25C/0.70V; regenerated from signed ODB+SPEF (regen.tcl); sibling TT clk->out reproduced 0.0000 ps')
        how='signed export fx6_hei3_1116 view files with regenerated FF ETM'
    else: raise SystemExit('unhandled '+m)
    for f in (m+'.lef',m+'_tt.lib',m+'_ff.lib','gates.json','provenance.json'): assert os.path.getsize(f'{d}/{f}'),(m,f)
    files={os.path.relpath(os.path.join(r,f),d):sh(os.path.join(r,f)) for r,_,fs in os.walk(d) for f in fs if f!='RECOVERY_QC_PUB_1205.json'}
    json.dump(dict(module=m,lane='QC-PUB',date='2026-12-05',source=how,files_sha256=files),open(f'{d}/RECOVERY_QC_PUB_1205.json','w'),indent=1)
    REC[m]=dict(source=how,files=files)
json.dump(REC,open(S+'/RECOVERY.json','w'),indent=1)
print(len(REC),'providers assembled')
