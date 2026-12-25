#!/usr/bin/env python3
"""exact_partition.py -- AUTOLOOP/EXACT: equivalence modulo lag at the PARTITION boundary of one leaf-parameter change
(DIECOMP 12-03: is the added stage elastic, a real fixed lag per output word, or neither).

  exact_partition.py cone --config C.json --out DIR      which partition output bits each leaf output can ever reach
                                                          (flattened netlist, leaf black-boxed; unbounded, any input)
  exact_partition.py lockstep --config C.json --out DIR  two copies of the bound partition (parameter off / on), leaf
                                                          data inputs cut to bench ports (same upstream logic in both),
                                                          every output bit compared at k = 0 and k = on - off, modes
                                                          "free" (every input random) and "legal"; runtime controls
  exact_partition.py judge --config C.json --out DIR     verdict per output word / field -> DIR/verdict.json

config: {"bound": file, "top": module, "inst": leaf instance, "leaf": module, "leaf_file": file, "param": name,
 "off": n, "on": m, "clock_re": regex, "reset": [input ports, active low], "sources": [...], "libdirs": [...],
 "cone_sources": [...] (black boxes allowed), "defines": [...], "fields": {output port: station instance},
 "legal": {cut port: [[weight, value|"rand"]]}, "legal_rest": value of every other input in legal mode,
 "strip_pins": [view-only input pins tied to a constant], "constants": {input port: value in both modes}, "control_prepare": [[old,new]], "controls": {name: [leaf output, old,
 new with @F@ = the run-time flag]},
 "cycles": n, "warm": n}
Verdict: ELASTIC (every output bit equal at k=0 in both modes) | LAG (each word has one k) | REFUSED."""
import argparse
import json
import os
import re
import subprocess
import sys
from collections import deque
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import exact_check as C  # noqa: E402
import exact_netlist as EN  # noqa: E402
import exact_stage as ST  # noqa: E402
import stage_cut as SC  # noqa: E402


def leaf_ports(text, leaf):
    """[(direction, name, width expression value)] of the leaf header (constant widths only)"""
    hdr = re.search(r'(?s)\bmodule\s+%s\b.*?\)\s*;' % re.escape(leaf), re.sub(r'//[^\n]*', '', text)).group(0)
    out = []
    for d, rng, name in re.findall(r'\b(input|output)\s+(?:wire|reg|logic)?\s*(\[[^\]]*\])?\s*([A-Za-z_]\w*)', hdr):
        w = 1
        if rng:
            hi, lo = rng[1:-1].split(':')
            w = eval(hi, {}) - eval(lo, {}) + 1              # constant arithmetic of the port range
        out.append((d, name, w))
    return out


def module_ports(text, top):
    t = re.sub(r'//[^\n]*|/\*.*?\*/', ' ', text, flags=re.S)
    hdr = re.search(r'(?s)\bmodule\s+%s\b\s*(?:#\s*\(.*?\))?\s*\((.*?)\)\s*;' % re.escape(top), t).group(1)
    out = []
    for d, rng, name in re.findall(r'\b(input|output)\s+(?:wire\s+|reg\s+|logic\s+)?(\[\s*\d+\s*:\s*\d+\s*\])?\s*([A-Za-z_]\w*)', hdr):
        w = 1
        if rng:
            hi, lo = rng[1:-1].split(':')
            w = int(hi) - int(lo) + 1
        out.append((d, name, w))
    return out


def instance_span(text, leaf, inst):
    m = re.search(r'\b%s\s+(?:#\s*\([^;]*?\)\s*)?%s\s*\(' % (re.escape(leaf), re.escape(inst)), text)
    if not m:
        raise ST.StageError('instance %s of %s not found' % (inst, leaf))
    end = text.index(';', m.end())
    return m, end


def variant(text, cfg, name, param, cut):
    """the bound module renamed, the instance's parameter set, its data inputs replaced by bench ports cut_<p>"""
    m, end = instance_span(text, cfg['leaf'], cfg['inst'])
    conns = text[m.end():end]
    decl = []
    for p, w in cut:
        pat = re.compile(r'\.%s\s*\(' % re.escape(p))
        mm = pat.search(conns)
        i, depth = mm.end(), 1
        while depth:
            depth += {'(': 1, ')': -1}.get(conns[i], 0)
            i += 1
        conns = conns[:mm.end()] + 'cut_%s' % p + conns[i - 1:]
        decl.append('    input wire %scut_%s,\n' % ('[%d:0] ' % (w - 1) if w > 1 else '', p))
    leaf_name = cfg['leaf'] + ('_ctl' if param is not None and param == cfg['on'] and cfg.get('controls') else '')
    inst = '%s %s%s (' % (leaf_name, '#(.%s(%d)) ' % (cfg['param'], param) if param is not None else '', cfg['inst'])
    t = text[:m.start()] + inst + conns + text[end:]
    for pin in cfg.get('strip_pins', []):       # view-only feedthrough pins the RTL model lacks: removed ONLY when tied
        t = re.sub(r',\s*\.%s\s*\(\s*1\'b[01]\s*\)(?=\s*[,)])' % re.escape(pin), '', t)
    top = re.search(r'\bmodule\s+%s\b\s*\(' % re.escape(cfg['top']), t)
    if not top:
        raise ST.StageError('bound module %s not found' % cfg['top'])
    return t[:top.start()] + 'module %s (\n' % name + ''.join(decl) + t[top.end():]


def control_leaf(cfg):
    """the leaf with each control switched by +CTL=<name> at run time (leaf renamed <leaf>_ctl)"""
    t = Path(cfg['leaf_file']).read_text()
    t = re.sub(r'\bmodule\s+%s\b' % re.escape(cfg['leaf']), 'module %s_ctl' % cfg['leaf'], t)
    for old, new in cfg.get('control_prepare', []):          # identity rewrite so each output has its own statement
        if t.count(old) != 1:
            raise ST.StageError('control_prepare: text %r occurs %d times' % (old, t.count(old)))
        t = t.replace(old, new)
    for name, (_, old, new) in cfg.get('controls', {}).items():
        if t.count(old) != 1:
            raise ST.StageError('control %s: text %r occurs %d times' % (name, old, t.count(old)))
        flag = 'ctl_%s' % re.sub(r'\W', '_', name)
        t = t.replace(old, new.replace('@F@', flag))
        i = t.index(');', t.index('module ')) + 2
        t = t[:i] + '\n    reg %s = 0; initial %s = $test$plusargs("CTL_%s");\n' % (flag, flag, name) + t[i:]
    return t


def cut_list(cfg):
    ports = leaf_ports(Path(cfg['leaf_file']).read_text(), cfg['leaf'])
    return [(n, w) for d, n, w in ports if d == 'input' and not re.search(cfg['clock_re'], n) and n not in cfg['reset']
            and not re.search(EN.RST_PORT, n)], [(n, w) for d, n, w in ports if d == 'output']


# ------------------------------------------------------------------------------------------------ cone of influence
def forward_cone(nl, start_bits):
    users = nl.users()
    seen, work = set(), deque(start_bits)
    while work:
        b = work.popleft()
        if not isinstance(b, int) or b in seen:
            continue
        seen.add(b)
        for n, p in users.get(b, ()):
            c = nl.cells[n]
            if EN.FF_RE.match(c['type']):
                if p != 'C':
                    work.append(c['conn']['Q'][0])
                continue
            work.extend(o for q, bits in c['conn'].items() if c['dirs'].get(q) == 'output' for o in bits)
    return seen


def cone(nl, inst_cell, outputs):
    """{leaf output: {partition output port: [bit indices reachable]}}"""
    c = nl.cells[inst_cell]
    res = {}
    for p in outputs:
        reach = forward_cone(nl, c['conn'].get(p, []))
        hit = {}
        for pn, (d, bits) in nl.ports.items():
            if d == 'output':
                ix = [i for i, b in enumerate(bits) if b in reach]
                if ix:
                    hit[pn] = ix
        res[p] = hit
    return res


def cmd_cone(cfg, out):
    ports = leaf_ports(Path(cfg['leaf_file']).read_text(), cfg['leaf'])
    bb = out / 'leaf_bb.v'
    bb.write_text('(* blackbox *) module %s(%s); endmodule\n' % (cfg['leaf'], ', '.join(
        '%s wire %s%s' % (d, '[%d:0] ' % (w - 1) if w > 1 else '', n) for d, n, w in ports)))
    outj = out / 'cone_netlist.json'
    q = ''.join(' -D%s' % d for d in cfg.get('defines', []))
    lines = ['read_verilog -sv -lib %s %s' % (q, bb)]
    lines += ['read_verilog -sv %s %s' % (q, f) for f in cfg['cone_sources']]
    lines += ['read_verilog -sv %s %s' % (q, cfg['bound'])]
    lines += ['hierarchy -check -top %s %s' % (cfg['top'], ' '.join('-libdir %s' % d for d in cfg.get('libdirs', []))),
              'proc', 'setattr -mod -unset keep_hierarchy', 'setattr -unset keep_hierarchy', 'flatten', 'memory', 'opt_dff -keepdc',
              'simplemap', 'opt_clean', 'write_json %s' % outj]
    (out / 'cone.ys').write_text('\n'.join(lines) + '\n')
    r = subprocess.run([C.find_yosys(), '-q', '-s', str(out / 'cone.ys')], capture_output=True, text=True)
    if r.returncode or not outj.exists():
        raise ST.StageError('yosys: ' + (r.stdout + r.stderr)[-1500:])
    nl = EN.load(json.loads(outj.read_text()), cfg['top'])
    outj.unlink()
    cells = [n for n, c in nl.cells.items() if c['type'].split('\\')[-1] == cfg['leaf'] or c['type'] == cfg['leaf']]
    if len(cells) != 1:
        raise ST.StageError('leaf instances in the flat netlist: %s' % cells)
    _, outs = cut_list(cfg)
    res = dict(cone=cone(nl, cells[0], [n for n, _ in outs]),
               black_boxes=sorted({c['type'] for c in nl.cells.values() if not c['type'].startswith('$')}),
               output_widths={pn: len(b) for pn, (d, b) in nl.ports.items() if d == 'output'},
               cells=len(nl.cells))
    (out / 'cone.json').write_text(json.dumps(res, indent=1) + '\n')
    print('CONE', {p: {k: len(v) for k, v in h.items()} for p, h in res['cone'].items()})
    return 0


# ------------------------------------------------------------------------------------------------ lock-step
def testbench(cfg, ports, cut):
    k = cfg['on'] - cfg['off']
    ncyc, warm = cfg.get('cycles', 3000), cfg.get('warm', 200)
    ins = [(n, w) for d, n, w in ports if d == 'input']
    outs = [(n, w) for d, n, w in ports if d == 'output']
    clk = [n for n, _ in ins if re.search(cfg['clock_re'], n)]
    rst = [n for n, _ in ins if n in cfg['reset']]
    const = cfg.get('constants', {})
    data = [(n, w) for n, w in ins if n not in clk + rst and n not in const]
    L = ['// GENERATED by tools/autoloop/exact_partition.py', '`timescale 1ns/1ps', 'module tb_partition;',
         '  reg ck = 0; always #0.5 ck = ~ck;', '  reg rst = 0; reg legal = 0; integer cyc = 0, i, r;']
    for n, w in data + [('cut_' + n, w) for n, w in cut]:
        L.append('  reg [%d:0] %s = 0;' % (w - 1, n))
    for n, w in outs:
        L += ['  wire [%d:0] r_%s, d_%s; reg [%d:0] h_%s [0:%d]; reg [%d:0] m0_%s = 0, mk_%s = 0, t_%s = 0, p_%s = 0;'
              % (w - 1, n, n, w - 1, n, k, w - 1, n, n, n, n)]
    for pre, mod in (('r', cfg['top'] + '_ref'), ('d', cfg['top'] + '_dut')):
        con = ['.%s(ck)' % n for n in clk] + ['.%s(rst)' % n for n in rst]
        con += ['.%s(%s)' % (n, n) for n, _ in data] + ['.%s(%d\'d%d)' % (n, w, const[n]) for n, w in ins if n in const]
        con += ['.cut_%s(cut_%s)' % (n, n) for n, _ in cut] + ['.%s(%s_%s)' % (n, pre, n) for n, _ in outs]
        L.append('  %s u_%s (%s);' % (mod, pre, ', '.join(con)))
    rnd = lambda w: '{%s}' % ', '.join(['$urandom'] * ((w + 31) // 32))
    L += ['  initial begin legal = $test$plusargs("LEGAL"); repeat (40) @(posedge ck); #0.1 rst = 1; end',
          '  always @(negedge ck) if (rst && cyc > 100) begin', '    if (!legal) begin']
    for n, w in data + [('cut_' + n, w) for n, w in cut]:
        L.append('      %s <= %s;' % (n, rnd(w)))
    L.append('    end else begin')
    for n, w in data:
        v = cfg.get('legal_rest', {}).get(n, 0)
        L.append('      %s <= %d\'d%d;' % (n, w, v))
    for n, w in cut:
        dist = cfg.get('legal', {}).get(n)
        if not dist:
            L.append('      cut_%s <= %s;' % (n, rnd(w)))
            continue
        L.append('      r = $urandom %% %d;' % sum(a for a, _ in dist))
        acc, parts = 0, []
        for a, v in dist:
            acc += a
            parts.append('if (r < %d) cut_%s <= %s;' % (acc, n, rnd(w) if v == 'rand' else "%d'd%d" % (w, v)))
        L.append('      ' + ' else '.join(parts))
    idle = cfg.get('legal_idle')
    if idle:
        L.append('      if ((cyc %% %d) > %d) begin %s end' % (idle['period'], idle['busy'], ' '.join('cut_%s <= 0;' % n for n in idle['ports'])))
    L += ['    end', '  end', '  always @(posedge ck) begin', '    #0.2;']
    for n, w in outs:
        L.append('    for (i = %d; i > 0; i = i - 1) h_%s[i] = h_%s[i-1];' % (k, n, n))
        L.append('    h_%s[0] = r_%s;' % (n, n))
    L += ['    cyc = cyc + 1;', '    if (cyc > %d) begin' % warm]
    for n, w in outs:
        L.append('      m0_%s = m0_%s | (d_%s ^ h_%s[0]); mk_%s = mk_%s | (d_%s ^ h_%s[%d]); t_%s = t_%s | (r_%s ^ p_%s); p_%s = r_%s;'
                 % (n, n, n, n, n, n, n, n, k, n, n, n, n, n, n))
    L += ['    end else begin %s end' % ' '.join('p_%s = r_%s;' % (n, n) for n, _ in outs),
          '    if (cyc == %d) begin' % ncyc]
    for n, w in outs:
        L.append('      $display("PART %s %%b %%b %%b", t_%s, m0_%s, mk_%s);' % (n, n, n, n))
    L += ['      $display("PART_DONE %0d", cyc); $finish;', '    end', '  end', 'endmodule']
    return '\n'.join(L) + '\n'


def parse_run(text):
    """{port: (toggle mask, mismatch-at-0 mask, mismatch-at-k mask)} as bit strings, LSB at index 0"""
    out = {}
    for line in text.split('\n'):
        p = line.split()
        if len(p) == 5 and p[0] == 'PART':
            out[p[1]] = tuple(x[::-1] for x in p[2:])
    if 'PART_DONE' not in text or not out:
        raise ST.StageError('the lock-step did not finish')
    return out


def cmd_lockstep(cfg, out, jobs):
    bound = Path(cfg['bound']).read_text()
    cut, _ = cut_list(cfg)
    for name, par in (('_ref', None), ('_dut', cfg['on'])):
        (out / ('part%s.sv' % name)).write_text(variant(bound, cfg, cfg['top'] + name, par, cut))
    files = [str(out / 'part_ref.sv'), str(out / 'part_dut.sv'), cfg['leaf_file']]
    if cfg.get('controls'):
        (out / 'leaf_ctl.sv').write_text(control_leaf(cfg))
        files.append(str(out / 'leaf_ctl.sv'))
    (out / 'tb_partition.sv').write_text(testbench(cfg, module_ports(bound, cfg['top']), cut))
    cmd = [ST.find_verilator(), '--binary', '--timing', '-O1', '-Wno-fatal', '-Wno-lint', '-Wno-style', '-Wno-TIMESCALEMOD',
           '-Wno-MULTIDRIVEN', '--x-assign', '0', '--x-initial', '0', '--top-module', 'tb_partition', '-Mdir', str(out / 'obj'),
           '--build-jobs', str(jobs), '-MAKEFLAGS', cfg.get('makeflags', 'OPT_FAST=-O1 OPT_SLOW=-O0 OPT_GLOBAL=-O0')]
    cmd += cfg.get('verilator_args', [])
    cmd += ['-D%s' % d for d in cfg.get('defines', [])]
    for d in cfg.get('libdirs', []):
        cmd += ['-y', d, '+incdir+' + d]
    cmd += ['+libext+.sv+.v', str(out / 'tb_partition.sv')] + files + cfg['sources']
    with open(out / 'build.log', 'w') as f:
        rc = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT).returncode
    if rc:
        print('BUILD_FAILED\n' + '\n'.join(l for l in (out / 'build.log').read_text().split('\n') if '%Error' in l)[:3000])
        return 2
    runs = [('free', []), ('legal', ['+LEGAL'])]
    runs += [('ctl_%s_%s' % (m, c), ([] if m == 'free' else ['+LEGAL']) + ['+CTL_%s' % c]) for c in cfg.get('controls', {})
             for m in ('legal',)]
    for name, args in runs:
        r = subprocess.run([str(out / 'obj' / 'Vtb_partition')] + args, capture_output=True, text=True, cwd=str(out))
        (out / ('run_%s.log' % name)).write_text(r.stdout + r.stderr)
        print('RUN', name, r.returncode, 'PART_DONE' in r.stdout)
    import shutil
    shutil.rmtree(out / 'obj', ignore_errors=True)
    return 0


# ------------------------------------------------------------------------------------------------ judge
def fields(bound, inst):
    """[(label, lsb, width)] of a station's d concatenation (MSB first in the text)"""
    insts, _ = SC.parse(bound)
    d = next(i for i in insts if i['name'] == inst)['ports']['d'].strip().strip('{}')
    parts = [x.strip() for x in d.split(',')]
    out, lsb = [], 0
    for x in reversed(parts):
        m = re.fullmatch(r'(\w+)\[(\d+):(\d+)\]', x)
        w = int(m.group(2)) - int(m.group(3)) + 1 if m else 1
        out.append((x, lsb, w))
        lsb += w
    return out


def classify(masks, bits):
    t, m0, mk = masks
    tog = [i for i in bits if t[i] == '1']
    bad0 = [i for i in bits if m0[i] == '1']
    badk = [i for i in bits if mk[i] == '1']
    if not tog and not bad0:
        return 'constant'
    if not bad0:
        return 'k0'
    if not badk:
        return 'lag'
    if all(m0[i] == '0' or mk[i] == '0' for i in bits):
        return 'mixed'
    return 'no-fixed-k'


def judge_run(run, cfg, bound):
    k = cfg['on'] - cfg['off']
    words = {}
    for port, masks in run.items():
        n = len(masks[0])
        fl = []
        if port in cfg.get('fields', {}):
            fl = fields(bound, cfg['fields'][port])
            used = sum(w for _, _, w in fl)
            if used < n:
                fl.append(('(station epoch / valid)', used, n - used))
        rows = {label: classify(masks, range(lsb, lsb + w)) for label, lsb, w in fl}
        kinds = {classify(masks, [i]) for i in range(n)} - {'constant'}
        if not kinds:
            v = 'constant'
        elif kinds == {'k0'}:
            v = 'k=0'
        elif kinds == {'lag'}:
            v = 'k=%d' % k
        elif 'no-fixed-k' in kinds:
            v = 'NO FIXED LAG'
        else:
            v = 'MIXED k=0 and k=%d' % k
        words[port] = dict(verdict=v, fields=rows)
    return words


def verdict_of(words):
    vs = {w['verdict'] for w in words.values()} - {'constant'}
    if any(v.startswith(('MIXED', 'NO FIXED')) for v in vs):
        return 'REFUSED'
    if vs <= {'k=0'}:
        return 'ELASTIC'
    return 'LAG'


def cmd_judge(cfg, out):
    bound = Path(cfg['bound']).read_text()
    res = dict(schema='autoloop.exact.partition.v1', top=cfg['top'], leaf=cfg['leaf'], instance=cfg['inst'],
               param=cfg['param'], off=cfg['off'], on=cfg['on'], cycles=cfg.get('cycles', 3000), bounded=True,
               modes={}, controls={})
    cone_p = out / 'cone.json'
    res['cone'] = json.loads(cone_p.read_text()) if cone_p.exists() else None
    for mode in ('free', 'legal'):
        run = parse_run((out / ('run_%s.log' % mode)).read_text())
        words = judge_run(run, cfg, bound)
        outside = []
        if res['cone']:
            inside = {(p, i) for h in res['cone']['cone'].values() for p, ix in h.items() for i in ix}
            outside = sorted({p for p, m in run.items() for i in range(len(m[0])) if m[1][i] == '1' and (p, i) not in inside})
        res['modes'][mode] = dict(verdict=verdict_of(words), words=words, mismatch_outside_cone=outside,
                                  toggled_bits=sum(m[0].count('1') for m in run.values()))
        if outside:
            res['modes'][mode]['verdict'] = 'REFUSED'
    for name, (leaf_out, _, _) in cfg.get('controls', {}).items():
        run = parse_run((out / ('run_ctl_legal_%s.log' % name)).read_text())
        base = parse_run((out / 'run_legal.log').read_text())
        k = cfg['on'] - cfg['off']
        broke = sorted({'%s[%d]' % (p, i) for p, m in run.items() for i in range(len(m[0]))
                        if m[2][i] == '1' and base[p][2][i] == '0'})
        res['controls'][name] = dict(leaf_output=leaf_out, verdict='FAIL' if broke else 'PASS (blind)',
                                     bits_that_lost_k=len(broke), examples=broke[:6], k=k)
    v = [m['verdict'] for m in res['modes'].values()]
    res['verdict'] = 'REFUSED' if 'REFUSED' in v else ('ELASTIC' if v == ['ELASTIC', 'ELASTIC'] else 'LAG')
    if any(c['verdict'] != 'FAIL' for c in res['controls'].values()):
        res['verdict'] = 'REFUSED' if res['verdict'] == 'REFUSED' else 'CHECK-BLIND'
    p = out / 'verdict.json'
    if p.exists():
        n = 1
        while (out / ('verdict.%d.json' % n)).exists():
            n += 1
        p.rename(out / ('verdict.%d.json' % n))
    p.write_text(json.dumps(res, indent=1) + '\n')
    print('PARTITION', res['verdict'], {m: d['verdict'] for m, d in res['modes'].items()})
    for m, d in res['modes'].items():
        for port, w in d['words'].items():
            if w['verdict'] not in ('constant', 'k=0'):
                print(' ', m, port, w['verdict'], {f[:60]: x for f, x in w['fields'].items()})
    for n, c in res['controls'].items():
        print('  control', n, c['verdict'], c['bits_that_lost_k'], c['examples'][:3])
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['cone', 'lockstep', 'judge'])
    ap.add_argument('--config', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--jobs', type=int, default=8)
    a = ap.parse_args(argv)
    cfg = json.loads(Path(a.config).read_text())
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    if a.cmd == 'cone':
        return cmd_cone(cfg, out)
    if a.cmd == 'lockstep':
        return cmd_lockstep(cfg, out, a.jobs)
    return cmd_judge(cfg, out)


if __name__ == '__main__':
    sys.exit(main())
