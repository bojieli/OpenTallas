#!/usr/bin/env python3
"""Order rules of the S81 end slices and of the seqhost rung, checked for a token calendar on the lanes of a die plan.

    calendar_order_check.py PLAN CALENDAR.json [--out RESULT.json] [--ring-dates DATES.json] [--leaf-routes ROUTES.json --bound-top TOP.v]
    exit 0 every rule was checked and holds, 1 a rule is broken, 2 unusable input, 3 what was given holds, but rules were not checked

These ports have no ready: when two words meet in one slot, one of them is lost and a sticky fault rises.  The dates of the
words come from the calendar, the way to the meeting point from the plan's lanes, so a new plan can break an old calendar.

CALENDAR (schema opentallas.s81.calendar_order.v1).  Every date is an edge at the SOURCE pin; a group is a list of
{at, count=1, step=1, source} (tags: also user, land, ab; elastic words from the link: early, late = how far the date can move).
  period            optional: the calendar repeats; every word is also laid one period later
  endpoints.<s_0N>  ring      words of the hub for the link (ro)
                    host      host words put into the ring at the merge of s_0N (same reference as ring), s_0N only
                    window    tag windows (mu_c at seqhost)
                    tree      tree words (tl from bk_sel; s_7N, s_7S: tp from bk_sel)
                    query     first beat of a 2-beat query word (qc from iqf), s_0N only
                    replay    replay commands (mu_rc at seqhost), with user
                    landed    link words that go to the landing store, date = write pin of the store, with user
                              "at": "after_landed" lets this tool place the command (see below)
                    landed_path  {plan_lanes, edges, rbl, lanes}: the dates of `landed` are edges at the start of the path to the
                              store; plan_lanes = names of the bound plan's lanes on it (cycles read from the plan, a missing one
                              stops); edges = the rest of the path up to the write pin of the store; rbl = 1 with the extra read register (RBL 1), else
                              0; lanes = collective lanes the words pass on that path.  RBL 1 costs 0 to 2 edges per lane
                              (measured, three dies, 60 % and 100 % load): the check holds for both ends
                    link      link words given to the ring in the same slot a replayed one would use (elastic)
                    tp_merge  words of s_0S for the tree at s_0N (tm); pair_b: link words of pair B, date = release (elastic)
  seqhost           north / south: own V commands, date = issue; vi_s / vi_n: words that pass, date = source pin
  bk_sel            south: words of the drain window, date = pin vo_s (`window` in the plan of lower_bk.py); vi_n: words that pass
                    southward, date = pin vo_s of seqhost.  Commands addressed to bk_sel itself (drain, tx job) end there: not in vi_n
  eng               own: row words, date = pins vo_s and vo_n (one date for both sides, 96 in a row, first one RETURN_AGE + 44 after f_ks);
                    vi_s / vi_n: words that pass, date = source pin (s_6S / s_6N)
  gunit             north / south: own words, date = pin vo_n / vo_s; vi_s / vi_n: words that pass, date = source pin (s_3S / s_3N)
                    a passing word is every word on the rung, control and result alike; an XQ or XB train has 4 fragments: count 4
  leaf_sums         sums of a slice over its five leaves: {slice, op: norm | engram, issue: [5 edges], source}; issue = the edge at which the
                    command of leaf 0..4 stands at the output of the slice's router u_xr
Rules:
  R1 ring, host, tree and query words never leave an end slice in the same slot
  R2 a tag window opens at least 2 edges before its first ring word, takes exactly NB words, no second one while open, no host word inside
  R3 a replay finds a complete message of its user, no replay while one runs, no landed word in a full store
  R4 a replayed word never meets a link word that goes straight to the ring
  R5 at s_0N a tp_merge word never meets a pair-B tree word
  R6 at seqhost a passing V word never meets an own V command; R7, R8, R9 the same at bk_sel, eng and gunit
  R10 the five partial sums of a command meet at the finish unit of the slice.  The way from the router to each leaf and back is read from
     the bound netlist: --leaf-routes = report of emitted_leaf_routes.py, --bound-top = the top it was made from (registers inside the
     leaves).  The lanes of the plan are not enough: registers of the slice behind the lane's landing are in no lane, and their number
     differs from leaf to leaf.  A report of another plan or one calculated from a table instead of traced stops the run
R2 is one edge stricter than the hardware on both sides; ring and window words must have fixed dates there (early /
late stop), a host word is judged over its whole range.
The clocks of two dies can differ in frequency, so a forwarded host word has no fixed arrival: a PASS holds for the `host` dates given
here and does not prove when the word really arrives.  A window that comes too late raises no fault, its first words stay untagged.
The constants of R1, R2 and R3 are measured (tools/s81_slice/lep_order.sh); those of R4 (one edge), R5 and R6 to R9 are read
from the RTL; R6 also agrees with a simulation of dsdv_seq_host.
A group that is absent is listed under not_checked; it is never assumed empty (write [] for "none", null stops the run).

--ring-dates writes the dates of the ring words of s_0N at the merge in front of its link sender (host words are merged in there;
schema opentallas.s81.ring_output_dates.v1, read by host_ring_quiet.py).  Tree, query and replayed words enter the sender behind the
merge and are not in it.  No file is written if a rule is broken.  The calendar has to state, nothing is assumed:
  ring_dates        {adapter, receiver_clock_identity, complete: [from, to]}: complete = edges between which `ring` holds every word
The merge (u_hbc in the C part of s_0N) is where the lane kd_s_0N starts, so the dates of `ring` and `host` are already dates at the
merge.  The landing in front of it (3 edges after the hub's ring output in T29.1, read from the source) is not in any lane: a calendar
written from the hub's output has to add it itself."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

SCHEMA = 'opentallas.s81.calendar_order.v1'
NB, MIN_LEAD = 80, 2
# edges from the input pin of the end slice to the slot in which the word is sent (ot_s81sl_slice_lep, IN_PIPE 1):
# measured by tools/s81_slice/lep_order.sh: ro 2 (face, rov), tl 3 (pin, face, iq_r), qc 3 after its second beat = 4 after the first
PIN_TO_SLOT = dict(ring=2, host=2, tree=3, query=4)
RBL_LATE = 2                                                # most edges RBL 1 adds per collective lane
AFTER = 'after_landed'
REPLAY_TO_SLOT = 5          # dsdv_mu_land: rc pin -> first word 4 edges, lep replay flop 1
TP_TO_CA, PAIR_B_TO_CA = 3, 2
# units that put own words on the V rung: rule, edges from input pin to output pin for a passing word,
# [(own group, edges from its date to the face, passing group, lane that brings those words)].  A date is the edge after which a word stands at a pin.
RUNG = dict(
    # dsdv_seq_host (the die has all five leaves): vi -> vo 6 + RL = 7; own: dv_layer_compile SEQ v_cmd_to_vo, + vo_s_land on the south face
    seqhost=('R6', 7, [('north', 7, 'vi_s', 'xtier__bk_sel__seqhost'), ('south', 8, 'vi_n', 'xtier__s_4N_C__seqhost')]),
    # dsdv_bk_g RF 7 behind the relay: BKSEL_TRANSIT; the die ties eg_n 0, so own words leave to the south only
    bk_sel=('R7', 5, [('south', 0, 'vi_n', 'xtier__seqhost__bk_sel')]),
    eng=('R8', 2, [('own', 0, 'vi_s', 'xtier__s_6S_C__eng'), ('own', 0, 'vi_n', 'xtier__s_6N_C__eng')]),       # ot_s81eng_xq: both sides at once
    gunit=('R9', 12, [('north', 0, 'vi_s', 'xtier__s_3S_C__gunit'), ('south', 0, 'vi_n', 'xtier__s_3N_C__gunit')]))     # norm_q_report bridges
TREE_LANE = dict(s_0N='tl__bk_sel__s_0N_LP', s_7N='tp__bk_sel__s_7N_LP', s_7S='tp__bk_sel__s_7S_LP')


class Bad(ValueError):
    pass


def lane(plan, name):
    c = (((plan.get('latency') or {}).get('lanes') or {}).get(name) or {}).get('cycles')
    if type(c) is not int or c < 0:
        raise Bad(f'plan latency.lanes has no cycles for {name}')
    return c


def words(rows, what, period=None):
    """[(lo, hi, row)] sorted; lo = hi unless the word is elastic"""
    out = []
    if not isinstance(rows, list):
        raise Bad(f'{what} is {json.dumps(rows)}: leave the group out if it is not known, write [] if there are no words')
    for i, r in enumerate(rows):
        for k, d in (('at', None), ('count', 1), ('step', 1), ('early', 0), ('late', 0)):
            v = r.get(k, d)
            if type(v) is not int or (k in ('count', 'step') and v < 1) or (k in ('early', 'late') and v < 0):
                raise Bad(f'{what}[{i}]: {k} {v!r}')
        if not str(r.get('source') or '').strip():
            raise Bad(f'{what}[{i}]: source missing')
        for shift in (0,) if period is None else (0, period):
            row = dict(r, first_word_at_pin=r['first_word_at_pin'] + shift) if 'first_word_at_pin' in r else r
            for n in range(r.get('count', 1)):
                e = r['at'] + shift + n * r.get('step', 1)
                out.append((e - r.get('early', 0), e + r.get('late', 0), row))
    return sorted(out, key=lambda x: x[:2])


def meet(a, b):
    """pairs of words of two groups that can share an edge; a, b = (name, [(lo, hi, row)])"""
    hits, j = [], 0
    A, B = a[1], b[1]
    longest = max((hi - lo for lo, hi, _ in B), default=0)
    for lo, hi, r in A:
        while j < len(B) and B[j][0] < lo - longest:
            j += 1
        k = j
        while k < len(B) and B[k][0] <= hi:
            if B[k][1] >= lo:
                hits.append(dict(edge=max(lo, B[k][0]), first=[a[0], r['source']], second=[b[0], B[k][2]['source']]))
            k += 1
    return hits


def shift(ws, n):
    return [(lo + n, hi + n, r) for lo, hi, r in ws]


def ring_lane(plan, ep):
    """both lanes of the ring word; the later one counts, a difference is a finding of its own"""
    a, b = lane(plan, f'kd_{ep}'), lane(plan, f'lepf__{ep}_C__{ep}_LP')
    return max(a, b), a != b


def windows(ring, wins, nb):
    """R2: ring / wins at the input pins of the end slice"""
    bad, todo = [], [e for e, _, _ in ring]
    i = 0
    free = None                                             # edge of the last word of the window before
    for lo, _, r in wins:
        while i < len(todo) and todo[i] <= lo:
            i += 1                                          # words before the window: not tagged
        if free is not None and lo <= free:
            bad.append(dict(edge=lo, what='second window while one is open', source=r['source']))
        mine = todo[i:i + nb]
        if len(mine) < nb:
            bad.append(dict(edge=lo, what=f'window gets {len(mine)} of {nb} ring words', source=r['source']))
            free = None if not mine else mine[-1]
            i += len(mine)
            continue
        if mine[0] - lo < MIN_LEAD:
            bad.append(dict(edge=lo, what=f'window opens {mine[0] - lo} edges before its first ring word', source=r['source']))
        want = r.get('first_word_at_pin')
        if want is not None and want != mine[0]:
            bad.append(dict(edge=lo, what=f'window tags the word at {mine[0]}, meant is {want}', source=r['source']))
        free = mine[-1]
        i += nb
    return bad


def host_in_window(ring, host, wins, nb):
    """R2: a host word while a tag window is open would be stamped as a word of the message"""
    bad, todo = [], [e for e, _, _ in ring]
    for lo, _, r in wins:
        mine = [e for e in todo if e > lo][:nb]
        last = mine[-1] if len(mine) == nb else None        # a window that never fills stays open
        bad += [dict(edge=max(e, lo), what='host word in an open tag window', source=h['source'], window=r['source'])
                for e, late, h in host if late >= lo and (last is None or e <= last)]
    return bad


def landed_at_pin(plan, rows, path):
    """landed words at the write pin of the store; path None = the calendar gives them there already"""
    if path is None:
        return rows
    if not isinstance(path, dict) or set(path) != {'plan_lanes', 'edges', 'rbl', 'lanes'}:
        raise Bad('landed_path needs plan_lanes, edges, rbl and lanes')
    names = path['plan_lanes']
    if not isinstance(names, list) or not names or len(set(names)) != len(names):
        raise Bad('landed_path.plan_lanes: names of the lanes of the plan')
    if any(type(path[k]) is not int for k in ('edges', 'rbl', 'lanes')) or path['edges'] < 0 or path['rbl'] not in (0, 1) or path['lanes'] < 1:
        raise Bad(f'landed_path {path}')
    late = RBL_LATE * path['rbl'] * path['lanes']
    way = path['edges'] + sum(lane(plan, n) for n in names)
    return [(lo + way, hi + way + late, r) for lo, hi, r in rows]


def leaf_ways(plan, routes, top):
    """{slice: {op: edges from the router to the finish unit, per leaf}}, registers counted in the netlist; the plan's lanes only check
    that the report belongs to this plan"""
    try:
        from . import leaf_transport as LT
    except ImportError:
        from layer_prog import leaf_transport as LT
    except ValueError as exc:                           # its tables are read for one define set: OT_S81_SELECTED_DEFINES
        raise Bad(f'leaf routes: {exc}')
    if routes.get('schema') != 'opentallas.s81.emitted_leaf_boundary_routes.v1' or routes.get('verdict') != 'PASS_SELECTED_BOUNDARY_WIRING':
        raise Bad('leaf routes: a report of emitted_leaf_routes.py is required')
    if 'derived_from_plan_offsets' in routes:
        raise Bad('leaf routes: the report was calculated from a table, not traced in the netlist')
    if hashlib.sha256(top).hexdigest() != routes.get('source_top_sha256'):
        raise Bad('leaf routes: the report was not made from this bound top')
    text, tab = top.decode(), {}
    for r in routes['leaves']:
        for total, own, name in (('xr_command_to_leaf_boundary_edges', 'local_command_edges', r['command_lane']),
                                 ('vn_b_partial_to_xr_input_edges', 'local_partial_edges', r['partial_lane'])):
            if r[own] < 0 or r[total] - r[own] != lane(plan, name):
                raise Bad(f'leaf routes: {name} has {r[total] - r[own]} edges in the report and {lane(plan, name)} in the plan')
        s = tab.setdefault(r['slice'], dict(dn={}, up={}, pdsk={}))
        if r['leaf'] in s['dn']:
            raise Bad(f'leaf routes: {r["slice"]} leaf {r["leaf"]} twice')
        for k, v in (('dn', 'xr_command_to_leaf_boundary_edges'), ('up', 'vn_b_partial_to_xr_input_edges'), ('pdsk', 'pdsk_edges')):
            s[k][r['leaf']] = r[v]
    out = {}
    for name, s in tab.items():
        if sorted(s['dn']) != [0, 1, 2, 3, 4]:
            raise Bad(f'leaf routes: {name} has leaves {sorted(s["dn"])}')
        params = re.findall(r'^\s*\w+\s*#\(([^;]*?)\)\s*' + re.escape(name) + r'\s*\(', text, re.M)
        if len(params) != 1:
            raise Bad(f'{len(params)} instances {name} in the bound top')
        s = LT.with_inner({name: {k: [v[i] for i in range(5)] for k, v in s.items()}}, {name: params[0]})[name]
        out[name] = dict(norm=LT.norm_totals(s), engram=LT.eng_totals(s))
    return out


def leaf_sums(rows, ways):
    """R10: (findings, slices without a sum of both kinds)"""
    bad, seen = [], set()
    if not isinstance(rows, list):
        raise Bad(f'leaf_sums is {json.dumps(rows)}: leave the group out if it is not known')
    for i, r in enumerate(rows):
        name, op, issue = r.get('slice'), r.get('op'), r.get('issue')
        if op not in ('norm', 'engram') or not isinstance(issue, list) or len(issue) != 5 or any(type(x) is not int for x in issue):
            raise Bad(f'leaf_sums[{i}]: op norm or engram and five issue edges')
        if not str(r.get('source') or '').strip():
            raise Bad(f'leaf_sums[{i}]: source missing')
        if name not in ways:
            raise Bad(f'leaf_sums[{i}]: {name} is not in the leaf routes')
        seen.add((name, op))
        at = [x + y for x, y in zip(issue, ways[name][op])]
        if len(set(at)) != 1:
            bad.append(dict(edge=max(at), what=f'the {op} partials of {name} reach the finish unit at {at}', source=r['source']))
    return bad, [f'{n} {op}' for n in sorted(ways) for op in ('norm', 'engram') if (n, op) not in seen]


def ring_dates(cal, plan_sha256):
    """the dates file of one die: every ring word of s_0N as [earliest, latest] at the merge input"""
    d, g = cal.get('ring_dates'), (cal.get('endpoints') or {}).get('s_0N') or {}
    if not isinstance(d, dict) or set(d) != {'adapter', 'receiver_clock_identity', 'complete'}:
        raise Bad('ring_dates needs adapter, receiver_clock_identity and complete')
    if any(not isinstance(d[k], str) or not d[k].strip() for k in ('adapter', 'receiver_clock_identity')):
        raise Bad('ring_dates: adapter and receiver_clock_identity are names')
    c = d['complete']
    if not isinstance(c, list) or len(c) != 2 or any(type(x) is not int for x in c) or c[0] > c[1]:
        raise Bad(f'ring_dates.complete {c!r}')
    if 'ring' not in g:
        raise Bad('s_0N.ring is not given')
    period, out = cal.get('period'), []
    early = max((r.get('early', 0) for r in g['ring']), default=0)
    late = max((r.get('late', 0) for r in g['ring']), default=0)
    for lo, hi, r in words(g['ring'], 's_0N.ring'):
        if period is None:
            out.append((lo, hi, r['source']))
            continue
        k = -((hi - c[0]) // period)                        # first repetition that ends inside the complete range
        while lo + k * period <= c[1]:
            out.append((lo + k * period, hi + k * period, r['source']))
            k += 1
    known = [c[0] + late, c[1] - early]         # a word from outside the range can move this far into it
    if known[0] > known[1] or known[0] < 0:
        raise Bad(f'ring_dates: nothing is known at the merge ({known})')
    out = sorted(w for w in out if w[1] >= known[0] and w[0] <= known[1])
    return dict(schema='opentallas.s81.ring_output_dates.v1', physical_plan_fingerprint=plan_sha256, point='merge_input',
                adapters={d['adapter']: dict(receiver_clock_identity=d['receiver_clock_identity'], known=known,
                                             intervals=[[max(a, 0), b] for a, b, _ in out], sources=[x for _, _, x in out])})


def place_replays(rows, landed, mu, nb):
    """rows with "at": "after_landed" get the earliest date at seqhost whose command finds the whole message in the store.
    One command per message, in the order of the messages; a user without a complete message left stops the run."""
    if not any(r.get('at') == AFTER for r in rows):
        return rows, []
    if not all(r.get('at') == AFTER for r in rows):
        raise Bad('replay: either every command is placed by this tool or none')
    if len(landed) != nb * len(rows):
        raise Bad(f'replay: {len(rows)} commands for {len(landed)} landed words, a message has {nb}')
    out = []
    for i, r in enumerate(rows):
        if r.get('count', 1) != 1:
            raise Bad(f'replay[{i}]: a placed command stands for one message')
        msg = landed[nb * i:nb * (i + 1)]
        if {w[2].get('user') for w in msg} != {r.get('user')}:
            raise Bad(f'replay[{i}]: message {i} is not one of user {r.get("user")}')
        out.append(dict(r, at=max(hi for _, hi, _ in msg) + 1 - mu))     # a word written at t counts from t + 1
    return out, [dict(source=r['source'], user=r.get('user'), at=r['at']) for r in out]


def landing(landed, replay, nb):
    """R3 with every landed word at its earliest and at its latest date"""
    first, played = landing_at([(lo, lo, r) for lo, _, r in landed], replay, nb)
    last, _ = landing_at([(hi, hi, r) for _, hi, r in landed], replay, nb)
    return first + [h for h in last if h not in first], played


def landing_at(landed, replay, nb):
    """R3: the landing store (one message): (findings, words it replays).  replay at the store's rc pin"""
    bad, out = [], []
    ev = sorted([(lo + 1, 0, r) for lo, _, r in landed] + [(lo + 1, 1, r) for lo, _, r in replay], key=lambda x: (x[0], -x[1]))
    cnt, user, busy_to = 0, None, None                      # registered state: a word written at t counts from t + 1
    for t, kind, r in ev:
        if busy_to is not None and t > busy_to:
            cnt, busy_to = 0, None
        if kind:
            if busy_to is not None:
                bad.append(dict(edge=t, what='replay while one is running', source=r['source']))
            elif cnt != nb or user != r.get('user'):
                bad.append(dict(edge=t, what=f'replay of user {r.get("user")}: store holds {cnt} of {nb} words of user {user}',
                                source=r['source']))
            else:
                busy_to = t + nb
                out += [(t - 1 + REPLAY_TO_SLOT + n,) * 2 + (r,) for n in range(nb)]
        elif cnt == nb:
            bad.append(dict(edge=t, what='landed word while the store is full', source=r['source']))
        elif cnt and user != r.get('user'):
            bad.append(dict(edge=t, what='landed word of another user', source=r['source']))
        else:
            cnt, user = cnt + 1, r.get('user')
    return bad, out


def check(plan, cal, ways=None):
    if cal.get('schema') != SCHEMA:
        raise Bad(f'calendar of schema {SCHEMA} required')
    period = cal.get('period')
    if period is not None and (type(period) is not int or period < 1):
        raise Bad('period')
    done, skipped, bad, placed = [], [], [], {}

    def note(rule, where, hits):
        done.append(f'{rule} {where}')
        bad.extend(dict(h, rule=rule, at=where) for h in hits)

    for ep, g in (cal.get('endpoints') or {}).items():
        if ep not in ('s_0N', 's_0S', 's_7N', 's_7S'):
            raise Bad(f'{ep} is no end slice')
        nb = g.get('nb', NB)
        g = {k: v for k, v in g.items() if k != 'nb'}
        path = g.pop('landed_path', None)
        if any(r.get('at') == AFTER for r in g.get('replay') or []):
            if path is None:
                raise Bad(f'{ep}: landed_path is needed to place a replay command')
            first = landed_at_pin(plan, words(g.get('landed') or [], f'{ep}.landed'), path)
            g['replay'], placed[ep] = place_replays(g['replay'], first, lane(plan, f'unit__seqhost__{ep}_LP'), nb)
        got = {k: words(g[k], f'{ep}.{k}', period) for k in g}
        if 'landed' in got:
            got['landed'] = landed_at_pin(plan, got['landed'], path)
        at = {}                                             # words at the input pins of the end slice
        if got.get('host') and ep != 's_0N':
            raise Bad(f'{ep} has no host input')
        if 'ring' in got or 'host' in got:
            d, torn = ring_lane(plan, ep)
            at.update({k: shift(got[k], d) for k in ('ring', 'host') if k in got})
            if torn:
                bad.append(dict(rule='R0', at=ep, what='ring word is torn in the plan, the later lane is used'))
        if got.get('tree') and ep not in TREE_LANE:
            raise Bad(f'{ep} has no tree input')
        if 'tree' in got:
            at['tree'] = shift(got['tree'], lane(plan, TREE_LANE[ep]) if got['tree'] else 0)
        if got.get('query') and ep != 's_0N':
            raise Bad(f'{ep} has no query input')
        if 'query' in got:
            at['query'] = shift(got['query'], lane(plan, 'qc__iqf__s_0N_LP') if got['query'] else 0)
        need = ['ring'] + (['host'] if ep == 's_0N' else []) + (['tree'] if ep in TREE_LANE else []) + (['query'] if ep == 's_0N' else [])
        for i, a in enumerate(need):
            for b in need[i + 1:]:
                if a in at and b in at:
                    note('R1', f'{ep} {a}/{b}', meet((a, shift(at[a], PIN_TO_SLOT[a])), (b, shift(at[b], PIN_TO_SLOT[b]))))
                else:
                    skipped.append(f'R1 {ep} {a}/{b}')
        mu = lane(plan, f'unit__seqhost__{ep}_LP')
        if 'window' in got and 'ring' in at:
            for k in ('window', 'ring') if got['window'] else ():
                if any(lo != hi for lo, hi, _ in got.get(k, [])):
                    raise Bad(f'{ep}.{k}: R2 needs fixed dates, no early or late')
            wins = shift(got['window'], mu)
            note('R2', ep, windows(at['ring'], wins, nb))
            if 'host' in at:
                note('R2', f'{ep} host', host_in_window(at['ring'], at['host'], wins, nb))
            elif ep == 's_0N':
                skipped.append(f'R2 {ep} host')
        else:
            skipped.append(f'R2 {ep}')
        if 'landed' in got and 'replay' in got:
            hits, played = landing(got['landed'], shift(got['replay'], mu), nb)
            note('R3', ep, hits)
            if 'link' in got:
                note('R4', ep, meet(('replay', played), ('link', got['link'])))
            else:
                skipped.append(f'R4 {ep}')
        else:
            skipped += [f'R3 {ep}', f'R4 {ep}']
        if ep == 's_0N':
            if 'tp_merge' in got and 'pair_b' in got:
                tm = shift(got['tp_merge'], lane(plan, 'tp__s_0S_LP__s_0N_LP') + TP_TO_CA)
                note('R5', ep, meet(('tp_merge', tm), ('pair_b', shift(got['pair_b'], PAIR_B_TO_CA))))
            else:
                skipped.append(f'R5 {ep}')
    skipped += [f'all rules at {e}' for e in ('s_0N', 's_0S', 's_7N', 's_7S') if e not in (cal.get('endpoints') or {})]
    for unit, (rule, transit, sides) in RUNG.items():
        g = cal.get(unit) or {}
        known = {x[k] for x in sides for k in (0, 2)}
        if set(g) - known:
            raise Bad(f'{unit}: unknown groups {sorted(set(g) - known)}, known are {sorted(known)}')
        for own, edges, via, name in sides:
            if own in g and via in g:
                a = shift(words(g[own], f'{unit}.{own}', period), edges)
                b = shift(words(g[via], f'{unit}.{via}', period), lane(plan, name) + transit)
                note(rule, f'{unit} {own}/{via}', meet((own, a), (via, b)))
            else:
                skipped.append(f'{rule} {unit} {own}/{via}')
    if 'leaf_sums' in cal and ways is not None:
        hits, missing = leaf_sums(cal['leaf_sums'], ways)
        note('R10', f'leaf sums of {len(ways)} slices', hits)
        skipped += [f'R10 {x}' for x in missing] + ([f'R10 {16 - len(ways)} slices without leaf routes'] if len(ways) < 16 else [])
    else:
        skipped.append('R10 leaf sums: ' + ('no leaf routes of the bound netlist' if 'leaf_sums' in cal else 'not in the calendar'))
    return dict(schema='opentallas.s81.calendar_order_result.v1', result='FAIL' if bad else 'PASS' if not skipped else 'INCOMPLETE',
                checked=done, not_checked=skipped, findings=len(bad), first=bad[:20],
                replay_placed=placed)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('plan', type=Path)
    ap.add_argument('calendar', type=Path)
    ap.add_argument('--out', type=Path)
    ap.add_argument('--ring-dates', type=Path)
    ap.add_argument('--leaf-routes', type=Path, help='report of emitted_leaf_routes.py for the bound netlist of this plan (R10)')
    ap.add_argument('--bound-top', type=Path, help='the die top that report was made from')
    a = ap.parse_args(argv)
    if (a.leaf_routes is None) != (a.bound_top is None):
        ap.error('--leaf-routes and --bound-top belong together')
    raw = a.plan.read_bytes()
    try:
        plan, cal = json.loads(raw), json.loads(a.calendar.read_text())
        ways = leaf_ways(plan, json.loads(a.leaf_routes.read_text()), a.bound_top.read_bytes()) if a.leaf_routes else None
        r = check(plan, cal, ways)
        dates = ring_dates(cal, hashlib.sha256(raw).hexdigest()) if a.ring_dates else None
    except Bad as exc:
        print(f'UNUSABLE: {exc}', file=sys.stderr)
        return 2
    r.update(plan_sha256=hashlib.sha256(raw).hexdigest(), calendar_sha256=hashlib.sha256(a.calendar.read_bytes()).hexdigest())
    if a.leaf_routes:
        r['leaf_routes_sha256'] = hashlib.sha256(a.leaf_routes.read_bytes()).hexdigest()
    text = json.dumps(r, indent=1)
    if a.out:
        a.out.write_text(text + '\n')
    print(text)
    if dates and r['findings']:
        print('a rule is broken: no ring dates written', file=sys.stderr)
    elif dates:
        dates.update(calendar_sha256=r['calendar_sha256'], order_check=dict(result=r['result'], not_checked=r['not_checked']))
        a.ring_dates.write_text(json.dumps(dates, indent=1) + '\n')
    return {'PASS': 0, 'FAIL': 1, 'INCOMPLETE': 3}[r['result']]


if __name__ == '__main__':
    raise SystemExit(main())
