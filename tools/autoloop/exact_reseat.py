#!/usr/bin/env python3
"""exact_reseat.py -- AUTOLOOP/ACT-RESEAT: exactness of a re-seat (netlist unchanged, 0 cycles).

Two independent checks:
  netlist   the bound netlist option-off and option-on are identical: comment- and whitespace-free token stream of every
            module, and the port list of the top.  Must-fail (generated): one changed cell, one changed net.
  geometry  the ON plan differs from the OFF plan in partition_types.<T>.relay_sites VALUES only (same keys), every moved
            seat is inside the outline and outside every hard core (6 um halo), and every moved chain is no longer than
            before and (reported) within the 405 um reach.  Must-fail (generated): a seat outside the outline, a seat in a
            core keep-out, a deleted seat key, an unrelated plan edit.
The die-level G0 (tools/die_plan/check.py) runs in the row gate of the rebuild; it is not re-implemented here.

    exact_reseat.py geometry --off PLAN --on PLAN --types T[,T] [--out J]
    exact_reseat.py netlist  --off DIR|FILES --on DIR|FILES --top NAME [--out J]
Exit 0 PASS, 1 FAIL (a mutation that passes = CHECK-BLIND, exit 1), 2 usage.
"""
import argparse
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reseat as RS  # noqa: E402

TOKEN = re.compile(r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\])*"|\\[^\s]+|[A-Za-z_$][A-Za-z0-9_$]*|\d*\'[sS]?[bodhBODH][0-9a-fA-FxXzZ_?]+|\d+|\S', re.S)


# ------------------------------------------------------------------------------------------------ netlist
def tokens(text):
    return [t for t in TOKEN.findall(text) if not (t.startswith('//') or t.startswith('/*'))]


def modules(paths):
    """{module name: token list} of a set of Verilog files; text outside modules under the key ''"""
    out = {'': []}
    for p in paths:
        tk = tokens(open(p, errors='replace').read())
        i = 0
        while i < len(tk):
            if tk[i] == 'module':
                j = i
                while j < len(tk) and tk[j] != 'endmodule':
                    j += 1
                name = tk[i + 1]
                if name in out and out[name] != tk[i:j + 1]:
                    name = name + '@2'
                out[name] = tk[i:j + 1]
                i = j + 1
            else:
                out[''].append(tk[i])
                i += 1
    return out


def ports(mod):
    """header port list of a module token list (ANSI or name list), parameters included"""
    return mod[2:mod.index(';') + 1] if ';' in mod else mod


def sha(tokens_):
    return hashlib.sha256('\x1f'.join(tokens_).encode()).hexdigest()


def files(spec):
    out = []
    for s in spec:
        if os.path.isdir(s):
            out += sorted(os.path.join(s, n) for n in os.listdir(s) if n.endswith(('.v', '.sv', '.vh', '.svh')))
        else:
            out.append(s)
    if not out:
        raise ValueError('no netlist files in %s' % spec)
    return out


def compare(a, b, top):
    errs = []
    if top not in a or top not in b:
        return ['TOP: module %s is not in both netlists' % top]
    if sha(ports(a[top])) != sha(ports(b[top])):
        errs.append('PORTS: port list of %s differs' % top)
    for m in sorted(set(a) | set(b)):
        if m not in a or m not in b:
            errs.append('MODULE: %s only on one side' % (m or '<outside>'))
        elif sha(a[m]) != sha(b[m]):
            errs.append('BODY: %s differs' % (m or '<outside>'))
    return errs


def instances(mod):
    """indexes of `master inst (` triples inside one module"""
    return [i for i in range(2, len(mod) - 2) if re.match(r'[A-Za-z_\\]', mod[i]) and re.match(r'[A-Za-z_\\]', mod[i + 1])
            and mod[i + 2] == '(' and mod[i - 1] in (';', 'begin', 'end') and mod[i] not in ('if', 'else', 'for', 'case', 'assign')]


def netlist_mutations(a, top):
    """-> [(name, mutant)]: one changed cell (instance master) and one changed net (a connection) in one module"""
    out = []
    names = [top] + sorted(m for m in a if m not in ('', top))
    for m in names:
        ins = instances(a[m])
        if ins:
            c = dict(a)
            c[m] = list(a[m])
            c[m][ins[len(ins) // 2]] += '_x'
            out.append(('one-cell-changed:%s' % m, c))
            break
    for m in names:
        con = [i for i in range(2, len(a[m]) - 1) if a[m][i - 2] == '(' or a[m][i - 1] == '(']
        con = [i for i in con if re.match(r'[A-Za-z_]', a[m][i]) and a[m][i + 1] in (')', '[') and i > a[m].index(';')]
        if con:
            c = dict(a)
            c[m] = list(a[m])
            c[m][con[len(con) // 2]] += '_x'
            out.append(('one-net-changed:%s' % m, c))
            break
    return out


def check_netlist(off, on, top):
    a, b = modules(files(off)), modules(files(on))
    errs = compare(a, b, top)
    muts = []
    for name, m in netlist_mutations(a, top):
        r = compare(a, m, top)
        muts.append(dict(name=name, expect='FAIL', verdict='FAIL' if r else 'PASS', why=(r or [''])[0]))
    kinds = {n.split(':')[0] for n in (x['name'] for x in muts)}
    if kinds != {'one-cell-changed', 'one-net-changed'}:
        errs.append('NO-MUTATION: only %s could be generated' % sorted(kinds))
    return dict(verdict=verdict(errs, muts), errors=errs[:40], mutations=muts, modules=len(a) - 1,
                netlist_sha_off=sha([sha(a[m]) for m in sorted(a)]), netlist_sha_on=sha([sha(b[m]) for m in sorted(b)]),
                port_sha_off=sha(ports(a[top])) if top in a else None, port_sha_on=sha(ports(b[top])) if top in b else None)


def verdict(errs, muts):
    if errs:
        return 'FAIL'
    return 'CHECK-BLIND' if any(m['verdict'] == 'PASS' for m in muts) else 'PASS'


# ------------------------------------------------------------------------------------------------ exact_check hook
def layers(ctx):
    """exact.x_reseat = {plan_off, plan_on, types, [netlist_off: [files|dirs], netlist_on, top]} ->
    [(layer name, result, mutation rows)].  Without the two bound netlists the netlist layer is PENDING (not a pass)."""
    spec = ctx.exact['x_reseat']
    out = []

    def run(name, fn):
        try:
            r = fn()
        except Exception as e:                      # a layer that cannot run never passes
            r = dict(verdict='FAIL', errors=['ERROR: %s: %s' % (type(e).__name__, str(e)[:600])], mutations=[])
        muts = [dict(m, layer=name) for m in r.pop('mutations', [])]
        out.append((name, r, muts))
    load = lambda k: json.loads(ctx.path(spec[k]).read_text())
    def pair():
        off, on = load('plan_off'), load('plan_on')
        if ctx.resp.get('x_action') != 'reseat':          # other constructs in the same response: judge the seat move alone
            only = off
            for tn in spec['types']:
                only = thaw(only, tn)
                only['partition_types'][tn]['relay_sites'] = on['partition_types'][tn].get('relay_sites') or {}
            on = only
        return off, on
    run('reseat_geometry', lambda: check_geometry(*pair(), spec['types']))
    if ctx.resp.get('x_action') != 'reseat':
        return out                                        # netlist identity does not apply: the other construct changes it
    if spec.get('netlist_off') and spec.get('netlist_on'):
        run('reseat_netlist', lambda: check_netlist([str(ctx.path(p)) for p in spec['netlist_off']],
                                                    [str(ctx.path(p)) for p in spec['netlist_on']], spec['top']))
    else:
        out.append(('reseat_netlist', dict(verdict='PENDING', errors=['PENDING: the bound netlists do not exist before '
                                           'the row gate; run exact_reseat.py netlist on them']), []))
    return out


# ------------------------------------------------------------------------------------------------ geometry
def thaw(plan, tn):
    """copy only the path to partition_types.<tn>.relay_sites (a die plan is large: never deep-copied)"""
    p = dict(plan)
    p['partition_types'] = dict(plan['partition_types'])
    if tn in p['partition_types']:
        t = p['partition_types'][tn] = dict(p['partition_types'][tn])
        t['relay_sites'] = dict(t.get('relay_sites') or {})
    return p


def geometry(off, on, types):
    """-> (errors, facts)"""
    errs, facts = [], {}
    a, b = off, on
    moved_total = 0
    for tn in types:
        ta, tb = a['partition_types'].get(tn), b['partition_types'].get(tn)
        if ta is None or tb is None:
            errs.append('TYPE: %s is not in both plans' % tn)
            continue
        ra, rb = ta.get('relay_sites') or {}, tb.get('relay_sites') or {}
        a, b = thaw(a, tn), thaw(b, tn)
        a['partition_types'][tn].pop('relay_sites'), b['partition_types'][tn].pop('relay_sites')
        if set(ra) != set(rb):
            errs.append('KEYS: %s relay_sites keys differ (%d added, %d removed)' % (tn, len(set(rb) - set(ra)), len(set(ra) - set(rb))))
        moved = sorted(k for k in set(ra) & set(rb) if ra[k] != rb[k])
        moved_total += len(moved)
        t = off['partition_types'][tn]
        rects, outline = RS.cores(t), t['outline_um']
        outside = [k for k in moved if not (0 <= rb[k][0] <= outline[0] and 0 <= rb[k][1] <= outline[1])]
        keep = [k for k in moved if k not in outside and not RS.legal(rb[k], rects, outline)]
        if outside:
            errs.append('OUTLINE: %s %d moved seat(s) outside %s, first %s %s' % (tn, len(outside), outline, outside[0], rb[outside[0]]))
        if keep:
            errs.append('KEEPOUT: %s %d moved seat(s) in a hard-core keep-out or the outline margin, first %s %s' % (tn, len(keep), keep[0], rb[keep[0]]))
        buses = sorted({m.group(1) for m in (re.match(r'u_lpad_(\w+?)\.[rq]\[', k) for k in moved) if m})
        other = [k for k in moved if not re.match(r'u_lpad_\w+?\.r\[\d+\]\[\d+\]$', k)]
        if other:
            errs.append('SCOPE: %s moved a seat that is not a pad rank: %s' % (tn, other[0]))
        per = {}
        for bus in buses:
            if errs:
                break
            ca = RS.chains(dict(t, relay_sites=ra), bus)
            old = new = 0.0
            over = worse = 0
            for bit, c in ca.items():
                if all(ra[k] == rb.get(k) for k in c['keys']):
                    continue
                o = max(RS.legs([c['start']] + [tuple(ra[k]) for k in c['keys']] + [c['end']], rects, outline))
                n = max(RS.legs([c['start']] + [tuple(rb[k]) for k in c['keys']] + [c['end']], rects, outline))
                old, new = max(old, o), max(new, n)
                over += n > RS.REACH_UM
                worse += n > o + 1e-6
            if worse:
                errs.append('LONGER: %s %s: %d moved chain(s) got a longer worst leg' % (tn, bus, worse))
            per[bus] = dict(old_max_leg_um=round(old, 1), new_max_leg_um=round(new, 1), moved_chains_over_reach=over)
        facts[tn] = dict(seats_moved=len(moved), buses=per)
    if a != b:
        keys = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
        errs.append('PLAN-DIFF: the plans differ outside relay_sites of %s (top keys %s)' % (types, keys))
    if not moved_total:
        errs.append('NOTHING-MOVED: the ON plan moves no seat (option ignored)')
    return errs, facts


def geometry_mutations(off, on, types):
    tn = types[0]
    t = off['partition_types'][tn]
    moved = sorted(k for k, v in on['partition_types'][tn].get('relay_sites', {}).items() if t.get('relay_sites', {}).get(k) != v)
    if not moved:
        return []
    k = moved[len(moved) // 2]

    def mut(f):
        m = thaw(on, tn)
        f(m)
        return m
    rects = RS.cores(t)
    out = [('seat-outside-outline', mut(lambda m: m['partition_types'][tn]['relay_sites'].__setitem__(k, [t['outline_um'][0] + 5.0, 10.0])))]
    if rects:
        r = rects[0]
        out.append(('seat-in-core-keepout', mut(lambda m: m['partition_types'][tn]['relay_sites'].__setitem__(k, [(r[0] + r[2]) / 2, (r[1] + r[3]) / 2]))))
    out.append(('seat-key-deleted', mut(lambda m: m['partition_types'][tn]['relay_sites'].pop(k))))
    out.append(('unrelated-plan-edit', mut(lambda m: m.__setitem__('x_mutant', 1))))
    return out


def check_geometry(off, on, types):
    errs, facts = geometry(off, on, types)
    muts = []
    for name, m in geometry_mutations(off, on, types):
        e, _ = geometry(off, m, types)
        muts.append(dict(name=name, expect='FAIL', verdict='FAIL' if e else 'PASS', why=(e or [''])[0][:200]))
    if not muts and not errs:
        errs.append('NO-MUTATION')
    return dict(verdict=verdict(errs, muts), errors=errs, mutations=muts, facts=facts)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    g = sub.add_parser('geometry'); g.add_argument('--off', required=True); g.add_argument('--on', required=True)
    g.add_argument('--types', required=True); g.add_argument('--out')
    n = sub.add_parser('netlist'); n.add_argument('--off', required=True, nargs='+'); n.add_argument('--on', required=True, nargs='+')
    n.add_argument('--top', required=True); n.add_argument('--out')
    a = ap.parse_args(argv)
    if a.cmd == 'geometry':
        r = check_geometry(json.load(open(a.off)), json.load(open(a.on)), a.types.split(','))
    else:
        r = check_netlist(a.off, a.on, a.top)
    text = json.dumps(r, indent=1)
    if a.out:
        open(a.out, 'w').write(text + '\n')
    print(text)
    return 0 if r['verdict'] == 'PASS' else 1


if __name__ == '__main__':
    sys.exit(main())
