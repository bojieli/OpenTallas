"""Host words on their way to a die need a quiet ring at every die they pass.

A die sends a host frame on through the merge in front of its link sender (dsdv_hostb_stage, slice s_0N).  A ring word of
that die in the same clock is dropped together with the host frame, and both dies' tokens are lost behind a fault.  So at
every die on the way the ring output must be quiet from the first to the last host frame of a load:

  before the first frame   MARGIN_BEFORE clocks: a full send queue of the link endpoint empties in that time.  Queue 512
                           words (parameter DT of ot_s81sl_lep_core), 0.764 words a clock (rate in the header of
                           ot_s81sl_slice_lep.sv).
  after the last frame     MARGIN_AFTER clocks: one register in the loader, two in the merge.

A die takes a host record only at distance 1, and every die that sends one on lowers the number by one: behind the head die
(0) stage S_k has k + 1.  This needs the stages cabled in order, as in connections_s81.csv.

User words are ring words: a load, job or RETURN frame may pass a die only while no user word leaves it, so the ring dates
have to contain them.  A RETURN frame passes every die up to the head and nothing books that way.  So every load record
states a return date in the past (at or before the epoch it loads): dsdv_hbc1_affine_book compares with ==, such a frame is
never sampled and never sent.  Sample and send date must differ, the loader refuses the record otherwise.

All dates of one die are in that die's own counter; nothing is converted here.  What is not stated is a gap, never quiet."""
import math
import re

SCHEMA = 'opentallas.s81.ring_output_dates.v1'
POINT = 'merge_input'                       # the dates are those at the merge, the way of the word to it (lanes, stages) included
QUEUE_WORDS, WORDS_PER_1000 = 512, 764
MARGIN_BEFORE = math.ceil(QUEUE_WORDS * 1000 / WORDS_PER_1000)
FORWARD = 3                                 # arrival at a die -> output of its merge: one register in the loader, two in the merge
MARGIN_AFTER = FORWARD
FRAME_GAP, BODY_LATEST = 4, 4000            # dsdv_hbc1_loader_id: host leaves 4 clocks between frames, a body comes within 4,000
NUMBERS = 16                                # running number of the job words, [417:414] (ID_RECORD 2)
HBC_FRAMES = 3                              # LOAD header, body, COMMIT


def _int(x):
    return type(x) is int and x >= 0


def _frames(host_slots, ks_slots, way):
    """edges of the booked frames (host word pairs, KS) at way point `way`; None if one is not booked"""
    out = []
    try:
        for s in host_slots:
            t = s['transit'][way]
            out.append((t['receiver_header_edge'], t['transit_body_edge']))
        out.append((ks_slots['transit'][way]['receiver_header_edge'],))
    except (KeyError, IndexError, TypeError):
        return None
    return out if all(_int(e) for f in out for e in f) else None


def _spacing(frames):
    """(two frames too close or out of order, body too late)"""
    e = [x for f in frames for x in f]
    return any(b - a < FRAME_GAP for a, b in zip(e, e[1:])), any(f[1] - f[0] > BODY_LATEST for f in frames if len(f) == 2)


def return_in_the_past(book):
    """True: this load record lets no RETURN frame out.  None: dates missing"""
    d = [book.get(k) for k in ('local_status_sample', 'local_return_send', 'local_epoch_at_config_body_capture')]
    return d[0] < d[1] <= d[2] if all(_int(x) for x in d) else None


def job_word_numbers(sets):
    """numbers of the job words the host sends to one die (ID_RECORD 2), one list per record set.

    sets: in order, dict(identity, accepted, old_context_ended, words).  The die starts again at 0 only with a COMMIT that takes
    effect.  It drops a repeated set (same identity while the old context has not ended) and a damaged one, and counts on; a host
    that starts again at 0 then loses a word without a fault, or gets fault 7."""
    n, active, out = 0, None, []
    for s in sets:
        if type(s.get('accepted')) is not bool or type(s.get('old_context_ended')) is not bool or not _int(s.get('words')) or s.get('identity') is None:
            raise ValueError('record set not fully stated: identity, accepted, old_context_ended, words')
        if s['accepted'] and (active is None or s['identity'] != active or s['old_context_ended']):
            n, active = 0, s['identity']
        if s['words'] and active is None:
            raise ValueError('job words before any accepted record set')
        out.append([(n + i) % NUMBERS for i in range(s['words'])])
        n = (n + s['words']) % NUMBERS
    return out


def ring_book(bookings):
    """(book by adapter, causes)"""
    b = bookings.get('ring_output_dates')
    if not isinstance(b, dict) or b.get('schema') != SCHEMA or not isinstance(b.get('adapters'), dict):
        return {}, ['ring_output_dates_missing']
    plan = bookings.get('selected_physical_plan_fingerprint')
    if not plan or b.get('physical_plan_fingerprint') != plan:
        return {}, ['ring_output_dates_not_of_the_selected_plan']
    if b.get('point') != POINT:
        return {}, ['ring_output_dates_taken_at_another_point']
    return b['adapters'], []


def dates_at_merge(booking, adapter):
    """(rows, causes): every frame of this load that die `adapter` sends on, dated at the output of its merge (next_ro), where the ring
    words are dated too.  rows = [{at, count, step, source}], the `host` group of calendar_order_check.py.  Load record frames come from
    host_way[].load_edges (header, body, COMMIT; arrival edges like the others).  Anything missing: no rows and a cause, never fewer rows."""
    route = [a.get('adapter_id') for a in booking.get('transit_route') or []]
    if route.count(adapter) != 1:
        return None, ['host_ring_die_not_on_the_way']
    host, i = booking['host_slots'], route.index(adapter)
    frames = _frames(host, booking['ks_slots'], i)
    ways = booking.get('host_way')
    ways = [w for w in ways if isinstance(w, dict) and w.get('adapter_id') == adapter] if isinstance(ways, list) else []
    load = ways[0].get('load_edges') if len(ways) == 1 else None
    if frames is None or not isinstance(load, (list, tuple)) or len(load) != HBC_FRAMES or not all(_int(e) for e in load):
        return None, ['host_ring_load_dates_unknown']
    names = [f'load record {n}' for n in ('header', 'body', 'commit')] + [f'host word {k} {n}' for k in range(len(host)) for n in ('header', 'body')] + ['KS']
    edges = [*load, *(e for f in frames for e in f)]
    if edges[0] != ways[0].get('first_frame_edge') or edges[-1] != ways[0].get('last_frame_edge'):
        return None, ['host_ring_load_dates_do_not_cover_the_frames']
    if any(b - a < FRAME_GAP for a, b in zip(edges, edges[1:])):
        return None, ['host_ring_frames_closer_than_4_clocks']
    return [dict(at=e + FORWARD, count=1, step=1, source=f'{adapter} {n}') for e, n in zip(edges, names)], []


def check(bookings, booking, copy='A'):
    """(gaps, record) of one load: the HBC records, the host words and the KS word of one job"""
    gaps, rec = [], dict(margin_before=MARGIN_BEFORE, margin_after=MARGIN_AFTER, way=[])
    gap = lambda cause, **k: gaps.append(dict(cause='host_ring_' + cause, **k))
    route, host = booking.get('transit_route') or [], booking['host_slots']
    here = [(s['receiver_header_edge'], s['receiver_body_capture_edge']) for s in host] + [(booking['ks_slots']['receiver_edge'],)]
    close, late = _spacing(here)
    if close:
        gap('frames_closer_than_4_clocks', at='destination')
    if late:
        gap('body_later_than_4000_clocks', at='destination')
    dist = booking.get('host_distance')
    if not _int(dist) or dist < 1:
        gap('distance_missing')
    elif dist - 1 != len(route):
        gap('way_incomplete', dies_passed=dist - 1, dies_booked=len(route))
    stage = re.fullmatch(r'S(\d{3})', str(booking.get('stage')))
    if not stage:
        gap('stage_unknown', stage=booking.get('stage'))
    elif _int(dist) and dist != int(stage[1]) + 1:         # another die would take the record, or none
        gap('distance_not_of_the_stage', stage=stage[0], distance=dist, needed=int(stage[1]) + 1)
    if copy != 'A':
        gap('no_way_to_copy_die', copy=copy)       # no die passes a host word to the second copy of a stage
    book = booking.get('hbc_book')
    past = return_in_the_past(book if isinstance(book, dict) else {})
    if past is None:
        gap('return_date_missing')
    elif book['local_status_sample'] >= book['local_return_send']:
        gap('return_dates_not_in_order', sample=book['local_status_sample'], send=book['local_return_send'])
    elif not past:
        gap('return_frame_not_in_the_past', send=book['local_return_send'], epoch=book['local_epoch_at_config_body_capture'])
    if not route:
        return gaps, rec
    ring, causes = ring_book(bookings)
    for c in causes:
        gap(c[5:] if c.startswith('ring_') else c)
    loads = booking.get('host_way')
    loads = {w.get('adapter_id'): w for w in loads if isinstance(w, dict)} if isinstance(loads, list) else {}
    for i, a in enumerate(route):
        name = a['adapter_id']
        w, frames = loads.get(name), _frames(host, booking['ks_slots'], i)
        if w is None or not _int(w.get('first_frame_edge')) or not _int(w.get('last_frame_edge')) or frames is None:
            gap('load_dates_unknown', adapter=name)
            continue
        first, last = w['first_frame_edge'], w['last_frame_edge']
        want = HBC_FRAMES + 2 * len(host) + 1
        if w.get('frames') != want:
            gap('load_frame_count', adapter=name, booked=w.get('frames'), needed=want)
        edges = [e for f in frames for e in f]
        if first > last or min(edges) < first or max(edges) > last:
            gap('load_dates_do_not_cover_the_frames', adapter=name, load=[first, last], frames=[min(edges), max(edges)])
            first, last = min(first, *edges), max(last, *edges)
        close, late = _spacing(frames)
        if close:
            gap('frames_closer_than_4_clocks', at=name)
        if late:
            gap('body_later_than_4000_clocks', at=name)
        lo, hi = first - MARGIN_BEFORE, last + MARGIN_AFTER
        rec['way'].append(dict(adapter=name, quiet=[lo, hi]))
        if causes:
            continue
        r = ring.get(name)
        known, words = (r.get('known'), r.get('intervals')) if isinstance(r, dict) else (None, None)
        pair = lambda x: isinstance(x, (list, tuple)) and len(x) == 2 and all(_int(v) for v in x) and x[0] <= x[1]
        if not pair(known) or not isinstance(words, list) or not all(pair(x) for x in words):
            gap('output_dates_unknown', adapter=name)
        elif not a.get('receiver_clock_identity') or r.get('receiver_clock_identity') != a['receiver_clock_identity']:
            gap('output_dates_in_another_clock', adapter=name)
        elif known[0] > max(lo, 0) or known[1] < hi:
            gap('output_dates_unknown', adapter=name, quiet=[lo, hi], known=list(known))
        else:
            hit = [list(x) for x in words if x[0] <= hi and x[1] >= lo]
            if hit:
                gap('not_quiet', adapter=name, quiet=[lo, hi], ring_words=hit[:4], count=len(hit))
    return gaps, rec
