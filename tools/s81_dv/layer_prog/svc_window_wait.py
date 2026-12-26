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
The measurement holds for T = 128 (no selected rows) and for rounds up to the longest measured one; anything else stops.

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


def needed(doc):
    """slice -> cycles its window needs; every slice must have its own numbers"""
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
        out[n] = -(-ROUNDS * (max(r, least) + each) * pct // 100) + _cycles(rows[n].get('odd'), n + ' odd') + once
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


def window_wait(default, plan_sha256=None, bound=None, env=None, T=T_MEASURED, wb=0, stages=None):
    """(cycles, record) for the GO word.  bound: a programme for a bound die (OT_BOUND_DATA); T, wb: rows and window ring base of the
    job; stages: stages_of() the define list the programme is dated for (None: not known to the caller)"""
    env = os.environ if env is None else env
    bound = bool(env.get('OT_BOUND_DATA')) if bound is None else bound
    path, asked = env.get('OT_S81_SVC_WINDOW_LANES'), env.get('OT_S81_SVC_WINDOW_WAIT')
    if path in (None, '', 'none'):
        if bound:
            raise WindowWaitError('OT_S81_SVC_WINDOW_LANES: a programme for a bound plan needs the window lanes of that plan')
        least, rec, limits = default, dict(status='CONSTANT', note='not checked against any lanes'), [LIMIT + ': constant, no lanes']
    else:
        with open(path) as f:
            doc = json.load(f)
        if bound and not plan_sha256:
            raise WindowWaitError('the bound plan has no sha256: the window lanes cannot be tied to it')
        if plan_sha256 and doc.get('plan_sha256') != plan_sha256:
            raise WindowWaitError(f'window lanes are for plan {str(doc.get("plan_sha256"))[:12]}, the programme for {plan_sha256[:12]}')
        if T != T_MEASURED:
            raise WindowWaitError(f'T = {T}: the wait is measured for the {T_MEASURED} window rows only, selected rows add reads')
        if wb % 32:
            raise WindowWaitError(f'window ring base {wb:#x} is not a multiple of 32 sectors: its bank order was not measured')
        need = needed(doc)
        if stages is not None and doc['stages'] != stages:
            raise WindowWaitError(f'stages {doc["stages"]}, the define list has {stages}')
        slowest, limits = max(need, key=need.get), limits_of(doc, path)
        least, rec = need[slowest], dict(status='DERIVED', need=need, slowest=slowest, hbm=doc['hbm'], stages=doc['stages'], plan_sha256=doc.get('plan_sha256'))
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


def check_go(schedule, wait):
    """the built schedule itself: no GO closer to WIN_LOAD than the wait"""
    have = schedule['go'] - schedule['at']['WIN_LOAD']
    if have < wait:
        raise WindowWaitError(f'GO leaves {have} cycles after WIN_LOAD, the window needs {wait}')
    return have
