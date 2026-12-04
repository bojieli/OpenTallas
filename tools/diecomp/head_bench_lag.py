#!/usr/bin/env python3
"""AUTOLOOP/CONS-HEAD: die-lane delay in the HEAD leaf unit benches, BY GENERATOR (the committed bench is never edited).

  head_bench_lag.py gen --bench B --out FILE [--lanes TABLE] [--path LINK] [--set NAME=N ...]
  head_bench_lag.py run --bench B --out DIR  [same options]      generate, then run the bench's own .sh on that file
Delays are die-lane cycles.  Without --lanes / --set every delay is 0 and FILE is a byte copy of the committed bench.
--lanes takes the die lane table (gen.py latency / bind format); the lanes of each delay come from the authority's
mesh_paths (mesh) or the lane ids below (host_ctl).  Run `run` through ot-run.

Benches with NO die-lane injection (reason, not silently skipped): see NOT_INJECTABLE.  tb_head_lepk_stages has its own
form: head_loops.py bench.  Stdlib only."""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AUTH = 'physical/die_plan/s81_head/lat/s81_head_authority.json'
TB = 'rtl/dsrom_sys/s81_head/test/'

NOT_INJECTABLE = {
    'mu': 'tb_head_mu_nr: lockstep of one memory inside hd_lep0N; no die lane crosses its boundary',
    'rx': 'tb_head_rx_nr: SRAM read primitive; no die lane crosses its boundary',
    'serdes': 'tb_s81hd_serdes_sc_ls / split lockstep: DUT and reference share the core-side input, a lane delay there '
              'delays both and cannot be observed (it would be a vacuous PASS)',
    'host_split': 'tb_s81hd_host_split_lockstep: lockstep of two netlists on one stimulus; same reason as serdes',
}

# delay name -> width; connection substitutions (old, new, count).  {d} = delayed signal made by the delay line.
BENCHES = {
    'mesh': dict(tb=TB + 'tb_s81hd_mesh_ep.sv', top='tb_s81hd_mesh_ep', sh='tools/s81_head/mesh_ep_bench.sh',
                 delays={'LAG_M_TX': 64, 'LAG_COLL': 512, 'LAG_M_RX': 64},
                 lines=[('LAG_M_TX', 'mtx_drv[0]', 'lg_mtx0'), ('LAG_M_TX', 'mtx_drv[1]', 'lg_mtx1'),
                        ('LAG_COLL', 'oa[1]', 'lg_oa1'), ('LAG_COLL', 'oa[0]', 'lg_oa0'),
                        ('LAG_COLL', '(ob[1] ^ imp[1])', 'lg_ob1'), ('LAG_COLL', '(ob[0] ^ imp[0])', 'lg_ob0'),
                        ('LAG_M_RX', 'mrx_d[0]', 'mrx[0]'), ('LAG_M_RX', 'mrx_d[1]', 'mrx[1]')],
                 subs=[('.m_tx_i(mtx_drv[0])', '.m_tx_i(lg_mtx0)'), ('.m_tx_i(mtx_drv[1])', '.m_tx_i(lg_mtx1)'),
                       ('.coll_ia({2\'b10, oa[1]})', '.coll_ia({2\'b10, lg_oa1})'),
                       ('.coll_ia({2\'b10, oa[0]})', '.coll_ia({2\'b10, lg_oa0})'),
                       ('.coll_ib({2\'b10, ob[1] ^ imp[1]})', '.coll_ib({2\'b10, lg_ob1})'),
                       ('.coll_ib({2\'b10, ob[0] ^ imp[0]})', '.coll_ib({2\'b10, lg_ob0})'),
                       ('.m_rx_o(mrx[0])', '.m_rx_o(mrx_d[0])'), ('.m_rx_o(mrx[1])', '.m_rx_o(mrx_d[1])')],
                 declare='    wire [63:0] mrx_d [0:1];\n', anchor='    genvar s;\n'),
    'host_ctl': dict(tb=TB + 'tb_s81hd_host_ctl_boot.sv', top='tb_s81hd_host_ctl_boot',
                     sh='tools/s81_head/head_host_ctl_bench.sh',
                     delays={'LAG_H_TX': None, 'LAG_H_RX': None},
                     lines=[('LAG_H_TX', 'hostlane_tx', 'lg_htx'), ('LAG_H_RX', 'hostlane_rx', 'lg_hrx')],
                     subs=[('.h_tx_i(hostlane_tx)', '.h_tx_i(lg_htx)'), ('.h_rx_i(hostlane_rx)', '.h_rx_i(lg_hrx)')],
                     declare='', anchor=' ot_s81hd_mesh_lane p0(', lanes={'LAG_H_TX': ['host_tx'], 'LAG_H_RX': ['host_rx']}),
}

DELAY_MODULE = '''
// generated die-lane delay: N core edges, empty (zero) at time 0
module ot_tb_die_lane #(parameter integer W = 1, N = 0)(input wire ck, input wire [W-1:0] d, output wire [W-1:0] q);
    generate if (N == 0) begin : g_wire
        assign q = d;
    end else begin : g_line
        reg [W-1:0] r [0:N-1];
        integer i;
        initial for (i = 0; i < N; i = i + 1) r[i] = {W{1'b0}};
        always @(posedge ck) begin r[0] <= d; for (i = 1; i < N; i = i + 1) r[i] <= r[i-1]; end
        assign q = r[N-1];
    end endgenerate
endmodule
'''


class BenchError(Exception):
    pass


def delays_from_lanes(bench, table, auth, path=None):
    """-> ({delay: cycles}, {delay: [lane ids]}) of one die lane table"""
    cyc = {k: (v['cycles'] if isinstance(v, dict) else v) for k, v in table.items()}
    if bench == 'mesh':
        paths = auth['mesh_paths']
        if path:
            hit = [p for p in paths if p['out_link'] == path]
            if not hit:
                raise BenchError('no mesh path for out link %s' % path)
            p = hit[0]
        else:
            p = max(paths, key=lambda p: sum(cyc[l] for l in p['lanes']))
        tx, down, up, rx = p['lanes']
        lanes = {'LAG_M_TX': [tx], 'LAG_COLL': [down, up], 'LAG_M_RX': [rx]}
    else:
        lanes = BENCHES[bench]['lanes']
    return {k: sum(cyc[l] for l in v) for k, v in lanes.items()}, lanes


def width_of(src, name):
    m = re.search(r'wire\s*\[(\d+):0\][^;]*\b%s\b' % name, src)
    if not m:
        raise BenchError('no declared width for %s' % name)
    return int(m[1]) + 1


def generate(bench, delays, root=ROOT):
    """-> source of the bench with the delays; all zero = the committed bytes"""
    if bench in NOT_INJECTABLE:
        raise BenchError('%s: NOT INJECTABLE: %s' % (bench, NOT_INJECTABLE[bench]))
    b = BENCHES[bench]
    unknown = set(delays) - set(b['delays'])
    if unknown or any(int(v) < 0 for v in delays.values()):
        raise BenchError('unknown or negative delay: %s' % sorted(unknown or delays))
    src = (Path(root) / b['tb']).read_text()
    active = {k for k, v in delays.items() if v}
    if not active:
        return src
    out, body = src, b['declare']
    for name, sig, dst in b['lines']:
        w = b['delays'][name] or width_of(src, re.match(r'\(?(\w+)', sig)[1])
        n = int(delays.get(name, 0))
        if not dst.endswith(']'):
            body += '    wire [%d:0] %s;\n' % (w - 1, dst)
        body += '    ot_tb_die_lane #(.W(%d), .N(%d)) u_%s (.ck(ck), .d(%s), .q(%s));\n' % (
            w, n, re.sub(r'\W', '_', dst), sig, dst)
    for old, new in b['subs']:
        if out.count(old) != 1:
            raise BenchError('%s: connection %r found %d times (bench changed: update the generator)' % (bench, old, out.count(old)))
        out = out.replace(old, new)
    # delay lines go after every source signal is declared: just before the module's endmodule
    decls = ''.join(l + '\n' for l in body.splitlines() if l.lstrip().startswith('wire'))
    insts = ''.join(l + '\n' for l in body.splitlines() if not l.lstrip().startswith('wire'))
    if out.count(b['anchor']) != 1:
        raise BenchError('%s: declaration anchor not found once' % bench)
    out = out.replace(b['anchor'], decls + b['anchor'], 1)
    k = out.rindex('endmodule')
    return out[:k] + insts + out[k:] + DELAY_MODULE


def run(bench, out, delays, root=ROOT):
    b = BENCHES[bench]
    out = Path(out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    tb = out / Path(b['tb']).name
    tb.write_text(generate(bench, delays, root))
    sh = (Path(root) / b['sh']).read_text()
    short = b['tb']
    ref = '$T/test/' + tb.name if bench == 'mesh' else short
    if ref not in sh:
        raise BenchError('%s does not name %s' % (b['sh'], ref))
    script = out / 'bench.sh'
    script.write_text(sh.replace(ref, str(tb)))
    env = dict(os.environ, OT_SOURCE_ROOT=str(root))
    return subprocess.run(['bash', str(script), str(out / 'run')], cwd=root, env=env).returncode


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=('gen', 'run'))
    ap.add_argument('--bench', required=True, choices=sorted(BENCHES) + sorted(NOT_INJECTABLE))
    ap.add_argument('--out', required=True); ap.add_argument('--lanes'); ap.add_argument('--path'); ap.add_argument('--set', action='append', default=[])
    a = ap.parse_args(argv)
    try:
        if a.bench in NOT_INJECTABLE:
            raise BenchError('%s: NOT INJECTABLE: %s' % (a.bench, NOT_INJECTABLE[a.bench]))
        delays, lanes = {}, {}
        if a.lanes:
            t = json.loads(Path(a.lanes).read_text())
            t = t.get('latency', {}).get('lanes') or t['lanes']
            delays, lanes = delays_from_lanes(a.bench, t, json.loads((ROOT / AUTH).read_text()), a.path)
        delays.update({k: int(v) for k, v in (s.split('=', 1) for s in a.set)})
        print('HEAD_BENCH_LAG %s delays %s lanes %s' % (a.bench, delays or 'none', lanes or '-'), flush=True)
        if a.cmd == 'gen':
            Path(a.out).write_text(generate(a.bench, delays))
            return 0
        return run(a.bench, a.out, delays)
    except BenchError as e:
        print('HEAD_BENCH_LAG REFUSED %s' % e)
        return 1


if __name__ == '__main__':
    sys.exit(main())
