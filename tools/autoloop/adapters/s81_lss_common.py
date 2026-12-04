"""Shared parts of the S81 non-column AUTOLOOP adapters (s81_leaf / s81_dsdv / s81_svc / s81_misc).  Interface v1
(hub lanes/handoff/AUTOLOOP/INTERFACE.md), tools/autoloop/cutreq.py.  Library functions; stdlib only."""
import argparse
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..'))
import cutreq  # noqa: E402


def sha12(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()[:12] if path and os.path.exists(path) else ''


def text_of(q):
    """every name a request gives for its bundle (instances, pins, hint, worst path) as one string, for rule matching"""
    b = q.get('bundle') or {}
    out = [b.get('name', ''), b.get('rtl_hint', '')]
    for end in ('from', 'to'):
        out += [str(v) for v in (b.get(end) or {}).values()]
    out += list((q.get('evidence') or {}).get('worst_path') or [])
    return ' '.join(x for x in out if x)


def asked(q, key, default=1):
    v = (q.get('ask') or {}).get(key)
    return v if isinstance(v, int) and v > 0 else default


def refused(rid, code, why, widen_to=None):
    assert code in cutreq.REFUSE_CODES, code
    r = {'id': rid, 'status': 'REFUSED', 'reason': '%s: %s' % (code, why)}
    if widen_to or code == 'INEXACT-AS-ASKED':
        r['widen_to'] = widen_to or 'unknown'
    return r


def applied(rid, status, why, tool, args, bundles, instances, lag, tok_pct, basis):
    return {'id': rid, 'status': status, 'reason': why, 'generator': {'tool': tool, 'args': list(args)},
            'cut': {'bundles': bundles, 'instances': instances}, 'lag': lag,
            'price': {'tok_s_pct': tok_pct, 'basis': basis}}


def lag(scope, delta, access=1, rate=1, kind=None):
    r = {'scope': scope, 'delta_cycles': int(delta), 'rate': rate, 'access_cycles': access}
    if kind:
        r['x_scope_kind'] = kind           # die lockfile scope (cutreq.LOCK_SCOPES)
    return r


def bundle_ref(q):
    b = q['bundle']
    return {'name': b['name'], 'bits': b['bits']}


def finish(name, a, req, results, outputs=(), new_plan='', exact=None, rebuild=None, x=None):
    """validate + write DIR/cut_response.json, merge the lag table; -> exit code (0 all taken, 3 any REFUSED)"""
    order = {q['id']: i for i, q in enumerate(req['requests'])}
    results = sorted(results, key=lambda r: order[r['id']])
    done = any(r['status'] in ('APPLIED', 'WIDENED') for r in results)
    resp = {'schema': cutreq.RESPONSE_SCHEMA, 'die': req['die'], 'type': req['type'], 'iter': req['iter'],
            'request_sha': cutreq.request_sha(req), 'results': results, 'outputs': list(outputs) if done else [],
            'new_plan': new_plan if done else '', 'exact': (exact or {}) if done else {},
            'rebuild': (rebuild or {}) if done else {}}
    resp.update(x or {})
    errs = cutreq.check_response(resp, req)
    if errs:
        raise SystemExit('%s: response invalid: %s' % (name, '; '.join(errs)))
    os.makedirs(a.out, exist_ok=True)
    cutreq.write_json(resp, os.path.join(a.out, 'cut_response.json'))
    if done and not a.no_lag_table:
        p = cutreq.lag_path(a.root, 'S81')
        table, changed = cutreq.merge_lag(cutreq.load_lag(p, 'S81'), cutreq.response_lag_entries(req, resp), req.get('plan'))
        if changed:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            cutreq.write_json(table, p)
        cutreq.record_lock(a.root, req, resp)
    nref = sum(r['status'] == 'REFUSED' for r in results)
    print('%s: %d request(s): %d taken, %d refused -> %s' % (name, len(results), len(results) - nref, nref,
                                                             os.path.join(a.out, 'cut_response.json')))
    return 3 if nref else 0


def cli(name, doc, probe, apply, argv=None, extra=None):
    ap = argparse.ArgumentParser(prog=name, description=doc, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('probe'); p.add_argument('--type', required=True)
    q = sub.add_parser('apply'); q.add_argument('--request', required=True); q.add_argument('--out', required=True)
    q.add_argument('--no-lag-table', action='store_true')
    for s in (p, q):
        s.add_argument('--root', default=ROOT)
        if extra:
            extra(s)
    a = ap.parse_args(argv)
    a.root = os.path.abspath(a.root)
    if a.cmd == 'probe':
        print(json.dumps(probe(a), indent=1))
        return 0
    req = cutreq.load_request(a.request)
    if req['die'] != 'S81':
        raise SystemExit('%s: die %s' % (name, req['die']))
    return apply(a, req)
