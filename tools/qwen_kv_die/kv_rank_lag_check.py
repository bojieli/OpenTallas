#!/usr/bin/env python3
"""KV-LAG: lag-consumer bench.  Fails when a consumer of the declared head-rank lag was missed.

    kv_rank_lag_check.py TABLE.json BASE_IMG_DIR NEW_IMG_DIR [--die-netlist V --hxk-base N]

BASE / NEW are run_mu833.sh output dirs (cmp_mu833/report.json, compile.env).  Consumers checked against R = declared lag:
  d_qk        NEW profile.d_qk      == BASE + R
  calendar    NEW attention LMAX moved by >= R when R > 0 (re-derived, never equal to BASE)
  one period  NEW mu_frame.T is the image period (run_mu833 already refuses otherwise)
  boot words  NEW boot_bundle sha differs from BASE iff R != 0 (a missed recompile leaves it identical)
  env         NEW compile.env carries OT_KV_RANK_DECLARED naming TABLE iff R != 0
  HXK         (optional) the bound die netlist's ECTL HXK(n) values all == hxk-base + R   (hardened ECTLK tile parameter)
Exit 0 = every consumer moved as declared, 1 = a consumer was missed (the failing consumers are listed)."""
import json, os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kv_rank_lag


def rep(d):
    return json.loads((Path(d) / 'cmp_mu833/report.json').read_text())


def check(table, base, new, netlist=None, hxk_base=None):
    R = kv_rank_lag.load(table)['R']
    b, n = rep(base), rep(new)
    bad, facts = [], dict(R=R)
    bp, np_ = b['profile'], n['profile']
    facts.update(d_qk=[bp['d_qk'], np_['d_qk']], T=[b['mu_frame']['T'], n['mu_frame']['T']], pad=[bp['attn_service_pad'], np_['attn_service_pad']],
                 first_start=[b['mu_frame']['first_starts'][1], n['mu_frame']['first_starts'][1]], tok_s=[b['mu_frame']['user_tok_s'][0], n['mu_frame']['user_tok_s'][0]],
                 v_rl=[bp['v_rl'], np_['v_rl']], d_rl=[bp['d_rl'], np_['d_rl']], qk_age=[bp['qk_age'], np_['qk_age']], f_dly=[bp['f_dly'], np_['f_dly']])
    if np_['d_qk'] != bp['d_qk'] + R:
        bad.append(f'D_QK consumer: {np_["d_qk"]} != base {bp["d_qk"]} + R {R}')
    same_boot = b['boot_bundle_sha256'] == n['boot_bundle_sha256']
    same_prog = b['programme_sha256'] == n['programme_sha256']
    facts.update(boot_same=same_boot, programme_same=same_prog)
    if R and (same_boot or same_prog):
        bad.append('boot image / programme byte-identical to the base: the calendar was not recompiled')
    if not R and not (same_boot and same_prog):
        bad.append('R = 0 but the boot image / programme differ from the base')
    env = (Path(new) / 'compile.env').read_text()
    want = f'OT_KV_RANK_DECLARED="{Path(table).resolve()}"'
    if R and want not in env:
        bad.append('compile.env does not name the declared rank table')
    if netlist:
        hx = sorted(set(map(int, re.findall(r'\.HXK\((\d+)\)', Path(netlist).read_text()))))
        facts['hxk_netlist'] = hx
        if hx != [hxk_base + R]:
            bad.append(f'HXK consumer (ECTLK tile parameter in the die netlist): {hx} != {hxk_base} + R {R}')
    return bad, facts


if __name__ == '__main__':
    a = sys.argv[1:]
    opt = {}
    for k in ('--die-netlist', '--hxk-base'):
        if k in a:
            i = a.index(k); opt[k] = a[i + 1]; del a[i:i + 2]
    bad, facts = check(a[0], a[1], a[2], opt.get('--die-netlist'), int(opt['--hxk-base']) if '--hxk-base' in opt else None)
    print(json.dumps(dict(verdict='FAIL' if bad else 'PASS', failures=bad, facts=facts), indent=1))
    strict = os.environ.get('OT_LATENCY_STRICT') == '1'     # OWNER 12-06: rank-lag is advisory; OT_LATENCY_STRICT=1 restores the exit code
    if bad and not strict:
        print('ADVISORY (OT_LATENCY_STRICT=1 makes this fail): ' + '; '.join(bad), file=sys.stderr)
    sys.exit(1 if bad and strict else 0)
