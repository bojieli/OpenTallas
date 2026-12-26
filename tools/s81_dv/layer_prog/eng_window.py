#!/usr/bin/env python3
"""Who may be on a memory channel while an Engram window is open.

The Engram lookup waits a fixed WAIT for its rows.  A row that queues behind other words is late: the lookup refuses it and sets its fault bit;
too many words on a channel overflow the landing FIFO (fault bits at tap and controller).  Either way the job aborts, so the compiler keeps the
channel free.  Rule of the S81 RTL and service owners, 12-26, counted in memory WORDS (a read of several words counts with all of them: a
refresh can close the row between two of them):
  1. at the start of an Engram window at most OPEN_MAX open words on a channel, all readers together;
  2. no other request into that channel until the last Engram request of the window has been accepted;
  3. open words + Engram words on a channel at most FIFO (the controller's landing FIFO, shared by all readers).
Writes go through the same queue: they count as open, none may be waiting at the window start, and rule 2 holds for them too.
A reader whose number of open words is not known counts with its hardware limit (FIFO when that is not known either) until its last answer
is due; when that date is not known either, until ANSWER after its last request.

A reader is a dict: name, first / last (first and last request edge), done (edge of the last answer, None = unknown), open (most open words on
one channel, None = unknown), limit (hardware limit in words, None = unknown), channels (list, None = all 32), writes (True = it also writes).

The rule holds only for a lookup that waits WAIT: check_bound() stops for a bound engine core that waits less, or whose wait is not known.

check() is called for every layer.  The lookup runs long before its layer and, with several users, while the die still reads for an earlier token,
which one layer's compile cannot see.  So each layer writes its readers and windows into FILE, and token_check() (called by
tokfunc/compile_layers.sh through main()) checks every die with all layers and all users on it.  A layer with an Engram window is "not
countable" in its manifest, and require() (called by tokfunc/run_layers.py) stops, until a token check has cleared that very programme.

    eng_window.py --stage-map MAP --out RECORD PROGRAMME_DIR ...        rc 1: a read in a window
"""
import argparse
import gzip
import hashlib
import json
import math
import re
import sys
from pathlib import Path

WAIT = 4096                  # edges the lookup waits for its rows (dsdv_eng_rr RETURN_AGE after the boot frame)
OPEN_MAX = 4                 # rule 1, for a wait of WAIT
FIFO = 24                    # rule 3
WORDS = 6                    # Engram requests on one channel in one window: 6 rows, the 9 atoms of a row on 9 channels
FIRST_REQUEST = 26           # token start (f_ks) -> first request (lower_eng)
# Calculated bounds of S81-RTL-MAIN, hub evidence S81-RTL-MAIN/engram-1226 (no waiting write, response queue never full):
# token start -> last request accepted, by the open words ahead.  4 words: 1,231 measured (406 + 825) on the T29.1 lanes, in RTL simulation and
# not on a bound die (hub evidence SVC-RTL/h3-engram-bound-1226/accept/ACCEPT-RESULT.txt).  406 = first request at its channel, 825 = first to
# last request there; both are the longest found, not a proof.  The rest is room for the tap stages of T30 (estimate).
# 5 words: about 1,490 (estimate), more than 1,400.  So a new OPEN_MAX needs its own entry here.
LAST_ACCEPTED = {4: 1400}[OPEN_MAX]
# last request -> its answer with a full channel: way there and back, refresh already due + reading out, words of other lanes on their way, each word
# 848 = path through the whole tap chain on the T29.1 lanes, measured by SVC-RTL in RTL simulation (h3-engram-bound-1226/PATH-RESULT.txt); not on a bound die
ANSWER = 848 + 70 + 134 + 260 * FIFO
CHANNELS = 32
FILE = 'hbm_readers.json'
SCHEMA, TOKEN_SCHEMA = 'opentallas.s81.hbm_readers.v1', 'opentallas.s81.engram_token_check.v1'
LIMIT = 'Engram window not checked against the readers of the whole token (eng_window.token_check)'


class EngramWindowError(ValueError):
    pass


def _reader(r):
    first, last, done = r.get('first'), r.get('last'), r.get('done')
    for k, v in (('first', first), ('last', last), *((k, r[k]) for k in ('done', 'open', 'limit') if r.get(k) is not None)):
        if type(v) is not int:
            raise EngramWindowError(f'ENGRAM_READER: {r.get("name")}: {k} {v!r} is no number of edges')
    if last < first or done is not None and done < last:
        raise EngramWindowError(f'ENGRAM_READER: {r.get("name")}: first {first}, last {last}, done {done} are not in order')
    ch = range(CHANNELS) if r.get('channels') is None else r['channels']
    if not ch or any(type(c) is not int or not 0 <= c < CHANNELS for c in ch):
        raise EngramWindowError(f'ENGRAM_READER: {r.get("name")}: channels {r.get("channels")!r}')
    limit = FIFO if r.get('limit') is None else r['limit']
    return dict(name=str(r.get('name')), first=first, last=last, until=last + ANSWER if done is None else done, writes=bool(r.get('writes')),
                open=limit if r.get('open') is None else r['open'], channels=set(ch))


def check(starts, readers, words=WORDS):
    """stop when a reader breaks the rule in the window of one of the token starts; every violation is named"""
    readers, bad, in_wait = [_reader(r) for r in readers], [], set()
    times = sorted(starts)
    bad += [f'ENGRAM_II: lookups start at {x} and {y}, one lookup takes {WAIT + 64} edges' for x, y in zip(times, times[1:]) if y - x < WAIT + 64]
    for t in sorted(set(starts)):
        a, b = t + FIRST_REQUEST, t + LAST_ACCEPTED
        found = {}
        for c in range(CHANNELS):
            here = [r for r in readers if c in r['channels']]
            held = [r for r in here if r['first'] <= a < r['until'] and r['open']]
            n = sum(r['open'] for r in held)
            who = ' + '.join(f'{r["name"]} {r["open"]}' for r in held)
            if n > OPEN_MAX:
                found.setdefault(f'ENGRAM_OPEN_WORDS: {n} open words at the window start, at most {OPEN_MAX} ({who})', []).append(c)
            if n + words > FIFO:
                found.setdefault(f'ENGRAM_FIFO: {n} open words + {words} Engram words, at most {FIFO} ({who})', []).append(c)
            for r in held:
                if r['writes']:
                    found.setdefault(f'ENGRAM_WRITE: {r["name"]} may have a write waiting at the window start', []).append(c)
            for r in here:
                if b < r['first'] <= a + WAIT + 64:
                    in_wait.add(f'{r["name"]} from {r["first"]}, window start {a}')
                if r['first'] <= b and r['last'] >= a:
                    found.setdefault(f'ENGRAM_OTHER_READ: {r["name"]} requests in {r["first"]}..{r["last"]}', []).append(c)
        bad += [f'{k}; window {a}..{b}, ' + ('all channels' if len(c) == CHANNELS else 'channels ' + ','.join(map(str, c))) for k, c in found.items()]
    if bad:
        raise EngramWindowError(' | '.join(bad))
    return dict(windows=len(set(starts)), readers=len(readers), in_wait=sorted(in_wait))


def check_wait(record, written=None):
    """record: function -> the entry of the bound engine core (lower_eng.core_wait: read from the finished core, never a default).  written: the wait
    a boot word of the programme loads (none does today); it counts instead of the built-in one, if the record says that the core loads it"""
    try:
        core = record()
        name, got = f'{core["module"]} database {core["db_sha12"]} ({core["lib"]})', core['return_age']
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise EngramWindowError(f'ENGRAM_WAIT_UNKNOWN: the wait of the bound engine core is not known: {e}') from None
    if written is not None:
        if core.get('boot_loads') is not True or type(written) is not int:
            raise EngramWindowError(f'ENGRAM_WAIT_UNKNOWN: the programme writes the wait {written!r}, but the record of {name} does not say that the core loads it')
        got = written
    if type(got) is not int or got < WAIT:
        raise EngramWindowError(f'ENGRAM_WAIT: engine core {name} waits {got} edges for its rows, needs {WAIT}; {WAIT} itself is enough only with at most '
                                f'{OPEN_MAX} open words on a channel (with 23 open an answer 4,160 edges old was seen)')
    return dict(core=name, wait=got)


def check_bound(ops, eng, plan):
    """compile of a placed die: stop when a layer with an Engram lookup is bound to an engine core that waits too short.  eng = lower_eng"""
    if not any(re.search(x, o['op']) for o in ops for x in eng.OPS):
        return None

    def record():
        raw = Path(plan).read_bytes()
        return eng.core_wait(json.loads(gzip.decompress(raw) if raw[:2] == b'\x1f\x8b' else raw))
    return check_wait(record)


def unlisted(ops, readers):
    """jobs of the layer that read the memory but are not lowered (no fixtures, say), so that nobody knows when"""
    import lower_idx
    import lower_svc
    jobs = {'attention job': lower_svc.OPS, 'index scan': lower_idx.OPS}
    return [k for k, rx in jobs.items() if any(re.search(x, o['op']) for o in ops for x in rx) and not any(r['name'].startswith(k) for r in readers)]


def layer_record(layer, starts, readers, token_edge=None, workload=None, open_jobs=()):
    """token_edge: edge of the layer's zero in the token, from the solve of the whole token"""
    return dict(schema=SCHEMA, layer=layer, workload=workload, token_edge=token_edge, engram_starts=sorted(set(starts)), readers=readers, unlisted=list(open_jobs))


def add_limit(limits, starts):
    """the manifest entry of a layer: with an Engram window it does not count before the check of the whole token"""
    return dict(limits=sorted({*limits.get('limits', []), LIMIT}), countable=False) if starts else limits


def _load(d):
    """(record, users per copy of the die or None, period, identity) of a layer programme"""
    f, m = Path(d) / FILE, Path(d) / 'prog/mu_slots.json'
    try:
        raw = f.read_bytes()
        r = json.loads(raw)
        cal = m.read_bytes() if m.exists() else b''
        mu = json.loads(cal) if cal else None
    except (OSError, ValueError) as e:
        raise EngramWindowError(f'ENGRAM_TOKEN: {f} or {m.name} not readable ({type(e).__name__}): the readers of this programme are unknown') from None
    if r.get('schema') != SCHEMA:
        raise EngramWindowError(f'ENGRAM_TOKEN: {f} has schema {r.get("schema")!r}')
    users = None
    if mu is not None:
        users = {}
        for x in mu['rows']:
            users.setdefault(x['copy'], []).append(x['start'])
    return r, users, mu and mu['period'], hashlib.sha256(raw + cal).hexdigest()


def _repeat(starts, readers, users, period):
    """windows of one period, and every reader of any user that can touch them; dates may be fractions of an edge, so readers grow to whole ones"""
    starts = sorted(t + s for t in starts for s in users)
    if not starts:
        return [], []
    lo, hi, out = starts[0], starts[-1] + period + WAIT + 64, []
    for r in readers:
        end = r['last'] + ANSWER if r.get('done') is None else r['done']
        for s in users:
            for k in range(math.ceil((lo - end - s) / period), math.floor((hi - r['first'] - s) / period) + 1):
                d = s + k * period
                out.append(dict(r, name=f'{r["name"]} (user start {s}, period {k:+d})', first=math.floor(r['first'] + d), last=math.ceil(r['last'] + d),
                                done=None if r.get('done') is None else math.ceil(r['done'] + d)))
    return [math.floor(t) for t in starts] + [math.floor(starts[0] + period)], out


def token_check(programmes, others=()):
    """one die: programmes = folders of all its layer programmes; others: readers that no layer programme lists, dated in token edges.
    -> their entries for require()"""
    starts, readers, files, seen, clocks = [], list(others), [], set(), []
    for d in programmes:
        r, users, period, ident = _load(d)
        edge = r.get('token_edge')
        if type(edge) is not int:
            raise EngramWindowError(f'ENGRAM_TOKEN: {d}: token edge {edge!r} is no whole number')
        starts += [t + edge for t in r['engram_starts']]
        for x in r['readers']:
            readers.append(dict(x, name=f'{r["layer"]} {x["name"]}', **{k: x[k] + edge for k in ('first', 'last', 'done') if x.get(k) is not None}))
        seen.add(r.get('workload'))
        clocks.append((users, period))
        files.append(dict(sha256=ident, layer=r['layer'], edge=edge))
    if len(seen) > 1 or any(c != clocks[0] for c in clocks):
        raise EngramWindowError(f'ENGRAM_TOKEN: programmes of one die from different workloads or calendars: {", ".join(map(str, programmes))}')
    users, period = clocks[0]
    if users is None:
        check(starts, readers)
    else:
        for x in users.values():                                  # the copies of a layer are different dies
            check(*_repeat(starts, readers, x, period))
    return [dict(f, tokens='one at a time' if users is None else 'multi-user calendar') for f in files]


def dies(stage_map):
    """layer -> its dies: the stages that hold its attention part, where the memory jobs and the lookup run"""
    out = {}
    for s in json.loads(Path(stage_map).read_text())['stages']:
        if s.get('dense_layer') is not None:
            out.setdefault(f'L{s["dense_layer"]}', set()).add(s['stage'])
    return out


def check_programmes(folders, stage_map):
    """all dies -> record for require(): `programmes` are cleared, `open` are not checked and why"""
    where, groups, cleared, not_checked = dies(stage_map), [], [], []
    for d in folders:
        r, users, _, _ = _load(d)
        if r['layer'] not in where:
            raise EngramWindowError(f'ENGRAM_TOKEN: {r["layer"]} is on no die of {stage_map}')
        here, mine = where[r['layer']], [str(d)]
        for g in [g for g in groups if g[0] & here and g[1] == (users is None)]:
            here, mine = here | g[0], g[2] + mine
            groups.remove(g)
        groups.append((here, users is None, mine))
    for stages, _, mine in groups:
        recs = [_load(d)[0] for d in mine]
        if not any(r['engram_starts'] for r in recs):
            continue
        lack = [f'{r["layer"]} {j} is not lowered, nobody knows when it reads' for r in recs for j in r.get('unlisted', ['every job'])]
        lack += [f'{k} is on the same die but was not compiled' for k, v in where.items() if v & stages and k not in {r['layer'] for r in recs}]
        if lack:
            not_checked.append(dict(programmes=mine, why=lack))
        else:
            cleared += token_check(mine)
    return dict(schema=TOKEN_SCHEMA, stage_map_sha256=hashlib.sha256(Path(stage_map).read_bytes()).hexdigest(), programmes=cleared, open=not_checked,
                rule=dict(WAIT=WAIT, OPEN_MAX=OPEN_MAX, FIFO=FIFO, WORDS=WORDS, FIRST_REQUEST=FIRST_REQUEST, LAST_ACCEPTED=LAST_ACCEPTED, ANSWER=ANSWER))


def require(folders, record=None):
    """for the schedule run: stop when a programme with an Engram window was not cleared by the token check, or has changed since"""
    done = {p['sha256'] for p in record.get('programmes', [])} if record and record.get('schema') == TOKEN_SCHEMA else set()
    miss = [str(d) for d, (r, _, _, ident) in ((d, _load(d)) for d in folders) if r['engram_starts'] and ident not in done]
    if miss:
        raise EngramWindowError('ENGRAM_TOKEN_UNCHECKED: Engram window, but no check over all readers of its die: ' + ', '.join(miss))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--stage-map', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('programmes', nargs='+')
    a = ap.parse_args(argv)
    try:
        rec = check_programmes(a.programmes, a.stage_map)
    except EngramWindowError as e:
        print(f'ENGRAM_WINDOW FAIL {e}')
        return 1
    Path(a.out).write_text(json.dumps(rec, indent=1) + '\n')
    for o in rec['open']:
        print('ENGRAM_WINDOW NOT CHECKED', ', '.join(o['programmes']), '|', '; '.join(o['why']))
    print(f'ENGRAM_WINDOW {len(rec["programmes"])} programmes checked, {len(rec["open"])} dies open')
    return 0


if __name__ == '__main__':
    sys.exit(main())
