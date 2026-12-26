"""Opt-in native realization of the same FIRM stations used by physical kits."""
import contextlib,io,json,re,shutil,copy
import core_latency as CL
from pathlib import Path


def selected_buses(ab,*names):
    """Optional per-type OUT bus scope (asbuilt.internal_stations_buses {type: [bus]}).

    None = every OUT bus of the type (the original per-type opt-in).  A listed
    type realises only the named OUT buses natively; its other OUT stations stay
    KIT stations exactly as before the type was selected.
    """
    scope=(ab or {}).get('internal_stations_buses') or {}
    for n in names:
        if n in scope:return set(scope[n])
    return None


def face_first(e,typ,tol=2.0):
    """True unless the entry is provably written core -> face: to_um on the type outline and from_um inside it.
    Without an outline or both ends (older plans, unit fixtures) it keeps the face-first reading."""
    o=typ.get('outline_um');a,z=e.get('from_um'),e.get('to_um')
    if not o or not a or not z:return True
    edge=lambda p:min(p[0],p[1],o[0]-p[0],o[1]-p[1])<=tol
    return not (edge(z) and not edge(a))


def source_entries(typ,only=None):
    """Coalesce only identical OUT geometry; IN/core entries remain owned by their existing flow."""
    buses={x['name']:x for x in typ.get('buses',[])}
    if only is not None:
        missing=set(only)-{n for n,x in buses.items() if x.get('dir')=='out'}
        if missing:raise ValueError(f'internal_stations_buses names unknown OUT buses {sorted(missing)}')
    selected={}
    for e in typ.get('internal_stations',[]):
        if not e.get('conn','').startswith('bus:'):continue
        name=e['conn'][4:]
        if name not in buses:raise ValueError(f'internal station references unknown bus {name}')
        if buses[name]['dir']!='out':continue
        if only is not None and name not in only:continue
        geometry={k:v for k,v in e.items() if k!='note'}
        if name in selected:
            old={k:v for k,v in next(row for row in typ['internal_stations'] if row.get('conn')=='bus:'+name).items() if k!='note'}
            if geometry!=old:raise ValueError(f'conflicting OUT station geometry {name}')
        else:
            item=copy.deepcopy(e)
            # Plan bus geometry is written face->core even for OUT signals;
            # actual source stage zero must sit nearest the launching core.
            # STATION-FIX-HBM 11-11: reverse only an entry still written face first (from_um on the outline, to_um
            # inside it).  An entry already written core -> face (station_lint S7 fix, plan stationfix_1111) is
            # source ordered and kept, so both forms give the same native stations (idempotent).
            if item.get('capture')=='face flop' and item.get('launch')!='face flop' and face_first(item,typ):
                item['regs_um']=list(reversed(item['regs_um']))
                item['from_um'],item['to_um']=item.get('to_um'),item.get('from_um')
            selected[name]=item
    return list(selected.values())


def guard_hint(b):
    """C-SPLITREF-RECEIPT-STALE: in strict (collect) mode a failed split_lane_reference guard is only RECORDED in b.errors and the
    lanes are packed greedily without the reference, so the first visible failure is this station check.  Name the guard error."""
    errs=[str(e) for e in getattr(b,'errors',[]) if str(e).startswith('SPLIT_LANE_REFERENCE')]
    if not errs:return ''
    return (f'; the split_lane_reference guard failed earlier and the lanes were packed WITHOUT the reference: {errs[0][:300]}'
            ' (a stale RTL receipt: split_lane_reference_export.py --rereceipt, or the full exporter)')


def annotate(b):
    selected=set(b.ab.get('internal_stations_types', []))
    if not selected:return
    unknown=selected-set(b.types)
    if unknown:raise ValueError(f'internal stations unknown types: {sorted(unknown)}')
    lanes={x['id']:x for x in b.plan.get('lanes',[])}
    for part,p in b.parts.items():
        if p['type'] not in selected:continue
        t=b.types[p['type']]
        for e in source_entries(t,selected_buses(b.ab,p['type'],t.get('split_of',p['type']))):
            name=e['conn'][4:];bus=next(x for x in t['buses'] if x['name']==name)
            count=len(e['regs_um']);matches=[L for L in b.out_bus[part] if L['oname']==name]
            if len(matches)!=1:raise ValueError(f'native stations {part}.{name}: expected one outgoing lane'+guard_hint(b))
            L=matches[0];raw=lanes.get(L.get('lane'),{})
            destination=b.parts.get(L.get('dst'),{})
            target=b.types.get(destination.get('type'),{})
            rows=[row for row in target.get('internal_stations',[]) if row.get('conn')=='bus:'+L.get('iname','')]
            incoming={len(row['regs_um']) for row in rows}
            # per-core rows of one bus merge to the deepest chain (kit_istations.bus_entries, KW-FIX-27); exact-site rows do not
            if len(incoming)>1 and any(row.get('bit_route') or 'bit_sites_um' in row or 'face_bit_sites_um' in row for row in rows):raise ValueError(f'native stations {L.get("lane")}: conflicting destination station counts')
            receiver = max(incoming, default=0)
            receiver_soft = CL.soft_in_cycles(target, L.get("iname", ""))
            # SOFT-OUT-NATIVE 12-25: the sender's own declared later exit (soft_latency.out, CORE-LAT-2) is lane depth built inside the
            # sender, exactly as annotate_kit counts it (CL.out_cycles): priced once here, and never padded again at the receiver
            source_soft = CL.soft_out_cycles(t, name)
            if int(raw.get("fixed_cycles", 0)) != count + source_soft + receiver + receiver_soft:
                raise ValueError(f'native stations {L.get("lane")}: fixed_cycles must equal '
                                 f'source {count} + source soft {source_soft} + destination {receiver} + receiver soft {receiver_soft}')
            base=2+sum(h['stations'] for h in L.get('ft',[]))+int(L.get('clock_landing_cycles',0))
            if L['cycles']<base+count+source_soft:raise ValueError('native stations exceed priced lane depth')
            L['internal_source_cycles']=count+source_soft


def kit_source_depth(typ,bus):
    """Depth of the KIT-built (kit_istations.py) OUT station chain of one bus: the deepest bus:<bus> entry
    (kit_istations.bus_entries merges per-core rows to the deepest chain; bit_route rows share one stage count)."""
    rows=[e for e in typ.get('internal_stations',[]) if e.get('conn')=='bus:'+bus]
    return max((len(e['regs_um']) for e in rows),default=0)+CL.out_cycles(typ,bus)   # + declared hard-core cycles (CORE-LAT-1)


def annotate_kit(b):
    """QC-BIND-IST-PAD 11-12: price KIT-built SOURCE stations like native ones.

    kit_istations.py builds a type's OUT-bus internal_stations as u_ist_<bus>_<j> flops inside the SOURCE kit
    (before u_bout_<bus>); the bind lands the lane pad only at the RECEIVER (u_lpad_<iname>), and kit_istations
    absorbs receiver pads only for that receiver's own IN-bus stations.  So when the latency table counts the
    source stations (schema lane_latency: fixed_cycles = source + destination), lane_pad() must not also pad them
    at the receiver, or the built lane is long by the source count.  Sets L['internal_kit_source_cycles'] on every
    lane whose source type carries OUT stations on its oname and is not realised natively (annotate()); lane_pad()
    subtracts it and the bound-stage count adds it back.  IN-bus (destination) stations stay in the pad: the
    receiver kit converts its u_lpad / pad stages into those stations (kit_istations packed_input_delay)."""
    # COMPAT (opt-in, default OFF = byte-identical bind to before): asbuilt key kit_source_station_pricing
    #   true            -> every non-native type of the die
    #   [type, ...]     -> only these types (split variants follow split_of)
    # A die enables it in the same event that refreshes its latency table (KIT_ISTATION_LATENCY lists stale lanes).
    sel=b.ab.get('kit_source_station_pricing')
    if not sel:return
    only=None if sel is True else set(sel)
    native=set(b.ab.get('internal_stations_types',[]))
    lanes={x['id']:x for x in b.plan.get('lanes',[])}
    for part,p in b.parts.items():
        t=b.types.get(p.get('type'),{})
        if not t.get('internal_stations'):continue
        if only is not None and p['type'] not in only and t.get('split_of') not in only:continue
        tn=p['type'];scope=selected_buses(b.ab,tn,t.get('split_of',tn)) if (tn in native or t.get('split_of') in native) else set()
        outs={x['name'] for x in t.get('buses',[]) if x.get('dir')=='out'}
        for L in b.out_bus.get(part,[]):
            name=L.get('oname')
            if name not in outs or not L.get('lane') or L.get('spine'):continue
            if L.get('internal_source_cycles'):continue          # realised natively: already priced by annotate()
            if scope is None or (scope and name in scope):continue  # natively selected bus (stations in the bound RTL)
            n=kit_source_depth(t,name)
            if not n:continue
            # Scope: only lanes whose plan PRICES the source stations as lane cycles (fixed_cycles = source + destination,
            # the STRUCT-CTL-1 / native_istations convention).  Station rows not priced in fixed_cycles (e.g. HEAD hd_spn
            # spine relays, realize_internal_stations source forms) keep the pre-fix pad unchanged.
            raw=lanes.get(L.get('lane'),{})
            if int(raw.get('fixed_cycles',0))<n:continue
            base=2+sum(h['stations'] for h in L.get('ft',[]))+int(L.get('clock_landing_cycles',0))
            if int(L.get('cycles',0))<base+n:
                # the table does not count the kit stations (stale since the stations were planned): the built lane
                # would be n cycles longer than the table.  Fail the bind; refresh the table (gen.py latency).
                msg=(f'KIT_ISTATION_LATENCY {L.get("lane")}: {part}.{name} has {n} kit source stations but the latency '
                     f'table prices {L.get("cycles")} < {base}+{n} cycles (refresh the latency table)')
                errs=getattr(b,'errors',None)
                if errs is None:raise ValueError(msg)
                errs.append(msg);continue
            L['internal_kit_source_cycles']=n


def annotate_kit_dest(b):
    """QC-SU-LPAD-1 11-13: price KIT-built DESTINATION core pin-face chains once (the IN-side twin of annotate_kit).

    kit_istations.core_pin_stations (SUL0-PINFACE-1) builds an IN bus's internal_stations entries that name a hard
    'core' as their OWN chains u_ist_<bus>__<cores>_<g>_<j> between the face register and the cores.  Unlike plain IN
    stations (packed_input_delay converts the receiver u_lpad into them), those chains are NOT absorbed from the
    receiver pad: a bind that also lands them as u_lpad_<bus> D gets them twice (QC su_l0/su_l1 x_su_c_i / _p1_i /
    flt_su_c_i: delivered = table + D, LANE_ASBUILT +2/+3/+4, and kit_istations refuses "still read outside the core
    chains").  Sets L['internal_kit_dest_core_cycles'] = the core chain depth on every receiving lane whose plan prices
    the chain (lane fixed_cycles >= depth); lane_pad() subtracts it and the bound-stage count adds it back, so the
    bound receiver carries no pad for them and the kit chain lands the lane at its table cycles.  Not a switch: the
    pre-fix bind cannot be kitted on such a bus at all."""
    lanes={x['id']:x for x in b.plan.get('lanes',[])}
    for part,p in b.parts.items():
        t=b.types.get(p.get('type'),{})
        rows=[e for e in t.get('internal_stations',[]) if e.get('core') and str(e.get('conn','')).startswith('bus:')]
        if not rows:continue
        ins={x['name'] for x in t.get('buses',[]) if x.get('dir')=='in'}
        for L in getattr(b,'in_bus',{}).get(part,[]):
            name=L.get('iname')
            if name not in ins or not L.get('lane') or L.get('spine'):continue
            n=max((len(e['regs_um']) for e in rows if e['conn']=='bus:'+name),default=0)
            if not n:continue
            raw=lanes.get(L.get('lane'),{})
            if int(raw.get('fixed_cycles',0))<n:continue          # chain not priced as lane cycles: pad unchanged
            base=(2+sum(h['stations'] for h in L.get('ft',[]))+int(L.get('clock_landing_cycles',0))
                  +int(L.get('internal_source_cycles',0))+int(L.get('internal_kit_source_cycles',0)))
            if int(L.get('cycles',0))<base+n:
                msg=(f'KIT_ISTATION_LATENCY {L.get("lane")}: {part}.{name} has a {n}-stage kit core pin-face chain but '
                     f'the latency table prices {L.get("cycles")} < {base}+{n} cycles (refresh the latency table)')
                errs=getattr(b,'errors',None)
                if errs is None:raise ValueError(msg)
                errs.append(msg);continue
            L['internal_kit_dest_core_cycles']=n


def annotate_soft_dest(b):
    """Charge explicitly declared receiver soft cycles once, in place of a lane pad."""
    # Table access mirrors annotate_kit_dest: walk the plan partitions (a bound in_bus also holds die-port and other
    # non-partition destinations, which carry no type and so no soft_latency); lane rows without an id are skipped.
    fixed = {row.get("id"): int(row.get("fixed_cycles", 0) or 0) for row in (b.plan.get("lanes") or []) if row.get("id")}
    in_bus = getattr(b, "in_bus", None) or {}
    for part, p in b.parts.items():
        typ = b.types.get((p or {}).get("type"), {})
        if not (typ or {}).get("soft_latency"):
            continue
        for link in in_bus.get(part, []):
            lid = link.get("lane")
            if not lid or link.get("spine") or not link.get("iname"):
                continue
            cycles = CL.soft_in_cycles(typ, link["iname"])
            if not cycles:
                continue
            promised = (int(link.get("internal_source_cycles", 0))
                        + int(link.get("internal_kit_source_cycles", 0))
                        + int(link.get("internal_kit_dest_core_cycles", 0)) + cycles)
            base = 2 + sum(hop["stations"] for hop in link.get("ft", []))
            base += int(link.get("clock_landing_cycles", 0))
            if fixed.get(lid, 0) < promised or int(link.get("cycles", 0)) < base + promised:
                b.errors.append(f"SOFT_DEST_LATENCY {lid}: {part}.{link['iname']} declares {cycles} receiver cycles "
                                f"but fixed_cycles={fixed.get(lid, 0)} and table={link.get('cycles', 0)} "
                                f"need at least {promised} fixed and {base + promised} total")
                continue
            link["internal_dest_soft_cycles"] = cycles


def native_view(typ,only=None):
    """The copy of a plan type that bind-time native materialization hands to kit_istations: OUT-bus rows only.
    IN-bus station forms (station_trees / pad_landing, kit_istation_forms) are realised by the kit-rtl kit_istations stage on the
    full plan row; kept here they fail closed (\"no internal_stations rows\") because the IN rows are filtered out (FAM-KV-IOPC-R4 11-22)."""
    typ=copy.deepcopy(typ)
    typ.pop('station_trees',None);typ.pop('pad_landing',None)
    typ['internal_stations']=source_entries(typ,only)
    return typ


def materialize(b,tn,file):
    typ=b.types[tn];original=typ.get('split_of',tn)
    selected=set(b.ab.get('internal_stations_types',[]))
    if tn not in selected and original not in selected:return
    typ=native_view(typ,selected_buses(b.ab,tn,original))
    if not typ['internal_stations']:return
    # Binding removes proven constant/unused payload bits from the functional
    # lane. The native station carries that exact bound payload plus its epoch,
    # rather than the wider planning pin capacity. Keep the public plan intact.
    widths={}
    for part in b.by_type.get(tn,[]):
        for lane in b.out_bus.get(part,[]):
            widths.setdefault(lane['oname'],set()).add(int(lane['width']))
    for entry in typ['internal_stations']:
        name=entry['conn'][4:]
        actual=widths.get(name,set())
        if len(actual)!=1:raise ValueError(f'native stations {tn}.{name}: no unique bound payload width')
        width=next(iter(actual));bus=next(v for v in typ['buses'] if v['name']==name)
        if not 0<width<=int(bus['width']):raise ValueError(f'native stations {tn}.{name}: bound width exceeds plan capacity')
        bus['width']=width
    import kit_istations
    file=Path(file).resolve();kd=file.parent.parent/'native_internal_stations'/tn;kd.mkdir(parents=True,exist_ok=True)
    local=kd/file.name;shutil.copyfile(file,local)
    plan=kd/'plan.json';plan.write_text(json.dumps({'partition_types':{tn:typ}}))
    man=kd/'kit_rtl.json';man.write_text(json.dumps({'bound_module':file.stem,'files':[str(local)]}))
    with contextlib.redirect_stdout(io.StringIO()):kit_istations.main([str(plan),tn,str(kd),'--apply'])
    report=json.loads(man.read_text())['kit_istations']
    expected={e['conn']:len(e['regs_um']) for e in typ.get('internal_stations',[])}
    for row in report:
        if 'conn' not in row:continue
        if row['planned']!=expected[row['conn']] or len(row['stations'])!=row['planned']:raise ValueError('native station materialization count mismatch')
    shutil.copyfile(local,file)
    (kd/'receipt.json').write_text(json.dumps(dict(type=tn,entries=report,pricing='source stations replace equal receiver padding; total lane cycles unchanged'),indent=1)+'\n')


# STATION-RELAY 12-25 (KV-PV L2383): a relay_depth sink row whose inst is a native station "ist_<out bus>_<j>" (port d) puts D
# stages in front of SOME payload bits of a bus, while the other bits of the same bus keep the bus's station count.  The
# station only exists after materialize(), so bind applies these rows there; no such row = no change at all.
_STATION=re.compile(r'ist_(\w+)_(\d+)')


def relay_station(b,tn,inst):
    """(out bus, station index) when relay_depth inst names a station materialize() builds in type tn, else None."""
    m=_STATION.fullmatch(inst)
    if not m:return None
    t=b.types[tn];original=t.get('split_of',tn);selected=set(b.ab.get('internal_stations_types',[]))
    if tn not in selected and original not in selected:return None
    for e in source_entries(t,selected_buses(b.ab,tn,original)):
        if e['conn'][4:]==m[1] and int(m[2])<len(e['regs_um']):return m[1],int(m[2])
    return None


def apply_relay_rows(b,tn,file,sv_id):
    """Stage the station rows _emit_type set aside for type tn in the materialized module (ValueError = refused row)."""
    rows=getattr(b,'_station_relay',{}).get(tn)
    if not rows:return
    import kit_relay_depth
    bad=[r['inst'] for r in rows if r.get('lockup') or r.get('lockup_cycles')]
    if bad:raise ValueError(f'relay_depth {tn}: {bad[0]}.d: lockup is not supported in front of a native station')
    file=Path(file);text,_=kit_relay_depth.apply(file.read_text(),tn,rows,lambda inst:'u_'+sv_id(inst),sv_id)
    file.write_text(text)


def type_parts(b):
    """{type: [partition]} as check_types sets it; align_landings asks before that step, so then from the same member list."""
    by=getattr(b,'by_type',None)
    if by is None:
        by={}
        for p in b.members:by.setdefault(b.parts[p]['type'],[]).append(p)
    return by


def relay_cycles(b):
    """{(leaf cell, port, bit): D} -- the extra cycles of all plan rows on native stations at every leaf input they reach.

    Each delayed bit of each partition of the type is followed over the bound lanes (forwarding partitions included) to its
    final sinks; from the plan, so it is the same before and after the RTL is written and in a scoped bind.  Fail closed: a
    bit outside the bus, a bit without a sink, a sink inside an or / and (one late leg is no per-sink cycle), a plan-cell bus."""
    rows=[(tn,r,relay_station(b,tn,r['inst'])) for tn,t in getattr(b,'types',{}).items() for r in t.get('relay_depth') or []
          if r.get('side')=='sink' and r.get('port')=='d']
    rows=[x for x in rows if x[2]]
    if not rows:return {}
    local={};mixed=set();kids={}
    def leaves(d):
        if d and d[0]=='x':yield b.bitpos[(d[1],d[6],d[2],d[3],d[4])]
        elif d and d[0] in ('or','and'):
            for x in d[1]:yield from leaves(x)
    for sink,d in b.sinks.items():
        if not isinstance(d,tuple):continue
        for L,j in leaves(d):
            local.setdefault((id(L),j),[]).append(sink)
            if d[0]!='x':mixed.add((id(L),j))
    for lanes in b.out_bus.values():
        for L in lanes:
            for k,it in enumerate(L.get('items') or ()):
                if it[0]=='fwd':kids.setdefault((id(it[1]),it[2]),[]).append((L,k))
    out={}
    by_type=type_parts(b)
    for tn,row,(name,_j) in rows:
        for part in by_type.get(tn,[]):
            lane=[L for L in b.out_bus[part] if L['oname']==name]
            if len(lane)!=1:raise ValueError(f"relay_depth {tn}: {row['inst']}.d: {part}.{name}: expected one outgoing lane")
            lane=lane[0];lo,hi=row.get('bits') or (0,lane['width']-1)
            for bit in range(int(lo),int(hi)+1):
                where=f"relay_depth {tn}: {row['inst']}.d: {part}.{name}[{bit}]"
                if lane.get('plan') or bit>=len(lane['items']):raise ValueError(f'{where} is no as-built lane bit')
                stack=[(lane,bit)]
                while stack:
                    L,k=stack.pop();key=(id(L),k)
                    if key in mixed:raise ValueError(f'{where} ends in an or / and of several drivers: its cycle cannot be declared')
                    ends=local.get(key,[]);nxt=kids.get(key,[])
                    if not ends and not nxt:raise ValueError(f'{where} reaches no leaf input ({L["oname"]}[{k}]): its cycle cannot be declared')
                    stack+=nxt
                    for sink in ends:out[sink]=out.get(sink,0)+int(row['D'])
    return out
