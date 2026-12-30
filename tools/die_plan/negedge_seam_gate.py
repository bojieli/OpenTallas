#!/usr/bin/env python3
"""Die-assembly gate NEGEDGE-SEAM: no falling-edge output of one unit may drive a falling-edge input of another.

  negedge_seam_gate.py --plan die_plan.json --edges DIR [--json OUT]

Connectivity: the plan's `ports` (src part.bus -> dst part.bus) and `partitions` (part -> unit type).
Edge evidence: DIR/<type>.json written by unit_port_edges.py from that type's netlist.
A combinational feedthrough is followed across the die to the flop that really launches / captures.
Per connection and bit: FAIL both sides falling; PASS both sides known and not both falling; UNKNOWN
otherwise (no netlist for the type, or an UNK label). Unknown is never passed.
Exit 0 all PASS, 1 at least one FAIL, 2 no FAIL but something UNKNOWN (or no connection to judge).
"""
import argparse, collections as C, json, os, sys

from unit_port_edges import FORMAT

# labels that are evidence of "no falling edge here"; anything not listed or parsed below is UNKNOWN
NOT_FALLING = ('R', 'CLK', 'ASYNC', 'CONST', 'OPEN')


class Die:
    def __init__(self, plan, edges):
        self.type = {p['name']: p['type'] for p in plan['partitions']}
        self.conns = plan['ports']
        self.edges = edges
        self.into, self.outof = C.defaultdict(list), C.defaultdict(list)
        for c in self.conns:
            self.into[c['dst']['part'], c['dst']['bus']].append((c['src']['part'], c['src']['bus']))
            self.outof[c['src']['part'], c['src']['bus']].append((c['dst']['part'], c['dst']['bus']))
        self.memo = {}

    def side(self, part, bus, bit, out, stack=()):
        """(falling, unknown-reason set) of one end of a connection; out=True is the driving end."""
        key = (part, bus, bit, out)
        if key in self.memo:
            return self.memo[key]
        if key in stack:
            return False, {'feedthrough-loop'}
        ent = self.edges.get(self.type.get(part))
        if ent is None:
            res = False, {'no-netlist'}
        elif ent.get('format') != FORMAT:
            res = False, {'stale-edge-table'}
        else:
            p = ent['ports'].get(bus)
            if p is None or p['dir'] != ('output' if out else 'input'):
                res = False, {'bus-not-in-netlist'}
            elif str(bit) not in p['bits']:
                res = False, {'bit-not-in-netlist'}
            else:
                fall, unk = False, set()
                for lab in p['bits'][str(bit)].split('|'):
                    if lab == 'F' or lab.startswith('F:'):
                        fall = True
                    elif lab in NOT_FALLING or lab.startswith('R:'):
                        pass
                    elif lab.startswith('UNK:'):
                        unk.add(lab.split(':')[1])
                    elif lab.startswith('THRU:'):
                        name = lab[5:]
                        tb, _, tail = name.partition('[')
                        ti = int(tail[:-1]) if tail else 0
                        far = (self.into if out else self.outof).get((part, tb))
                        if not far:
                            unk.add('feedthrough-to-die-edge')
                        for q, qb in far or ():
                            f, u = self.side(q, qb, ti, out, stack + (key,))
                            fall, unk = fall or f, unk | u
                    else:
                        unk.add('empty-or-unrecognised-label')
                res = fall, unk
        if not stack:
            self.memo[key] = res
        return res

    def judge(self):
        rows = []
        for c in self.conns:
            s, d = c['src'], c['dst']
            n = C.Counter()
            why = C.Counter()
            for bit in range(c['width']):
                sf, su = self.side(s['part'], s['bus'], bit, True)
                df, du = self.side(d['part'], d['bus'], bit, False)
                if sf and df:
                    n['fail'] += 1
                elif su or du:
                    n['unknown'] += 1
                    why.update({'src:' + x for x in su} | {'dst:' + x for x in du})
                else:
                    n['pass'] += 1
                n['src_fall'] += sf
                n['dst_fall'] += df
            status = 'FAIL' if n['fail'] else 'UNKNOWN' if n['unknown'] or not c['width'] else 'PASS'
            rows.append({'id': c['id'], 'src': '%s.%s' % (s['part'], s['bus']), 'dst': '%s.%s' % (d['part'], d['bus']),
                         'src_type': self.type.get(s['part']), 'dst_type': self.type.get(d['part']),
                         'width': c['width'], 'status': status, 'bits': dict(n), 'unknown_why': dict(why)})
        return rows


def load_edges(d):
    out = {}
    for f in sorted(os.listdir(d)):
        if f.endswith('.json'):
            j = json.load(open(os.path.join(d, f)))
            out[j['unit']] = j
    return out


def report(plan, edges):
    die = Die(plan, edges)
    rows = die.judge()
    types = set(die.type.values())
    st, bits, why = C.Counter(r['status'] for r in rows), C.Counter(), C.Counter()
    for r in rows:
        bits.update({k: r['bits'].get(k, 0) for k in ('pass', 'fail', 'unknown')})
        why.update(r['unknown_why'])
    have = types & set(edges)
    return {'gate': 'NEGEDGE-SEAM', 'connections': len(rows), 'status': {k: st[k] for k in ('PASS', 'FAIL', 'UNKNOWN')},
            'bits': {k: bits[k] for k in ('pass', 'fail', 'unknown')},
            'unit_types': len(types), 'unit_types_with_netlist': len(have),
            'instances': len(die.type), 'instances_with_netlist': sum(t in have for t in die.type.values()),
            'unknown_why_connections': {k: sum(k in r['unknown_why'] for r in rows) for k in sorted(why)},
            'rows': rows}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--plan', required=True)
    ap.add_argument('--edges', required=True)
    ap.add_argument('--json')
    a = ap.parse_args(argv)
    r = report(json.load(open(a.plan)), load_edges(a.edges))
    if a.json:
        json.dump(r, open(a.json, 'w'), indent=1)
    for row in r['rows']:
        if row['status'] == 'FAIL':
            print('FAIL NEGEDGE-SEAM %s: %s -> %s (%d of %d bits fall -> fall)' %
                  (row['id'], row['src'], row['dst'], row['bits']['fail'], row['width']))
    print(json.dumps({k: v for k, v in r.items() if k != 'rows'}))
    if r['status']['FAIL']:
        return 1
    return 2 if r['status']['UNKNOWN'] or not r['connections'] else 0


if __name__ == '__main__':
    sys.exit(main())
