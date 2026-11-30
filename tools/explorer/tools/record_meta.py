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
                drc=_num(drc), probe_through=probe, lec=lec_verdict or _d(ch.get('lec')).get('verdict'), reasons=reasons[:4])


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
