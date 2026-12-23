"""Rejudge counting records from their measured sign-off evidence."""

import inspect
import re
from pathlib import Path

here = Path(__file__).resolve().parent
profile_file = here.parent / 'die_plan' / 'signoff_profile.py'
if not profile_file.is_file():
    profile_file = here / 'signoff_profile.py'
_PROFILE_PY = profile_file.read_text()
_profile = {}
exec(compile(_PROFILE_PY, str(profile_file), 'exec'), _profile)
judge_minimal = _profile['judge']
probe_signoff = _profile['probe_signoff']


def measured_minimal(d):
    try:
        if d.get("known_defect"):
            return False
        return judge_minimal(d)['verdict'] == 'SIGNED'
    except (AttributeError, TypeError, ValueError, OverflowError):
        return False


def _fin(x):
    try: x = float(x)
    except (TypeError, ValueError): return None
    return x if abs(x) < 1e6 else None
def record_clock_period(d):
    # largest create_clock period the record's STA ran at (corners.<c>.periods; generated clocks print 0); None when not recorded
    best = None
    for c in (d.get('corners') or {}).values():
        if not isinstance(c, dict) or not isinstance(c.get('periods'), dict): continue
        for v in c['periods'].values():
            v = _fin(v)
            if v is not None and v > 0 and (best is None or v > best): best = v
    return best
def legacy_period_problem(d):
    # OWNER 11-20 (superseding the 1000 ps part of (1)): nothing signs above 833 ps (tools/die_plan/signoff_profile.period_problem):
    # a record timed at a relaxed clock never counts, with or without signed_period_ps
    sp, cp = _fin(d.get('signed_period_ps')), record_clock_period(d)
    if sp is None: return cp is not None and cp > 833.5
    return sp < 832.5 or sp > 833.5 or cp is None or abs(cp - sp) > 0.5
def legacy_rminimal(d):
    # Compatibility for unprofiled historical records only.
    # COUNT-FRICTION-1 11-14 (R-MINIMAL, OWNER 11-13 17:5x; same metrics as tools/die_plan/signoff_profile.py): a record counts when detailed-route
    # DRC is 0, TT setup WNS >= -42 ps (833 ps) and the INTERNAL FF hold >= 0 (a hold miss only at input ports is allowed); every other
    # check is advisory.  This lets a record whose legacy verdict is NOT SIGNED for an advisory reason count.
    try:
        ch = d.get('checks') or {}
        drc = (ch.get('drc') or {}).get('count') if isinstance(ch.get('drc'), dict) else None
        if drc is None: drc = (d.get('route') or {}).get('drc')
        st = ch.get('setup_tt') if isinstance(ch.get('setup_tt'), dict) else {}
        tt = _fin(st.get('wns_ps'))
        if tt is None: tt = _fin(st.get('sdc_wns_ps'))
        hf = ch.get('hold_ff') if isinstance(ch.get('hold_ff'), dict) else {}
        ff = _fin(hf.get('wns_ps'))
        if ff is None: ff = _fin(hf.get('sdc_wns_ps'))
        if drc is None or int(drc) != 0 or tt is None or tt < -42.0 or ff is None: return False
        if legacy_period_problem(d): return False
        return ff >= 0.0 or (bool(hf.get('port_only_needs_parent')) and hf.get('verdict') == 'PASS')
    except Exception:
        return False
def timing_masked(rec):
    """COORD 12-03: an endpoint with no timing constraint has not passed timing.  -> '' or why the record's timing is incomplete: unconstrained
    endpoints, or an sdc_lint finding that removes or masks timing.  A lint finding that only says the linter could not read a line (parse / unknown
    non-exception command) or a period within 832.5..833.5 ps is report-only, and only while the STA's own unconstrained check passed."""
    import re
    ch = rec.get("checks") or {}
    un = ch.get("unconstrained") if isinstance(ch.get("unconstrained"), dict) else {}
    sl = ch.get("sdc_lint") if isinstance(ch.get("sdc_lint"), dict) else {}
    said = {str(r).partition(":")[0].strip() for r in rec.get("reasons") or [] if not str(r).partition(":")[2].strip().startswith("NOT RUN")}
    if un.get("verdict") == "FAIL" or "unconstrained" in said:
        return "unconstrained endpoints"
    if sl.get("verdict") != "FAIL" and "sdc_lint" not in said:
        return ""
    exceptions = ("set_false_path", "set_multicycle_path", "set_max_delay", "set_min_delay", "set_disable_timing", "set_clock_groups", "set_case_analysis")
    errors = sl.get("errors")
    if not errors or un.get("verdict") != "PASS":
        return "sdc_lint FAIL without a readable finding list or a passing unconstrained check"
    for e in map(str, errors):
        if (e.startswith("parse (fail-closed)") or e.startswith("forbidden / unknown")) and not any(x in e for x in exceptions):
            continue
        m = re.match(r"units/relaxation: clock \S+ period ([0-9.]+) x 1 ps", e)
        if m and 832.5 <= float(m.group(1)) <= 833.5:
            continue
        return "sdc_lint: " + e[:160]
    return ""


def counts_signed(d):
    if timing_masked(d):   # COORD 12-03: unconstrained / masked timing is not a timing pass (ported from the hub counter, COUNT-AUDIT RT-PLAN-PORT-LIST-1223 item 1)
        return False
    if d.get("known_defect"):   # OWNER 11-29 ~22:40: signed off = routed, viewable, passing timing, no known defect
        return False
    # OWNER rule 11-29 ~22:20: exported routing + passing timing counts; probe_signoff(d) is metadata only.
    # Minimal verdict stamps can be written by older callers. Always replay
    # their evidence, including the complete internal FF census.
    if d.get('profile') == 'minimal':
        return measured_minimal(d)
    v = d.get('verdict')
    if v == 'SIGNED':
        return True
    # OWNER 11-03: the parent receipt can be deferred for port-only hold.
    if v == 'LOCAL_PASS_NEEDS_PARENT' and d.get('local_verdict') == 'SIGNED':
        return all(str(r).startswith('io_hold_parent') for r in (d.get('reasons') or []))
    if v == 'HARD-IP':
        ch = d.get('checks') or {}
        return (d.get('schema') == 'opentallas.hard_ip_view.v1' and (ch.get('bind') or {}).get('errors') == 0
                and ch.get('port_bind') == 'PASS' and not ch.get('face_guard_fails'))
    return legacy_rminimal(d)


def archive_record_counts(record, declared_minimal):
    """An index row declaring R-MINIMAL needs its exact measured record."""
    if not isinstance(record, dict):
        return not declared_minimal
    return measured_minimal(record) if declared_minimal else counts_signed(record)


# Remote scans run in an isolated interpreter and have no checkout dependency.
REMOTE_PY = (_PROFILE_PY + '\njudge_minimal = judge\n'
             + '\n'.join(inspect.getsource(fn) for fn in
                          (measured_minimal, _fin, record_clock_period, legacy_period_problem, legacy_rminimal, timing_masked, counts_signed))
             + '\n')


def index_record(listing, row, store=None):
    """-> the measured record of an index row (immutable index ID or exact meta path), or None."""
    import signed_store

    meta = row.get('meta')
    record = (listing.get('agidock_count_signoffs') or {}).get(meta)
    if record is None:
        record = (listing.get('agidock_signoffs') or {}).get(meta)
    eid = row.get('record') or ''
    if record is None and len(eid) == 64 and all(c in '0123456789abcdef' for c in eid):
        try:
            entry = signed_store.read_entry(signed_store.entry_path(eid, str(store) if store else None))
            record = signed_store.unblob(entry.get('signoff_json'))
        except (OSError, EOFError, ValueError):
            pass
    return record


def index_record_counts(listing, row, store=None):
    record = index_record(listing, row, store)
    declared_minimal = re.search(r'\bR-MINIMAL\b', row.get('src') or '') is not None
    return archive_record_counts(record, declared_minimal)
