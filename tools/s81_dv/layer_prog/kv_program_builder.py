#!/usr/bin/env python3
"""Build native SUKV programmes from actual source row/clock bindings.

Input readiness is never inherited from model op starts. This builder selects
actual existing operation IDs, derives local command/commit ages from the
qualified source, and schedules only jobs whose real producer-row receipts are
present. Missing CAP/inter-rank receipts remain named work, not zero dates.

The binding names the actual die SHA, selected u_s_3N parameters, source closure,
clock identity, and seqhost native-command epoch. Ledger dates must explicitly be
relative to that command epoch (native row issue zero); raw receiver/absolute
clock edges cannot be substituted. Each owner requires owner::input_rows;
normalizers additionally require owner::parameters and owner::gain_upload_rows.
Each producer record references a hashed JSON receipt containing identical rows,
writes, source kind and clock/command epoch. Rows carry lo/hi, ready_edge,
release_edge, producer, source_receipt and format; optional producer_job names an
already emitted native output dependency. Writes carry the existing lower_kv
native input-write fields. Gain upload records carry an explicit finite
gain_bank_release_edge through the arithmetic consumer's completion. The
builder retains these dates, derives last-read bounds from selected source,
and fails if a lease cannot cover execution. Programme output always remains
unqualified until the emitted jobs run on the selected physical binding.
"""
from __future__ import annotations
import argparse
from copy import deepcopy
import hashlib
import json
import math
import re
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from dv_layer_compile import Die, ctl_path, VP_SR
from layer_prog.kv_bank_contract import kv_timing, seam_word, t2_relayed_timing

# t2B row of record (S81-KVLEAF-T2-ARCH-R2 row_t2B.json v5d, RTL main d97edba9f3a3).
T2B_V5D=dict(KV_XD="48'h131230006620",KV_KST="64'h2668123621154115",KV_XST="64'h7444441144115532",
    KV_XMRG=1,KV_YBASE=1,KV_CPQ=4,OT_S81_KVLEAF_INPUT_RELAYS=1,OT_S81_KVLEAF_EXIT_RELAYS=1)
# Unit receipt sha -> what that bench run measured.  parameters = exact values the binding must carry.
# what a receipt with relay stages has to name: each of these moves a date or chooses the relay places
RELAY_PARAMETERS={'KV_SEAM','KV_XD','KV_KST','KV_XST','KV_XMRG','KV_YBASE','KV_CPQ'}
UNIT_RECEIPTS={
    '0576658123f753e2dace8e3549bca06ccd11a6155a9d11ca49c44abcd3eff3aa':dict(hard_rq=0,seam=(0,0)),
    '4d169bcd4bc1edb34574ef4a2cd41c14927eae4bfc865438b3567d1bf9513aee':dict(hard_rq=1,seam=(0,0)),
    # t2B v5d at seam 2+2, VLAT 5 (OT_S81SL_VP_SRAMREG), results/token_pass/s81_kv_t2b_seam_1124/unit_vlat5_seam22.json
    'f6e09fa91356742079e552e9ff74e056b8e8f0d43e5f97691629b64e515f707d':dict(hard_rq=2,seam=(2,2),vlat=5,parameters=T2B_V5D),
}
NATIVE_COMMIT_SOURCE={
    'rtl/dsrom_sys/s81_dv/slice/ot_s81sl_vp.sv':'d7073948db44727894d838f37b47056749e07890a2ada02ee6fb0f2bd9dc9b15',
    'physical/asap7_memory_macros_v2/ot_sram_1r1w_512x128_m4_r2c2/ot_sram_1r1w_512x128_m4_r2c2.v':'6f87b48e0860f3645178d2973638322af7867280a6884809be5e2024b2d91828',
}
TRANSPORT_RECEIPT_SHA='b07a81645924fd52a68d4b25e0ff20594b8bc7d8a8a215fd5b05009821bd4199'


def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def selected_groups(schedule):
    groups={}
    for op in schedule['ops']:
        name=op['op'].removeprefix('mtp.')
        kind=('CP' if name=='attn.cmp.pool' else
              'CN' if name.startswith('attn.cmp.norm.') or name=='attn.cmp.row_qdq' else
              'IK' if name.startswith('attn.cmp.k_norm.') or name=='attn.cmp.k_rope_qdq' else
              'KV' if name.startswith('attn.kv_norm.') or name=='attn.kv_rope_qdq' else None)
        if kind:groups.setdefault(kind,[]).append(op)
    result=[]
    for kind,ops in groups.items():
        owner=next((o for o in ops if o['op'].endswith('.sumsq')),ops[0])
        result.append(dict(kind=kind,owner=owner['id'],covers=[o['id'] for o in ops],
                           earliest_model_issue=math.ceil(owner['start'])))
    return sorted(result,key=lambda x:(x['earliest_model_issue'],x['kind']))


def check_unit_profile(selected,parameters):
    """The bound leaf must be the form the receipt measured: a t2 A|B seam cannot use the uncut dates, nor the reverse."""
    if (parameters.get('KV_SEAM_IN',0),parameters.get('KV_SEAM_OUT',0))!=tuple(selected['seam']):
        raise ValueError('bound kv_leaf seam differs from the measured source profile')
    # KV_SEAM moves every date: a word the receipt did not measure stops here, also when the receipt names no parameters.
    if seam_word(parameters.get('KV_SEAM'))!=seam_word(selected.get('parameters',{}).get('KV_SEAM')):
        raise ValueError('bound kv_leaf KV_SEAM differs from the measured source profile')
    if seam_word(parameters.get('KV_SEAM')) and not RELAY_PARAMETERS<=set(selected['parameters']):
        raise ValueError('the receipt of a kv_leaf with relay stages must name '+', '.join(sorted(RELAY_PARAMETERS)))
    for key,value in selected.get('parameters',{}).items():
        if key!='KV_SEAM' and parameters.get(key)!=value:
            raise ValueError('bound kv_leaf parameter differs from the measured source profile '+key)


def unit_timing(selected,unit,vp_sr):
    """Dates of the selected receipt; a seam receipt's own finish_edges must equal them (done = finish_edges - 1)."""
    relay=seam_word(selected.get('parameters',{}).get('KV_SEAM'))
    if relay and tuple(selected['seam'])!=(0,0):
        raise ValueError('relay stages inside the leaf and a t2 A|B seam were never measured together')
    timing=t2_relayed_timing(vp_sr,relay) if relay else kv_timing(*selected['seam'],vp_sr=vp_sr)
    if tuple(selected['seam'])!=(0,0) or relay:
        if selected['vlat']!=4+vp_sr:
            raise ValueError('seam receipt VLAT differs from the selected vp SRAM-register form')
        # The receipt itself must state the form it ran (two forms can give byte-identical results).
        ran={k.removeprefix('D:'):str(v) for k,v in unit['params'].items()}
        want={k:str(v) for k,v in selected.get('parameters',{}).items()}
        want.update(VLAT=str(selected['vlat']),HARD_RQ=str(selected['hard_rq']),
                    SEAM_IN=str(selected['seam'][0]),SEAM_OUT=str(selected['seam'][1]))
        if relay:   # the bench default for no A|B seam is 0; a relay receipt need not name it
            ran={'SEAM_IN':'0','SEAM_OUT':'0',**ran}
        if any(ran.get(k)!=v for k,v in want.items()):
            raise ValueError('seam receipt ran another kv_leaf form')
        kinds={'1':'KV','7':'GK','12':'CN','13':'IK','14':'CP'};seen=set()
        for case in unit['results'].values():
            for line in case['lines']:
                m=re.match(r'SUKV_JOB \S+ kind=(\d+) finish_edges=(\d+) ',line)
                if m:
                    kind=kinds[m.group(1)];seen.add(kind)
                    if int(m.group(2))-1!=timing['done'][kind]:
                        raise ValueError('measured finish edge differs from the compiled date '+line)
        if seen!=set(timing['done']):
            raise ValueError('seam receipt did not measure every SUKV job kind')
    return timing


def kv_downrelay(die,binding,leaf_routes=None):
    """stages from the router to the KV leaf (leaf 0 of u_s_3N): the slice source's DL, or the bound plan's own lane depth.  A bound die
    without its leaf routes stops: DL is then only the default of the source"""
    if leaf_routes is not None:
        from layer_prog import leaf_transport as LT
        if leaf_routes.get('source_top_sha256')!=binding.get('bound_top_sha256') or not binding.get('bound_top_sha256'):
            raise ValueError('leaf routes and KV binding name different bound tops')
        return LT.slices(leaf_routes)['u_s_3N']['dn'][0]
    if binding.get('bound_top_sha256') or getattr(die,'die_source',{}).get('bound_rtl'):
        raise ValueError('a KV programme for a bound plan needs its leaf routes')
    return binding['parameters']['DL']


def derive_profile(die,binding,transport_receipt,unit_receipt,leaf_routes=None):
    if binding['die_v_sha256']!=die.die_sha:
        raise ValueError('native producer binding differs from actual die.v')
    if binding.get('status')!='PASS' or binding.get('instance')!='u_s_3N':
        raise ValueError('actual selected KV slice binding PASS required')
    if sha(transport_receipt)!=TRANSPORT_RECEIPT_SHA or sha(unit_receipt) not in UNIT_RECEIPTS:
        raise ValueError('selected XRT/SUKV timing receipts differ; use a measured source profile')
    selected=UNIT_RECEIPTS[sha(unit_receipt)];hard_rq=selected['hard_rq']
    check_unit_profile(selected,binding['parameters'])
    if binding['parameters'].get('HARD_RQ',0)!=hard_rq:
        raise ValueError('selected HARD_RQ differs from exact measured source profile')
    source=Path(binding['source_root'])
    for name,digest in binding['source_hashes'].items():
        if sha(source/name)!=digest:raise ValueError('bound RTL source changed '+name)
    for name,digest in NATIVE_COMMIT_SOURCE.items():
        if binding['source_hashes'].get(name)!=digest:
            raise ValueError('native VP/SRAM commit source differs '+name)
    unit=json.loads(Path(unit_receipt).read_text())
    if unit.get('status')!='PASS':raise ValueError('qualified SUKV source receipt must pass')
    for name,digest in unit['source_sha256'].items():
        if '/test/' in name or name.startswith('tools/'):continue
        if binding['source_hashes'].get(name)!=digest:
            raise ValueError('SUKV measured source does not match selected component '+name)
    transport=json.loads(Path(transport_receipt).read_text())
    for name,rec in transport['source_pins'].items():
        if binding['source_hashes'].get(name)!=rec['sha256']:
            raise ValueError('XRT transport source does not match selected component '+name)
    if binding['parameters'].get('KV_ENABLE')!=1 or binding['parameters'].get('KV_CNIK')!=1 or binding['parameters'].get('KV_CP')!=1:
        raise ValueError('selected bank must really enable KV/CNIK/CP')
    dl=kv_downrelay(die,binding,leaf_routes)
    if type(dl) is not int or dl<0:raise ValueError('actual downrelay depth required')
    cp=ctl_path(die,'u_s_3N')
    # ctl_path events include RSTOP2. Qualified XRT raw CTL pin->c_v is5;
    # then DL relay, VP pin sample1, SU forward1, KV pin sample1.
    # J6: vp SR (OT_S81SL_VP_SRAMREG) moves the SU forward one edge (xtier_land.vp_sr_edges)
    offset=cp['edges']-2+transport['component_edges']['CTL_pin_to_c_v']+dl+3+VP_SR
    timing=unit_timing(selected,unit,VP_SR)
    return dict(capture_offset=offset,leaf_downrelay=dl,ctl_path=cp,hard_rq=hard_rq,
        source_receipt=str(unit_receipt),source_receipt_sha256=sha(unit_receipt),
        native_commit_source_sha256=NATIVE_COMMIT_SOURCE,
        transport_receipt_sha256=sha(transport_receipt),adapter_done=timing['done'],
        seam_in=timing['seam_in'],seam_out=timing['seam_out'],vp_sr=timing['vp_sr'],relay=timing.get('relay',0),
        **{k:timing[k] for k in ('first_native_write','last_read_completion_bound',
                                 'native_write_commit_after_done','native_read_ready_after_done')},
        convention='sampled posedges; finish_edges in SUKV bench counts first capture, so done_age=finish_edges-1',
        derivation=['capture_offset=ctl_path.edges-RSTOP2+XRT5+DL+VP/KV3+VP_SR',
          'norm drain1024: first x_wv after capture+1028, VP captures+1029, SRAM commits+1030',
          'CP64 outputs at period4: first x_wv=done-1-4*63; native commit adds2',
          'last x_wv=done-1; VP captures at done; read-before-write SRAM commits done+1, new read at done+2',
          'last input receipt bounds: reads74/66 or issue-calendar372, plus selected VLAT4 and2 registered edges',
          't2 A|B seam: kv_bank_contract.kv_timing (fixed-drain jobs + in + out, CP + 2 (in + out)); A pins are the boundary'])


def build(die,schedule,binding,ledger,transport_receipt,unit_receipt,leaf_routes=None):
    profile=derive_profile(die,binding,transport_receipt,unit_receipt,leaf_routes)
    DONE=profile['adapter_done'];readable=profile['native_read_ready_after_done']
    groups=selected_groups(schedule)
    if ledger.get('die_v_sha256')!=die.die_sha or ledger.get('clock_epoch_identity')!=binding['clock_epoch_identity']:
        raise ValueError('producer row dates belong to a different die or clock epoch')
    if ledger.get('edge_convention')!='native_command_epoch_relative_sampled_edges':
        raise ValueError('producer row dates must explicitly use native command epoch relative sampled edges')
    if ledger.get('native_command_epoch_seq_edge')!=binding.get('native_command_epoch_seq_edge') or type(binding.get('native_command_epoch_seq_edge')) is not int:
        raise ValueError('explicit selected seqhost command epoch required; do not cast absolute clock dates')
    jobs=[];missing=[];port_free=0
    for group in groups:
        kind=group['kind'];owner=group['owner']
        # These records come from actual CAP/carriage/parameter producers, not
        # reference tensor outputs or a model reservation. The builder never
        # supplies missing row ready/consumer release dates.
        wanted=[owner+'::input_rows']
        if kind!='CP':wanted+=[owner+'::gain_upload_rows',owner+'::parameters']
        absent=[key for key in wanted if key not in ledger['producers'] or ledger['producers'][key].get('status')!='PASS']
        if absent:
            missing.append(dict(owner=owner,kind=kind,missing_producer_receipts=absent,
                required_native_rows=([[0,511]] if kind=='CP' else [[672,819]]),
                source_requirement='Actual selected die/epoch CAP or native carriage commits, parameter/gain uploads and finite row leases',
                inter_rank_requirement='All four ranks each carry 128 values before a D512 operand is claimed'));continue
        records={key:deepcopy(ledger['producers'][key]) for key in wanted}
        for key,record in records.items():
            if record.get('status')!='PASS' or record.get('producer_kind') in ('fixture_output','prospective_capture_map'):
                raise ValueError('actual source producer receipt required '+key)
            receipt=Path(ledger['receipt_root'])/record['receipt_path']
            if sha(receipt)!=record['receipt_sha256']:raise ValueError('producer receipt changed '+key)
            recorded=json.loads(receipt.read_text())
            for field in ('rows','writes','clock_epoch_identity','producer_kind','status','gain_bank_release_edge','edge_convention','native_command_epoch_seq_edge'):
                if record.get(field)!=recorded.get(field):
                    raise ValueError('producer ledger differs from hashed source receipt '+key+' '+field)
            if record.get('edge_convention')!=ledger['edge_convention'] or record.get('native_command_epoch_seq_edge')!=ledger['native_command_epoch_seq_edge']:
                raise ValueError('source producer rows use a different native command epoch '+key)
            if record.get('clock_epoch_identity')!=binding['clock_epoch_identity']:
                raise ValueError('producer row dates cannot be cast between clock epochs '+key)
        gain_set=3 if kind=='CN' else 0
        capture_offset=profile['capture_offset']
        def append_job(k,rows,covers,earliest,extra):
            nonlocal port_free
            if not rows:raise ValueError('empty actual producer row set '+owner+' '+k)
            ready=max(r['ready_edge'] for r in rows)
            issue=max(earliest,ready+1-capture_offset,port_free-capture_offset,0)
            capture=issue+capture_offset;done=capture+DONE[k]
            lastread=capture+profile['last_read_completion_bound'][k]
            for row in rows:
                if type(row['ready_edge']) is not int or row['ready_edge']>=capture:
                    raise ValueError('actual producer row is not ready '+owner)
                row['last_read_edge']=lastread
                if row['release_edge']<lastread+1:
                    raise ValueError('actual producer lifetime ends before final input read '+owner)
            for write in extra.get('writes',[]):
                if type(write['commit_edge']) is not int or write['commit_edge']>=capture:
                    raise ValueError('actual input write has not committed before capture '+owner)
            job=dict(id=owner+'::'+k,kind=k,covers=covers,owner=owner,issue=issue,
                context=ledger['context'],capture_offset=capture_offset,leaf_downrelay=profile['leaf_downrelay'],
                done_age=DONE[k],release_edge=done+readable,source_receipt=str(unit_receipt),
                residency=rows,gain_set=gain_set,jid=ledger['job_ids'][owner],drain_age=1024,**extra)
            if k!='GK':
                job.update(output_ready_edge=done+readable,
                    first_output_write_edge=capture+profile['first_native_write'][k])
            port_free=done+1;jobs.append(job);return job
        gain=None
        if kind!='CP':
            # Upload each physical consumer's actual gain payload. KV and IK
            # both use bank0 but have different weights; do not cache by bank#.
            g=records[owner+'::gain_upload_rows']
            gain=append_job('GK',g['rows'],[],max(0,group['earliest_model_issue']-DONE['GK']),
                            dict(parameter_base=528,operand_base=896,writes=g.get('writes',[])))
        rows=records[owner+'::input_rows']['rows']
        if kind!='CP':rows+=records[owner+'::parameters']['rows']
        extra=(dict(slot0_base=0,slot1_base=256,output_base=692) if kind=='CP' else
               dict(parameter_base=672,operand_base=692,
                    gain_residency=dict(gain_set=gain_set,
                       ready_edge=gain['issue']+capture_offset+DONE['GK'],
                       release_edge=records[owner+'::gain_upload_rows']['gain_bank_release_edge'],
                       source_receipt=str(unit_receipt))))
        writes=[]
        for key,rec in records.items():
            if not key.endswith('::gain_upload_rows'):writes+=rec.get('writes',[])
        extra['writes']=writes
        arithmetic=append_job(kind,rows,group['covers'],group['earliest_model_issue'],extra)
        if gain and extra['gain_residency']['release_edge']<arithmetic['issue']+capture_offset+DONE[kind]:
            raise ValueError('actual gain bank lease expires before consumer completion '+owner)
    program=dict(schema='opentallas.s81.kv_program.v1',die_v_sha256=die.die_sha,
        source_binding=binding,source_timing_derivation=profile,jobs=jobs,
        edge_convention=ledger['edge_convention'],native_command_epoch_seq_edge=binding['native_command_epoch_seq_edge'],
        missing=missing,selected_model_operations=groups,
        status='SOURCE_PROGRAMME' if not missing else 'PARTIAL',
        calendar_qualified=False,production_enabled=False,
        next='Bind actual native CAP/carriage row receipts and current source clock/landing dates; run emitted native jobs')
    if (profile['seam_in'],profile['seam_out'],profile['vp_sr'],profile.get('relay',0))!=(0,0,0,0):
        program['kv_seam']={'in':profile['seam_in'],'out':profile['seam_out'],'vp_sr':profile['vp_sr'],
                            **({'relay':profile['relay']} if profile.get('relay') else {})}
    if jobs:
        from layer_prog.lower_kv import validate
        validate(program,schedule)
    return program


def relative_constraints(schedule,ledger):
    """Keep measured component readiness useful without inventing a die epoch."""
    if ledger.get('schema')!='opentallas.s81.native_producer_ledger.v1' or not ledger.get('source_relative_only'):
        raise ValueError('actual source-relative producer ledger required')
    if ledger.get('edge_convention')!='replay_native_command_epoch_relative_sampled_edges' or ledger.get('physical_projection_applied'):
        raise ValueError('component observations must retain their separate replay edge domain')
    groups=[]
    for group in selected_groups(schedule):
        kind=group['kind'];owner=group['owner']
        required=set(range(512)) if kind=='CP' else set(range(692,820))
        available=[r for r in ledger.get('row_availability',[]) if r.get('intended_consumer_owner')==owner
                   and r['row'] in required and r.get('known_mask')==15 and r.get('ready_edge') is not None]
        rows={r['row'] for r in available};missing=sorted(required-rows)
        gain=ledger.get('producers',{}).get(owner+'::gain_upload_rows') if kind!='CP' else None
        groups.append(dict(group,observed_input_rows=available,missing_input_rows=missing,
            observed_input_values=4*len(rows),missing_input_values=4*len(missing),
            complete_input_ready_edge=max((r['ready_edge'] for r in available),default=None) if not missing else None,
            source_gain_record=gain,arithmetic_dispatch_admitted=False,
            required_next=['Complete actual native operand and parameter commits',
                           'Matched finite row and gain leases for the actual arithmetic consumer',
                           'Explicit selected die clock/route projection into the native issuer epoch']))
    return dict(schema='opentallas.s81.kv_relative_constraints.v1',status='PARTIAL',
        run_id=ledger['run_id'],event_stream_sha256=ledger.get('event_stream_sha256'),
        edge_convention=ledger['edge_convention'],native_clock_domain=ledger['native_clock_domain'],
        physical_epoch_mapping=ledger.get('physical_epoch_mapping'),physical_projection_applied=False,
        native_command_epoch_seq_edge=None,source_sha256=ledger['source_sha256'],
        observed_native_commands=ledger.get('native_commands',[]),groups=groups,
        ranks_observed=ledger.get('ranks_observed',[]),required_ranks_for_D512=[0,1,2,3],
        calendar_qualified=False,production_enabled=False,jobs=[],
        next='Use measured relative source events; keep missing operands, consumer leases and physical clock origin explicit')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--tree',type=Path)
    p.add_argument('--schedule',type=Path,required=True)
    p.add_argument('--binding',type=Path)
    p.add_argument('--producer-ledger',type=Path,required=True)
    p.add_argument('--transport-receipt',type=Path)
    p.add_argument('--unit-receipt',type=Path)
    p.add_argument('--source-relative-only',action='store_true',help='emit actual partial producer constraints with no physical epoch or native jobs')
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    if a.out.exists():raise ValueError('preserve prior programme; choose fresh output')
    if a.source_relative_only:
        result=relative_constraints(json.loads(a.schedule.read_text()),json.loads(a.producer_ledger.read_text()))
        a.out.write_text(json.dumps(result,indent=2)+'\n')
        print('PARTIAL source-relative constraints;',sum(g['observed_input_values'] for g in result['groups']),'observed input values; no physical epoch or full command admission')
        return 2
    if any(x is None for x in (a.tree,a.binding,a.transport_receipt,a.unit_receipt)):
        p.error('full programme emission requires --tree, --binding, --transport-receipt and --unit-receipt')
    result=build(Die(a.tree),json.loads(a.schedule.read_text()),json.loads(a.binding.read_text()),
                 json.loads(a.producer_ledger.read_text()),a.transport_receipt,a.unit_receipt)
    a.out.write_text(json.dumps(result,indent=2)+'\n')
    print(result['status'],len(result['jobs']),'actual native jobs;',len(result['missing']),'missing producer groups')
    return 0 if not result['missing'] else 2


if __name__=='__main__':sys.exit(main())
