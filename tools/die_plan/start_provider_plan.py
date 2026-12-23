#!/usr/bin/env python3
"""Attach actual emitted START stage geometry to the landing infrastructure graph.

The optional provider contract uses complete emitted flop row rectangles. Reach
is checked conservatively between every endpoint corner, not an invented point
inside an unplaced flop. This does not claim routed timing or clock-load closure.
"""
import argparse
import copy
import json
import math
from pathlib import Path
import schema as S
import start_cell_geom as G


def corners(rect):
    if len(rect) != 4 or not all(math.isfinite(float(x)) for x in rect) or rect[2] < rect[0] or rect[3] < rect[1]:
        raise ValueError('invalid physical provider rectangle')
    return [(rect[x], rect[y]) for x in (0, 2) for y in (1, 3)]


def hop(a, b):
    return max(sum(abs(x-y) for x,y in zip(p,q)) for p in corners(a) for q in corners(b))


def pin_rect(P, part, name):
    p = next(q for q in P.ptype(part)['clock']['landing_contract']['pins'] if q['name'] == name)
    xy = P.to_die(part, p['xy_um'])
    return list(xy) + list(xy)


def wavefront_pin_rect(P, part, name):
    """die point of a native registered output of the die reset wavefront (reset_route.scalar_pins), rounded exactly as
    start_tree_resolve.wavefront_exports writes it.  StopIteration when the type has no such pin."""
    import reset_route as RR
    q = next(x for x in RR.scalar_pins(P, P.parts[part]['type']) if x['name'] == name)
    xy = [round(v, 4) for v in P.to_die(part, q['xy_um'])]
    return xy + xy


def declared_raw_exports(P):
    """every declared registered raw reset export of the placed parts that is its own pin: [(part, port, rect, depth)];
    depth = the part's reset release at the exporting raw relay (head_start_reset_exports formula)."""
    import reset_tree as RT
    offsets = RT.wf_plan(P)['parts']
    out = []
    for pn, p in sorted(P.parts.items()):
        t = P.types[p['type']]
        rows = [r for r in t.get('reset_start_raw_exports', []) if not r.get('existing_port')]
        if not rows:
            continue
        tree = RT.for_type(P, p['type'])
        relays = {r['name']: r for r in (RT.start_relays(tree) if tree.get('start') else tree['relays'])}
        base = offsets[pn]['release'] - RT.release_clocks(tree) + RT.entry_stages(tree)
        for r in rows:
            relay = relays.get(r['instance'])
            if relay is None or relay['q'] != r['net']:
                raise ValueError(f"{pn}.{r['port']}: declared raw export differs from the type reset tree")
            out.append((pn, r['port'], pin_rect(P, pn, r['port']), base + relay['depth']))
    return out


def rehome_reset(raw, stages, plan_path=None, reach=405.0):
    """feed every stage's reset from the nearest DECLARED raw export of this plan (no type, pin or RTL change) and rewrite
    landing_network.start_tree uses / open to exactly those feeds.  -> (plan, stage manifest, report).  The report is
    geometry and reset release only; the root SETTLE guard (span + 4 <= settle) is checked, phase and timing are not."""
    P = S.Plan(raw, plan_path)
    exports = declared_raw_exports(P)
    if not exports:
        raise ValueError('plan declares no raw reset export')
    out, doc = copy.deepcopy(raw), copy.deepcopy(stages)
    chosen, over, hops, depth = {}, [], [], {}
    for s in doc['stages']:
        d, pn, port, rect, rel = min((hop(r, s['rect_um']), pn, port, r, rel) for pn, port, r, rel in exports)
        net = 'wr_' + ''.join(c if c.isalnum() or c == '_' else '_' for c in pn) + '__' + port
        chosen[pn, port] = net
        s['reset_source'] = dict(part=pn, port=port, type=P.parts[pn]['type'], raw_release=rel)
        s['reset_port'] = 'wrst_' + net[3:]
        s['reset_hop_um'] = round(d, 3)
        hops.append(d)
        depth[s['id']] = rel
        if d > reach + 1e-6:
            over.append(dict(stage=s['id'], part=pn, port=port, hop_um=round(d, 3)))
    roots = [s['id'] for s in doc['stages'] if s.get('root')]
    span = max(depth.values()) - min(depth[r] for r in roots) if roots else max(depth.values()) - min(depth.values())
    doc['reset_ports'] = {'wrst_' + n[3:]: dict(part=p, port=q) for (p, q), n in sorted(chosen.items())}
    st = out['clock']['landing_network']['start_tree']
    old = st.get('uses', [])
    raw_ports = {(pn, port) for pn, port, _, _ in exports}
    keep = [u for u in old if (u['part'], u['pin']) not in raw_ports]
    st['uses'] = sorted(keep + [dict(part=p, pin=q, net=n) for (p, q), n in chosen.items()],
                        key=lambda u: (u['part'], u['pin'], u['net']))
    st['open'] = ([o for o in st.get('open', []) if (o['part'], o['pin']) not in raw_ports]
                  + [dict(part=p, pin=q) for p, q in sorted(raw_ports - set(chosen))])
    settle = int(doc.get('root_settle', 0) or 0)
    report = dict(stages=len(doc['stages']), declared_exports=len(exports), exports_used=len(chosen),
                  raw_uses_before=sum((u['part'], u['pin']) in raw_ports for u in old), raw_uses_after=len(chosen),
                  uses_changed=len({(u['part'], u['pin']) for u in old} ^ {(u['part'], u['pin']) for u in st['uses']}),
                  max_hop_um=round(max(hops), 3), over_reach=len(over), over_reach_rows=over[:50],
                  raw_release_span=span, root_settle=settle, settle_guard_ok=bool(settle >= span + 4),
                  phase_timing_qualified=False)
    return out, doc, report


def move_output_stages(pv, limit=404.0):
    """a stage whose START output is over reach is re-sited between its parent stage and the part pin(s) when every
    one of its hops (parent, child stages, outputs, reset feed) then fits `limit`: no relay, no cycle, no sidecar
    change; only the die clock leg to the stage gets longer (the clock-tree owner's tap).  -> report rows."""
    import reach_relay_plan as RR

    by = {n['id']: n for n in pv['nodes']}
    kids, into, outs, resets = {}, {}, {}, {}
    for e in pv['edges']:
        if e.get('signal') == 'reset':
            resets.setdefault(e.get('dst_stage'), []).append(e)
        elif 'src_stage' in e and 'dst_stage' in e:
            kids.setdefault(e['src_stage'], []).append(e)
            into[e['dst_stage']] = e
        elif 'src_stage' in e:
            outs.setdefault(e['src_stage'], []).append(e)
        elif 'dst_stage' in e:
            into[e['dst_stage']] = e
    taken = RR.Grid([tuple(n['rect_um']) for n in pv['nodes']])
    rows = []
    for sid, es in sorted(outs.items()):
        if sid not in into or max(hop(e['src_rect_um'], e['dst_rect_um']) for e in es) <= 405:
            continue
        s, up = by[sid], into[sid]
        w = s['rect_um'][2] - s['rect_um'][0]
        n = int(s.get('flops') or math.ceil(w / RR.FLOP_W - 1e-6))      # the stage's own flop count; the width only for a manifest without one
        src = up['src_rect_um']
        fixed = ([src] + [e['dst_rect_um'] for e in es + kids.get(sid, [])]
                 + [e['src_rect_um'] for e in resets.get(sid, [])])
        ok = lambda r: all(hop(q, r) <= limit for q in fixed)
        a = RR.centre(src)
        far = max(es, key=lambda e: hop(src, e['dst_rect_um']))
        L = [RR._along(a, RR.centre(far['dst_rect_um']), f * sum(abs(x - y) for x, y in zip(a, RR.centre(far['dst_rect_um']))))
             for f in (.5, .55, .45, .6, .4, .65, .35, .7, .3)]
        r = next((q for q in (RR.free_rect((c[0] + dx, c[1] + dy), taken, ok, n=n, width=G.row_width_um(n))
                              for c in L for dx in (0, -20, 20, -60, 60) for dy in (0, -5.4, 5.4, -27, 27, -81, 81)) if q), None)
        if r is None:
            continue
        taken.add(tuple(r))
        old = s['rect_um']
        for e in pv['edges']:
            if e.get('dst_stage') == sid:
                e['dst_rect_um'] = r
            if e.get('src_stage') == sid:
                e['src_rect_um'] = r
        s['rect_um'] = r
        rows.append(dict(stage=sid, parts=sorted(e['part'] for e in es), moved_um=round(abs(old[0] - r[0]) + abs(old[1] - r[1]), 1),
                         clock_access_um=round(hop(list(s['clock_node_xy_um']) * 2, r), 1)))
    return rows


def relay_over_reach(raw, side, plan_path=None, trigger=405.0, move=True, outputs=True):
    """registered relays for every provider edge over `trigger` um (405 = the check's rule; reach_relay_plan's own
    generator trigger is 300); raw, side: a materialized plan + sidecar, copies are returned.  stage -> stage:
    reach_relay_plan.start_relays.  stage -> part START
    output: `output_relay` nodes on the L path to the pin (clocked from the feeding stage's node; +1 START cycle each,
    added to the part region's PAD).  raw reset export -> stage: `reset_relay` nodes (+1 raw release each).  The sidecar
    PADs are the count_align_plan --edge-pad input: K / n_nominal must be re-derived by the bind before the row is
    adopted.  -> (plan, sidecar, report)."""
    import reach_relay_plan as RR

    raw, side = copy.deepcopy(raw), copy.deepcopy(side)
    P = S.Plan(raw, plan_path) if plan_path else S.Plan(raw)
    pv = raw['clock']['landing_network']['start_tree']['provider']
    regions = side['count_aligned']['regions']
    moved = move_output_stages(pv) if move else []
    stage_rows = RR.start_relays(P, pv, regions, trigger=trigger)
    nodes = {n['id']: n for n in pv['nodes']}
    taken = RR.Grid([tuple(n['rect_um']) for n in pv['nodes']])
    new_edges, out_rows, rst_rows = [], [], []

    def chain(start, end, k, flops, tag):
        a, b = RR.centre(start), RR.centre(end)
        prev, rects = start, []
        for i, tg in enumerate(RR.targets(a, b, k)):
            ok = lambda r: hop(prev, r) <= RR.SITE_MAX and hop(r, end) <= RR.SITE_MAX * (k - i)
            r = next((q for q in (RR.free_rect((tg[0] + dx, tg[1] + dy), taken, ok, n=flops, width=G.row_width_um(flops))
                                  for dx in (0, -5, 5, -15, 15, -30, 30) for dy in (0, -2.7, 2.7, -10.8, 10.8, -27, 27))
                      if q), None)
            if r is None:
                raise ValueError(f'no relay site for {tag} near {tg}')
            taken.add(tuple(r))
            rects.append(r)
            prev = r
        return rects

    for e in pv['edges']:
        reset = e.get('signal') == 'reset'
        h = hop(e['src_rect_um'], e['dst_rect_um'])
        output = outputs and not reset and 'src_stage' in e and 'dst_stage' not in e and 'part' in e
        limit = trigger if output else 405.0
        if not ((output or (reset and 'part' in e and 'dst_stage' in e)) and h > limit + 1e-6):
            new_edges.append(e)
            continue
        k = max(1, math.ceil(h / RR.SITE_MAX))          # conservative corner hops: one more segment than distance/reach
        k = max(1, k - 1) if h / k <= RR.SITE_MAX * .9 else k
        if output:
            feed = nodes[e['src_stage']]
            rects = chain(e['src_rect_um'], e['dst_rect_um'], k, 1, e['net'])
            prev = feed
            for i, r in enumerate(rects, 1):
                rid = f"{feed['id']}_o_{e['part']}_{i}"
                n = dict(id=rid, region=f"{feed['region']}>{e['part']}#{i}", kind='output_relay', feeds=e['part'],
                         rect_um=r, clock_node=feed['clock_node'], clock_node_xy_um=feed['clock_node_xy_um'],
                         clock_port=f't_st_{rid}__clk', module=RR.START_RELAY_MODULE, flops=1, parent=prev['region'],
                         root=False)
                pv['nodes'].append(n)
                nodes[rid] = n
                new_edges.append(dict(src_stage=prev['id'], dst_stage=rid, src_rect_um=prev['rect_um'], dst_rect_um=r,
                                      max_hop_um=405, source_registered=True, capture_registered=True))
                prev = n
            new_edges.append(dict(e, src_stage=prev['id'], src_rect_um=prev['rect_um']))
            reg = regions.get(e['part'])
            if reg is not None:
                reg['pad'] = int(reg.get('pad', 0) or 0) + k
            out_rows.append(dict(part=e['part'], net=e['net'], stage=feed['id'], hop_um=round(h, 1), relays=k,
                                 part_region_padded=reg is not None))
        else:
            dst = nodes[e['dst_stage']]
            rects = chain(e['src_rect_um'], e['dst_rect_um'], k, 1, f"reset {dst['id']}")
            prev = e
            for i, r in enumerate(rects, 1):
                rid = f"{dst['id']}_rr{i}"
                n = dict(id=rid, region=f"{dst['region']}#rr{i}", kind='reset_relay', relay_for_reset=dst['region'],
                         rect_um=r, clock_node=dst['clock_node'], clock_node_xy_um=dst['clock_node_xy_um'],
                         clock_port=f't_st_{rid}__clk', module=RR.START_RELAY_MODULE, flops=1, parent=None, root=False)
                pv['nodes'].append(n)
                nodes[rid] = n
                if i == 1:
                    new_edges.append(dict(e, dst_stage=rid, dst_rect_um=r))
                else:
                    new_edges.append(dict(signal='reset', src_stage=prev['id'], dst_stage=rid, src_rect_um=prev['rect_um'],
                                          dst_rect_um=r, max_hop_um=405, source_registered=True, capture_registered=True))
                prev = n
            new_edges.append(dict(signal='reset', src_stage=prev['id'], dst_stage=dst['id'], src_rect_um=prev['rect_um'],
                                  dst_rect_um=dst['rect_um'], max_hop_um=405, source_registered=True,
                                  capture_registered=True))
            rst_rows.append(dict(stage=dst['id'], part=e['part'], pin=e['pin'], hop_um=round(h, 1), relays=k))
    pv['edges'] = new_edges
    # START cycles added to each node / part: relays on its path from the root
    kids = {}
    for e in new_edges:
        if e.get('signal') != 'reset' and 'src_stage' in e:
            kids.setdefault(e['src_stage'], []).append((e.get('dst_stage'), e.get('part')))
    added, todo = {}, [(n['id'], 0) for n in pv['nodes'] if n.get('root')]
    while todo:
        n, c = todo.pop()
        for d, part in kids.get(n, ()):
            if d is None:
                added[part] = c
            else:
                todo.append((d, c + (nodes[d].get('kind') in ('relay', 'output_relay'))))
    check_ = check(S.Plan(raw, plan_path) if plan_path else S.Plan(raw), pv)
    report = dict(moved_leaf_stages=len(moved), moved_rows=moved,
                  output_relay_parts_need_type_pad_strap=sorted({r['part'] for r in out_rows}), stage_relays=sum(r['relays'] for r in stage_rows), stage_edges=len(stage_rows),
                  output_relays=sum(r['relays'] for r in out_rows), output_edges=len(out_rows),
                  output_parts_without_region=[r['part'] for r in out_rows if not r['part_region_padded']],
                  reset_relays=sum(r['relays'] for r in rst_rows), reset_edges=len(rst_rows),
                  start_trigger_um=trigger, site_max_um=RR.SITE_MAX,
                  start_cycles_added_max_part=max(added.values() or [0]),
                  parts_with_added_start_cycles=sum(v > 0 for v in added.values()),
                  start_cycles_added_by_count={str(k): sum(v == k for v in added.values()) for k in sorted(set(added.values()))},
                  reset_release_cycles_added_max=max([r['relays'] for r in rst_rows] or [0]),
                  provider_check=dict(errors=len(check_['errors']), first=check_['errors'][:10],
                                      max_hop_um=check_['max_hop_um'], max_clock_access_um=check_['max_clock_access_um']),
                  data_cycles_added=0, count_align_rebind_required=True,
                  stage_rows=stage_rows, output_rows=out_rows, reset_rows=rst_rows)
    return raw, side, report


def materialize(raw, stages, plan_path=None):
    out = copy.deepcopy(raw)
    st = out['clock']['landing_network']['start_tree']
    if 'provider' in st:
        raise ValueError('START provider already materialized; regenerate from the clean plan')
    if stages.get('schema') != 'ot_start_stages/1':
        raise ValueError('unknown START provider manifest')
    P = S.Plan(out, plan_path) if plan_path else S.Plan(out)
    by = {s['region']: s for s in stages['stages']}
    ids = {s['id']: s for s in stages['stages']}
    if len(by) != len(stages['stages']) or len(ids) != len(by):
        raise ValueError('duplicate START provider stage')
    nodes = [dict(id=s['id'], region=s['region'], rect_um=s['rect_um'], clock_node=s['node_cell'],
                  clock_node_xy_um=s['node_xy_um'], clock_port=s['clock_port'], module=s['module'],
                  flops=s['flops'], parent=s['parent'], root=s['root'],
                  # start_stage_emit relays (R-REACH-1): relay stages and the stage they feed keep their chain fields
                  **{k: s[k] for k in ('relay_for', 'fed_by', 'relay_cycles') if k in s},
                  **({'kind': 'relay'} if s.get('relay') else {})) for s in stages['stages']]
    edges = []
    for s in stages['stages']:
        if s.get('fed_by',s['parent']) in by:
            p=by[s.get('fed_by',s['parent'])]
            edges.append(dict(src_stage=p['id'],dst_stage=s['id'],src_rect_um=p['rect_um'],dst_rect_um=s['rect_um']))
    for side in ('die_inputs','die_outputs'):
        for e in stages[side]:
            node=ids[e['stage']]
            part=e['src_part'] if side=='die_inputs' else e['dst_part']
            pin='cland_tstart_out' if side=='die_inputs' else 'cland_tstart_in'
            r=pin_rect(P,part,pin)
            edges.append(dict(net=e['net'],part=part,pin=pin,
                **(dict(dst_stage=node['id'],src_rect_um=r,dst_rect_um=node['rect_um']) if side=='die_inputs' else
                   dict(src_stage=node['id'],src_rect_um=node['rect_um'],dst_rect_um=r))))
    for e in stages.get('reset_inputs',[]):
        r=pin_rect(P,e['part'] if 'part' in e else e['src_part'],'cland_raw_reset_out')
        region=e.get('region')
        for node in stages['stages']:
            if node['parent'] == region:
                edges.append(dict(signal='reset',net=e['net'],part=e.get('part',e.get('src_part')),pin='cland_raw_reset_out',
                    dst_stage=node['id'],src_rect_um=r,dst_rect_um=node['rect_um']))
    # local raw-wavefront form (head_start_local_reset): each stage's reset comes from one registered raw export pin of a
    # type relay; the die net is the declared START use on that pin (an export that already drives a landing net: existing)
    uses={(u['part'],u['pin']):u['net'] for u in st.get('uses',[])}
    for s in stages['stages']:
        src=s.get('reset_source')
        if not src:continue
        key=(src['part'],src['port'])
        if src.get('wavefront'):
            # die reset wavefront form (S81, start_tree_resolve --reset-source wavefront): the stage is one more load on
            # the EXISTING die reset net of a native registered wavefront output; nothing is declared as a START use
            if not src.get('net'):raise ValueError(f"stage {s['id']}: wavefront reset source without its die net")
            edges.append(dict(signal='reset',part=key[0],pin=key[1],dst_stage=s['id'],src_rect_um=wavefront_pin_rect(P,*key),
                dst_rect_um=s['rect_um'],net=src['net'],existing=True,wavefront=True))
            continue
        edges.append(dict(signal='reset',part=key[0],pin=key[1],dst_stage=s['id'],src_rect_um=pin_rect(P,*key),
            dst_rect_um=s['rect_um'],**(dict(net=uses[key]) if key in uses else dict(existing=True))))
    # start_tree_resolve manifests: die reset relays (1 flop, own clock tap) between a raw export and a stage
    for s in stages['stages']:
        chain=s.get('reset_relays')
        if not chain:continue
        feed=next(e for e in edges if e.get('signal')=='reset' and e.get('dst_stage')==s['id'])
        edges.remove(feed)
        for i,r in enumerate(chain):
            nodes.append(dict(id=r['id'],region=f"{s['region']}#rr{i+1}",kind='reset_relay',relay_for_reset=s['region'],
                rect_um=r['rect_um'],clock_node=s['node_cell'],clock_node_xy_um=s['node_xy_um'],
                clock_port=f"t_st_{r['id']}__clk",module='ot_dp_rrelay',flops=1,parent=None,root=False))
        edges.append(dict(feed,dst_stage=chain[0]['id'],dst_rect_um=chain[0]['rect_um']))
        path=[dict(id=r['id'],rect_um=r['rect_um']) for r in chain]+[dict(id=s['id'],rect_um=s['rect_um'])]
        for u,v in zip(path,path[1:]):
            edges.append(dict(signal='reset',src_stage=u['id'],dst_stage=v['id'],src_rect_um=u['rect_um'],dst_rect_um=v['rect_um']))
    for e in edges:
        e.update(max_hop_um=405,source_registered=True,capture_registered=True)
    st['provider']=dict(form='emitted_start_stage_rows',nodes=nodes,edges=edges,
                        physical_qualified=False,rtl_module='ot_die_start_stages')
    return out


def wavefront_nets(P):
    """{(part, pin): die net} of every native registered wavefront output that drives a reset in the die reset network"""
    import reset_route as RR
    return {(e['src']['part'],e['src']['pin']):e['net'] for e in RR.network(P)['edges']}


def feed_region(n):
    """physical parent region of a provider node: a REACH relay (kind 'relay', R-REACH-1) is fed by its parent; a stage
    with relays on its parent edge is fed by its last relay ('fed_by'); else by its logical parent."""
    return n['parent'] if n.get('kind')=='relay' else n.get('fed_by',n['parent'])


def relay_chains(nodes):
    """errors of the REACH relay chains: every relay belongs to exactly one chain that runs from a stage's logical parent
    to that stage (relay_for), and the stage declares relay_cycles == chain length (count-aligned PAD of its region)."""
    errors=[];regions={n['region']:n for n in nodes};used=set()
    for n in nodes:
        if n.get('kind')=='relay':
            if n.get('root') or n.get('relay_for') not in regions or regions[n['relay_for']].get('kind')=='relay':
                errors.append(f"relay {n.get('id')}: needs relay_for = a materialized stage region and no root")
            continue
        if 'fed_by' not in n and not n.get('relay_cycles'):continue
        r=regions.get(n.get('fed_by'));k=0
        while r is not None and r.get('kind')=='relay' and r['region'] not in used:
            if r.get('relay_for')!=n['region']:errors.append(f"relay {r['id']}: relay_for {r.get('relay_for')} != {n['region']}");break
            used.add(r['region']);k+=1;r=regions.get(r['parent'])
        if r is None or r['region']!=n['parent'] or k<1 or k!=n.get('relay_cycles'):
            errors.append(f"stage {n.get('id')}: relay chain from {n.get('fed_by')} does not reach parent {n['parent']} "
                          f"in relay_cycles {n.get('relay_cycles')} relays (found {k})")
    for n in nodes:
        if n.get('kind')=='relay' and n['region'] not in used:errors.append(f"relay {n.get('id')}: not on its stage's chain")
    return errors


def check(P, contract):
    errors=[]
    nodes=contract.get('nodes',[]);edges=contract.get('edges',[])
    by={n['id']:n for n in nodes};regions={n['region']:n for n in nodes}
    if contract.get('form')!='emitted_start_stage_rows' or len(by)!=len(nodes) or len(regions)!=len(nodes):
        errors.append('invalid/duplicate emitted START provider nodes')
    clock_access=0
    roots=[n for n in nodes if n.get('root')]
    if len(roots)>1 or not nodes:errors.append('START provider requires a nonempty tree with at most one virtual root')
    errors+=relay_chains(nodes)
    for n in nodes:
        try:
            corners(n['rect_um'])
            xy=n['clock_node_xy_um']
            clock_access=max(clock_access,hop(list(xy)+list(xy),n['rect_um']))
            if n['flops']<=0 or not n.get('clock_node') or not n.get('clock_port'):raise ValueError('stage lacks flops or clock access')
            if n['parent'] is not None and n['parent'] not in regions:
                # Real-region launch parents are represented by rs_ boundary edges below.
                if not any(e.get('dst_stage')==n['id'] and e.get('pin')=='cland_tstart_out' for e in edges):
                    raise ValueError('stage parent is not materialized')
        except (KeyError,ValueError,TypeError) as ex:errors.append(f"stage {n.get('id')}: {ex}")
    boundary=set();incoming={n:0 for n in by};maximum=0;adj={n:[] for n in by};seeds={n['id'] for n in roots}
    wf=None;fed=set()
    for e in edges:
        try:
            a,b=e['src_rect_um'],e['dst_rect_um']
            for end,r in [('src_stage',a),('dst_stage',b)]:
                if end in e and (e[end] not in by or r!=by[e[end]]['rect_um']):raise ValueError('stage endpoint rectangle mismatch')
            if 'src_stage' in e and 'dst_stage' in e and e.get('signal')!='reset':
                if feed_region(by[e['dst_stage']])!=by[e['src_stage']]['region']:raise ValueError('START provider parent edge mismatch')
                adj[e['src_stage']].append(e['dst_stage'])
            if 'part' in e:
                reset=e.get('signal')=='reset'          # a raw reset export pin of any declared name drives a stage
                if not reset and e['pin'] not in ('cland_tstart_in','cland_tstart_out','cland_raw_reset_out'):raise ValueError('invalid START boundary pin')
                if e.get('wavefront'):
                    if not (reset and e.get('existing') and e.get('net')):raise ValueError('wavefront edge must be an existing die reset net')
                    wf=wavefront_nets(P) if wf is None else wf
                    if wf.get((e['part'],e['pin']))!=e['net']:raise ValueError('wavefront reset net differs from the die reset network')
                    r=wavefront_pin_rect(P,e['part'],e['pin'])
                else:
                    r=pin_rect(P,e['part'],e['pin'])
                if r!=(b if e['pin']=='cland_tstart_in' else a):raise ValueError('boundary pin geometry mismatch')
                if not e.get('existing'):boundary.add((e['part'],e['pin'],e['net']))
                if e['pin']=='cland_tstart_out':seeds.add(e['dst_stage'])
            if not(e.get('source_registered') and e.get('capture_registered')):raise ValueError('unregistered START edge')
            if e.get('max_hop_um')!=405:raise ValueError('START reach contract must retain405um')
            h=hop(a,b);maximum=max(maximum,h)
            if h>405+1e-6:raise ValueError(f'physical START row envelope hop {h:.3f}um exceeds405')
            if 'dst_stage' in e and e.get('signal')!='reset':incoming[e['dst_stage']]+=1
            if 'dst_stage' in e and e.get('signal')=='reset':fed.add(e['dst_stage'])
        except (KeyError,ValueError,TypeError,StopIteration) as ex:errors.append(str(ex))
    for n,c in incoming.items():
        if by[n].get('kind')=='reset_relay':continue
        if c!=(0 if by[n].get('root') else 1):errors.append(f'START stage {n} incoming edges {c}')
    seen=set();todo=list(seeds)
    while todo:
        n=todo.pop()
        if n not in seen:seen.add(n);todo.extend(adj[n])
    if seen!={n for n,x in by.items() if x.get('kind')!='reset_relay'}:errors.append('START provider has unreachable physical stages')
    if any(e.get('wavefront') for e in edges):
        # die reset wavefront form: no stage may be left without its registered reset feed
        dry=sorted(set(by)-fed)
        if dry:errors.append(f'START stages without a reset feed: {dry[:5]} ({len(dry)})')
    declared={(u['part'],u['pin'],u['net']) for u in P.clock['landing_network']['start_tree'].get('uses',[])}
    if boundary!=declared:errors.append('physical START provider boundary differs from declared START uses')
    return dict(errors=errors,stages=len(nodes),edges=len(edges),max_hop_um=maximum,max_clock_access_um=clock_access,physical_qualified=False,
                **({'relays':sum(n.get('kind')=='relay' for n in nodes)} if any(n.get('kind')=='relay' for n in nodes) else {}))


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('plan');ap.add_argument('stages');ap.add_argument('--out',required=True)
    ap.add_argument('--relay-sidecar',help='add reach relays (stage, output and reset edges); this sidecar gets the PADs, written to OUT.sidecar.json with OUT.relays.json')
    ap.add_argument('--relay-trigger-um',type=float,default=405.0)
    ap.add_argument('--rehome-reset',action='store_true',help='re-feed every stage reset from the nearest declared raw export of this plan and rewrite the START uses; writes OUT.stages.json + OUT.rehome.json')
    a=ap.parse_args();path=Path(a.plan);raw=S.load(path);stages=json.load(open(a.stages))
    if a.rehome_reset:
        raw,stages,rep=rehome_reset(raw,stages,path)
        Path(a.out).with_suffix('.stages.json').write_text(json.dumps(stages,indent=1))
        Path(a.out).with_suffix('.rehome.json').write_text(json.dumps(rep,indent=1))
        print(json.dumps({k:v for k,v in rep.items() if k!='over_reach_rows'}))
    raw=materialize(raw,stages,path)
    if a.relay_sidecar:
        raw,side,rel=relay_over_reach(raw,S.load(a.relay_sidecar),path,a.relay_trigger_um)
        Path(a.out).with_suffix('.sidecar.json').write_text(json.dumps(side))
        Path(a.out).with_suffix('.relays.json').write_text(json.dumps(rel,indent=1))
        print(json.dumps({k:v for k,v in rel.items() if not k.endswith('_rows') and k!='output_relay_parts_need_type_pad_strap'}))
    result=check(S.Plan(raw,path),raw['clock']['landing_network']['start_tree']['provider'])
    Path(a.out).write_text(json.dumps(raw));Path(a.out).with_suffix('.provider.json').write_text(json.dumps(result,indent=1));print(json.dumps(result))
    return bool(result['errors'])


if __name__=='__main__':raise SystemExit(main())
