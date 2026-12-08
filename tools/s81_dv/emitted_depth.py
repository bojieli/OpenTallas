#!/usr/bin/env python3
"""Register depth of declared relay stages read from the EMITTED bound band wrappers (bind/rtl/<type>.sv).

frame_schedule_asb.py traces the as-built frame with the plan's relay_depth rows added.  Comparing that trace with a figure
taken from the same rows proves nothing about the hardware, so this reader counts the stages the binder actually wrote: it
follows `assign` statements and `ot_dp_dly` instances backward, bit by bit, from a leaf input (or the xo output station)
to the first net driven by anything else.  Only the relay_depth instances (u_y_xd_*) count: other ot_dp_dly chains on
the same path (seam station chains, pads) are bound-plan depths that the frame check accounts separately.  Relay lockup
latches (ot_dp_lk u_lk_xd_*) are passed through and add no edge between flops; the one that drives the sink itself is
reported apart, because the binder prices it as one declared edge (lockup_cycles) when the core captures on the falling
edge, which the wrapper alone cannot show.  The xo walk also passes through the u_y_xo<k>_<n> relay leaves (their own
registers are part of the static figure): a relay_depth row may sit before or after the last relay.  The walk reads only
the wrapper text; no plan, row or pipe record enters it.

As a command it checks EVERY declared stage of selected frames: each bit of the bind's bind_core_input_pipe.json whose sink
is an emitted leaf must have that many relay flops in front of it in bind/rtl (plus one only where the pin is driven by a
relay latch and the plan row declares a lockup edge), and no emitted leaf pin may have relay flops the record lacks.
A record on flattened glue ($N.<port>) is checked at that cell's output net w_<band>_N_Y (or w_N_Y), and walks from further down
stop there (those stages are the glue record's).

  emitted_depth.py --bind DIR --plan PLAN.json --map MAP.json --frame u_f_0L01 [--frame ...] [--out R.json]
"""
import argparse
import collections
import json
import re
import sys
from pathlib import Path

_IDENT = r'[A-Za-z_]\w*'
_TERM = re.compile(r'^\s*(' + _IDENT + r')\s*(?:\[\s*(\d+)\s*(?::\s*(\d+)\s*)?\])?\s*$')
_DECL = re.compile(r'^\s*(?:input|output|inout)?\s*(?:wire|reg|logic)\s*(?:\[\s*(\d+)\s*:\s*0\s*\])?\s*(' + _IDENT + r')\s*[;,)]?', re.M)
_PORT = re.compile(r'^\s*(?:input|output|inout)\s+(?:wire\s+|reg\s+|logic\s+)?\[\s*(\d+)\s*:\s*0\s*\]\s*(' + _IDENT + r')', re.M)
_ASSIGN = re.compile(r'^\s*assign\s+(.+?)\s*=\s*(.+?);', re.M)
_DLY = re.compile(r'^\s*ot_dp_dly(?:_keep)?\s*#\(\.W\(\d+\),\s*\.D\((\d+)\)\)\s*(' + _IDENT + r')\s*\((.*)\);', re.M)
_LK = re.compile(r'^\s*ot_dp_lk\s*#\(\.W\(\d+\)\)\s*(' + _IDENT + r')\s*\((.*)\);', re.M)
_CONN = re.compile(r'\.(' + _IDENT + r')\(((?:[^()]|\([^()]*\))*)\)')
_ASBUILT = re.compile(r'^\s*// as-built (\S+)\s*$')


class Wrapper:
    def __init__(self, text):
        self.width = {n: int(h or 0) + 1 for h, n in _DECL.findall(text)}
        self.width.update({n: int(h) + 1 for h, n in _PORT.findall(text)})
        self.drive = {}                       # bit -> (source bit, relay flops, relay lockup latches)
        for lhs, rhs in _ASSIGN.findall(text):
            a, b = self.bits(lhs), self.bits(rhs)
            if a is None or b is None:
                continue                      # logic, constants: the net is a path origin
            for x, y in zip(a, b):
                self.drive[x] = (y, 0, 0)
        for d, name, body in _DLY.findall(text):
            con = dict(_CONN.findall(body))
            a, b = self.bits(con['q']), self.bits(con['d'])
            if a is None or b is None or len(a) != len(b):
                raise ValueError(f'ot_dp_dly {name}: unreadable or unequal d/q')
            for x, y in zip(a, b):
                self.drive[x] = (y, int(d) if name.startswith('u_y_xd_') else 0, 0)
        for name, body in _LK.findall(text):
            con = dict(_CONN.findall(body))
            a, b = self.bits(con['q']), self.bits(con['d'])
            if a is None or b is None or len(a) != len(b):
                raise ValueError(f'ot_dp_lk {name}: unreadable or unequal d/q')
            for x, y in zip(a, b):
                if name.startswith('u_lk_xd_'):
                    self.drive[x] = (y, 0, 1)       # any other latch ends the walk
        self.leaves = {}                      # as-built instance path -> {port: expression}
        self.stations = {}                    # instance name -> {port: expression}
        lines = text.split('\n')
        i = 0
        while i < len(lines):
            m = _ASBUILT.match(lines[i])
            if m:
                body, j = [], i + 1
                while j < len(lines):
                    body.append(lines[j])
                    if lines[j].rstrip().endswith(');'):
                        break
                    j += 1
                self.leaves[m.group(1)] = dict(_CONN.findall('\n'.join(body)))
                i = j
            else:
                s = re.match(r'^\s*ot_dp_st\s*#\([^)]*\)\)\s*(' + _IDENT + r')\s*\((.*)\);', lines[i])
                if s:
                    self.stations[s.group(1)] = dict(_CONN.findall(s.group(2)))
            i += 1

    def bits(self, expr):
        """LSB-first [(net, index)] of an identifier / slice / concatenation, or None for anything else"""
        expr = expr.strip()
        if expr.startswith('{') and expr.endswith('}'):
            parts, depth, cur = [], 0, ''
            for ch in expr[1:-1]:
                depth += ch in '{[('
                depth -= ch in '}])'
                if ch == ',' and not depth:
                    parts.append(cur)
                    cur = ''
                else:
                    cur += ch
            parts.append(cur)
            out = []
            for p in reversed(parts):
                b = self.bits(p)
                if b is None:
                    return None
                out += b
            return out
        m = _TERM.match(expr)
        if not m:
            return None
        n, h, lo = m.group(1), m.group(2), m.group(3)
        if h is None:
            return [(n, k) for k in range(self.width.get(n, 1))]
        if lo is None:
            return [(n, int(h))]
        return [(n, k) for k in range(int(lo), int(h) + 1)]

    def stages(self, expr):
        """set of relay flops over the bits of expr"""
        return {f for f, _ in self.counts(expr)}

    def counts(self, expr, drive=None):
        drive = self.drive if drive is None else drive
        """set of (relay flops, 1 if a relay lockup latch drives this sink else 0) over the bits of expr"""
        bits = self.bits(expr)
        if bits is None:
            raise ValueError('unreadable connection ' + expr)
        return {self.walk(b, drive) for b in bits}

    def walk(self, b, drive=None, stop=()):
        """(relay flops, 1 if a relay lockup latch drives this sink) from one sink bit back to its origin"""
        drive = self.drive if drive is None else drive
        total, tail, seen = 0, 0, set()
        while b in drive and b not in stop:
            if b in seen:
                raise ValueError(f'assignment loop at {b}')
            seen.add(b)
            b, s, k = drive[b]
            if k and not total:
                tail = 1                        # before any flop going backward: this latch drives the sink
            total += s
        return total, tail

    def leaf_stages(self, suffix, port):
        """relay flops in front of one leaf input; suffix = '<band>.<as-built instance>' (the frame prefix is ignored)"""
        return self.stages(self.leaf_expr(suffix, port))

    def leaf_counts(self, suffix, port):
        return self.counts(self.leaf_expr(suffix, port))

    def leaf_expr(self, suffix, port):
        hit = [c for n, c in self.leaves.items() if n.endswith('.' + suffix)]
        if len(hit) != 1:
            raise ValueError(f'{suffix}: {len(hit)} emitted instances')
        if port not in hit[0]:
            raise ValueError(f'{suffix}.{port}: no such emitted connection')
        return hit[0][port]

    def xo_stages(self):
        hit = [c for n, c in self.stations.items() if n.startswith('u_bout_xo')]
        if not hit:
            raise ValueError('no xo output station in the wrapper')
        drive = dict(self.drive)
        for name, con in self.leaves.items():
            if re.search(r'u_y_xo\d+_\d+$', name) and 'i' in con and 'o' in con:
                a, b = self.bits(con['o']), self.bits(con['i'])
                if a is None or b is None or len(a) != len(b):
                    raise ValueError(f'{name}: unreadable or unequal relay i/o')
                for x, y in zip(a, b):
                    drive[x] = (y, 0, 0)
        return {f for c in hit for f, _ in self.counts(c['d'], drive)}


def san(name):
    return re.sub(r'_+', '_', re.sub(r'[^A-Za-z0-9_]', '_', name)).strip('_')


def lockup_pins(plan, type_name, band):
    """{(instance in bind form without the band, port)} whose plan rows declare a lockup edge"""
    out = set()
    for r in plan['partition_types'][type_name].get('relay_depth') or []:
        if r.get('lockup_cycles'):
            out.add((san(re.sub('^' + band + '_', '', r['inst'])), r.get('port', 'i')))
    return out


def check_band(wrapper, record, band, lockups):
    """record = {'<leaf path>.<port>[bit]' or '<leaf path>.<port>': D} of one frame band -> counts + mismatches"""
    leaves = {}
    for name, con in wrapper.leaves.items():
        parts = name.split('.')
        if band in parts:
            leaves['.'.join(parts[parts.index(band) + 1:])] = con
    want = collections.defaultdict(dict)
    for key, d in record.items():
        m = re.fullmatch(r'(.+)\.([A-Za-z_]\w*)(?:\[(\d+)\])?', key)
        if not m:
            raise ValueError('unreadable pipe record key ' + key)
        want[m.group(1), m.group(2)][None if m.group(3) is None else int(m.group(3))] = d
    checked, bad, glue = 0, [], 0
    glue_net = {}
    for leaf, _ in want:
        if leaf.startswith('$'):                     # a type's glue nets carry the band prefix or not
            names = [n for n in (f'w_{band}_{leaf[1:]}_Y', f'w_{leaf[1:]}_Y') if n in wrapper.width]
            if len(names) == 1:
                glue_net[leaf] = names[0]
    stop = {(n, k) for n in glue_net.values() for k in range(wrapper.width.get(n, 0))}
    for (leaf, port), bits_d in sorted(want.items()):
        net = glue_net.get(leaf)
        if net in wrapper.width:
            for i, d in bits_d.items():
                for k in range(wrapper.width[net]) if i is None else [i]:
                    got = wrapper.walk((net, k), stop=stop - {(net, k)})[0]
                    checked += 1
                    if got != d:
                        bad.append(f'{band}.{leaf}.{port}[{k}] emitted {got} record {d}')
            continue
        if leaf not in leaves or port not in leaves[leaf]:
            glue += len(bits_d)               # sink is flattened glue, not an emitted instance: NOT verified
            continue
        expr = leaves[leaf][port]
        n = wrapper.bits(expr)
        if n is None:
            raise ValueError(f'{band}.{leaf}.{port}: unreadable connection {expr}')
        for i, d in sorted(bits_d.items(), key=lambda kv: -1 if kv[0] is None else kv[0]):
            for k in range(len(n)) if i is None else [i]:
                flops, tail = wrapper.walk(n[k], stop=stop)
                got = flops + (1 if tail and (san(leaf), port) in lockups else 0)
                checked += 1
                if got != d:
                    bad.append(f'{band}.{leaf}.{port}[{k}] emitted {got} record {d}')
    for leaf, con in sorted(leaves.items()):
        for port, expr in con.items():
            n = wrapper.bits(expr)
            if n is None:
                continue
            have = want.get((leaf, port), {})
            for k, bit in enumerate(n):
                if wrapper.walk(bit, stop=stop)[0] and k not in have and None not in have:
                    bad.append(f'{band}.{leaf}.{port}[{k}] has emitted relay flops and no record')
    return dict(bits_checked=checked, bits_glue_not_verified=glue, mismatches=bad)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    for n in ('bind', 'plan', 'map'):
        ap.add_argument('--' + n, type=Path, required=True)
    ap.add_argument('--frame', action='append', required=True)
    ap.add_argument('--out', type=Path)
    a = ap.parse_args(argv)
    plan = json.loads(a.plan.read_text())
    pipe = json.loads((a.bind / 'bind_core_input_pipe.json').read_text())
    parts = json.loads(a.map.read_text())['parts']
    types = {p['name']: p['type'] for p in plan['partitions']}
    by = collections.defaultdict(dict)
    for key, d in pipe.items():
        bits = key.split('.', 2)
        if len(bits) == 3:
            by[bits[0], bits[1]][bits[2]] = d
    cache, out = {}, {}
    for frame in a.frame:
        tot = dict(bits_checked=0, bits_glue_not_verified=0, mismatches=[])
        for band in ('u_r0', 'u_r1', 'u_r2'):
            t = types[parts[f'{frame}.{band}']]
            if t not in cache:
                cache[t] = load(a.bind / 'rtl', t)
            r = check_band(cache[t], by.get((frame, band), {}), band, lockup_pins(plan, t, band))
            tot['bits_checked'] += r['bits_checked']
            tot['bits_glue_not_verified'] += r['bits_glue_not_verified']
            tot['mismatches'] += r['mismatches']
        tot['verdict'] = 'PASS' if tot['bits_checked'] and not tot['mismatches'] else 'FAIL'
        out[frame] = tot
        print('EMITTED_PIPE', frame, tot['verdict'], 'bits', tot['bits_checked'], 'glue_not_verified',
              tot['bits_glue_not_verified'], 'mismatches', len(tot['mismatches']), tot['mismatches'][:3], flush=True)
    if a.out:
        a.out.write_text(json.dumps(out, indent=1) + '\n')
    return 0 if all(v['verdict'] == 'PASS' for v in out.values()) else 1


def load(rtl_dir, type_name):
    return Wrapper((Path(rtl_dir) / f'{type_name}.sv').read_text())


if __name__ == '__main__':
    sys.exit(main())
