#!/usr/bin/env python3
"""KV-HG 2026-12-25: registers of the distributed ASTK read chain (owner 0 .. 7 of a stack), counted per link instead of assumed.

qkd_astk_er_owner_st: 7 registers from read_v to response_v of the answering owner; every other owner of the chain adds 2 (one on the
request or response pin, one at its output).  So   read time = 7 + 7 * 2 + sum of the 7 link lengths,   whichever owner answers, because the
request and the response of a link have the same length (checked here).  With the wires-only composition (RL 3 in every link) this is 42.
Measured with the real owners on plan w6 (rtl/test/kv_astk_read_time): WS 73, WN 68, ES 69, EN 68.

    kv_astk_links.py R8_LANDING.json [--plan PLAN.json] [--bind BIND_DIR]
--plan: stop when the table belongs to another plan.  --bind: count the same links in bind_sinks.json of a bind and stop on any difference."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

STACKS = ('WS', 'WN', 'ES', 'EN')
OWNER, PASS_ON = 7, 2
PORTS = ('read_v', 'read_addr', 'prev_v', 'prev_addr', 'prev_data', 'prev_fault')
SINK = re.compile(r'astk_(\w\w)__u_strip_g_er_chain_u_er_g_owner_(\d)__u_owner')


def read_time(links):
    if len(links) != 7 or any(type(x) is not int or x < 1 for x in links):
        raise ValueError(f'read chain: 7 link lengths of at least 1 required, got {links}')
    return OWNER + 7 * PASS_ON + sum(links)


def issue_edges(links):
    """edge at which owner e sees the request, counted from read_v of owner 0"""
    return [PASS_ON + sum(links[:e]) + PASS_ON * e for e in range(8)]


def _levels(got, what):
    out = {}
    for s in STACKS:
        row = []
        for e in range(1, 8):
            c = {p: got.get((s, e, p), set()) for p in PORTS}
            miss = [p for p, x in c.items() if not x]
            if miss:
                raise ValueError(f'{what}: {s} link {e - 1}-{e}: no count for {miss}')
            v = set().union(*c.values())
            if len(v) != 1:
                raise ValueError(f'{what}: {s} link {e - 1}-{e}: ports land at different depths {({p: sorted(x) for p, x in c.items()})}')
            row.append(v.pop())
        out[s] = row
    return out


def from_landing(doc, plan_sha=None):
    """{stack: [7 landed link lengths]} from an r8_landing table"""
    have = (doc.get('plan_binding') or {}).get('plan_sha256')
    if plan_sha is not None and have != plan_sha:
        raise ValueError(f'landing table belongs to plan {str(have)[:12]}, not {plan_sha[:12]}')
    got = {}
    for m in doc['members']:
        q = SINK.fullmatch(m['sink'])
        if q and int(q[2]) and m['sink_port'] in PORTS:
            t = SINK.fullmatch(m['source'].rsplit('.', 1)[0])
            if not t or t[1] != q[1] or int(t[2]) != int(q[2]) - 1:
                raise ValueError(f'landing table: {m["sink"]}.{m["sink_port"]} is fed by {m["source"]}')
            got.setdefault((q[1], int(q[2]), m['sink_port']), set()).add(m['landed'])
    return _levels(got, 'landing table')


def from_bind(sinks):
    """the same from bind_sinks.json: {pin: [kind, source, registers, glue]}"""
    got = {}
    for pin, x in sinks.get('sinks', sinks).items():
        inst, _, port = pin.partition('.')
        q = SINK.fullmatch(inst)
        port = port.split('[')[0]
        if q and int(q[2]) and port in PORTS:
            if x[0] != 'pin' or x[3]:
                raise ValueError(f'bind: {pin} is not a plain registered lane: {x}')
            got.setdefault((q[1], int(q[2]), port), set()).add(x[2])
    return _levels(got, 'bind')


def table_from_env(environ):
    """{stack: links} of OT_KV_ASTK_LANDING (+ OT_KV_ASTK_PLAN_SHA256, required with it); None when no plan is named.
    With OT_KV_HUB_BOOT_VALUES the value file must name this plan and this landing table (plan_sha256, landing_sha256)."""
    p = environ.get('OT_KV_ASTK_LANDING', '')
    if not p:
        if environ.get('OT_KV_HUB_BOOT_VALUES', 'none') not in ('', 'none'):
            raise ValueError('OT_KV_ASTK_LANDING is missing: with the values of a planned hub_C the read chain has to be counted, not assumed')
        return None
    sha = environ.get('OT_KV_ASTK_PLAN_SHA256', '')
    if not re.fullmatch(r'[0-9a-f]{64}', sha):
        raise ValueError('OT_KV_ASTK_LANDING needs OT_KV_ASTK_PLAN_SHA256 (full sha of the plan the compile is for)')
    raw = Path(p).read_bytes()
    table = from_landing(json.loads(raw), sha)
    values = environ.get('OT_KV_HUB_BOOT_VALUES', 'none')
    if values not in ('', 'none'):                           # the values belong to one plan and one landing table of it (a plan can have variants)
        doc = json.loads(Path(values).read_text())
        for key, want in (('plan_sha256', sha), ('landing_sha256', hashlib.sha256(raw).hexdigest())):
            if doc.get(key) != want:
                raise ValueError(f'OT_KV_HUB_BOOT_VALUES {values}: {key} {doc.get(key)!r}, this compile is for {want}')
    return table


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('landing')
    ap.add_argument('--plan')
    ap.add_argument('--bind')
    a = ap.parse_args()
    try:
        t = from_landing(json.loads(Path(a.landing).read_text()), hashlib.sha256(Path(a.plan).read_bytes()).hexdigest() if a.plan else None)
        if a.bind:
            b = from_bind(json.loads((Path(a.bind) / 'bind_sinks.json').read_text()))
            if b != t:
                raise ValueError(f'the bind has {b}, the table {t}')
    except ValueError as e:
        print('ASTK_LINKS FAIL', e)
        return 1
    print('ASTK_LINKS PASS', json.dumps({s: dict(links=x, read_time=read_time(x)) for s, x in t.items()}), 'counted in the bind too' if a.bind else 'table only')
    return 0


if __name__ == '__main__':
    sys.exit(main())
