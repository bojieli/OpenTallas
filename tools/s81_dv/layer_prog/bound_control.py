"""Compose source-qualified atomic control stages with current per-bit bound routes.

No bind9 tree, historical link table, seqhost latency or ring latency is read.
The origin is an actual seqhost output-register edge. Issuing-calendar timing and
leaf-store readiness remain separate until their local receipts are supplied.
"""
from __future__ import annotations
import copy
import hashlib
import json
import os
from pathlib import Path
import re

CTL_BITS=207  # valid + kind/hops/source + 186-bit CTL payload at bit21


class BoundControl:
    def __init__(self, die, timing, source_root, asbuilt_manifest=None):
        self.die=die
        self.timing=json.loads(Path(timing).read_text()) if not isinstance(timing,dict) else timing
        if self.timing.get('schema')!='opentallas.s81.bound_control_local.v1' or self.timing.get('verdict')!='PASS':
            raise ValueError('native control needs measured current local-stage receipts')
        self.source_root=Path(source_root)
        for name,wanted in self.timing['source_sha256'].items():
            if Path(name).is_absolute() or '..' in Path(name).parts:
                raise ValueError('local-stage source paths must be repo-relative')
            path=self.source_root/name
            if hashlib.sha256(path.read_bytes()).hexdigest()!=wanted:
                raise ValueError('local-stage source changed: '+name)
        from layer_prog.slice_source import manifest_selection
        manifest=asbuilt_manifest or os.environ.get('OT_S81_SELECTED_ASBUILT_MANIFEST')
        if not manifest:
            raise ValueError('native control needs an explicit current as-built source manifest')
        self.selection=manifest_selection(self.source_root,manifest)
        self.cache={}

    def atomic(self, sl, suffix):
        hits=[n for n in self.die.units if n.startswith(sl+'.') and n.endswith('.'+suffix)]
        if len(hits)!=1:
            raise ValueError(f'{sl}: need one exact retained atomic {suffix}, found {hits}')
        return hits[0]

    def transport(self, source, sport, target, tport, source_bits=None, target_bits=None):
        sp=self.die.units[source]['ports'][sport];tp=self.die.units[target]['ports'][tport]
        si=list(range(len(sp['bits']))) if source_bits is None else list(source_bits)
        ti=list(range(len(tp['bits']))) if target_bits is None else list(target_bits)
        if len(si)!=len(ti) or not si or len(set(si))!=len(si) or len(set(ti))!=len(ti):
            raise ValueError('native transport needs explicit nonempty one-to-one bit views')
        if any(type(i) is not int or i<0 or i>=len(sp['bits']) for i in si) or any(type(i) is not int or i<0 or i>=len(tp['bits']) for i in ti):
            raise ValueError('native transport bit view outside current port')
        key=(source,sport,target,tport,tuple(si),tuple(ti))
        if key not in self.cache:
            # Query views retain exact source graph net IDs. They do not create
            # RTL ports, aliases, nets or transport; BoundDie proves each bit.
            view=copy.copy(self.die)
            view.units=dict(self.die.units)
            sn,tn='@native_source_view','@native_target_view'
            view.units[sn]=dict(ports={'p':dict(dir=sp['dir'],bits=[sp['bits'][i] for i in si])})
            view.units[tn]=dict(ports={'p':dict(dir=tp['dir'],bits=[tp['bits'][i] for i in ti])})
            r=view.route(sn,'p',tn,'p')
            self.die.sinks=view.sinks
            self.cache[key]=dict(r,source=source,source_port=sport,target=target,target_port=tport,
                                 source_bits=si,target_bits=ti)
        return self.cache[key]

    def group(self, label, requests):
        routes=[self.transport(*r) for r in requests]
        ages={r['age_edges'] for r in routes}
        if len(ages)!=1:
            raise ValueError(label+' control/payload bound ages disagree: '+str(sorted(ages)))
        return dict(kind='transport',label=label,edges=ages.pop(),routes=routes)

    @staticmethod
    def _integer(value):
        if type(value) is int:return value
        text=str(value).replace('_','').strip()
        if re.fullmatch(r'-?\d+',text):return int(text)
        m=re.fullmatch(r"(?:\d+)?'[sS]?([bBoOdDhH])([0-9a-fA-F]+)",text)
        if m:return int(m[2],{'b':2,'o':8,'d':10,'h':16}[m[1].lower()])
        raise ValueError('unsupported measured parameter constant '+text)

    def local(self, unit, transition):
        master=self.die.units[unit]['master']
        entry=self.timing['masters'].get(master)
        if not entry or transition not in entry['edges']:
            raise ValueError('unmeasured local control stage '+master+'.'+transition)
        # Every accepted wrapper has its own source hash in the receipt, plus
        # the measured underlying atomic ring/XRT source. No master-name alias.
        import bind_elab
        chosen,ambiguous=bind_elab.pick(self.selection[2],master,self.selection[3])
        expected=self.source_root/entry['source_path']
        if ambiguous or not chosen or Path(chosen).resolve()!=expected.resolve():
            raise ValueError('local timing is not for current preferred source: '+master)
        actual_defines=set(self.selection[1].get('defines',[]))
        if 'defines' in entry:
            scope=set(entry.get('define_scope',actual_defines|set(entry['defines'])))
            if actual_defines&scope!=set(entry['defines'])&scope:
                raise ValueError('local measured define set changed: '+master)
        body=bind_elab.module_body(expected,master)
        actual_params=self.die.units[unit].get('params',{})
        for name,wanted in entry.get('params',{}).items():
            value=actual_params.get(name)
            if value is None:
                # An omitted source parameter uses its declared literal default,
                # or this exact selected wrapper bakes the measured literal.
                default=re.search(r'\b'+re.escape(name)+r'\s*=\s*([^,)\n]+)',body)
                baked=re.findall(r'\.'+re.escape(name)+r'\(\s*([^()]+)\)',body)
                choices=[default[1]] if default else baked
                if len(choices)!=1:
                    raise ValueError('measured parameter has no unique current value: '+master+'.'+name)
                value=choices[0]
            if self._integer(value)!=self._integer(wanted):
                raise ValueError('local measured parameter changed: '+master+'.'+name)
        for name,wanted in entry.get('straps',{}).items():
            if self.die.strap(unit,name)!=self._integer(wanted):
                raise ValueError('local measured source strap changed: '+unit+'.'+name)
        if entry['source_path'] not in self.timing['source_sha256']:
            raise ValueError('local wrapper source missing from receipt: '+master)
        return dict(kind='local',unit=unit,master=master,transition=transition,edges=entry['edges'][transition])

    def delivery(self, sl, port):
        xg,xr=self.atomic(sl,'u_xg'),self.atomic(sl,'u_xr')
        if port=='vi': valid,data='dl_vv','dl_vb'
        elif port=='ri_e': valid,data='dl_wv','dl_w'
        elif port=='ri_w': valid,data='dl_ev','dl_e'
        else:raise ValueError('unsupported actual ring control input '+port)
        # XRT drops the redundant bit0 and unused high fields at its physical
        # input. Retain every live CTL field and its separate valid exactly.
        bus=self.group(sl+' '+port+' delivery',[(xg,valid,xr,valid),
             (xg,data,xr,data,range(1,CTL_BITS),range(CTL_BITS-1))])
        return [self.local(xg,port+'_to_delivery'),bus]

    def path(self, sl):
        slices=self.die.slices()
        if sl not in slices:raise ValueError('native target is not a current source slice: '+sl)
        sid=slices[sl]['sid'];tier='N' if sid&1 else 'S';col=sid//2
        by_sid={v['sid']:n for n,v in slices.items()}
        entry=by_sid[8+(sid&1)];xg=self.atomic(entry,'u_xg');xr=self.atomic(entry,'u_xr')
        parts=[]
        if tier=='N':
            parts.append(self.group('seqhost north egress', [('u_seqhost','vo_n',xg,'vi',range(CTL_BITS),range(CTL_BITS))]))
        else:
            parts.append(self.group('seqhost to bk selector', [('u_seqhost','vo_s','u_bk_sel','vi_n',range(CTL_BITS),range(CTL_BITS))]))
            parts.append(self.local('u_bk_sel','vi_n_to_vo_s'))
            parts.append(self.group('bk selector south egress', [('u_bk_sel','vo_s',xg,'vi',range(CTL_BITS),range(CTL_BITS))]))
        if col==4:
            parts+=self.delivery(entry,'vi');return self._result(sl,'vi',parts)
        # Only the V entry reinjects through XRT. Intermediate stops forward
        # the existing line packet; they do not reinject it a second time.
        parts+=self.delivery(entry,'vi')
        parts.append(self.local(xr,'dl_ctl_to_ci'))
        parts.append(self.group(entry+' ci injection',[(xr,'ci_dir',xg,'ci_dir'),
            (xr,'ci_b',xg,'ci_b',range(CTL_BITS),range(CTL_BITS))]))
        parts.append(self.local(xg,'ci_to_line'))
        direction=-1 if col<4 else 1;c=4;current=entry
        while c!=col:
            nxt=c+direction;other=by_sid[2*nxt+(sid&1)]
            src=self.atomic(current,'u_xg');dst=self.atomic(other,'u_xg')
            out_port,in_port=('ro_w','ri_e') if direction<0 else ('ro_e','ri_w')
            parts.append(self.group(current+' to '+other,[(src,out_port,dst,in_port,range(CTL_BITS),range(CTL_BITS))]))
            c=nxt;current=other
            if c==col:parts+=self.delivery(other,in_port)
            else:parts.append(self.local(dst,in_port+'_to_line'))
        return self._result(sl,in_port,parts)

    def _result(self,sl,port,parts):
        edge=0
        for p in parts:
            edge+=p['edges'];p['after_edge']=edge
        xr=self.atomic(sl,'u_xr')
        command=self.local(xr,'dl_ctl_to_command')
        return dict(slice=sl,entry_port=port,origin='actual u_seqhost vo output-register edge0',
                    xr_input_edge=edge,xr_command_pin_edge=edge+command['edges'],parts=parts,
                    command_stage=command,die_sha256=self.die.die_sha,
                    scope='current CTL transport to atomic XRT command pins; seqhost calendar and leaf-write readiness separate')


def xr_deskew(die, sl):
    hits=[n for n in die.units if n.startswith(sl+'.') and n.endswith('.u_xr')]
    if len(hits)!=1:raise ValueError('one exact current XR source required for deskew: '+sl)
    params=die.units[hits[0]].get('params',{})
    if 'PDSK' not in params:raise ValueError('current XR evaluated deskew parameter absent: '+sl)
    value=BoundControl._integer(params['PDSK'])
    return [(value>>(3*k))&7 for k in range(5)]


def _leaf_route_table(die, leaf_routes):
    """(per-slice dn/up/pdsk table from an emitted_leaf_routes report, or None); the report must be this die's view."""
    if leaf_routes is None:
        return None
    from layer_prog import leaf_transport as LT
    table=LT.slices(leaf_routes)
    if set(table)!=set(die.slices()):
        raise ValueError('leaf route report does not cover the actual source slices')
    if leaf_routes.get('source_top_sha256')!=die.die_sha:
        raise ValueError('leaf route report belongs to a different emitted top')
    for sl,s in table.items():
        if die.slices()[sl]['sid']!=s['sid']:
            raise ValueError('leaf route report SID differs from source: '+sl)
    LT.with_inner(table,{sl:die.slices()[sl].get('params','')for sl in table})
    return table


def retime_norm(entry, die, deskew_by_slice=None, leaf_routes=None):
    """Proposed reorder of NORMR slots.  Default: PDSK-only consecutive slots; GO dates and source span stay unchanged.
    leaf_routes (an emitted_leaf_routes report): issue offsets per leaf_transport.norm_issue (dn + up + pdsk from the
    bound routes, so the partials align at the XR input), slices first-fit packed on each command engine, and each
    XFIN_GO moved to >= 8 edges after that slice's last NORMR where the wider NORMR span requires it."""
    from dv_layer_compile import pack_row
    result=copy.deepcopy(entry)
    route_table=_leaf_route_table(die,leaf_routes)
    commands=result['commands'];original={c['template']:c['issue'] for c in commands}
    slices=die.slices();by_tier={0:[],1:[]};occupied={0:set(),1:set()}
    if deskew_by_slice is not None and set(deskew_by_slice)!=set(slices):raise ValueError('explicit selected PDSK table must cover actual source slices')
    for sl,info in slices.items():by_tier[info['sid']&1].append((info['sid'],sl))
    for tier,units in by_tier.items():
        ordered=sorted(units)
        group=[c for c in commands if c['slice'] in {sl for _,sl in ordered}]
        norms=[c for c in group if c['kind']=='NORMR']
        gos=[c for c in group if c['kind']=='XFIN_GO']
        if len(norms)!=40 or len(gos)!=8 or len(group)!=48:
            raise ValueError('native retime requires exactly40 NORMR+8 GO commands per tier')
        slots=sorted(c['issue'] for c in norms)
        if slots!=list(range(slots[0],slots[0]+40)):
            raise ValueError('native NORMR source slots are not the expected contiguous40-slot window')
        for ordinal,(_,sl) in enumerate(ordered):
            local=[c for c in norms if c['slice']==sl]
            if sorted(c['leaf'] for c in local)!=list(range(5)):
                raise ValueError('native norm needs all five distinct leaf commands: '+sl)
            if route_table is not None:
                from layer_prog import leaf_transport as LT
                offsets,clash=LT.norm_issue(route_table[sl])
                if clash:
                    raise ValueError(f'no legal NORMR issue on {sl}: leaves {clash} tie on dn+up+pdsk (needs one +1 lane stage plan item)')
                base=slots[0]
                while {base+o for o in offsets}&occupied[tier]:
                    base+=1
                for c in local:c['issue']=base+offsets[c['leaf']]
                occupied[tier].update(base+o for o in offsets)
                continue
            depths=(deskew_by_slice[sl]if deskew_by_slice is not None else xr_deskew(die,sl))
            if len(depths)!=5 or any(type(d)is not int or not 0<=d<8 for d in depths):raise ValueError('selected PDSK needs five literal3bit depths')
            offsets=[max(depths)-d for d in depths]
            if sorted(offsets)!=list(range(5)):
                raise ValueError('current deskew cannot accept five distinct consecutive command slots: '+sl)
            for c in local:c['issue']=slots[0]+5*ordinal+offsets[c['leaf']]
            go=next(c for c in gos if c['slice']==sl)
            if go['issue']-max(c['issue'] for c in local)<8:
                raise ValueError('proposed retime shortens inherited GO separation below8: '+sl)
        if route_table is not None:                 # GO moves after this slice's NORMRs, one free engine edge each
            for _,sl in ordered:
                go=next(c for c in gos if c['slice']==sl)
                edge=max(go['issue'],max(c['issue'] for c in norms if c['slice']==sl)+8)
                while edge in occupied[tier]:
                    edge+=1
                go['issue']=edge
                occupied[tier].add(edge)
        if len({c['issue'] for c in group})!=48:
            raise ValueError('native source command collision')
    changed={c['template']:c['issue']-original[c['template']] for c in commands}
    for row in result['rows']:
        delta=changed[row['tix']]
        row['issue']+=delta;row['done']+=delta
        row['row76']=f"{pack_row(row['done'],row['issue'],row['eng'],row['arg']):019x}"
    result['rows'].sort(key=lambda r:(r['issue'],r['eng']))
    if len({(r['issue'],r['eng']) for r in result['rows']})!=len(result['rows']):
        raise ValueError('native encoded engine row collision')
    holds=['actual GO/start/first-partial contract','leaf-store residency',
           'global NX/rstd/XQ calendar and retirement']
    if route_table is None:
        retime=dict(normr_order='five consecutive commands per actual source SID',
                    go_dates='unchanged from inherited unqualified prototype',
                    source_span_added_cycles=0,min_go_after_last_normr_edges=8,
                    arithmetic_and_payloads_changed=False,holds=holds)
    else:
        retime=dict(normr_order='per-leaf issue = slice base + leaf_transport.norm_issue(dn + up + pdsk); slice bases first-fit per command engine',
                    go_dates='>= 8 edges after the slice\'s last NORMR, moved only as needed; still unqualified against actual partial arrival',
                    source_span_added_cycles=max(c['issue'] for c in commands)-max(original.values()),
                    min_go_after_last_normr_edges=8,arithmetic_and_payloads_changed=False,
                    leaf_routes=dict(source_top_sha256=leaf_routes['source_top_sha256'],source_view_sha256=leaf_routes.get('source_view_sha256')),
                    holds=holds+['eight-edge round-robin spacing of the base prototype is not kept; consecutive commands to one slice as in the PDSK-only retime',
                                 'issuer-to-XR ring transport (common per slice, not part of leaf alignment)'])
    result.update(status='PROPOSED_CONTROL_RETIME',native_job_sealed=False,
        source_command_dates_qualified=False,go_readiness_qualified=False,retime=retime)
    return result


def norm_spacing(commands, die, leaf_routes=None):
    report={}
    route_table=_leaf_route_table(die,leaf_routes)
    # Target5-only entry pages use the same transport without a norm cohort.
    # A partial NORMR/GO cohort still fails closed below.
    def actual_target5(c):
        if c.get('kind')!='TARGET5':return False
        try:return ((int(c['payload186'],16)>>16)&31)==5
        except (KeyError,ValueError,TypeError):return False
    norm_slices={c['slice'] for c in commands if not actual_target5(c)}
    for sl in sorted(norm_slices):
        norms=sorted((c for c in commands if c['slice']==sl and c['kind']=='NORMR'),key=lambda c:c['leaf'])
        if len(norms)!=5 or any('xr_command_pin_edge_from_age0_command' not in c for c in norms):
            report[sl]=dict(status='BLOCKED',reason='five measured native command arrivals required');continue
        edges=[c['xr_command_pin_edge_from_age0_command'] for c in norms]
        deltas=[b-a for a,b in zip(edges,edges[1:])]
        depths=xr_deskew(die,sl)
        if route_table is not None:
            s=route_table[sl];aligned=[e+s['dn'][k]+s['up'][k]+s['pdsk'][k] for k,e in enumerate(edges)]
            if s['pdsk']!=depths:raise ValueError('leaf route PDSK differs from current source: '+sl)
        else:
            aligned=[e+d for e,d in zip(edges,depths)]
        report[sl]=dict(status='PASS_CONTROL_SPACING' if len(set(aligned))==1 else 'FAIL_CONTROL_SPACING',
                       leaf_edges=edges,successive_leaf_edges=deltas,current_source_pdsk=depths,
                       command_edges_plus_pdsk=aligned,
                       scope='command-pin spacing only; partial/GO/global readiness not qualified')
    return report


def compile_control(*, layer, out, bound, inventory, timing, source_root, asbuilt_manifest, entry_program=None, retime_entry=False, boot=None, leaf_routes=None):
    """Compile actual control transport and optional native command landing dates."""
    from layer_prog.bound_die import BoundDie
    out=Path(out)
    if out.exists():raise ValueError('preserve previous native compiler result; choose a fresh output')
    if entry_program is not None and leaf_routes is None:
        raise ValueError('norm commands for a bound plan need --leaf-routes, the depths of its leaf buses')
    if isinstance(leaf_routes,(str,Path)):
        from layer_prog.leaf_transport import load as load_routes
        leaf_routes=load_routes(leaf_routes)
    die=BoundDie(bound,inventory)
    control=BoundControl(die,timing,source_root,asbuilt_manifest)
    paths={}
    for sl in sorted(die.slices()):
        try:paths[sl]=dict(status='PASS',**control.path(sl))
        except (ValueError,KeyError) as exc:paths[sl]=dict(status='BLOCKED',slice=sl,reason=str(exc))
    commands=[]
    proposed=None
    original_spacing=None
    if entry_program is not None:
        entry=json.loads(Path(entry_program).read_text())
        if entry.get('die_sha256')!=die.die_sha:
            raise ValueError('entry commands belong to a different bound top')
        original_entry=entry
        if retime_entry:entry=retime_norm(entry,die,leaf_routes=leaf_routes);proposed=entry
        table={t['i']:t for t in entry['templates']}
        for command in entry['commands']:
            sl=command['slice'];p=paths.get(sl)
            rec=dict(command)
            if not p or p['status']!='PASS':
                rec.update(status='BLOCKED',reason='target has no complete measured control route')
            else:
                try:
                    sid=die.slices()[sl]['sid'];port='vo_n' if sid&1 else 'vo_s'
                    local=control.local('u_seqhost','calendar_command_to_'+port)
                    tx=command['issue']+local['edges']
                    rec.update(status='PARTIAL',payload186=table[command['template']]['payload186'],
                        seqhost_output_edge_from_age0_command=tx,
                        xr_input_edge_from_age0_command=tx+p['xr_input_edge'],
                        xr_command_pin_edge_from_age0_command=tx+p['xr_command_pin_edge'],
                        basis='exact current local command-to-output plus strict bound per-bit control transport',
                        leaf_store_commit_edge=None,
                        hold='actual XR output to leaf-store transport/commit, root boot phase and global exchange not sealed')
                except (KeyError,ValueError) as exc:rec.update(status='BLOCKED',reason=str(exc))
            commands.append(rec)
    spacing=norm_spacing(commands,die,leaf_routes) if commands else None
    if proposed:
        before=[]
        original={c['template']:c for c in original_entry['commands']}
        for c in commands:
            b=dict(c);delta=original[c['template']]['issue']-c['issue'];b['issue']+=delta
            for key in ('seqhost_output_edge_from_age0_command','xr_input_edge_from_age0_command','xr_command_pin_edge_from_age0_command'):
                if key in b:b[key]+=delta
            before.append(b)
        original_spacing=norm_spacing(before,die,leaf_routes)
    blocked=sum(p['status']!='PASS' for p in paths.values())
    spacing_fail=bool(spacing and any(r['status']!='PASS_CONTROL_SPACING' for r in spacing.values()))
    from dv_layer_compile import programme_status
    record=dict(schema='opentallas.s81.bound_control_compile.v1',layer=layer,
        verdict='PASS_CONTROL_TRANSPORT' if not blocked else 'BLOCKED',die_sha256=die.die_sha,
        paths=paths,commands=commands,blocked_paths=blocked,
        norm_control_spacing=spacing,inherited_norm_control_spacing=original_spacing,
        source_asbuilt_sha256=die.inventory['source_asbuilt_sha256'],
        timing_origin='actual seqhost output-register edge0; optional command dates relative to observed age0-command event',
        legacy_geometry_used=False,legacy_local_latency_used=False,
        root_boot_phase_qualified=False,leaf_store_residency_qualified=False,
        native_job_sealed=False,full_token=False,**programme_status(True))
    if proposed and not blocked and not spacing_fail:record['verdict']='PROPOSED_CONTROL_RETIME'
    elif spacing_fail:record['verdict']='FAIL_CONTROL_SPACING'
    out.mkdir(parents=True)
    if proposed:(out/'native_entry_norm_proposed.json').write_text(json.dumps(proposed,indent=1)+'\n')
    (out/'bound_control.json').write_text(json.dumps(record,indent=1)+'\n')
    if boot is not None:
        if blocked or spacing_fail or any(c['status']=='BLOCKED' for c in commands):
            raise ValueError('failed native control cannot emit boot words')
        from layer_prog.bound_boot import emit
        read=lambda p:json.loads(Path(p).read_text()) if p else None
        measured=control.timing
        phase_receipt=read(boot['seqhost_receipt'])
        from layer_prog.bound_boot_contract import resolve
        contract=resolve(entry,dict(measured,seqhost_input_clock=phase_receipt['seqhost_input_clock']),source_root)
        if entry.get('stage') is not None and entry['stage']!=contract['stage']:
            raise ValueError('native programme header stage differs from actual selected source')
        entry=dict(entry,stage=contract['stage'],native_boot_contract=contract)
        (out/'native_boot_contract.json').write_text(json.dumps(contract,indent=1)+'\n')
        kwargs=dict(seqhost_receipt=phase_receipt,
                    mux_config=read(boot.get('mux_config')),host_booking=read(boot.get('host_booking')),
                    reset_after_fault=read(boot.get('reset_after_fault')))
        emit(entry,record,measured,read(boot['cadence']),out/'boot_norm',**kwargs)
        if boot.get('entry_rows'):
            emit(read(boot['entry_rows']),record,measured,read(boot['cadence']),out/'boot_entry',**kwargs)
    print(json.dumps(dict(verdict=record['verdict'],paths=len(paths),blocked=blocked,commands=len(commands))))
    return 2 if blocked or spacing_fail or any(c['status']=='BLOCKED' for c in commands) else 0
