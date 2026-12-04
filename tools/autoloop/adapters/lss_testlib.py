"""synthetic autoloop.cut_request.v1 documents for the S81 non-column adapter tests"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
sys.path.insert(0, HERE)
import cutreq  # noqa: E402


def one(rid, family, frm, to, construct='stage', ask=None, wns=-300.0, path=()):
    ask = ask if ask is not None else ({'stages': 1} if construct == 'stage' else {})
    if family == 'PORT' and construct == 'stage':
        ask.setdefault('side', 'in')
    return {'id': rid, 'family': family, 'construct': construct, 'alternatives': [],
            'bundle': {'name': rid + '_bus', 'bits': 32, 'rtl_hint': frm,
                       'from': {'inst': frm, 'module': '', 'pin_or_port': ''},
                       'to': {'inst': to, 'module': '', 'pin_or_port': ''}},
            'evidence': {'wns_ps': wns, 'n_endpoints': 1, 'need_cycles': cutreq.need_cycles(wns), 'path_um': 0, 'dist_um': 0,
                         'cells': 0, 'loop_k': None, 'loop_true': False, 'worst_path': list(path)}, 'ask': ask}


def request(type_id, reqs, kit_dir='/nonexistent'):
    fam = {f: 0 for f in cutreq.FAMILIES}
    for r in reqs:
        fam[r['family']] += 1
    return cutreq.validate({'schema': cutreq.REQUEST_SCHEMA, 'die': 'S81', 'type': type_id, 'plan': 'x', 'iter': 0,
                            'kit': {'host': 'h', 'dir': kit_dir, 'stage': 'place', 'db': 'd', 'db_sha': '', 'rt': ''},
                            'clock': {'period_ps': 833, 'limit_ps': -42, 'propagated': True},
                            'summary': {'wns_ps': -300, 'tns_ps': -300, 'n_endpoints': len(reqs), 'by_family': fam},
                            'requests': reqs})


def save(path, obj):
    json.dump(obj, open(path, 'w'))
    return str(path)
