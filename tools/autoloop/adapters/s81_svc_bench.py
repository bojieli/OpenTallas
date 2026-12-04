#!/usr/bin/env python3
"""Exactness bench of the S81 svc depth defines: the 16-slice lower bench (tools/s81_dv/layer_prog/svc/run_svc_bench.sh)
on service images that lower_svc.py emits with the SAME depths (its schedule dates are the lag consumer), against the L0
fixture golden.

  s81_svc_bench.py --mode off|on|mutant --out DIR [--fixtures DIR] [--svc-cut-k K] [--svc-setap-d D] [--svc-ptap-d D]
                   [--pcpipe N] [--rdreg] [--mutant-image pio_early] [--judge-only]

off     no define, images without date options: both base seeds must PASS.
on      the defines + the matching images: both base seeds must PASS.
mutant  the ON build run on the compiler's shifted-calendar image (--mutant-image): it must FAIL.
Exit status is the VERDICT of the run asked for: 0 PASS, 1 FAIL, 2 the run did not finish (never counted as a FAIL).
So a mutant is expected to exit 1.  Repo root = cwd.
"""
import argparse
import os
import re
import subprocess
import sys

FX_DEFAULT = '/srv/opentallas-scratch2/claude/S10-SVC/svchi-rtlstage-1201/k_fx/L0'   # epyc13
BENCH = 'tools/s81_dv/layer_prog/svc/run_svc_bench.sh'
LOWER = 'tools/s81_dv/layer_prog/lower_svc.py'
VERDICT = re.compile(r'^SVCLOW die=.*verdict=([A-Z]+)', re.M)


def lower_args(a):
    out = []
    for opt, v in (('--svc-cut-k', a.svc_cut_k), ('--svc-setap-d', a.svc_setap_d), ('--svc-ptap-d', a.svc_ptap_d)):
        if v:
            out += [opt, str(v)]
    return out


def defines(a):
    out = []
    for n, v in (('OT_SVC_ATT_K', a.svc_cut_k), ('OT_SVC_SETAP_D', a.svc_setap_d), ('OT_SVC_PTAP_D', a.svc_ptap_d),
                 ('OT_SVC_PCPIPE', a.pcpipe)):
        if v:
            out.append('-D%s=%d' % (n, v))
    if a.rdreg:
        out.append('-DOT_S81_SVC_PBUF_RDREG')
    return out


def verdict(path):
    """PASS / FAIL from a run log, None when the run never printed its verdict line"""
    try:
        m = VERDICT.findall(open(path, errors='replace').read())
    except OSError:
        return None
    return m[-1] if m else None


def judge(build, mode, mutant):
    runs = ['run_%s_s1.log' % mutant] if mode == 'mutant' else ['run_base_s1.log', 'run_base_s2.log']
    got = [verdict(os.path.join(build, r)) for r in runs]
    print('s81_svc_bench %s: %s' % (mode, ' '.join('%s=%s' % (r, g) for r, g in zip(runs, got))))
    if any(g is None for g in got):
        return 2
    return 0 if all(g == 'PASS' for g in got) else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--mode', choices=('off', 'on', 'mutant'), required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--fixtures', default=os.environ.get('OT_SVC_FIXTURES', FX_DEFAULT))
    for k in ('--svc-cut-k', '--svc-setap-d', '--svc-ptap-d', '--pcpipe'):
        ap.add_argument(k, type=int, default=0)
    ap.add_argument('--rdreg', action='store_true')
    ap.add_argument('--mutant-image', default='pio_early')
    ap.add_argument('--judge-only', action='store_true')
    a = ap.parse_args(argv)
    side = 'off' if a.mode == 'off' else 'on'
    out = os.path.abspath(os.path.join(a.out, side))
    img, build = os.path.join(out, 'img'), os.path.join(out, 'build')
    if not a.judge_only:
        os.makedirs(out, exist_ok=True)
        import fcntl
        lock = open(os.path.join(out, 'lock'), 'w')
        fcntl.flock(lock, fcntl.LOCK_EX)        # on and mutant share one build and one set of runs
        if verdict(os.path.join(build + '_closing', 'run_base_s1.log')) is None:
            env = dict(os.environ, OT_SVC_ALLQ='1', OT_SVC_SMT='1',
                       PYTHONPATH=os.pathsep.join([os.path.abspath('tools'), os.path.abspath('tools/s81_dv/layer_prog')]))
            for k in ('OT_SVC_ATT_K', 'OT_SVC_SETAP_D', 'OT_SVC_PTAP_D'):
                env.pop(k, None)
            dates = lower_args(a) if side == 'on' else []
            if not os.path.isfile(a.fixtures + '/meta.json'):
                print('s81_svc_bench: no fixture at %s' % a.fixtures)
                return 2
            r = subprocess.run([sys.executable, LOWER, '--fixtures', a.fixtures, '--out', img,
                                '--timing-profile', 'closing_allq'] + dates, env=env)
            if r.returncode:
                return 2
            env['SVC_DEFS'] = ' '.join(['-DOT_SVC_ALLQ'] + (defines(a) if side == 'on' else []))
            r = subprocess.run(['bash', BENCH, build, img], env=env)
            if r.returncode:
                return 2
    return judge(build + '_closing', a.mode, a.mutant_image)


if __name__ == '__main__':
    sys.exit(main())
