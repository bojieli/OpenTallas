"""Explicit exact post-bind groups; project real resets before grouping their RTL.

This never waives a missing hard-core reset. Every original member/module/pin
must match once, all delivery taps retain the published cycle and START role,
and materialization must connect the new group to that exact scheduled net.
"""
import json
import re


class BoundGroupError(ValueError):
    pass


def reset_members(cells, members, rel_of, target, hc, tree, leaf_tap):
    contract=hc.get('bound_group')
    if contract is None:
        return None
    if contract.get('kind')!='exact_post_bind_group' or contract.get('reset_pin')!=target['pin'] or len(contract.get('members',[]))!=5:
        raise BoundGroupError('invalid explicit five-member reset group '+hc['inst'])
    expected=contract['members']
    if len({x['inst'] for x in expected})!=5:
        raise BoundGroupError('duplicate group member')
    depth={r['q']:r['depth'] for r in tree['relays']}
    source=f"rst_n_t{leaf_tap}";dest=f"rst_n_t{target['tap']}"
    if source not in depth or depth.get(source)!=depth.get(dest):
        raise BoundGroupError(f'{hc["inst"]}: group reset changes published release depth {source}->{dest}')
    roles=tree.get('tap_roles',{})
    if roles.get(leaf_tap,'mission')!=roles.get(target['tap'],'mission'):
        raise BoundGroupError(f'{hc["inst"]}: group reset changes START role')
    out=[]
    for item in expected:
        found=[i for i in members if rel_of(i)==item['inst']]
        if len(found)!=1:
            raise BoundGroupError(f'{hc["inst"]}: exact member {item["inst"]} count{len(found)}')
        i=found[0];c=cells[i];pin=item['reset_pin']
        if c.module!=item['module'] or c.dirs.get(pin)!='input' or len(c.ports.get(pin,[]))!=1:
            raise BoundGroupError(f'{hc["inst"]}: member module/reset contract differs {item["inst"]}')
        out.append((i,pin))
    return out


def _code(s):
    return re.sub(r'\s+','',re.sub(r'//[^\n]*','',s))


def register_masters(binder,source,grouped,segmented_memory_delay=0):
    """A group may bind a member to a successor master that the as-built leaves do not use (QC-MEM9: the lane head
    qfd_dv_lane_h_safe2 -> qfd_dv_lane_h_su_mem9, rtl/physical).  Its source is part of the bound design: record it in
    binder.extra_lib (bind_report extra_lib -> bind_verify's yosys interface set and lint closure); before this it was
    in neither the as-built lib nor extra_lib and bind_verify stopped with 'Module ... is not part of the design'."""
    import qc_su_lane_cut as C
    from pathlib import Path
    old={m['module'] for m in C.LEAF.finditer(source)}
    now=set(re.findall(r'^    (\w+)(?: #\([^\n]*?\))? u_u_(?:exp|rsq|head|rcp|lrly)\d+ \(',grouped,re.M))
    if type(segmented_memory_delay) is not int or segmented_memory_delay not in (0,1):
        raise BoundGroupError('segmented memory dependency requires explicit 0 or 1')
    required=[Path(binder.base)/'rtl/physical'/(m+'.sv') for m in sorted(now-old)]
    if segmented_memory_delay:
        heads=re.findall(r'^    qfd_dv_lane_h_su_mem9 #\(([^\n]*)\) u_u_head\d+ \(',grouped,re.M)
        if len(heads)!=1 or '.SEGMENTED_MEMORY_DELAY(1)' not in heads[0]:
            raise BoundGroupError('segmented memory dependency has no exact enabled mem9 head')
        # The opt-in long S2 delay has precisely this additional native leaf.
        # Do not load unrelated memory interfaces or traverse a library tree.
        required.append(Path(binder.base)/'physical/asap7_memory_macros_v2'/
                        'ot_sram_1r1w_32x64_m1/ot_sram_1r1w_32x64_m1.v')
    for f in required:
        if not f.is_file():
            raise BoundGroupError(f'group member dependency has no source {f}')
    for f in required:
        if str(f) not in binder.extra_lib:
            binder.extra_lib.append(str(f))


def input_abi_contract(base, tn, module, spec):
    """Load one explicitly selected prior partition's immutable input aliases."""
    from pathlib import Path
    if spec is None:
        return None
    def path(name):
        p=Path(name)
        return p if p.is_absolute() else Path(base)/p
    reference=path(spec['reference_rtl']).read_text()
    artifact=json.loads(path(spec['aliases_file']).read_text())
    if artifact.get('schema')!='opentallas.qc.explicit_group_input_aliases.v1':
        raise BoundGroupError('unsupported explicit input ABI alias schema')
    source_type=spec.get('source_type',tn)
    source_partition=spec['source_partition']
    reference_module=spec.get('reference_module',module)
    if reference_module!=module and spec.get('retarget_module')!=module:
        raise BoundGroupError('explicit input ABI module retarget differs')
    groups=[g for g in artifact['groups'] if g['type']==source_type and g['partition']==source_partition and g['module']==reference_module]
    if not groups:
        raise BoundGroupError('explicit input ABI has no exact type/partition/module aliases')
    return dict(reference_rtl=reference,reference_sha256=spec['reference_sha256'],aliases=groups,
                reference_module=reference_module,retarget_module=spec.get('retarget_module'),
                source_type=source_type,source_partition=source_partition)


def materialize(binder, tn, frame):
    from pathlib import Path
    import reset_tree as RT
    import qc_su_lane_cut as C
    t=binder.types[tn];groups=[h for h in t.get('hard_cores',[]) if h.get('bound_group')]
    if not groups:
        return []
    P=binder.wavefront_plan()
    if P is None:
        raise BoundGroupError('explicit post-bind groups require published wavefront reset')
    tree=RT.for_type(P,t.get('split_of',tn));targets={x['inst']:x for x in tree.get('core_resets',[])}
    text=frame.read_text();products=[];records=[]
    for hc in groups:
        c=hc['bound_group'];target=targets.get(hc['inst'])
        if target is None:
            raise BoundGroupError('group has no planned reset target '+hc['inst'])
        lane=int(re.fullmatch(r'u_lane(\d+)',hc['inst'])[1])
        reference=Path(binder.base)/'rtl/physical'/(hc['module']+'.sv')
        # core-specific synchronous landing (ot_qc_su_qfd_dv_s5_lrly.sv): a plan row `sync_landing` 0/1 is enforced; without the row the
        # committed lane module decides, so a plan older than the committed cut files still binds
        sync=c.get('sync_landing')
        if sync is None:
            sync=int(reference.is_file() and bool(re.search(r'(?m)^    ot_qc_su_qfd_dv_s5_lrly u_u_lrly\d',reference.read_text())))
        if sync not in (0,1):
            raise BoundGroupError('sync_landing requires explicit 0 or 1')
        knobs=dict(kv_wr_pipe=c.get('kv_wr_pipe',0),memory_read_extra=c.get('memory_read_extra',0),segmented_memory_delay=c.get('segmented_memory_delay',0),sync_landing=sync)
        explicit=input_abi_contract(binder.base,tn,hc['module'],c.get('input_abi'))
        rtl,new,report=C.cut(text,lane,hc['module'],memory_alignment=c['memory_alignment'],input_abi=explicit,**knobs)
        derived=None
        if explicit is None and reference.is_file() and _code(reference.read_text())!=_code(rtl):
            # P-SU-LANE-COMMITTED-STALE: R8 landing pads outside the lane renamed its inputs; keep the committed module
            # (all leaf port bits re-verified) and rewire only the frame hookup.  Any other difference still fails below.
            derived=C.landing_pad_input_abi(text,lane,hc['module'],reference.read_text(),source_type=tn,source_partition=hc['inst'],**knobs)
            if derived is not None:
                rtl,new,report=C.cut(text,lane,hc['module'],memory_alignment=c['memory_alignment'],input_abi=derived,**knobs)
        actual={(x['instance'].replace('u_u_','u_',1),x['module']) for x in report['leaves']}
        expected={(x['inst'],x['module']) for x in c['members']}
        net=f"rst_n_t{target['tap']}"
        if actual!=expected or report['reset_source']!=net:
            raise BoundGroupError(f'{hc["inst"]}: final member/reset projection differs, got{report["reset_source"]} expected{net}')
        if not reference.is_file() or _code(reference.read_text())!=_code(rtl):
            raise BoundGroupError(f'{hc["inst"]}: grouped source differs from committed actual module')
        register_masters(binder,text,rtl,segmented_memory_delay=c.get('segmented_memory_delay',0))
        out=frame.parent/(hc['module']+'.sv')
        if out.exists() and _code(out.read_text())!=_code(rtl):
            raise BoundGroupError('group module has inconsistent source across types '+hc['module'])
        out.write_text(rtl);products.append(out);text=new
        binder.__dict__.setdefault('bound_group_products',[]).append(str(out))
        depths={r['q']:r['depth'] for r in tree['relays']}
        original=f'rst_n_t{RT.leaf_tap(P,t.get("split_of",tn))}'
        records.append(dict(inst=hc['inst'],module=hc['module'],reset_net=net,member_count=5,added_cycles=0,
                            source_matches_committed=True,
                            input_abi=('explicit' if explicit is not None else 'landing_pad' if derived is not None else 'raw'),
                            input_abi_changed_bits=report.get('input_abi_changed_bits',0),reset_delivery=c.get('reset_delivery','preserve_release'),
                            previous_leaf_release_depth=depths[original],planned_core_release_depth=depths[net],
                            reset_release_delta_cycles=depths[net]-depths[original]))
    # clock.core_input_lockup on a grouped core (its module exists only after the cut, so no leaf input could carry it)
    import core_input_lockup_rtl as LK
    for hc,rec in zip(groups,records):
        text,lockup=LK.emit_group(binder.plan,tn,hc,text)
        if lockup is not None:
            rec['core_input_lockup']=lockup
            binder.__dict__.setdefault('lockup_seen',set()).add(hc['module'])
            binder.__dict__.setdefault('typed_lockup_seen',set()).add((tn,hc['module']))
    binder.__dict__.setdefault('bound_group_records',{})[tn]=records
    frame.write_text(text)
    (frame.parent/(frame.stem+'.bound_groups.json')).write_text(json.dumps(dict(groups=records),indent=1)+'\n')
    return products


def scope_for_member(t, rel):
    found=[h['inst'] for h in t.get('hard_cores',[]) if any(m['inst']==rel for m in h.get('bound_group',{}).get('members',[]))]
    if len(found)>1:
        raise BoundGroupError('member occurs in multiple explicit groups '+rel)
    return found[0]+'.' if found else ''
