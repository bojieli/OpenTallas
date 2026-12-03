#!/usr/bin/env python3
"""frame_plan_regen.py -- S81-CALVIEW 12-03: the recipe of every committed col frame band plan file, and the check that
re-running it reproduces the committed bytes.

rtl/dsrom_sys/s81_dv/frame_lp/plan/col_<M>_l4_lp_plan_kit.sv is bound by the live die plan and by signed records, so a
committed file and its generator must agree byte for byte; a hand edit of the file, or a generator change that was not
re-run, makes this check fail.  Recipe per master (RECIPE below is the only record of it):

  plan_kit.sv     frame_band_plan.py --kit kit/<M>_l4_lp_kit_vgcs.sv            (K)
                  then frame_plan_events.py --ifn 0                              (rom_q split + col st station)
  plan_kit_cr.sv  frame_band_plan.py --core-reset-wavefront --from <(K)>         (K BEFORE the events: the _cr kit carries
  + _cr_map.json  neither of them)
  plan.sv         frame_band_plan.py (default: vgcs twin)                          (sim twin: neither event)
  plan_btop.sv, plan_map.json   outputs of the same default run

Not covered: physical/die_plan/s81/final_1109/romq/col_<M>_l4_lp_plan_kit.sv, the 11-09 switch input snapshot (it predates
the 11-11 BF go alignment); it is a dated record, not a generator output.

usage (cwd anywhere): frame_plan_regen.py [--master col_h9 ...] [--committed DIR] [--keep DIR]    exit 1 on any difference
"""
import argparse
import difflib
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLAN = 'rtl/dsrom_sys/s81_dv/frame_lp/plan'
MASTERS = ('col_h9', 'col_h10')
KIT_EVENTS = ['--ifn', '0']
TWIN_EVENTS = None             # the committed twin is the bare default run


def files(m):
    s = f'{m}_l4_lp_plan'
    return [f'{s}_kit.sv', f'{s}_kit_cr.sv', f'{s}_kit_cr_map.json', f'{s}.sv', f'{s}_btop.sv', f'{s}_map.json']


def _run(tool, args, cwd):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    r = subprocess.run([sys.executable, str(ROOT / 'tools/s81_dv' / tool), *args], cwd=cwd, env=env, capture_output=True,
                       text=True)
    if r.returncode:
        raise RuntimeError(f'{tool} {" ".join(args)}: rc {r.returncode}\n{r.stdout[-2000:]}{r.stderr[-2000:]}')


def regenerate(m, out):
    """write every file of files(m) under out/<PLAN>/ (out = an empty scratch directory)"""
    d = Path(out) / PLAN
    d.mkdir(parents=True, exist_ok=True)
    s = f'{m}_l4_lp_plan'
    kit, cr, crmap = d / f'{s}_kit.sv', d / f'{s}_kit_cr.sv', d / f'{s}_kit_cr_map.json'
    _run('frame_band_plan.py', ['--master', m, '--kit', f'rtl/dsrom_sys/s81_dv/frame_lp/kit/{m}_l4_lp_kit_vgcs.sv',
                                '--out', str(kit), '--map', str(d / f'{s}_kit_map.json')], ROOT)
    # --from is written into the header and the map as given: run it from the scratch root with the committed relative path
    _run('frame_band_plan.py', ['--master', m, '--core-reset-wavefront', '--from', f'{PLAN}/{s}_kit.sv',
                                '--out', str(cr), '--map', str(crmap)], out)
    _run('frame_plan_events.py', ['--master', m, '--in', str(kit)] + KIT_EVENTS, ROOT)
    twin = d / f'{s}.sv'
    _run('frame_band_plan.py', ['--master', m, '--out', str(twin), '--map', str(d / f'{s}_map.json'),
                                '--bench-top', str(d / f'{s}_btop.sv')], ROOT)
    if TWIN_EVENTS:
        _run('frame_plan_events.py', ['--master', m, '--in', str(twin)] + TWIN_EVENTS, ROOT)
    return d


def compare(m, regen_dir, committed_dir):
    """-> [one message per committed file that the recipe does not reproduce]"""
    bad = []
    for f in files(m):
        a, b = Path(regen_dir) / f, Path(committed_dir) / f
        if not b.is_file():
            bad.append(f'{f}: committed file missing')
            continue
        x, y = a.read_bytes(), b.read_bytes()
        if x == y:
            continue
        dl = [l for l in difflib.unified_diff(x.decode().split('\n'), y.decode().split('\n'), n=0, lineterm='')
              if l[:1] in '+-' and l[:3] not in ('+++', '---')]
        bad.append(f'{f}: committed bytes differ from the recipe ({len(dl)} diff lines); first: '
                   + ' | '.join(l[:120] for l in dl[:2]))
    return bad


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--master', nargs='+', default=list(MASTERS), choices=MASTERS)
    ap.add_argument('--committed', default=str(ROOT / PLAN))
    ap.add_argument('--keep', help='regenerate into this empty directory and keep it')
    a = ap.parse_args(argv)
    bad = []
    with tempfile.TemporaryDirectory(prefix='s81planregen.') as t:
        out = Path(a.keep).resolve() if a.keep else Path(t)
        for m in a.master:
            bad += compare(m, regenerate(m, out), a.committed)
    for b in bad:
        print('FAIL S81-PLAN-REGEN', b)
    if not bad:
        print(f'PASS S81-PLAN-REGEN {len(a.master) * len(files("col_h9"))} committed plan files reproduced byte for byte')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
