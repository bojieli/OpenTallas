# bftile_record.py KITDIR PLAN GENENV [FORMTAG] (TILES2-BFT 12-06; plan/mkrecord.py of the h9_r2 BFTILE, parameterised): write the truthful tile-spec provenance record into the generated kit, copy the lane checker + its tests beside it
import json,hashlib,sys,shutil,re,base64,subprocess
B='/srv/opentallas-scratch2/claude/TILES2/bft'; K=sys.argv[1]; PLAN=sys.argv[2]; GENENV=sys.argv[3]; FORM=sys.argv[4] if len(sys.argv)>4 else 'BFTILE form'
sys.path.insert(0,B+'/lanecheck'); import env_provenance as EP
h=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
ref='/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/485bc8164f/items/col_h9_r2__t1__clce45cab5__pvfd79e8b6/gen/col_h9_r2__t1__clce45cab5__pvfd79e8b6/kit_env_provenance.json'; w=json.load(open(ref))
import shutil as _s
if not __import__('os').path.exists(B+'/asbuilt/config.mk'): _s.copy(w['kit']+'/config.mk',B+'/asbuilt/config.mk')
env={}
for l in open(GENENV):
    m=re.match(r"export (OT_\w+)='(.*)'$",l.strip())
    if m: env[m[1]]=m[2]
diff={k:dict(wave=w['env'].get(k),tile=env.get(k)) for k in set(w['env'])|set(env) if w['env'].get(k)!=env.get(k)}
assert set(diff)=={'OT_SIGNED_VIEW_SHA'},diff
diff['OT_SIGNED_VIEW_SHA']['reason']=('points at the tile table plan/signed_view_sha_tile.json = the wave table unchanged (its cfg7_seq_bfp signed lib is the lib the tile binds, checked) '
  'plus lef/tt/ff sha of every bound tile view (full-OBS LEFs derived from the signed views; two-register station libs from main 0f48fb73652)')
gen_args=['--hold-ff-margin','0','--max-wire-um','100','--trial']
shutil.copy('/srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/plan/signed_view_sha_tile.json',K+'/signed_view_sha_tile.json')
views={f.name:h(f) for f in __import__('pathlib').Path(K+'/macros').iterdir()}
json.dump(views,open(K+'/tile_view_sha.json','w'),indent=1)
bay='column-type plan row not on the tile: that stage logic / seating is already as-built RTL or the floorplan here'
cfg={'OT_PREGRT_HOLD_PORTS':'face hold is the receiving tile job (coordinator ruling): input ports stay in the pre-GRT FF hold build (stock option); pre_cts.tcl also marks the 1242 seam nets dont_touch (bftile-x/posthook.py)',
 'OT_TAP_PITCH_UM':'tile clock tap plan (DIECOMP INPUT-SCHEMA v1.3): soft taps on a 405-um grid',
 'OT_TAP_TARGET_PS':'tile tap plan: one insertion target T=250 ps at all sinks (die common latency; every core insertion >= T)',
 'OT_VCLK_TT':'virtual IO clock follows T','OT_VCLK_FF':'virtual IO clock follows T',
 'OT_HOLD_OUT_MIN':'generated for private tile ports (output min delay = tap window); no die lane contract on this kit',
 'OT_KEEP_WIRES':'subset: kept-register classes absent from the tile netlist','OT_SIGNOFF_SDC_SHA':'the tile SDC',
 'OT_RELAY_POLY_FILE':bay,'OT_RELAY_FALLBACK_MAX_FRAC':bay,'OT_RESET_CHAIN_SPREAD':bay,'OT_STAGEBAL':bay,'OT_STAGEBAL_AUTO':bay,'OT_STAGEBAL_PS_PER_UM':bay}
rec=dict(source='tile-spec',die='s81',item='ot_s81_bftile__t1',lane='TILES2-BFT',
  note='HAND-COMPOSED TILE KIT (%s): no die bind, not a wave item. RTL emitted by bftile_wrap.py from the bftile_cut.py cut of the as-built region netlist (zero-lag equivalence proof work/proof_kit_1); plan = bftile_plan.py of the h9_r2 BFTILE mini plan'%FORM,
  reference=dict(file=ref,sha256=h(ref),kit=w.get('item')),wave_env=w['env'],env=env,plan_derived=['OT_SIGNED_VIEW_SHA'],differences=diff,
  wave_gen_args=w['gen_args'],gen_args=gen_args,
  gen_args_why='--clock-landing dropped: no landing monitor in the tile (clock = per-tile tap plan: 2 soft + 21 core taps from plan clock.taps); --trial added: private trial kit; (--rtl-root/--kit-rtl name the lane tree and hand-composed filelist)',
  config_diff=cfg,view_sha_file='tile_view_sha.json',plan=PLAN,plan_sha256=h(PLAN),
  flow_tag=env.get('OT_FLOW_TAG',''),ab=None,tile_posthook='bftile_posthook.py: seam nets dont_touch in pre_cts.tcl; export OT_PREGRT_HOLD_PORTS = 1',tool_commit='71f2434cdf4fcf118953a967861a03f66959c6c4')
def exports(p,top):
    o={}
    for l in open(p):
        mm=re.match(r'\s*(?:override\s+)?export\s+([A-Z][A-Z0-9_]*)\s*(\?=|:=|\+=|=)\s*(.*?)\s*$',l)
        if mm and not mm[1].startswith('OT_'): o.setdefault(mm[1],[]).append(mm[3].replace(top,'T').replace(w['item'],'T'))
    return o
a=exports(B+'/asbuilt/config.mk',w['item']); b=exports(K+'/config.mk','ot_s81_bftile__t1')
rec['non_ot_config_diff']={k:dict(wave=' '.join(a.get(k,[]))[:200],tile=' '.join(b.get(k,[]))[:200]) for k in sorted(set(a)|set(b)) if a.get(k)!=b.get(k)}
print('non-OT config differences:',sorted(rec['non_ot_config_diff']))
EP.write(K,rec)
shutil.copy(B+'/lanecheck/env_provenance.py',K+'/env_provenance.py')
shutil.copy(B+'/lanecheck/test_env_provenance_tile.py',K+'/test_env_provenance_tile.py')
r=subprocess.run([sys.executable,'-I',K+'/env_provenance.py','check',K],capture_output=True,text=True); print(r.stdout,r.returncode)
