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

check() is called for every layer.  An Engram lookup may run while ANOTHER layer reads, which one layer's compile cannot see: each layer writes
its readers and windows into FILE, and token_check() checks all of them together, each layer at its own edge.  A layer with an Engram window is
"not countable" in its manifest, and require() stops, until a token_check() record names that very file."""
import gzip
import hashlib
import json
import re
from pathlib import Path

WAIT = 4096                  # edges the lookup waits for its rows (dsdv_eng_rr RETURN_AGE after the boot frame)
OPEN_MAX = 4                 # rule 1, for a wait of WAIT
FIFO = 24                    # rule 3
WORDS = 6                    # Engram requests on one channel in one window: 6 rows, the 9 atoms of a row on 9 channels
FIRST_REQUEST = 26           # token start (f_ks) -> first request (lower_eng)
# Calculated bounds of S81-RTL-MAIN, hub evidence S81-RTL-MAIN/engram-1226 (no waiting write, response queue never full):
# token start -> last request accepted with at most OPEN_MAX words ahead: about 1,125 edges on the T29.1 lanes
LAST_ACCEPTED = 1200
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


def layer_record(layer, starts, readers):
    return dict(schema=SCHEMA, layer=layer, engram_starts=sorted(set(starts)), readers=readers)


def add_limit(limits, starts):
    """the manifest entry of a layer: with an Engram window it does not count before the check of the whole token"""
    return dict(limits=sorted({*limits.get('limits', []), LIMIT}), countable=False) if starts else limits


def _load(d):
    f = Path(d) / FILE
    try:
        raw = f.read_bytes()
        r = json.loads(raw)
    except (OSError, ValueError) as e:
        raise EngramWindowError(f'ENGRAM_TOKEN: {f} not readable ({type(e).__name__}): the readers of this programme are unknown') from None
    if r.get('schema') != SCHEMA:
        raise EngramWindowError(f'ENGRAM_TOKEN: {f} has schema {r.get("schema")!r}')
    return r, hashlib.sha256(raw).hexdigest()


def token_check(programmes, others=(), out=None):
    """programmes: [(layer programme folder, edge of the layer's zero in the token)], all layers of the token on one die; others: readers that no
    layer programme lists, dated in token edges.  -> record for require()"""
    starts, readers, files = [], list(others), []
    for d, edge in programmes:
        if type(edge) is not int:
            raise EngramWindowError(f'ENGRAM_TOKEN: {d}: token edge {edge!r} is no whole number')
        r, sha = _load(d)
        starts += [t + edge for t in r['engram_starts']]
        for x in r['readers']:
            readers.append(dict(x, name=f'{r["layer"]} {x["name"]}', **{k: x[k] + edge for k in ('first', 'last', 'done') if x.get(k) is not None}))
        files.append(dict(sha256=sha, layer=r['layer'], edge=edge))
    rec = dict(schema=TOKEN_SCHEMA, programmes=files, others=len(others), **check(starts, readers),
               rule=dict(WAIT=WAIT, OPEN_MAX=OPEN_MAX, FIFO=FIFO, WORDS=WORDS, FIRST_REQUEST=FIRST_REQUEST, LAST_ACCEPTED=LAST_ACCEPTED, ANSWER=ANSWER))
    if out is not None:
        Path(out).write_text(json.dumps(rec, indent=1) + '\n')
    return rec


def require(folders, record=None):
    """for the schedule run: stop when a programme with an Engram window is not in the token check, or has changed since"""
    done = {p['sha256'] for p in record.get('programmes', [])} if record and record.get('schema') == TOKEN_SCHEMA else set()
    miss = [str(d) for d, (r, sha) in ((d, _load(d)) for d in folders) if r['engram_starts'] and sha not in done]
    if miss:
        raise EngramWindowError('ENGRAM_TOKEN_UNCHECKED: Engram window, but no check over all readers of the token: ' + ', '.join(miss))
