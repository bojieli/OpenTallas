"""Arrival edges of host frames at the loader of every die on their way, from the lanes of the bound plan.

The booking states each frame where it leaves the link endpoint of a die (source pin of the lane ku_s_0N), in that die's own counter:

  host_link   [{adapter_id, load_edges: [header, body, COMMIT], word_edges: [[header, body], ...], ks_edge}], the dies passed in the order of
              transit_route, then the die the load is for (adapter_id DESTINATION)
              load_edges of the destination are in its boot counter, like hbc_book.boot_header_edge and boot_commit_edge

The loader (u_hbc, C part of s_0N) sees a frame ku_s_0N clocks later; the lane holds the relay stages of lepk_o0 of the LP part and of lepk_i0
of the C part.  write() puts these edges into the booking, check() computes them again from the plan the bookings name:

  bookings.host_arrival_plan  {path, sha256}, the sha256 has to be selected_physical_plan_fingerprint

A missing statement is a gap, the programme stays PARTIAL.  Another plan, a plan without the lane or an edge that differs stops the compile: a
frame that arrives beside its date is not reported by every die on the way."""
import copy
import hashlib
import json
from pathlib import Path

LANE = 'ku_s_0N'
DESTINATION = 'destination'
LOAD_BODY_GAP = 4                           # header to body of a load record, pipeline_boot.hbc_payload


def lane_cycles(plan):
    c = (((plan.get('latency') or {}).get('lanes') or {}).get(LANE) or {}).get('cycles')
    if type(c) is not int or c < 1:
        raise ValueError(f'HOST_ARRIVAL_LANE: the plan has no cycles for {LANE}, the way of a host word from the link to the loader')
    return c


def _edges(link, nwords):
    """[(name, edge)] of one die at the link endpoint"""
    load, words, ks = link.get('load_edges'), link.get('word_edges'), link.get('ks_edge')
    ok = isinstance(load, (list, tuple)) and len(load) == 3 and isinstance(words, (list, tuple)) and len(words) == nwords \
        and all(isinstance(w, (list, tuple)) and len(w) == 2 for w in words)
    out = [*zip(('load header', 'load body', 'load COMMIT'), load), *((f'host word {i} {n}', e) for i, w in enumerate(words) for n, e in zip(('header', 'body'), w)),
           ('KS', ks)] if ok else []
    if not out or not all(type(e) is int and e >= 0 for _, e in out):
        raise ValueError(f'HOST_ARRIVAL_LINK: edges at the link of {link.get("adapter_id")} are not fully stated')
    return out


def _dies(booking):
    want = [a['adapter_id'] for a in booking.get('transit_route') or []] + [DESTINATION]
    link = booking['host_link']
    if not isinstance(link, list) or [x.get('adapter_id') if isinstance(x, dict) else None for x in link] != want:
        raise ValueError(f'HOST_ARRIVAL_LINK: host_link has to name the dies {want} in this order')
    return link


def write(booking, plan):
    """copy of the booking with every arrival edge = edge at the link + lane"""
    lat, b = lane_cycles(plan), copy.deepcopy(booking)
    host, ks, way = b['host_slots'], b['ks_slots'], []
    for i, link in enumerate(_dies(b)):
        e = [x + lat for _, x in _edges(link, len(host))]
        load, words, last = e[:3], e[3:-1], e[-1]
        if link['adapter_id'] == DESTINATION:
            if load[1] - load[0] != LOAD_BODY_GAP:
                raise ValueError('HOST_ARRIVAL_LINK: body of the load record has to follow its header by 4 clocks at the destination')
            b['hbc_book'].update(boot_header_edge=load[0], boot_commit_edge=load[2])
            ks['receiver_edge'] = last
            for k, s in enumerate(host):
                s.update(receiver_header_edge=words[2 * k], receiver_body_capture_edge=words[2 * k + 1])
            continue
        way.append(dict(adapter_id=link['adapter_id'], first_frame_edge=e[0], last_frame_edge=e[-1], frames=len(e), load_edges=load))
        for k, s in enumerate(host):
            s['transit'][i].update(receiver_header_edge=words[2 * k], transit_body_edge=words[2 * k + 1])
        ks['transit'][i].update(receiver_header_edge=last)
    b['host_way'] = way
    return b


def _booked(booking, i, die):
    host, ks = booking['host_slots'], booking['ks_slots']
    if die == DESTINATION:
        h = booking['hbc_book']
        return [h['boot_header_edge'], h['boot_header_edge'] + LOAD_BODY_GAP, h['boot_commit_edge'],
                *(e for s in host for e in (s['receiver_header_edge'], s['receiver_body_capture_edge'])), ks['receiver_edge']]
    way = [w for w in booking.get('host_way') or [] if w.get('adapter_id') == die]
    if len(way) != 1 or len(way[0].get('load_edges') or ()) != 3:
        raise ValueError(f'HOST_ARRIVAL_DIFFERS: load record edges of {die} are not booked')
    return [*way[0]['load_edges'], *(e for s in host for e in (s['transit'][i]['receiver_header_edge'], s['transit'][i]['transit_body_edge'])),
            ks['transit'][i]['receiver_header_edge']]


def check(bookings, booking, root):
    """gaps of one load; raises when a stated date is not the one of the bound plan"""
    ref = bookings.get('host_arrival_plan')
    missing = [n for n, x in (('plan', ref), ('link_dates', booking.get('host_link'))) if not x]
    if missing:
        return [dict(cause=f'host_arrival_{n}_missing') for n in missing]
    raw = (Path(root) / ref['path']).read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != ref.get('sha256') or sha != bookings.get('selected_physical_plan_fingerprint'):
        raise ValueError(f'HOST_ARRIVAL_PLAN: {ref["path"]} ({sha[:12]}) is not the selected plan')
    lat = lane_cycles(json.loads(raw))
    for i, link in enumerate(_dies(booking)):
        die = link['adapter_id']
        for (name, e), booked in zip(_edges(link, len(booking['host_slots'])), _booked(booking, i, die)):
            if booked != e + lat:
                raise ValueError(f'HOST_ARRIVAL_DIFFERS: {name} at {die} is booked for {booked}, the plan gives {e} + {lat} = {e + lat}')
    return []
