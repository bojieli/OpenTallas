#!/usr/bin/env python3
"""exact_stage.py -- AUTOLOOP/EXACT: proof of ONE more register stage inside a leaf of a bound partition (the knob is a
leaf parameter).  Used by exact_check for a response whose exact block has x_instage:
  {"top": leaf module, "files": [leaf sources], "core_bb": [black boxes], "core_sim": [RTL the black boxes stand for],
   "param": name, "off": n, "on": m, "instances": [instance names in the bound netlist],
   "outputs": {port: lag scope | 0 | {"cover": scope}},     0 = same edge; cover = off(t) -> on(t) and
                                                            on(t) -> OR off(t-j), j = 0..k (a busy-type strobe)
   "bound_off": bound partition .sv, "bound_on": same with the parameter set,
   "stim": {"values": {port: [[weight, value|"rand"],..]}, "zero_in_gap": [ports], "gap_every": n, "gap_max": n,
            "cycles": n, "warm": n},
   "independent_words": {station instance: reason}, "local_consumers": {instance: reason}}
lag table: each scope's delta_cycles must be on - off.
Layers it feeds:
  structural (exact_netlist, unbounded): the leaf with the core black-boxed is a retiming of itself: every core data pin
      and every declared output exactly k later, rd_v-type outputs unmoved; cover outputs and the logic only they read
      are left to the bench;
  boundary (bound netlist): ON differs from OFF only in that parameter; every reader of a moved output is listed; a
      station word that mixes moved and unmoved bits is a PARTIAL-WORD, a block that reads outputs with different lags is
      MIXED-LAG; both fail unless a reason is declared, and every reader stays a coverage cell until a consumer covers it;
  bench (bounded sequential, real core RTL): lock-step OFF vs ON, out(t+k) == ref(t) on every edge after warm-up;
      generated mutants (one word member not staged, one stage too many, stale lag table) must FAIL.
Subcommands (run by the bench layer):  sim --tb F --dut F... --out DIR"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import exact_netlist as EN  # noqa: E402
import stage_cut as SC  # noqa: E402

PASS_RE = r'^INSTAGE_LOCKSTEP PASS'
FAIL_RE = r'^INSTAGE_LOCKSTEP FAIL'
WORD_STAGES = ('ot_dp_st', 'ot_dp_dly', 'ot_dp_dly_keep', 'ot_dp_dly_cnt')


class StageError(Exception):
    pass


def relations(cfg, lags):
    """{output port: (kind, k, scope)}; refuses a lag entry that is not the parameter step"""
    k = cfg['on'] - cfg['off']
    out = {}
    for p, r in cfg['outputs'].items():
        if r == 0:
            out[p] = ('delay', 0, None)
            continue
        kind, scope = ('cover', r['cover']) if isinstance(r, dict) else ('delay', r)
        if scope not in lags:
            raise StageError('output %s names lag scope %r which the response does not declare' % (p, scope))
        out[p] = (kind, lags[scope]['delta_cycles'], scope)
    if k < 1 or not any(s for _, _, s in out.values()):
        raise StageError('x_instage: on must exceed off and at least one output must lag')
    return out


# ------------------------------------------------------------------------------------------------ structural
def spec_for(cfg, core_insts, rel):
    scopes = {}
    for p, (kind, _, s) in rel.items():
        if s and kind == 'delay':
            scopes.setdefault(s, []).append(r'%s\[' % re.escape(p))
    first = next(s for _, _, s in rel.values() if s)
    scopes.setdefault(first, []).extend(r'%s$' % re.escape(c) for c in core_insts)
    return dict(nodes=[dict(scope=s, match='^(%s)' % '|'.join(v)) for s, v in scopes.items()],
                unstructured=[dict(match=r'^%s\[' % re.escape(p), why='cover relation: lock-step bench only')
                              for p, (kind, _, _) in rel.items() if kind == 'cover'])


def members(off, on):
    """{core pin "inst.pin": [added registers that feed it directly]}: the members of the staged word"""
    new = set(on.regs) - set(off.regs)
    q = {on.cells[on.regs[k]]['conn']['Q'][0]: k for k in new}
    out = {}
    for n, c in on.cells.items():
        if c['type'].startswith('$'):
            continue
        for p, bits in c['conn'].items():
            if c['dirs'].get(p) != 'output':
                keys = sorted({q[b] for b in bits if b in q})
                if keys:
                    out['%s.%s' % (n, p)] = keys
    return out


def structural_cells(off, on, spec, lags, scope):
    cells = []
    for m, keys in sorted(members(off, on).items()):
        s = EN.Structural(off, EN.bypass(on, keys), spec, lags)
        r = s.run()
        why = next((e for e in s.errors if e.startswith('LAG')), '')
        cells.append(dict(entry=scope, member=m, consumer='leaf:core-pins', fed=True, bits=len(keys),
                          observed_by=['structural'] if r['verdict'] == 'FAIL' and why else [],
                          structural_mutation=dict(name='%s not staged' % m, verdict=r['verdict'], why=why[:200])))
    return cells


def cover_registers(off, on, spec, lags):
    """added registers that feed only cover outputs (e.g. the extension of a busy relay line): the structural layer
    leaves them to the bench, so the bench needs a mutant of them"""
    return sorted(EN.Structural(off, on, spec, lags).unstructured_registers(set(on.regs) - set(off.regs)))


# ------------------------------------------------------------------------------------------------ mutants as netlists
def drop_member(raw, top, on, keys, name):
    """raw yosys JSON of ON with the added registers `keys` bypassed at every reader, top renamed `name`"""
    m = json.loads(json.dumps(raw['modules'][top]))
    sub = {on.cells[on.regs[k]]['conn']['Q'][0]: on.cells[on.regs[k]]['conn']['D'][0] for k in keys}
    for c in m['cells'].values():
        for p, bits in c['connections'].items():
            if c.get('port_directions', {}).get(p) != 'output' and p != 'Q':
                c['connections'][p] = [sub.get(b, b) for b in bits]
    mods = {k: v for k, v in raw['modules'].items() if k != top}
    mods[name] = m
    return dict(creator=raw.get('creator', ''), modules=mods)


def write_verilog(yosys, raw, name, path):
    j = Path(str(path) + '.json')
    j.write_text(json.dumps(raw))
    r = subprocess.run([yosys, '-q', '-p', 'read_json %s; write_verilog -noattr %s' % (j, path)], capture_output=True, text=True)
    j.unlink()
    if r.returncode:
        raise StageError('yosys write_verilog failed: %s' % (r.stdout + r.stderr)[-500:])
    # black-box declarations are not part of the mutant: the bench compiles the real core RTL
    t = Path(path).read_text()
    Path(path).write_text('\n'.join(mm.group(0) for mm in re.finditer(r'(?ms)^module %s\b.*?^endmodule' % re.escape(name), t)) + '\n')


# ------------------------------------------------------------------------------------------------ lock-step bench
def testbench(off_nl, cfg, rel, dut, dut_param, ks):
    """dut: module name; dut_param: parameter value or None (netlist mutant); ks: {output: k} used for the comparison"""
    st = cfg.get('stim', {})
    ncyc, warm = int(st.get('cycles', 20000)), int(st.get('warm', 40))
    clk = [p for p, (d, b) in off_nl.ports.items() if d == 'input' and re.search(EN.CLK_PIN, p)]
    rst = [p for p, (d, b) in off_nl.ports.items() if d == 'input' and re.search(EN.RST_PORT, p)]
    ins = [(p, len(b)) for p, (d, b) in off_nl.ports.items() if d == 'input' and p not in clk + rst]
    outs = [(p, len(b)) for p, (d, b) in off_nl.ports.items() if d == 'output']
    if sorted(p for p, _ in outs) != sorted(rel):
        raise StageError('x_instage.outputs must name every output of %s exactly: %s' % (cfg['top'], sorted(p for p, _ in outs)))
    H = max([k for k in ks.values()] + [1]) + 2
    L = ['// GENERATED by tools/autoloop/exact_stage.py', '`timescale 1ns/1ps', 'module tb_instage;',
         '  reg ck = 0; always #0.5 ck = ~ck;', '  reg rst = 0;', '  integer cyc = 0, bad = 0, quiet = 0, i, hold = 24, gap = 0;']
    for p, w in ins:
        L.append('  reg [%d:0] %s = 0;' % (w - 1, p))
    for p, w in outs:
        L += ['  wire [%d:0] r_%s, d_%s;' % (w - 1, p, p), '  reg [%d:0] h_%s [0:%d]; reg [%d:0] p_%s = 0; integer t_%s = 0, m_%s = 0;'
              % (w - 1, p, H - 1, w - 1, p, p, p)]
    for pre, mod, par in (('r', cfg['top'], cfg['off']), ('d', dut, dut_param)):
        con = ['.%s(ck)' % p for p in clk] + ['.%s(rst)' % p for p in rst] + ['.%s(%s)' % (p, p) for p, _ in ins]
        con += ['.%s(%s_%s)' % (p, pre, p) for p, _ in outs]
        L.append('  %s %su_%s (%s);' % (mod, '#(.%s(%d)) ' % (cfg['param'], par) if par is not None else '', pre, ', '.join(con)))
    L += ['  initial begin repeat (6) @(posedge ck); #0.1 rst = 1; end', '  always @(negedge ck) if (rst) begin',
          '    if (hold > 0) hold = hold - 1;', '    else begin']
    for p, w in ins:
        dist = st.get('values', {}).get(p)
        rnd = '{%s}' % ', '.join(['$urandom'] * ((w + 31) // 32))
        if not dist:
            L.append('      %s <= %s;' % (p, rnd))
        else:
            tot = sum(a for a, _ in dist)
            L.append('      i = $urandom %% %d;' % tot)
            acc, parts = 0, []
            for a, v in dist:
                acc += a
                parts.append('if (i < %d) %s <= %s;' % (acc, p, rnd if v == 'rand' else "%d'd%d" % (w, v)))
            L.append('      ' + ' else '.join(parts))
    if st.get('gap_every'):
        L.append('      if (gap > 0) begin gap = gap - 1; %s end' % ' '.join('%s <= 0;' % p for p in st.get('zero_in_gap', [])))
        L.append('      else if ($urandom %% %d == 0) gap = 1 + $urandom %% %d;' % (st['gap_every'], st.get('gap_max', 64)))
    L += ['    end', '  end', '  always @(posedge ck) begin', '    #0.2;']
    for p, w in outs:
        L.append('    for (i = %d; i > 0; i = i - 1) h_%s[i] = h_%s[i-1];' % (H - 1, p, p))
        L.append('    h_%s[0] = r_%s;' % (p, p))
    L.append('    cyc = cyc + 1;')
    L.append('    if (cyc > %d) begin' % warm)
    for p, w in outs:
        kind, k = rel[p][0], ks[p]
        if kind == 'cover':
            cover = ' | '.join('h_%s[%d]' % (p, j) for j in range(k + 1))
            cond = '((r_%s & ~d_%s) != 0) || ((d_%s & ~(%s)) != 0)' % (p, p, p, cover)
        else:
            cond = 'd_%s !== h_%s[%d]' % (p, p, k)
        L.append('      if (%s) begin m_%s = m_%s + 1; bad = bad + 1; if (m_%s == 1) $display("INSTAGE_MISMATCH %s first at edge %%0d", cyc); end'
                 % (cond, p, p, p, p))
        L.append('      if (r_%s !== p_%s) t_%s = t_%s + 1; p_%s = r_%s;' % (p, p, p, p, p, p))
    L += ['    end', '    if (cyc == %d) begin' % ncyc]
    for p, w in outs:
        L.append('      $display("INSTAGE_TOGGLE %s %%0d mismatches %%0d", t_%s, m_%s);' % (p, p, p))
        L.append('      if (t_%s < 2) quiet = quiet + 1;' % p)
    tail = 'edges=%0d mismatch_samples=%0d quiet_outputs=%0d", cyc, bad, quiet);'
    L += ['      if (bad != 0) $display("INSTAGE_LOCKSTEP FAIL ' + tail,
          '      else if (quiet != 0) $display("INSTAGE_LOCKSTEP QUIET ' + tail,
          '      else $display("INSTAGE_LOCKSTEP PASS ' + tail,
          '      $finish;', '    end', '  end', 'endmodule']
    return '\n'.join(L) + '\n'


def find_verilator():
    import pwd
    rel = '.local/opentallas-tools/verilator-5.050/bin/verilator'
    for c in (os.environ.get('OT_VERILATOR'), os.path.expanduser('~/' + rel), os.path.join(pwd.getpwuid(os.getuid()).pw_dir, rel),
              shutil.which('verilator')):
        if c and os.access(c, os.X_OK):
            return c
    raise StageError('no verilator (set OT_VERILATOR)')


def sim(tb, files, out, jobs=4):
    """build and run; exit 0 = PASS line, 1 = FAIL line, 2 = anything else (build failure, quiet outputs)"""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    cmd = [find_verilator(), '--binary', '--timing', '-O1', '-Wno-fatal', '-Wno-lint', '-Wno-style', '-Wno-TIMESCALEMOD',
           '--x-assign', '0', '--x-initial', '0', '--top-module', 'tb_instage', '-Mdir', str(out / 'obj'),
           '--build-jobs', str(jobs), '-MAKEFLAGS', 'OPT_FAST=-O1 OPT_SLOW=-O0 OPT_GLOBAL=-O0', tb] + files
    with open(out / 'build.log', 'w') as f:
        rc = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT).returncode
    if rc:
        print('BUILD_FAILED\n' + (out / 'build.log').read_text()[-1500:])
        return 2
    r = subprocess.run([str(out / 'obj' / 'Vtb_instage')], capture_output=True, text=True, cwd=str(out))
    text = '\n'.join(l for l in r.stdout.split('\n') if l.startswith('INSTAGE'))
    print(text)
    shutil.rmtree(out / 'obj', ignore_errors=True)
    if re.search(FAIL_RE, text, re.M):
        return 1
    return 0 if re.search(PASS_RE, text, re.M) and r.returncode == 0 else 2


# ------------------------------------------------------------------------------------------------ boundary
def _norm(text, cfg, value):
    t = re.sub(r'//[^\n]*|/\*.*?\*/', ' ', text, flags=re.S)
    for inst in cfg['instances']:
        pat = r'\b%s\s+(?:#\s*\(\s*\.%s\s*\(\s*(\d+)\s*\)\s*\)\s*)?%s\s*\(' % (re.escape(cfg['top']), re.escape(cfg['param']), re.escape(inst))
        m = re.search(pat, t)
        if not m:
            raise StageError('instance %s of %s not found in the bound netlist' % (inst, cfg['top']))
        got = int(m.group(1)) if m.group(1) else None
        if value is not None and got != value and not (got is None and value == cfg.get('default', cfg['off'])):
            raise StageError('%s has %s=%s, expected %s' % (inst, cfg['param'], got, value))
        t = t[:m.start()] + '%s %s (' % (cfg['top'], inst) + t[m.end():]
    return ' '.join(t.split())


def boundary(off_text, on_text, cfg, rel):
    """-> (errors, consumer rows [{reader, kind, outputs, note}])"""
    errs, rows = [], []
    a, b = _norm(off_text, cfg, cfg['off']), _norm(on_text, cfg, cfg['on'])
    if a != b:
        errs.append('BOUND-DIFF: the ON bound netlist differs from OFF in more than %s on %s' % (cfg['param'], cfg['instances']))
    all_inst = len(re.findall(r'\b%s\s+(?:#\s*\([^;]*?\)\s*)?\w+\s*\(' % re.escape(cfg['top']),
                              re.sub(r'(?m)^\s*module\b[^;]*;', ' ', on_text)))
    if all_inst != len(cfg['instances']):
        errs.append('INSTANCES: %d instances of %s in the bound netlist, %d declared' % (all_inst, cfg['top'], len(cfg['instances'])))
    insts, stmts = SC.parse(off_text)
    by = {i['name']: i for i in insts}
    for inst in cfg['instances']:
        u = by.get(inst)
        if not u:
            raise StageError('cannot parse instance %s' % inst)
        out_net = {p: set(SC.idents(u['ports'].get(p, ''))) for p in rel}
        moved = {p for p, (kind, k, _) in rel.items() if k}
        readers = {}
        for i in insts:
            if i['name'] == inst:
                continue
            for port, e in i['ports'].items():
                ids = set(SC.idents(e))
                hit = [p for p in rel if out_net[p] & ids]
                if hit:
                    readers.setdefault(i['name'], dict(mod=i['mod'], outputs=set(), foreign=set()))
                    readers[i['name']]['outputs'].update(hit)
                    if i['mod'] in WORD_STAGES and port == 'd':
                        known = set().union(*out_net.values())
                        readers[i['name']]['foreign'] |= ids - known
        for _, rhs, label in stmts:
            hit = [p for p in rel if out_net[p] & set(rhs)]
            if hit:
                readers.setdefault('logic: ' + label, dict(mod='logic', outputs=set(), foreign=set()))['outputs'].update(hit)
        for name, r in sorted(readers.items()):
            hit = sorted(r['outputs'])
            if not (set(hit) & moved):
                continue
            kinds = {(rel[p][0], rel[p][1]) for p in hit}
            row = dict(reader=name, module=r['mod'], outputs=hit)
            if r['mod'] in WORD_STAGES:
                row['kind'] = 'word'
                unmoved = sorted(r['foreign']) + [p for p in hit if p not in moved]
                if unmoved:
                    row['unmoved_members'] = unmoved
                    why = cfg.get('independent_words', {}).get(name)
                    row['declared'] = why
                    if not why:
                        errs.append('PARTIAL-WORD: %s carries %s (moved) together with %d unmoved net(s) %s: the word is not '
                                    'delayed whole' % (name, hit, len(unmoved), unmoved[:4]))
            elif r['mod'] == 'logic':
                row['kind'] = 'logic'
                errs.append('LOGIC-READER: %s read by flattened logic (%s)' % (hit, name[7:70]))
            else:
                row['kind'] = 'block'
                if len(kinds) > 1:
                    why = cfg.get('local_consumers', {}).get(name)
                    row['declared'] = why
                    if not why:
                        errs.append('MIXED-LAG: %s reads %s whose lags differ %s and no contract is declared'
                                    % (name, hit, sorted(kinds)))
            rows.append(row)
        if not readers:
            errs.append('NO-READERS: no reader of any output of %s found' % inst)
    return errs, rows


def consumer_cells(rows, rel, consumers_cfg, consumer_ok):
    """one cell per (lag entry, moved output, reader): observed only by a passing x_consumers entry with "covers" that
    matches the reader and whose own mutation failed"""
    cells = []
    for r in rows:
        for p in r['outputs']:
            kind, k, scope = rel[p]
            if not k:
                continue
            seen = ['consumers (%s)' % c.get('on', c.get('type')) for i, c in enumerate(consumers_cfg)
                    if i in consumer_ok and any(re.search(x, r['reader']) for x in c.get('covers') or [])]
            cells.append(dict(entry=scope, member='out:' + p, consumer='die:' + r['reader'], fed=True, observed_by=seen,
                              status='OBSERVED' if seen else 'UNOBSERVED'))
    return cells


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('sim')
    s.add_argument('--tb', required=True)
    s.add_argument('--out', required=True)
    s.add_argument('--jobs', type=int, default=4)
    s.add_argument('files', nargs='+')
    a = ap.parse_args(argv)
    return sim(a.tb, a.files, a.out, a.jobs)


if __name__ == '__main__':
    sys.exit(main())
