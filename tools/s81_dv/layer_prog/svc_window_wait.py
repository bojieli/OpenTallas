"""WIN_LOAD -> GO wait of an attention job from the lanes of the bound plan.

One job starts all 16 service slices with one GO word.  Before it each slice reads its window: 64 code rows + 2 scale rows on
each of its two HBM channels, with at most 8 reads open a channel (dsdv_svc_att; ot_s81ph_ctrl_pcr PQD 8).  A slice needs
    9 rounds x (lane cycles controller -> PHY -> controller + HBM access + reserve) + its odd lane cycles
and the slowest slice decides.  GO too early = fault 10 (row not landed at its release cycle) in the engine.

OT_S81_SVC_WINDOW_LANES names the file, or is the word none (the constant of lower_svc, never for a bound plan):
{"schema": SCHEMA, "plan_sha256": .., "hbm": {"access": cycles, "reserve": cycles, "basis": "where both come from"},
 "slices": {"u_rsv_00": {"round": cycles, "odd": cycles}, .. 16}}
The HBM numbers are stated in the file with their basis: they are not measured with the real controller.
OT_S81_SVC_WINDOW_WAIT: a longer wait on purpose; a shorter one than the lanes need is refused."""
import json
import os

SCHEMA = 'opentallas.s81.svc_window_lanes.v1'
READS, OPEN = 64 + 2, 8
ROUNDS = -(-READS // OPEN)
SLICES = tuple(f'u_rsv_{i:02d}' for i in range(16))


class WindowWaitError(ValueError):
    pass


def _cycles(v, what, least=0):
    if type(v) is not int or v < least:
        raise WindowWaitError(f'{what}: {v!r} is not a whole number of cycles >= {least}')
    return v


def needed(doc):
    """slice -> cycles its window needs; every slice must have its own numbers"""
    if doc.get('schema') != SCHEMA:
        raise WindowWaitError(f'window lanes: schema {doc.get("schema")!r}, expected {SCHEMA}')
    hbm, rows = doc.get('hbm') or {}, doc.get('slices') or {}
    if not str(hbm.get('basis') or '').strip():
        raise WindowWaitError('window lanes: hbm.basis missing: say where access and reserve come from')
    each = _cycles(hbm.get('access'), 'hbm.access', 1) + _cycles(hbm.get('reserve'), 'hbm.reserve')
    if set(rows) != set(SLICES):
        raise WindowWaitError(f'window lanes: missing {sorted(set(SLICES) - set(rows))}, unknown {sorted(set(rows) - set(SLICES))}')
    return {n: ROUNDS * (_cycles(rows[n].get('round'), n + ' round', 1) + each) + _cycles(rows[n].get('odd'), n + ' odd') for n in SLICES}


def window_wait(default, plan_sha256=None, bound=None, env=None):
    """(cycles, record) for the GO word.  bound: a programme for a bound die (OT_BOUND_DATA)"""
    env = os.environ if env is None else env
    bound = bool(env.get('OT_BOUND_DATA')) if bound is None else bound
    path, asked = env.get('OT_S81_SVC_WINDOW_LANES'), env.get('OT_S81_SVC_WINDOW_WAIT')
    if path in (None, '', 'none'):
        if bound:
            raise WindowWaitError('OT_S81_SVC_WINDOW_LANES: a programme for a bound plan needs the window lanes of that plan')
        least, rec = default, dict(status='CONSTANT', note='not checked against any lanes')
    else:
        with open(path) as f:
            doc = json.load(f)
        if bound and not plan_sha256:
            raise WindowWaitError('the bound plan has no sha256: the window lanes cannot be tied to it')
        if plan_sha256 and doc.get('plan_sha256') != plan_sha256:
            raise WindowWaitError(f'window lanes are for plan {str(doc.get("plan_sha256"))[:12]}, the programme for {plan_sha256[:12]}')
        need = needed(doc)
        slowest = max(need, key=need.get)
        least, rec = need[slowest], dict(status='DERIVED', need=need, slowest=slowest, hbm=doc['hbm'], plan_sha256=doc.get('plan_sha256'))
    wait = least
    if asked:
        if not asked.isdigit():
            raise WindowWaitError(f'OT_S81_SVC_WINDOW_WAIT={asked!r} is not a whole number of cycles')
        wait = int(asked)
        if wait < least:
            raise WindowWaitError(f'OT_S81_SVC_WINDOW_WAIT={wait} is below the {least} cycles needed ({rec.get("slowest", "constant")})')
    return wait, dict(rec, wait=wait)
