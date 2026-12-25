"""record_meta: the sign-off figures of one exported record, shown by the explorer beside its routed layout (OWNER 11-29: routed,
viewable, passing timing and no known defect; probe-through, port hold and LEC are fields, never rewritten).  Stdlib only: runs on
the archive host (archive_index.py) and in the tests."""
import hashlib
import json
import os


def _num(x):
    try:
        x = float(x)
    except (TypeError, ValueError):
        return None
    return x if abs(x) < 1e6 else None


def _d(x):
    return x if isinstance(x, dict) else {}


def summarize(rec, record_sha=None, lec_verdict=None):
    """signoff.json dict -> compact fields; anything the record does not carry is None"""
    rec = _d(rec)
    ch = _d(rec.get('checks'))
    st, hf = _d(ch.get('setup_tt')), _d(ch.get('hold_ff'))
    tt = _num(st.get('wns_ps')) if st.get('wns_ps') is not None else _num(st.get('sdc_wns_ps'))
    ff = _num(hf.get('wns_ps')) if hf.get('wns_ps') is not None else _num(hf.get('sdc_wns_ps'))
    drc = _d(ch.get('drc')).get('count')
    if drc is None:
        drc = _d(rec.get('route')).get('drc')
    reasons = [str(x) for x in rec.get('reasons') or []]
    probe = bool(rec.get('probe') is True or _d(ch.get('probe_through')).get('verdict') == 'FAIL'
                 or any(x.startswith('probe_through: FAIL') for x in reasons))
    parent = _d(rec.get('parent_qualification')).get('status') or _d(ch.get('io_hold_parent')).get('verdict')
    port_only = bool(hf.get('port_only_needs_parent'))
    if ff is not None and ff < 0 and port_only:
        port_hold = 'negative at input ports only (%.1f ps), parent check %s' % (ff, parent or 'not run')
    else:
        port_hold = 'met' if ff is not None and ff >= 0 else None
    return dict(record=record_sha, verdict=rec.get('verdict'), tt_setup_wns_ps=tt, ff_hold_wns_ps=ff,
                internal_hold_wns_ps=_num(_d(rec.get('internal_hold')).get('wns_ps')), port_hold=port_hold, parent_check=parent,
                drc=_num(drc), probe_through=probe, lec=lec_verdict or _d(ch.get('lec')).get('verdict'), reasons=reasons[:4], tier_evidence=tier_evidence(rec), tier=tier_label(rec))


HEX64 = set('0123456789abcdef')
# PER-RECORD RULING (COORD 12-07): databases whose die PG obligation is proven although the kit's plan sha is older (kv3_sys_c)
PG_RULED = ('f948c5ee885352a71d6d667bcb92ba2effbe66c2516a4bf97420974536ddfb5a',)


def _hex64(x):
    return isinstance(x, str) and len(x) == 64 and set(x) <= HEX64


def tier_evidence(rec):
    """ROUTED-DRC-OPEN tier columns of one signoff record (TIER-ROUTED 12-06).  Every value is read from the record (EXTRACTED);
    anything the record does not carry is None / 'NONE' and is never filled in.  The tier never changes the clean sign-off."""
    rec = _d(rec)
    ch = _d(rec.get('checks'))
    drc = _d(ch.get('drc'))
    router = _num(drc.get('count'))
    router_src = drc.get('source')
    if router is None:
        router = _num(_d(rec.get('route')).get('drc'))
        bind = _d(_d(rec.get('route')).get('binding'))
        if router is not None and bind.get('state') == 'BOUND-RECEIPT' and _hex64(bind.get('odb_sha256')):
            # 12-09 COORD: the sign-off record's route.drc comes from a router receipt bound to these database bytes (route_binding.json)
            router_src = 'route.binding BOUND-RECEIPT odb %s' % bind['odb_sha256']
    fresh = None
    for k in ('fresh_check_drc', 'check_drc', 'fresh_count'):
        if _num(drc.get(k)) is not None:
            fresh = _num(drc.get(k))
            break
    ss = _d(ch.get('short_scan')) or _d(rec.get('short_scan'))
    shorts = ss.get('shorts')
    if not ss:
        scan = 'NONE'
    elif ss.get('verdict') == 'PASS' and shorts == 0:
        scan = 'PASS'
    elif ss.get('verdict') == 'FAIL' or (isinstance(shorts, (int, float)) and shorts > 0):
        scan = 'FAIL'
    else:
        scan = 'NOT RUN'
    pgc = _d(rec.get('pg_connectivity')) or _d(ch.get('pg_connectivity'))
    pg = _d(ch.get('pg'))
    if pgc:
        bad = (pgc.get('macros_without_supply_pin') or 0) + (pgc.get('open_macro_supply_iterms') or 0)
        # TOOL-DIEPG 12-06 die mode: every measured check passes, die cells on block rails discharged by a listed proof (none rejected).
        # The sign-off check stores it as verdict REPORT + finding_verdict; a raw result carries it as its verdict.
        ob = _d(pgc.get('block_rail_obligation'))
        rail = (pgc.get('verdict') != 'FAIL' and 'PASS-WITH-BLOCK-RAIL-OBLIGATION' in (pgc.get('verdict'), pgc.get('finding_verdict'))
                and bool(ob.get('accepted')) and ob.get('rejected') == 0)
        ruled = (pgc.get('verdict') == 'PASS-WITH-DIE-OBLIGATION'
                 and (_d(ch.get('short_scan')) or _d(rec.get('short_scan'))).get('odb_sha256') in PG_RULED)
        power = 'UNPOWERED' if (pgc.get('verdict') == 'FAIL' or bad) else ('POWERED' if pgc.get('verdict') == 'PASS' or rail or ruled else 'NO-EVIDENCE')
        power_basis = 'pg_connectivity+block_rail' if rail else 'pg_connectivity'
    elif pg:
        power = 'UNPOWERED' if (pg.get('verdict') == 'FAIL' or (pg.get('open_terms') or 0)) else ('POWERED' if pg.get('verdict') == 'PASS' else 'NO-EVIDENCE')
        power_basis = 'pg'
    else:
        power, power_basis = 'NO-EVIDENCE', None
    st, hf = _d(ch.get('setup_tt')), _d(ch.get('hold_ff'))
    merged = _d(ch.get('merged_gds_drc'))
    return dict(drc_router=router, drc_router_source=router_src, drc_fresh_check=fresh,
                short_scan=scan, short_scan_shorts=shorts if isinstance(shorts, (int, float)) else None,
                short_scan_odb=ss.get('odb_sha256') if _hex64(ss.get('odb_sha256')) else None,
                power=power, power_basis=power_basis,
                tt_ps=_num(st.get('wns_ps')) if st.get('wns_ps') is not None else _num(st.get('sdc_wns_ps')),
                ff_ps=_num(hf.get('wns_ps')) if hf.get('wns_ps') is not None else _num(hf.get('sdc_wns_ps')),
                merged_drc=merged.get('verdict'), label='EXTRACTED',
                internal_ff_ps=_num(_d(rec.get('internal_hold')).get('wns_ps')),
                hold_port_only=bool(hf.get('port_only_needs_parent')) and hf.get('verdict') == 'PASS')


def tier_label(rec, ev=None):
    """TIER-ROUTED 12-06: the reporting tier a record shows in the explorer, from the record alone (EXTRACTED; the counter's signed-off count is not decided here).
    ROUTED needs a router DRC count from 5_2_route.json, an all-layer short scan of 0 on the record's own database hash, powered macros;
    +DRC when that count is 0; +TIMING when TT >= -42 ps and the internal FF hold is >= 0 (an ESTIMATE never qualifies: everything here is read from the record).
    A record without a short-scan result shows 'ROUTED (short scan UNVERIFIED)' when the rest holds, so the label never claims evidence it lacks."""
    ev = ev or tier_evidence(rec)
    rec = _d(rec)
    own = _d(rec.get('inputs')).get('odb_sha256')
    bound = ev['short_scan_odb'] is None or own is None or own == ev['short_scan_odb']
    base = ev['drc_router'] is not None and 'route' in str(ev['drc_router_source'] or '') and ev['power'] == 'POWERED' and bound
    if not base or ev['short_scan'] not in ('PASS', 'NONE'):
        return dict(label='not in a routed tier', routed=False, router_drc=ev['drc_router'], basis=None)
    verified = ev['short_scan'] == 'PASS'
    ff, tt = ev['ff_ps'], ev['tt_ps']
    hf = _d(_d(rec.get('checks')).get('hold_ff'))
    ok_hold = ff is not None and (ff >= 0 or (hf.get('port_only_needs_parent') and hf.get('verdict') == 'PASS' and (ev['internal_ff_ps'] is None or ev['internal_ff_ps'] >= 0)))
    parts = ['ROUTED'] + (['DRC'] if ev['drc_router'] == 0 else []) + (['TIMING'] if tt is not None and tt >= -42.0 and ok_hold else [])
    return dict(label='+'.join(parts) + ('' if verified else ' (short scan UNVERIFIED)'), routed=True, router_drc=ev['drc_router'],
                basis='RECORD-SCAN' if verified else 'UNVERIFIED', evidence='EXTRACTED')


def from_dir(path):
    """summary of <path>/signoff.json (with <path>/lec.json) or None"""
    try:
        with open(os.path.join(path, 'signoff.json'), 'rb') as f:
            raw = f.read(8 << 20)
        rec = json.loads(raw)
    except (OSError, ValueError):
        return None
    lec = None
    try:
        with open(os.path.join(path, 'lec.json')) as f:
            lec = json.load(f).get('verdict')
    except (OSError, ValueError, AttributeError):
        pass
    return summarize(rec, hashlib.sha256(raw).hexdigest(), lec)


def child_macro_credit(element, src, name):
    """COUNT 12-07: a child landing macro signed inside a parent kit never credits the parent.  True when the INDEX row
    <element> carries the record of a landing macro: its source is <kit>/macros/landing/<macro>/ of another name, or the
    record's design is a landing macro (cland / land) and the credited element is not one."""
    import re
    element, src, name = str(element or ""), str(src or ""), str(name or "")
    m = re.search(r"/macros/landing/([^/]+)/", src)
    if m and element != m.group(1) and not element.startswith(m.group(1)):
        return True
    return bool(re.search(r"cland|(^|_)land(ing)?(_|$)", name)) and "land" not in element
