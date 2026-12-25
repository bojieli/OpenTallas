#!/usr/bin/env python3
"""S81-CALVIEW: STA-only replay of one finished frame sign-off (its own cmd.sh / session.tcl / database), old base566 libs vs the
new view.  Runs on the host that holds the record; writes only under OUT.  usage: resta.py KIT_X OUT"""
import json, re, shlex, shutil, subprocess, sys, hashlib, time
from pathlib import Path
X, OUT = Path(sys.argv[1]), Path(sys.argv[2])
ORIG = (X / 'ORIG.txt').read_text().strip() if (X / 'ORIG.txt').is_file() else str(X)      # path the record's cmd.sh names (X may be a relocated copy)
M = 'ot_s81_sstn_base566'
res = {}
for which in ('old', 'new'):
    for c in ('tt', 'ff'):
        d = OUT / which / c
        d.mkdir(parents=True, exist_ok=True)
        src = X / 'signoff' / c
        shutil.copytree(src / 'sdcdir', d / 'sdcdir', dirs_exist_ok=True)
        for f in ('session.tcl', 'kit_tap_related_pairs.tcl'):
            if (src / f).is_file():
                shutil.copyfile(src / f, d / f)
        argv = shlex.split((src / 'cmd.sh').read_text())
        argv = [a.replace(ORIG + '/signoff/' + c + '/sdcdir', str(d / 'sdcdir')).replace(ORIG + '/signoff/' + c + ':/out', str(d) + ':/out').replace(ORIG + '/', str(X) + '/').replace(ORIG + ':', str(X) + ':') for a in argv]
        argv[argv.index('--name') + 1] = 's81calview_%s_%s_%d' % (which, c, int(time.time()))
        i = argv.index('openroad/orfs:asap7lock')
        if which == 'new':
            argv[i:i] = ['-v', '%s:/work/macros/%s_%s.lib:ro' % (OUT / 'lib' / ('%s_%s.lib' % (M, c)), M, c)]
        assert str(src) + ':/out' not in ' '.join(argv) and (ORIG == str(X) or ORIG not in ' '.join(argv)), argv
        (d / 'cmd.sh').write_text(' '.join(shlex.quote(a) for a in argv) + '\n')
        t0 = time.time()
        r = subprocess.run(argv, capture_output=True, text=True)
        (d / 'sta.log').write_text(r.stdout + r.stderr)
        vals = {}
        for k in ('sdc_wns_max', 'sdc_tns_max', 'sdc_nviol_max', 'sdc_wns_min', 'sdc_tns_min', 'sdc_nviol_min', 'std_wns_max', 'std_wns_min', 'std_tns_min', 'std_nviol_min'):
            mm = re.findall(r'^SO %s (\S+)' % k, r.stdout, re.M)
            vals[k] = mm[-1] if mm else None
        lj = (d / 'libraries.json').read_text() if (d / 'libraries.json').is_file() else ''
        mm = re.search(r'%s_%s\.lib","sha256":"([0-9a-f]{12})' % (M, c), lj)
        res['%s_%s' % (which, c)] = dict(rc=r.returncode, seconds=round(time.time() - t0), base566_lib=mm.group(1) if mm else None, **vals)
        (OUT / 'result.json').write_text(json.dumps(res, indent=1) + '\n')
        print(which, c, json.dumps(res['%s_%s' % (which, c)]), flush=True)
