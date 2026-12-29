#!/usr/bin/env python3
"""leaf_consumer.py (AUTOLOOP/GEN-QCHEAD): the ONE consumer of register cycles added INSIDE a partition (a leaf
parameter stage, or a relay_depth sink row on a leaf), priced from one lag entry of autoloop_lag.json.

Lag scope (entry delta_cycles = the added edges):
  leafparam:<type>:<module>:<PARAM>   a register-count parameter of the leaf master on every instance of plan type <type>
                                      (plan form: existing partition_types[T].leaf_params; generator_args
                                      ["--value", N, "--outputs", "a,b,c"] = the new value and the delayed output ports)
  relaydepth:<type>:<inst>:<port>     existing partition_types[T].relay_depth sink row on that leaf input port
                                      (--outputs = the leaf outputs the delay reaches)

  leaf_consumer.py --bind BIND_DIR --plan PLAN --lag TABLE --out DIR [--tree ROOT]
      -> DIR/leaf_consumer.json; DIR/plan.json (leaf_params / relay_depth rows); DIR/core_pin_cycles.tsv and
         DIR/core_pin_cycles.asbuilt.json (existing HBM-HUB-RTL-1 form that bind's latency_consumers reads).
         No lag entry of these scopes: PLAN is copied byte for byte and nothing else is written.  Exit 0 consumed,
         3 REFUSED NO-CONSUMER.

Where the cycles can land: lane latency counts source LEAF to destination leaf, so a leaf-internal edge is never a lane
cycle (adding it to lane fixed_cycles would make bind build a SECOND register).  The reader of record is bind's
latency-consumer check: a fixed-latency contract (bind_latency_consumers.json) on a leaf that reads a delayed output
pin.  The readers are taken from the finished bind (bind_sinks.json).  If NO reader of the delayed pins holds a latency
contract, no table anywhere carries a number that this cycle moves: REFUSED NO-CONSUMER, with the readers listed.
Whether a strobe-driven reader is elastic (needs no consumer) is a design ruling, never inferred here.
"""
import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'die_plan'))
import bind_files as BF  # noqa: E402  (asbuilt.json / bind_sinks.json: plain, .zst or .gz)


class Refused(Exception):
    pass


def scope_of(entry):
    p = entry['scope'].split(':')
    if len(p) == 4 and p[0] in ('leafparam', 'relaydepth'):
        return dict(kind=p[0], type=p[1], what=p[2], name=p[3])
    return None


def arg(entry, key):
    a = entry.get('generator_args') or []
    return a[a.index(key) + 1] if key in a else None


def leaf_instances(plan, names, sc):
    """bound instance paths of the staged leaf on every partition of the type -> {partition: [path]}.
    names: bind_names.json {"<partition>.<local>": <as-built path>}"""
    parts = {p['name'] for p in plan['partitions'] if p['type'] == sc['type']}
    out = {}
    want = sc['what']
    for key, path in names.items():
        part, _, local = key.partition('.')
        if part not in parts:
            continue
        hit = (local == want or re.sub(r'_+', '_', local) == re.sub(r'_+', '_', want)) if sc['kind'] == 'relaydepth' \
            else bool(re.search(want if want.startswith('(') else r'(^|[._])%s$' % re.escape(want), local))
        if hit:
            out.setdefault(part, []).append(path)
    return out


def readers(sinks, sources, outputs):
    """{(reader leaf path, reader port): {source pin: bits}} of every bit driven by <source>.<output>"""
    want = {'%s.%s' % (s, o) for s in sources for o in outputs}
    out = {}
    for key, v in sinks.items():
        if not v or v[0] != 'pin':
            continue
        src = re.sub(r'\[\d+\]$', '', v[1])
        if src in want:
            leaf, port = re.sub(r'\[\d+\]$', '', key).rsplit('.', 1)
            r = out.setdefault((leaf, port), {})
            r[src] = r.get(src, 0) + 1
    return out


def fed_contracts(contracts, rd):
    """contracts whose instance reads a delayed pin on one of the ports the contract names (req or resp)"""
    hit = []
    for c in contracts:
        for (leaf, port), _ in rd.items():
            if c.get('inst') == leaf:
                pats = list(c.get('resp_ports') or []) + list(c.get('req_ports') or [])
                if not pats or any(re.fullmatch(p, port) for p in pats):
                    hit.append(dict(inst=leaf, param=c.get('param'), port=port))
                    break
    return hit


def consume(entry, plan, names, sinks, contracts, instances=None):
    """-> record; raises Refused('NO-CONSUMER: ...') carrying .record"""
    sc = scope_of(entry)
    outs = [x for x in (arg(entry, '--outputs') or '').split(',') if x]
    if not outs:
        raise Refused('NO-CONSUMER: the lag entry names no delayed output port (--outputs)')
    inst = instances or leaf_instances(plan, names, sc)
    parts = [p['name'] for p in plan['partitions'] if p['type'] == sc['type']]
    if not parts or set(inst) != set(parts):
        raise Refused('NO-CONSUMER: %s not found on every partition of %s in the bind (%d of %d)'
                      % (sc['what'], sc['type'], len(inst), len(parts)))
    srcs = sorted({s for v in inst.values() for s in v})
    rd = readers(sinks, srcs, outs)
    summary = {}
    for (leaf, port) in rd:
        key = '%s.%s' % (re.sub(r'_[WE]\d\.', '.', leaf), port)
        summary[key] = summary.get(key, 0) + 1
    fed = fed_contracts(contracts, rd)
    rec = dict(scope=entry['scope'], delta_cycles=entry['delta_cycles'], instances=srcs, outputs=outs, readers=summary,
               fixed_latency_contracts_fed=fed, contracts_total=len(contracts))
    if not rd:
        e = Refused('NO-CONSUMER: the bind shows no reader of %s' % ','.join(outs))
        e.record = rec
        raise e
    if not fed:
        e = Refused('NO-CONSUMER: %d reader port(s) of the delayed pins (%s) and none holds a fixed-latency contract (%d '
                    'contracts in the bind): no latency table carries a number this cycle moves'
                    % (len(summary), ', '.join(sorted(summary)[:6]), len(contracts)))
        e.record = rec
        raise e
    return rec


def plan_edit(plan, entry, module=None):
    """the generator's plan form: leaf_params rule / relay_depth sink row (idempotent per value)"""
    sc = scope_of(entry)
    t = plan['partition_types'][sc['type']]
    if sc['kind'] == 'leafparam':
        value = int(arg(entry, '--value'))
        rules = t.setdefault('leaf_params', [])
        r = next((r for r in rules if r.get('module') == sc['what']), None)
        if r is None:
            r = dict(module=sc['what'], params={}, note='AUTOLOOP %s' % entry['request'])
            rules.append(r)
        r['params'][sc['name']] = value
    else:
        rows = t.setdefault('relay_depth', [])
        row = dict(inst=sc['what'], port=sc['name'], side='sink', D=entry['delta_cycles'])
        if row not in rows:
            rows.append(row)
    return plan


def pin_rows(rec, module):
    """core_pin_cycles TSV (core, sub_block, port_or_bus, dir, added_cycles, note) for the delayed pins"""
    return ['\t'.join((module, 'autoloop', p, 'out', str(rec['delta_cycles']), rec['scope'])) for p in rec['outputs']]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for x in ('--bind', '--plan', '--lag', '--out'):
        ap.add_argument(x, required=True)
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    entries = [e for e in (json.load(open(a.lag))['entries'] if os.path.exists(a.lag) else []) if scope_of(e)]
    if not entries:
        shutil.copyfile(a.plan, out / 'plan.json')
        print('leaf_consumer: no in-partition lag entry; plan unchanged')
        return 0
    plan = json.load(open(a.plan))
    entries = [e for e in entries if scope_of(e)['type'] in plan['partition_types']]
    load = lambda f: json.load(open(os.path.join(a.bind, f)))
    names, sinks, contracts = load('bind_names.json'), BF.load(os.path.join(a.bind, 'bind_sinks.json')), load('bind_latency_consumers.json')['contracts']
    recs, bad, rows = [], [], []
    for e in entries:
        try:
            rec = consume(e, plan, names, sinks, contracts)
            plan_edit(plan, e)
            rows += pin_rows(rec, scope_of(e)['what'])
            recs.append(dict(rec, verdict='CONSUMED'))
        except Refused as x:
            bad.append(str(x))
            recs.append(dict(getattr(x, 'record', dict(scope=e['scope'])), verdict='REFUSED', reason=str(x)))
    (out / 'leaf_consumer.json').write_text(json.dumps(dict(bind=a.bind, entries=recs), indent=1) + '\n')
    if bad:
        for b in bad:
            print('REFUSED', b)
        return 3
    (out / 'plan.json').write_text(json.dumps(plan, indent=1) + '\n')
    (out / 'core_pin_cycles.tsv').write_text('\n'.join(['# core\tsub_block\tport_or_bus\tdir\tadded_cycles\tnote'] + rows) + '\n')
    (out / 'core_pin_cycles.asbuilt.json').write_text(json.dumps([
        dict(tsv=str((out / 'core_pin_cycles.tsv').resolve()), core=scope_of(e)['what'], module=scope_of(e)['what'])
        for e in entries], indent=1) + '\n')
    print('leaf_consumer: %d entr(ies) consumed' % len(recs))
    return 0


if __name__ == '__main__':
    sys.exit(main())
