"""Native reset-wavefront pins and connectivity for static die infrastructure.

This exports the existing reset_tree contract. It neither invents registers nor
qualifies reset timing; physical native masters and actual relay RTL remain the
source of those registers. No raw reset fanout except the one root input.
"""
import re
import reset_tree as RT


RELAY_MACRO = 'ot_reset_relay_route'
RELAY_W_UM, RELAY_H_UM = 2.16, 0.27


def relay_lef():
    """Route-only M7 access anchor of one die reset relay (reset.die_relays; bound cell ot_dp_rrelay .d -> .q).  The
    mapped flop, its clock and PDN are a separate physical gate."""
    lines = ['VERSION 5.8 ;', 'BUSBITCHARS "[]" ;', 'DIVIDERCHAR "/" ;', f'MACRO {RELAY_MACRO}', '  CLASS BLOCK ;',
             '  ORIGIN 0 0 ;', f'  SIZE {RELAY_W_UM:.4f} BY {RELAY_H_UM:.4f} ;', '  SYMMETRY X Y ;']
    for pin, direction, x in (('d', 'INPUT', RELAY_W_UM / 4), ('q', 'OUTPUT', 3 * RELAY_W_UM / 4)):
        lines += [f'  PIN {pin}', f'    DIRECTION {direction} ;', '    USE SIGNAL ;', '    PORT', '      LAYER M7 ;',
                  f'        RECT {x - .056:.4f} .0300 {x + .056:.4f} {RELAY_H_UM - .030:.4f} ;', '    END', f'  END {pin}']
    return '\n'.join([*lines, f'END {RELAY_MACRO}', 'END LIBRARY', ''])


def start_relay_sites(part, decl, sites):
    """die xy of the START relay of every die relay stage of one hop (reset.die_relays.<part>).  The reset relay and the
    START relay of a stage are two cells: the same position for both (before 12-22) put two anchors on one spot, their
    M7 pins shorted.  start_sites_um in the plan row gives the START sites; without it the START relay abuts its reset
    relay on the right (one anchor width)."""
    own=decl.get('start_sites_um')
    if own is None:
        return [[float(x)+RELAY_W_UM,float(y)] for x,y in sites]
    if len(own)!=len(sites):
        raise ValueError(f'reset die relays of {part}: {len(own)} start_sites_um for {len(sites)} stages')
    return [[float(x),float(y)] for x,y in own]


def _relays_clear(relays, start_relays):
    """no START relay anchor may overlap another die relay anchor (ValueError by name)"""
    box=lambda r:(*relay_origin(r),relay_origin(r)[0]+RELAY_W_UM,relay_origin(r)[1]+RELAY_H_UM)
    rows=[(n,box(r)) for n,r in relays.items() if 'xy_um' in r]
    for s in start_relays:
        a=box(relays[s])
        for n,b in rows:
            if n!=s and a[0]<b[2]-1e-6 and b[0]<a[2]-1e-6 and a[1]<b[3]-1e-6 and b[1]<a[3]-1e-6:
                raise ValueError(f'die relay anchors overlap: {s} at {relays[s]["xy_um"]} and {n} at {relays[n]["xy_um"]}')


def relay_origin(relay):
    x, y = relay['xy_um']
    return x - RELAY_W_UM / 2, y - RELAY_H_UM / 2


def scalar_pins(P, tn):
    if not RT.wavefront(P):
        raise ValueError('reset infrastructure requires reset.release wavefront')
    # a START-broadcast plan (decision 13c) also re-drives start_o_<k> beside every rst_o_<k>
    rows = list(RT.out_pins(P,tn)) + (list(RT.start_out_pins(P,tn)) if RT.start_broadcast(P) else [])
    return [dict(name=n, dir='out', kind='ctl', layer=P.layer_budget['partition_signal_max'],
                 xy_um=[float(x),float(y)]) for n,x,y in rows]


def _no_source(P, W):
    """QC-RESET-PINS 12-22: name every consumer the wavefront left without a legal source (no parent at all, or only one
    beyond the hop), with the nearest source it was offered; says when the die runs on counted view pins."""
    rows=[]
    hop=W['hop_um']
    for part in sorted(set(P.parts)-set(W['parts'])):
        rows.append(f'{part} ({P.parts[part]["type"]}): no reset output of any partition is offered to it')
    for part in sorted(set(W['unreachable'])&set(W['parts'])):
        r=W['parts'][part]
        if r.get('hop_um',0.0)>hop+1e-6:
            rows.append(f'{part} ({r["type"]}): nearest source {r["source"]} is {r["hop_um"]} um away, hop limit {hop:g}')
        else:
            rows.append(f'{part} ({r["type"]}): its source {r["source"]} is itself unreachable')
    if not rows:
        rows=[f'{p} ({W["parts"][p]["type"]}): source {s} is {d} um away, hop limit {hop:g}' for p,s,d in W.get('long_hops',[])]
    counted=sorted(getattr(P,'_counted_view_reset_pins',{}))
    tail=(f' [{len(counted)} types use the reset outputs of their counted views only]' if counted else '')
    return ': no legal reset source for '+'; '.join(rows[:40])+(f'; and {len(rows)-40} more' if len(rows)>40 else '')+tail


def reach_report(P):
    """every reset / START leg the wavefront cannot close within the hop: [{consumer, type, source, hop_um, limit_um,
    over_um, why}] (why: over_hop = this leg is too long; behind_over_hop = its own hop is legal, its source is not
    reachable).  Empty = the wavefront is legal.  die_trial --report-reach writes it."""
    W=RT.wf_plan(P);hop=W['hop_um'];rows=[]
    for part in sorted(set(W['unreachable'])|{p for p,_s,_d in W.get('long_hops',[])}):
        r=W['parts'].get(part)
        if r is None or r['parent'] is None:continue
        over=r.get('hop_um',0.0)>hop+1e-6
        rows.append(dict(consumer=part,type=r['type'],source=r['source'],hop_um=r.get('hop_um'),limit_um=hop,
                         over_um=round(r.get('hop_um',0.0)-hop,1) if over else 0.0,
                         why='over_hop' if over else 'behind_over_hop',start_leg=RT.start_broadcast(P) and r['type'] in W['types']))
    return rows


DIE_START='start'      # the die START input net / top port of the route netlist


def network(P, start=True):
    """start=False: a kit built before the START broadcast pins existed (die_trial route-netlist on it)."""
    if not RT.wavefront(P):
        raise ValueError('reset infrastructure requires reset.release wavefront')
    W=RT.wf_plan(P)
    # die_trial --report-reach (explicit, PROVISIONAL-REACH kits only): a consumer whose only source is beyond the hop
    # keeps that source and is LISTED (reach_report) instead of stopping; a consumer with no source at all still stops
    provisional=getattr(P,'_reset_report_reach',False)
    if set(W['parts'])!=set(P.parts) or (W['unreachable'] and not provisional):
        raise ValueError('reset infrastructure has unreachable partitions'+_no_source(P,W))
    if W.get('long_hops') and not provisional:
        raise ValueError('reset infrastructure has long native wavefront hops'+_no_source(P,W))
    root=W['root'];bindings={};wires=set();edges=[];relays={};die_start=False
    for part,p in P.parts.items():
        tn=p['type'];b={}
        for pin in scalar_pins(P,tn):
            if pin['name'].startswith('start_o_'):continue
            wire='rstw_'+re.sub(r'\W','_',part+'.'+pin['name'])
            if wire in wires:raise ValueError('reset net identifier collision '+wire)
            wires.add(wire);b[pin['name']]=wire
        bindings[part]=b
    def chain(wire,part,r,kind,ends=None):
        """reset.die_relays: registered die-level stages on this hop, wired and named as reset_tree._die_relay_chain.
        kind stw = the START relay of each stage: its own site (start_relay_sites), never the reset relay's; ends =
        (source pin, consumer pin) die xy, every START segment is checked against the hop."""
        n=int(r.get('die_relays') or 0)
        if not n:return wire
        decl=((getattr(P,'reset',None) or {}).get('die_relays') or {}).get(part,{})
        sites=decl.get('sites_um') or []
        if len(sites)!=n:raise ValueError(f'reset die relays of {part}: {len(sites)} sites for {n} stages')
        if kind=='stw':
            sites=start_relay_sites(part,decl,sites)
            path=[ends[0],*sites,ends[1]]
            for i,(u,v) in enumerate(zip(path,path[1:])):
                d=abs(u[0]-v[0])+abs(u[1]-v[1])
                if d>W['hop_um']+1e-6:
                    raise ValueError(f'START die relays of {part}: segment {i+1} of {len(path)-1} is {d:.1f} um, hop limit {W["hop_um"]:g}')
        tag=re.sub(r'\W','_',part)
        for i,xy in enumerate(sites,1):
            q=f'{kind}_rl_{tag}_{i}';inst=f'u_{q}'
            if q in wires or inst in P.parts:raise ValueError('reset relay identifier collision '+q)
            wires.add(q);relays[inst]=dict(xy_um=[float(v) for v in xy],bindings=dict(d=wire,q=q));wire=q
            if kind=='stw':start_relays.append(inst)
        return wire
    start_relays=[]
    for part,r in W['parts'].items():
        if r['parent'] is None:
            if part!=root:raise ValueError('multiple reset roots')
            wire='rst_n'
        else:
            parent,pin=r['source'].rsplit('.',1)
            if parent!=r['parent'] or pin not in bindings[parent]:
                raise ValueError('reset source lacks native output '+r['source'])
            wire=bindings[parent][pin]
            edges.append(dict(src=dict(part=parent,pin=pin),dst=dict(part=part,pin='arst_n'),
                              net=wire,hop_um=r['hop_um'],release_cycles=r['release']))
            wire=chain(wire,part,r,'rstw')
        bindings[part]['arst_n']=wire
    # START broadcast rides the reset wavefront (reset_tree.wf_die_start): parent start_o_<k> -> child start_i of every
    # soft partition (hard leaves have no start pin; the root's start_i is the die start pin, a die IO, not routed)
    if start and RT.start_broadcast(P):
        for part,r in W['parts'].items():
            if r['parent'] is None or r['type'] not in W['types']:continue
            src=r['source'].replace('.rst_o_','.start_o_')
            parent,pin=src.rsplit('.',1)
            if pin not in {q['name'] for q in scalar_pins(P,P.parts[parent]['type'])}:
                raise ValueError('START source lacks native output '+src)
            wire='stw_'+re.sub(r'\W','_',src)
            wires.add(wire);bindings[parent][pin]=wire
            cv=RT.counted_view_pins(P,r['type'])
            if cv is not None and cv['start_i'] is None:
                raise ValueError(f'START consumer {part}: counted view of type {r["type"]} has no start_i pin')
            sxy=next((x,y) for nm,x,y in RT.start_out_pins(P,P.parts[parent]['type']) if nm==pin)
            bindings[part]['start_i']=chain(wire,part,r,'stw',(P.to_die(parent,sxy),P.to_die(part,RT.start_in_pin(P,r['type']))))
        _relays_clear(relays,start_relays)
        # the root's start_i is the die start input: the top port `start` (die_start_pin), one net with the STA netlist
        # (gen_rtl `input wire start`); before this it stayed unconnected in route.v (tapgate: start_on_no_net 1 of 1)
        if W['parts'][root]['type'] in W['types']:
            bindings[root]['start_i']=DIE_START
            die_start=True
    import spine_relays
    sw, sr = spine_relays.route_network(P)
    wires.update(sw); relays.update(sr)
    return dict(schema='ot_reset_route/1',root=root,wires=sorted(wires),bindings=bindings,
                **({'die_relays':relays} if relays else {}),**({'die_start':DIE_START} if die_start else {}),
                edges=edges,raw_loads=[dict(part=root,pin='arst_n')],
                max_release_cycles=W['max_release'],max_hop_um=W['max_die_hop_um'],
                scope='native pin/net composition only; actual relay cells and timing not qualified')


def check_provider_root(P, source, provider):
    """Check an explicit local native reset output feeding one virtual START root.

    This checks declared real registered pins and conservative physical reach;
    it never treats those checks as built phase or reset timing qualification.
    """
    import math
    import gen_phys
    import start_provider_plan as SP
    errors=[]
    try:
        if not isinstance(source,dict) or source.get('port')!='rst_raw_n':
            raise ValueError('virtual START root requires its one explicit local rst_raw_n input')
        if not provider or not isinstance(provider,dict):
            raise ValueError('local root reset requires a physical START provider')
        roots=[n for n in provider.get('nodes',[]) if n.get('root')]
        if len(roots)!=1:raise ValueError('local root reset requires exactly one virtual START root')
        part=source['part'];pin=source['pin']
        if part not in P.parts:raise ValueError('root reset source is not a native partition')
        tn=P.parts[part]['type']
        native=next((q for q in scalar_pins(P,tn) if q['name']==pin),None)
        if native is None:raise ValueError('root reset source is not an actual registered wavefront output')
        xy=list(P.to_die(part,native['xy_um']))
        declared=source.get('xy_um',[])
        if len(declared)!=2 or any(not math.isfinite(float(v)) for v in declared) or any(abs(float(a)-b)>1e-6 for a,b in zip(declared,xy)):
            raise ValueError('root reset native pin position mismatch')
        net=network(P)
        if source.get('net')!=net['bindings'][part][pin]:raise ValueError('root reset source net mismatch')
        release=RT.wf_plan(P)['parts'][part]['release']
        if source.get('source_part_release_cycles')!=release:raise ValueError('root reset source release price mismatch')
        tw=gen_phys.LAYER_W[P.layer_budget['partition_signal_max']]/2
        hh=gen_phys.tap_pin_height(P,tn,pin)/2
        x,y=native['xy_um'];a=P.to_die(part,[x-tw,y-hh]);b=P.to_die(part,[x+tw,y+hh])
        rect=[min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0]),max(a[1],b[1])]
        distance=SP.hop(rect,roots[0]['rect_um'])
        if distance>405+1e-6:raise ValueError(f'local root reset native pin to all root FF bodies {distance:.3f}um exceeds405')
        return dict(errors=[],part=part,pin=pin,net=source['net'],source_part_release_cycles=release,
                    max_hop_um=distance,physical_qualified=False,phase_qualified=False)
    except (KeyError,ValueError,TypeError,StopIteration) as ex:
        errors.append(str(ex))
    return dict(errors=errors,physical_qualified=False,phase_qualified=False)
