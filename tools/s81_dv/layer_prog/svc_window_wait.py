"""WIN_LOAD -> GO wait of an attention job from the lanes of the bound plan.

One job starts all 16 service slices with one GO word.  Before it each slice reads its window: 64 code rows + 2 scale rows on each of its
two HBM channels, at most 8 requests open a channel (ot_s81ph_ctrl_pcr PQD 8, the credit comes back with the data), so 9 rounds over the
lanes controller -> PHY -> controller.  GO too early = fault 10 (row not landed at its release cycle) in the engine.

    wait of a slice = 9 x (round + access) x (1 + reserve_percent / 100) + odd + fixed         the slowest slice decides
      round   lane cycles controller -> PHY -> controller, from the plan
      access  the rest of a round (HBM, controller, refresh, the job's own two writes): MEASURED below, never less than ACCESS
      odd     lane cycles between slice and controller that are crossed once (odd slices)
      fixed   register stages of the slice, dsdv_svc_att.sv / dsfd_svc_pc.sv: header -> read generator -> request (2), request and response
              tile (1 + 1), row present (1), and OT_SVC_MWX + OT_SVC_PCPIPE of the define list the slices are built with.
              OT_SVC_LANDX takes its stages out of MWX and adds none.

MEASURED: longest first request -> last response of the 66 reads after the slot and scale write of the job's own row, real controller
ot_s81ph_ctrl_pcr + ot_s81_hbm_pcc and its device model, ring addresses 68 x user for user 0..7, 16 start slots, 384 refresh phases over the
whole refresh period: 49,152 runs a lane pair, all passed (SOURCE).  ACCESS is the largest measured / 9 - round.  The reserve covers what the
model does not know: a real part may have longer timings than its parameters, thermal refresh at twice the rate, or more traffic.
The measurement had the channel to itself.  Until the file names one with the other readers of these channels, in
"other_readers": {"file": path from the lane file, "sha256": ..}, every programme carries LIMIT and countable = false; no switch removes it.
Rounds above the longest measured one stop.

Selected rows (T > 128) are read behind the window on the same two channels, at scattered addresses: SELECTED gives the longest measured
time of window and rows together, for the lanes and for the rows on ONE channel (counted by selected_rows).  Between two measured points the
next larger lanes and rows count; above the largest ones the programme stops.  A slice asks for its last row when it has scanned all ids.
If that is later than its window can be done, the channel may have run dry, and the whole time counts from the end of the scan.
OT_S81_SVC_SELECTED_ROWS: the rows on one channel the programme is dated for (dated_for_rows of the record).  A bound plan needs it for every
job with selected rows, there is no default: the ids of one token say nothing about the next one.  If the ids it is compiled with put more
rows on a channel, the programme stops.  A token with still more rows would start its softmax too early at run time; that this always
raises fault 10 (a row not landed at its release cycle, dsdv_svc_att.sv) is not simulated, so the sender of the ids has to keep the limit.

OT_S81_SVC_WINDOW_LANES names the file, or is the word none (the constant of lower_svc, never for a bound plan):
{"schema": SCHEMA, "plan_sha256": .., "hbm": {"access": cycles, "reserve_percent": n, "source": {all names of SOURCE}},
 "stages": {"OT_SVC_MWX": n, "OT_SVC_PCPIPE": n}, "slices": {"u_rsv_00": {"round": cycles, "odd": cycles}, .. 16}}
OT_S81_SVC_WINDOW_WAIT: a longer wait on purpose; a shorter one than the lanes need is refused."""
import hashlib
import json
import os
import re
import sys

SCHEMA = 'opentallas.s81.svc_window_lanes.v2'
READS, OPEN = 64 + 2, 8
ROUNDS = -(-READS // OPEN)
SLICES = tuple(f'u_rsv_{i:02d}' for i in range(16))
MEASURED = {17: 1106, 45: 1323, 57: 1414, 70: 1510, 79: 1578, 83: 1611, 98: 1725, 131: 2024, 139: 2101, 151: 2219}   # round -> longest wait, cycles of 833 ps
# 139 and 151: same bench binary, addresses, slots and refresh phases, 49,152 runs each, all passed; hub evidence
# SVC-RTL/window-lanes/svcrtl-h2-hbm-window-wait-long-1226.tgz sha256 72736453f48f99e879dfacf158f494ce5ef10e9177601da071e874c74ab01f0e
ACCESS, RESERVE, FACE_STAGES, T_MEASURED = 106, 10, 5, 128
# hub evidence SVC-RTL/window-lanes/svcrtl-h2-selected-rows-random-1226.tar.zst and svcrtl-h2-selected-rows-same-bank-1226.tar.zst
# lanes -> {selected rows on one channel: longest first request -> last response, cycles of 833 ps}; all runs passed; the larger of
# 16 scattered row sets x 6 ring positions x 192 refresh phases (bench tb6.sv, sweep.txt sha256 741677ccb208296c78741aae597608ec1f13080cc38e04b3197cc8eb8125a63b) and
# all rows on one bank x 19 block starts x 2 ring positions x 96 refresh phases (tb8.sv, sweep.txt sha256 214adc40d98243a4ed1bce14c274a0c38839c7a358bc58ba0e181b38171913c4
# and 1e726a956db13095af40a4e2b8a9198a5de99e26fa3743b2aefebd1f9e1f3275).  Each further row costs about 58 cycles
SELECTED = {79: {0: 1513, 2: 1679, 4: 1941, 8: 2147, 12: 2524, 16: 2624, 18: 2695, 20: 2801, 24: 3021, 28: 3254, 32: 3526, 36: 3699, 48: 4399, 64: 5344},
            98: {0: 1649, 2: 1931, 4: 2086, 8: 2276, 12: 2661, 16: 2926, 18: 3037, 20: 3131, 24: 3383, 28: 3589, 32: 3841, 36: 4062, 48: 4723, 64: 5668},
            131: {0: 1954, 2: 2176, 4: 2501, 8: 2654, 12: 2944, 16: 3108, 18: 3218, 20: 3344, 24: 3564, 28: 3797, 32: 4022, 36: 4247, 48: 4955, 64: 5880}}
SCAN = 512                   # a slice looks at one id an edge; the longest list
QUICKEST = 30                # least cycles of an access: tRCD + tCL = 28 HBM cycles of 900 ps
LIMIT = 'wait not proven with other readers on the same HBM channels'
STAGES = ('OT_SVC_MWX', 'OT_SVC_PCPIPE')
SOURCE = dict(
    bench='hub evidence SVC-RTL/helper3-hbm-window-wait-1225.tgz tb4.sv, w66h.sh, sweeph.txt',
    sha256='36e56612ed8a1691fc8e045ca67aea13f6913b00cc3b992e9661370136e49ef9',
    addresses='68 x user + slot >> 1, rotated by the first window position, 2 own-row writes first; user 0..7 x 16 start slots',
    refresh='per bank, one every 240 cycles of 160 cycles, 16 banks: 384 phases over 3,840 cycles',
    clocks='stream 833 ps, HBM 900 ps',
    timing='tRCD 14 tRP 14 tRAS 33 tRTP 5 tWR 16 tCCD 2/4 tRRD 4 tFAW 16 tWTR 8 tRTW 6 tCL 14 tWL 6 (HBM cycles)')


class WindowWaitError(ValueError):
    pass


def _cycles(v, what, least=0):
    if type(v) is not int or v < least:
        raise WindowWaitError(f'{what}: {v!r} is not a whole number >= {least}')
    return v


def stages_of(defines):
    """the optional register stages of a define list (NAME or NAME=value, -D or +define+ in front); not in the list = not built = 0"""
    pairs = [re.sub(r'^(?:-D|\+define\+)', '', d).partition('=')[::2] for d in defines]
    out = {}
    for name in STAGES:
        got = sorted({v for n, v in pairs if n == name})
        if len(got) > 1 or (got and not got[0].isdigit()):
            raise WindowWaitError(f'{name} in the define list has no single number: {got}')
        out[name] = int(got[0]) if got else 0
    return out


def selected_rows(ids):
    """most selected rows on one channel, over every rank and stack: row g lies on die g[5:4], stack g[7:6], channel g[8]"""
    count = [0] * 32
    for g in ids:
        count[int(g) >> 4 & 31] += 1
    return max(count)


def dated_rows(ids, asked, bound):
    """rows on one channel the wait has to hold for: OT_S81_SVC_SELECTED_ROWS, without it the ids of the job (never for a bound plan)"""
    have = selected_rows(ids)
    if not len(ids):
        return 0
    if asked in (None, ''):
        if bound:
            raise WindowWaitError('OT_S81_SVC_SELECTED_ROWS: a job with selected rows for a bound plan needs the rows on one channel it must hold for')
        return have
    if not (asked.isascii() and asked.isdigit()) or not int(asked):
        raise WindowWaitError(f'OT_S81_SVC_SELECTED_ROWS={asked!r} is not a whole number of rows >= 1')
    if have > int(asked):
        raise WindowWaitError(f'{have} selected rows on one channel, the programme is to be dated for {int(asked)} (OT_S81_SVC_SELECTED_ROWS)')
    return int(asked)


def _selected(name, lanes, rows):
    L = [x for x in SELECTED if x >= lanes]
    if not L:
        raise WindowWaitError(f'{name}: {lanes} lane cycles, with selected rows measured only up to {max(SELECTED)}')
    n = [x for x in SELECTED[min(L)] if x >= rows]
    if not n:
        raise WindowWaitError(f'{rows} selected rows on one channel, measured only up to {max(SELECTED[min(L)])}')
    return dict(lanes=min(L), rows=min(n), cycles=SELECTED[min(L)][min(n)])


def scan_wait(doc, need, scanned):
    """WIN_LOAD -> GO when the last id is scanned `scanned` cycles after WIN_LOAD: see the text about selected rows above"""
    return max(n + (scanned if scanned > (READS // OPEN) * (doc['slices'][k]['round'] + QUICKEST) else 0) for k, n in need.items())


def needed(doc, selected=0):
    """slice -> cycles its window and the selected rows behind it need; every slice must have its own numbers"""
    if doc.get('schema') != SCHEMA:
        raise WindowWaitError(f'window lanes: schema {doc.get("schema")!r}, expected {SCHEMA}')
    hbm, rows, src = doc.get('hbm') or {}, doc.get('slices') or {}, (doc.get('hbm') or {}).get('source') or {}
    gone = sorted(k for k in SOURCE if not str(src.get(k) or '').strip())
    if gone:
        raise WindowWaitError(f'window lanes: hbm.source without {gone}: say where access comes from')
    each = _cycles(hbm.get('access'), 'hbm.access (measured)', ACCESS)
    pct = 100 + _cycles(hbm.get('reserve_percent'), 'hbm.reserve_percent', RESERVE)
    once = FACE_STAGES + sum(_cycles((doc.get('stages') or {}).get(k), 'stages.' + k) for k in STAGES)
    if set(rows) != set(SLICES):
        raise WindowWaitError(f'window lanes: missing {sorted(set(SLICES) - set(rows))}, unknown {sorted(set(rows) - set(SLICES))}')
    out, least, most = {}, min(MEASURED), max(MEASURED)
    for n in SLICES:
        r = _cycles(rows[n].get('round'), n + ' round', 1)
        if r > most:
            raise WindowWaitError(f'{n} round: {r} lane cycles, measured only up to {most}: measure it, do not extrapolate')
        time = ROUNDS * (max(r, least) + each)
        if selected:
            time = max(time, _selected(n, r, selected)['cycles'])
        out[n] = -(-time * pct // 100) + _cycles(rows[n].get('odd'), n + ' odd') + once
    return out


def limits_of(doc, lanes_path):
    """[] only when the measurement with the other readers is named and is there, byte for byte; else [LIMIT + why]"""
    e = doc.get('other_readers')
    e = e if isinstance(e, dict) else {}
    name, sha = e.get('file'), e.get('sha256')
    if not (isinstance(name, str) and name.strip() and isinstance(sha, str) and re.fullmatch('[0-9a-f]{64}', sha)):
        return [f'{LIMIT}: no measurement named']
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(lanes_path)), name), 'rb') as f:
            raw = f.read()
    except OSError:
        return [f'{LIMIT}: {name} not found']
    return [] if raw.strip() and hashlib.sha256(raw).hexdigest() == sha else [f'{LIMIT}: {name} is not the file named']


def window_wait(default, plan_sha256=None, bound=None, env=None, T=T_MEASURED, wb=0, stages=None, ids=()):
    """(cycles, record) for the GO word.  bound: a programme for a bound die (OT_BOUND_DATA); T, wb, ids: rows, window ring base and selected
    ids of the job; stages: stages_of() the define list the programme is dated for (None: not known to the caller)"""
    env = os.environ if env is None else env
    bound = bool(env.get('OT_BOUND_DATA')) if bound is None else bound
    path, asked = env.get('OT_S81_SVC_WINDOW_LANES'), env.get('OT_S81_SVC_WINDOW_WAIT')
    if path in (None, '', 'none'):
        if bound:
            raise WindowWaitError('OT_S81_SVC_WINDOW_LANES: a programme for a bound plan needs the window lanes of that plan')
        least, rec, limits = default, dict(status='CONSTANT', note='not checked against any lanes'), [LIMIT + ': constant, no lanes']
        if len(ids):
            rec.update(dated_for_rows=0, selected=len(ids))
    else:
        with open(path) as f:
            doc = json.load(f)
        if bound and not plan_sha256:
            raise WindowWaitError('the bound plan has no sha256: the window lanes cannot be tied to it')
        if plan_sha256 and doc.get('plan_sha256') != plan_sha256:
            raise WindowWaitError(f'window lanes are for plan {str(doc.get("plan_sha256"))[:12]}, the programme for {plan_sha256[:12]}')
        if T != T_MEASURED + len(ids):
            raise WindowWaitError(f'T = {T}: {T_MEASURED} window rows and {len(ids)} selected ids, the wait needs the id of every selected row')
        if wb % 32:
            raise WindowWaitError(f'window ring base {wb:#x} is not a multiple of 32 sectors: its bank order was not measured')
        rows = dated_rows(ids, env.get('OT_S81_SVC_SELECTED_ROWS'), bound)
        need = needed(doc, rows)
        if stages is not None and doc['stages'] != stages:
            raise WindowWaitError(f'stages {doc["stages"]}, the define list has {stages}')
        slowest, limits = max(need, key=need.get), limits_of(doc, path)
        least, rec = need[slowest], dict(status='DERIVED', need=need, slowest=slowest, hbm=doc['hbm'], stages=doc['stages'], plan_sha256=doc.get('plan_sha256'))
        if len(ids):
            rec.update(selected=len(ids), selected_on_one_channel=selected_rows(ids), dated_for_rows=rows, table={k: _selected(k, v['round'], rows) for k, v in doc['slices'].items()}, slices=doc['slices'])
    wait = least
    if asked:
        if not asked.isdigit():
            raise WindowWaitError(f'OT_S81_SVC_WINDOW_WAIT={asked!r} is not a whole number of cycles')
        wait = int(asked)
        if wait < least:
            raise WindowWaitError(f'OT_S81_SVC_WINDOW_WAIT={wait} is below the {least} cycles needed ({rec.get("slowest", "constant")})')
    for x in limits:
        print(f'NOT COUNTABLE: {x}', file=sys.stderr)
    return wait, dict(rec, wait=wait, limits=limits, countable=not limits)


def programme_limits(jobs):
    """what the manifest of a layer says about its attention jobs; a job without a wait record is not countable either"""
    limits = sorted({x for j in jobs for x in (j.get('window_wait') or {}).get('limits', [LIMIT + ': no record'])})
    return dict(limits=limits, countable=False) if limits else {}


def programme_rows(jobs):
    """for the manifest, read by the host before it loads: rows on one channel every job with selected rows of the programme is dated for;
    0 = a job is not dated for any number (no lanes), None = no job with selected rows.  svc_selected_ids: how many ids each such job was
    compiled with; the scan of the id list and the frames are dated for exactly that many.  The host has to check both for every token:
    rows on each channel <= svc_selected_rows, and the number of ids is one of svc_selected_ids (the one of that job)"""
    rows = [j['window_wait']['dated_for_rows'] for j in jobs if 'dated_for_rows' in (j.get('window_wait') or {})]
    ids = {j['window_wait'].get('selected') for j in jobs if 'dated_for_rows' in (j.get('window_wait') or {})}
    return dict(svc_selected_rows=min(rows, default=None), svc_selected_ids=sorted(ids))


def scanned(schedule_at, words):
    """WIN_LOAD -> the last id is scanned at the latest: all SEL_IDS words are in, then one id an edge"""
    return schedule_at['SEL_IDS'] - schedule_at['WIN_LOAD'] + words + SCAN


def check_go(schedule, wait, record=None):
    """the built schedule itself: no GO closer to WIN_LOAD than the wait"""
    have = schedule['go'] - schedule['at']['WIN_LOAD']
    if record and record.get('selected') and 'need' in record:          # without measured lanes the record counts the ids only
        wait = max(wait, scan_wait(record, record['need'], scanned(schedule['at'], len(schedule['frame_words']['SEL_IDS']))))
    if have < wait:
        raise WindowWaitError(f'GO leaves {have} cycles after WIN_LOAD, the window needs {wait}')
    return have
