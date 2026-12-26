"""User-tag windows of the S81 end LEPs, judged from the bound lanes.

A mu_c command opens a window of NB ring beats in u_lep (ot_s81sl_slice_lep g_mtx); each K_XB / K_XQ beat inside it gets the
command's user / position.  The beats carry no user on the ring side, so the RTL cannot see a window that opens on the wrong
beat: its fault `te` covers only a second command while a window is open and a beat of another kind.  When all commands are late
by the same k beats, k beats leave without a tag, every later window takes k beats of the next user, and nothing faults.
The program compiler therefore has to stop such a programme.

Edges (u_lep; IN_PIPE and ROS delay ro and mu_c alike and cancel):
  mu_c   visible at the seqhost pin after edge V            -> sampled at the LEP pin at  e = V + unit__seqhost__s_*_LP
  beat   visible at the hub C pin after edge B              -> sampled at the LEP pin at  a = B + kd_s_*   (+ 0 .. jitter)
  a beat belongs to the window of command e when a >= e + 1; the last beat of the window before may be sampled at a = e
Lanes per end LP: mu_c, the ring word towards the LP (kd: lepk_o0 -> lepk_i0; lepf: lepf_o0 = top data bit, the 1,103 others incl.
the valid ride kd), the ring word from the LP (ku: lepk_o0 -> lepk_i0 of the hub), and mu_rt where the LP returns it.
"""
from __future__ import annotations

import json
from pathlib import Path

from layer_prog import bound_ctl_lanes as BC

ENDS = ('0N', '0S', '7N', '7S')
RET = {'0N': 'ctrl__s_0N_LP__seqhost', '7N': 'unit__s_7N_LP__seqhost'}
KIND = {'XQ': 1, 'XB': 2}                         # K_XQ / K_XB of ot_s81sl_slice_lep
SCHEMA = 'opentallas.s81.mu_tag_window_book.v1'


def end_lanes(ep):
    """{role: lane name} of one end LP"""
    out = dict(mu_c=f'unit__seqhost__s_{ep}_LP', ring_in=f'kd_s_{ep}', ring_in_top=f'lepf__s_{ep}_C__s_{ep}_LP', ring_out=f'ku_s_{ep}')
    if ep in RET:
        out['mu_rt'] = RET[ep]
    return out


def load(bind):
    """{end LP: {role: bound stages}} from a bind (dir, bind_latency.json or its dict).  A lane that is missing, listed twice or
    not bound to its plan cycles raises ValueError, as does a ring word whose two lanes differ in depth (torn word)."""
    if isinstance(bind, (str, Path)):
        p = Path(bind)
        bind = json.loads((p / 'bind_latency.json' if p.is_dir() else p).read_text())
    rows = {}
    for b in bind.get('buses', []):
        rows.setdefault(b.get('lane'), []).append(b)
    out, bad = {}, []
    for ep in ENDS:
        out[ep] = {}
        for role, lane in end_lanes(ep).items():
            r = rows.get(lane, [])
            if len(r) != 1:
                bad.append(f'{lane} ({role}): {len(r)} bus rows in the bind, one expected')
                continue
            st, pc = r[0].get('bound_stages'), r[0].get('plan_cycles')
            if type(st) is not int or st < 0 or st != pc:
                bad.append(f'{lane} ({role}): bound_stages {st} != plan_cycles {pc}')
                continue
            out[ep][role] = st
        k, f = out[ep].get('ring_in'), out[ep].get('ring_in_top')
        if None not in (k, f) and k != f:
            bad.append(f's_{ep}: the ring word is torn, kd {k} stages (valid + 1,102 data bits) against lepf {f} (top data bit): '
                       f'{abs(k - f)} missing on {"lepf" if f < k else "kd"}')
    if bad:
        raise ValueError('tag window lanes: ' + '; '.join(bad))
    return out


def _int(d, k, where, low=None):
    v = d.get(k)
    if type(v) is not int or (low is not None and v < low):
        raise ValueError(f'{where}: {k} needs an integer' + ('' if low is None else f' >= {low}'))
    return v


def check(lanes, book, events=None):
    """problems of one end-LP window book against the bound lanes ([] = every beat gets its own user's tag).

    book = dict(schema, endpoint='0N'.., window_beats=NB, commands=[...], groups=[...])
      command  dict(user, position, pin_visible_after_edge=V)
      group    dict(user, position, kind='XB'|'XQ'|'other', tagged=bool, beats=n, first_edge, last_edge, jitter, jitter_source):
               the beats of one message at the hub C pin; `jitter` = the most cycles back-pressure can delay any of them
    `events` = mu_c rows of native_hwin_calendar.event_ledger for this end LP; they must be the commands of the book.
    Every group that passes the port must be listed, tagged or not.  A missing term raises ValueError; there are no defaults."""
    if not isinstance(book, dict) or book.get('schema') != SCHEMA:
        raise ValueError(f'tag window book of schema {SCHEMA} required')
    ep = book.get('endpoint')
    if ep not in lanes:
        raise ValueError(f'tag window book: endpoint {ep!r}')
    nb = _int(book, 'window_beats', 'tag window book', 1)
    t_c, t_k = lanes[ep]['mu_c'], lanes[ep]['ring_in']
    cmds, groups = [], []
    for i, c in enumerate(book.get('commands') or []):
        w = f's_{ep} command {i}'
        cmds.append(dict(user=_int(c, 'user', w, 0), position=_int(c, 'position', w, 0), e=_int(c, 'pin_visible_after_edge', w) + t_c))
    for i, g in enumerate(book.get('groups') or []):
        w = f's_{ep} group {i}'
        a, b, j, n = (_int(g, k, w, lo) for k, lo in (('first_edge', None), ('last_edge', None), ('jitter', 0), ('beats', 1)))
        if not str(g.get('jitter_source') or '').strip():
            raise ValueError(f'{w}: jitter without a source')
        if type(g.get('tagged')) is not bool or g.get('kind') not in (*KIND, 'other') or b - a < n - 1:
            raise ValueError(f'{w}: tagged / kind / edges malformed')
        if g['tagged'] and g['kind'] == 'other':
            raise ValueError(f'{w}: only XB / XQ beats can be tagged')
        groups.append(dict(user=_int(g, 'user', w, 0), position=_int(g, 'position', w, 0), tagged=g['tagged'], kind=g['kind'], beats=n,
                           lo=a + t_k, hi=b + t_k + j, first_hi=a + t_k + j, jitter=j, source=g['jitter_source'], index=i))
    if not groups and not cmds:
        raise ValueError(f's_{ep}: empty tag window book')
    bad = []

    def add(cause, missing=None, **kw):
        bad.append(dict(cause=cause, endpoint=ep, **({} if missing is None else dict(missing_cycles=missing)), **kw))

    if events is not None:
        have = sorted((c['e'] - t_c, c['user'], c['position']) for c in cmds)
        want = sorted((v['pin_visible_after_edge'], v['user'], v['position']) for v in events)
        if have != want:
            add('tag_window_commands_are_not_the_programme_events', programme=want[:8], book=have[:8])
    cmds.sort(key=lambda c: c['e'])
    groups.sort(key=lambda g: (g['lo'], g['hi']))
    # the variation of one message must not reach into the next one: no command date can separate them then
    for p, q in zip(groups, groups[1:]):
        if (p['tagged'] or q['tagged']) and q['lo'] <= p['hi']:
            add('tag_window_gap_smaller_than_arrival_variation', p['hi'] + 1 - q['lo'], users=[p['user'], q['user']],
                last_arrival=p['hi'], next_first_arrival=q['lo'], variation=p['jitter'], source=p['source'])
    tagged = [g for g in groups if g['tagged']]
    if len(cmds) != len(tagged):
        add('tag_window_command_count', commands=len(cmds), tagged_messages=len(tagged))
    for i, (c, g) in enumerate(zip(cmds, tagged)):
        k = groups.index(g)
        before = max((p['hi'] for p in groups[:k]), default=None)
        lim = dict(command_user=c['user'], message_user=g['user'], command_at_lep=c['e'],
                   earliest_at_lep=before, latest_at_lep=g['lo'] - 1, mu_c_stages=t_c, ring_in_stages=t_k)
        if (c['user'], c['position']) != (g['user'], g['position']):
            add('tag_window_opens_for_another_user', **lim)
        if g['beats'] != nb:
            add('tag_window_beat_count', beats=g['beats'], window_beats=nb, **lim)
        if c['e'] > g['lo'] - 1:
            add('tag_window_opens_after_the_first_beat', c['e'] - g['lo'] + 1, **lim)
        if before is not None and c['e'] < before:
            add('tag_window_opens_while_other_beats_arrive', before - c['e'], **lim)
    return bad


def rtl_model(lanes, book):
    """what u_lep does with the book at zero back-pressure: ([(message user, tag user or None)], te) - the reason for check()"""
    ep, nb = book['endpoint'], book['window_beats']
    cmd = {c['pin_visible_after_edge'] + lanes[ep]['mu_c'] + 1: c['user'] for c in book['commands']}
    beat = {}
    for g in book['groups']:
        for n in range(g['beats']):
            beat[g['first_edge'] + n + lanes[ep]['ring_in'] + 1] = (g['user'], g['kind'])
    left, tag, te, out = 0, None, False, []
    for x in range(min([*cmd, *beat]), max([*cmd, *beat]) + 1):     # x: edge on which mcq / rov of this cycle are used
        b = beat.get(x)
        if b:
            out.append((b[0], tag if left else None))
            te |= bool(left) and b[1] not in KIND
        if x in cmd:
            te |= bool(left) and not (b and left == 1)
            left, tag = nb, cmd[x]
        elif b and left:
            left -= 1
    return out, te


def calendar_countable(cal):
    """{} or a mark for a calendar whose crossing dates are no bound lanes.

    dv_mu_calendar(_phys) date every die crossing with the constant X_FLAT = 563 (453-cycle switched leg replaced by the leg of
    the hop class) +- RX_JIT = 2, measured on tb_xdie_s81_2.  The record is a throughput model; no programme date taken from it
    holds on a bound die.  A calendar made from bound lanes says so with crossing_source = 'bound_lanes'."""
    if cal.get('crossing_source') == 'bound_lanes':
        return {}
    return dict(cause='calendar_crossing_is_a_constant_not_countable', constant='X_FLAT 563 / RX_JIT 2 (dv_mu_calendar, dv_mu_calendar_phys)')


def resource_problems(bookings, root, resource, events):
    """problems of one physical resource (stage, copy, rank) in pipeline_boot: `events` = the mu_c rows of all its jobs.

    Foreign beats come from the other jobs of the resource, so the books cover the whole resource, not one job:
    bookings['native_mu_tag_window_books'] = [dict(resource=[stage, copy, rank], ends=[book, ...])], one book per end LP that
    gets a command.  Without a bind or a book the programme is not countable."""
    if not events:
        return []
    ref = bookings.get('native_mu_bind_latency')
    if not ref:
        return [dict(cause='native_MU_tag_window_lanes_not_bound', resource=list(resource))]
    rows = [r for r in bookings.get('native_mu_tag_window_books') or [] if r.get('resource') == list(resource)]
    if len(rows) != 1:
        return [dict(cause='native_MU_tag_window_book_missing', resource=list(resource), books=len(rows))]
    try:
        lanes = load(Path(root) / ref)
        books = {}
        for b in rows[0].get('ends') or []:
            if b.get('endpoint') in books:
                raise ValueError(f'two tag window books for {b.get("endpoint")}')
            books[b.get('endpoint')] = b
        need = {}
        for v in events:
            need.setdefault(v['endpoint_name'].removeprefix('s_'), []).append(v)
        miss = sorted(set(need) - set(books))
        if miss:
            return [dict(cause='native_MU_tag_window_book_missing', resource=list(resource), endpoints=miss)]
        return [dict(p, resource=list(resource)) for ep, b in sorted(books.items()) for p in check(lanes, b, need.get(ep, []))]
    except (ValueError, KeyError, TypeError, OSError) as exc:
        return [dict(cause='native_MU_tag_window_unqualified', resource=list(resource), detail=str(exc))]
