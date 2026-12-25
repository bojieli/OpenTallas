#!/usr/bin/env python3
"""stage_cut.py (AUTOLOOP/GEN-QCHEAD): the exact cut of "one more register stage on a named leaf input port inside a
partition", computed from the bound partition netlist.  Plan form (existing, nothing new): sink rows
partition_types[T].relay_depth = [{inst, port, side: "sink", D, bits: [lo, hi]}] (bind.py / kit_relay_depth.py realise
them; absent = byte-identical).

  stage_cut.py BOUND.sv --sink INST.PORT [--sink ...] [-D 1]      -> JSON closure and verdict

Word closure: the port word is staged whole.  Every input lane (u_lpad_ / u_bin_ output) that feeds a bit of a staged
word, directly or through as-built landing pads, must then be staged at EVERY one of its readers (else the lane's bits
arrive on two different edges), and every word that mixes such a lane in is staged whole, until nothing changes.
Verdicts:
  REFUSED INEXACT-AS-ASKED  a reader in the closure is not a leaf input port (flattened logic: assign / always), or a word
                            of the closure also carries bits that no lane drives (they would stay one edge early);
                            widen_to names the lanes: only a lane-level change can cut them together.
  REFUSED NO-CONSUMER       the closure is expressible as rows, but no calendar reads relay_depth cycles:
                            plan latency.internal_pipe_ack only acknowledges their digest (lane_asbuilt_latency), and
                            latency_consumers counts crossing lanes.  `consumer` = None until one exists.
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from exact_lockup import _split_ports, _strip, input_ports  # noqa: E402

PAD_Q = re.compile(r'^u_(lpad|bin)_(.+)$')
STAGE_MODS = ('ot_dp_dly', 'ot_dp_dly_keep', 'ot_dp_dly_cnt')
INST = re.compile(r'(?m)^[ \t]*(?:\(\*[^\n]*?\*\)[ \t]*)?([A-Za-z_]\w*)[ \t]*(?:#[ \t]*\((?:[^()\n]|\([^()\n]*\))*\)[ \t]*)?'
                  r'(?<![\w])([A-Za-z_]\w*)[ \t]*\(((?:[^;])*?)\)[ \t]*;')
KEYWORDS = {'module', 'assign', 'wire', 'reg', 'input', 'output', 'always', 'if', 'else', 'begin', 'end', 'case', 'generate',
            'for', 'localparam', 'parameter', 'integer', 'genvar', 'function', 'initial'}


def idents(expr):
    expr = re.sub(r"\d+'[bdh][0-9a-fA-FxzXZ_]+", ' ', expr)
    return [m.group(1) for m in re.finditer(r'(?<![\w$.\\])([A-Za-z_][\w$]*)', expr)]


def parse(text):
    """-> (instances [{mod, name, ports}], other statements [(lhs names, rhs names, label)])"""
    t = _strip(text)
    insts, spans = [], []
    for m in INST.finditer(t):
        if m.group(1) in KEYWORDS or m.group(2) in KEYWORDS:
            continue
        ports = _split_ports(m.group(3))
        if not ports:
            continue
        insts.append(dict(mod=m.group(1), name=m.group(2), ports=ports))
        spans.append(m.span())
    rest, last = [], 0
    for a, b in spans:
        rest.append(t[last:a])
        last = b
    # everything outside instance statements, statement by statement: whatever mentions a lane net and is not a bare
    # declaration is a reader that no leaf-port row can cut (conservative: nothing is judged by its syntax)
    stmts = []
    for chunk in ''.join(r + ';' for r in rest + [t[last:]]).split(';'):
        c = chunk.strip()
        if not c or (re.match(r'(module|input|output|wire|reg)\b', c) and '=' not in c):
            continue
        label = ' '.join(c.split())[:60]
        if c.startswith('wire') or c.startswith('assign'):
            rhs = idents(c.split('=', 1)[1]) if '=' in c else []
        else:
            rhs = [x for x in idents(c) if x not in KEYWORDS]
        stmts.append(([], rhs, label))
    return insts, stmts


class Net:
    def __init__(self, text):
        self.insts, self.stmts = parse(text)
        self.by_name = {i['name']: i for i in self.insts}
        self.lane_of, self.stage_of = {}, {}
        for i in self.insts:
            out = idents(i['ports'].get('q', ''))
            m = PAD_Q.match(i['name'])
            if m and out:
                for n in out:
                    # u_bin_ feeding u_lpad_: the pad's output wins (it is what the partition reads)
                    if m.group(1) == 'lpad' or n not in self.lane_of:
                        self.lane_of[n] = m.group(2)
            elif i['mod'] in STAGE_MODS:
                for n in out:
                    self.stage_of[n] = i
        padded = {i['name'][len('u_lpad_'):] for i in self.insts if i['name'].startswith('u_lpad_')}
        for n, b in list(self.lane_of.items()):       # drop u_bin_ outputs of buses that continue into a lane pad
            if b in padded and any(n in idents(self.by_name['u_bin_' + b]['ports'].get('q', '')) for _ in [0]
                                   if 'u_bin_' + b in self.by_name):
                del self.lane_of[n]

    def origins(self, name, seen=None):
        """the input lanes a net comes from through as-built stages; {None} part = something that is not a lane"""
        seen = seen or set()
        if name in self.lane_of:
            return {self.lane_of[name]}
        s = self.stage_of.get(name)
        if s is None or name in seen:
            return {None}
        seen.add(name)
        out = set()
        for n in idents(s['ports'].get('d', '')):
            out |= self.origins(n, seen)
        return out or {None}

    def readers(self, lane):
        """-> ([(inst, port)] leaf input ports, [labels] other statements) that read the lane, through as-built stages"""
        nets = {n for n, b in self.lane_of.items() if b == lane}
        grown = True
        while grown:
            grown = False
            for n, s in self.stage_of.items():
                if n not in nets and nets & set(idents(s['ports'].get('d', ''))):
                    nets.add(n)
                    grown = True
        ports, other = [], []
        for i in self.insts:
            if i['mod'] in STAGE_MODS or PAD_Q.match(i['name']):
                continue
            for p, e in i['ports'].items():
                if nets & set(idents(e)):          # a lane net is driven by its pad only: every connection reads it
                    ports.append((i['name'], p))
        for _, rhs, label in self.stmts:
            if nets & set(rhs):
                other.append(label)
        return ports, other


def closure(text, sinks, D=1):
    """sinks [(inst, port)] -> dict(verdict, reason, widen_to, lanes, rows, other_readers, non_lane_words, consumer)"""
    net = Net(text)
    for inst, port in sinks:
        if inst not in net.by_name or port not in net.by_name[inst]['ports']:
            return dict(verdict='REFUSED', reason='NO-GENERATOR-KNOB: %s.%s is not a leaf port of the bound netlist' % (inst, port))
    words, lanes, other, mixed = set(sinks), set(), set(), {}
    todo = list(words)
    while todo:
        inst, port = todo.pop()
        org = set()
        for n in idents(net.by_name[inst]['ports'][port]):
            org |= net.origins(n)
        if None in org:
            mixed['%s.%s' % (inst, port)] = sorted(x for x in org if x) or []
        for lane in sorted(x for x in org if x):
            if lane in lanes:
                continue
            lanes.add(lane)
            ports, oth = net.readers(lane)
            other |= {'%s: %s' % (lane, x) for x in oth}
            for w in ports:
                if w not in words:
                    words.add(w)
                    todo.append(w)
    r = dict(lanes=sorted(lanes), words=sorted('%s.%s' % w for w in words), n_other_readers=len(other),
             other_readers=sorted(other)[:12], non_lane_words=dict(sorted(mixed.items())[:12]), n_non_lane_words=len(mixed),
             rows=[], consumer=None)
    if not lanes:
        return dict(r, verdict='REFUSED', reason='NO-CONSUMER: no input lane feeds the word: its latency is internal to the '
                    'partition and no calendar reads it')
    if other or mixed:
        return dict(r, verdict='REFUSED', widen_to=['lane:%s' % x for x in sorted(lanes)],
                    reason='INEXACT-AS-ASKED: the closure of %d lane(s) has %d reader(s) that are not leaf input ports and %d '
                    'word(s) carrying non-lane bits; rows on the named port(s) would cut the word partially'
                    % (len(lanes), len(other), len(mixed)))
    r['rows'] = [dict(inst=i, port=p, side='sink', D=D) for i, p in sorted(words)]
    return dict(r, verdict='REFUSED', reason='NO-CONSUMER: %d relay_depth sink row(s) would cut the word whole, but no '
                'calendar reads relay_depth cycles (latency.internal_pipe_ack only acknowledges their digest)' % len(words))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('bound')
    ap.add_argument('--sink', action='append', required=True)
    ap.add_argument('-D', type=int, default=1)
    a = ap.parse_args(argv)
    import gzip
    text = (gzip.open if a.bound.endswith('.gz') else open)(a.bound, 'rt').read()
    print(json.dumps(closure(text, [tuple(s.rsplit('.', 1)) for s in a.sink], a.D), indent=1))
    return 3


if __name__ == '__main__':
    sys.exit(main())
