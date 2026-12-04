#!/usr/bin/env python3
"""The svc calendar consumer of the depth defines, as lower_svc.py reads them (exact_check x_prepare / x_consumers).

  s81_svc_cal.py dump --out DIR --define NAME=N ...   DIR/{off,on}_<KEY>.json for P_ARR, PV_LAT, SOT_W_LAT
  s81_svc_cal.py pio-slack --setap D                  exit 0 when the closing profile's PIO slack over the tight PIO
                                                      covers D SE-tap edges without moving PIO, else 1
Repo root = cwd.
"""
import argparse
import json
import os
import sys

KEYS = ('P_ARR', 'PV_LAT', 'SOT_W_LAT')


def load():
    sys.path[:0] = [os.path.abspath('tools'), os.path.abspath('tools/s81_dv/layer_prog')]
    import lower_svc
    return lower_svc


def dates(L, defines, tmp):
    with open(tmp, 'w') as f:
        json.dump({'defines': list(defines)}, f)
    L.apply_asbuilt_dates(tmp)
    return {k: getattr(L, k) for k in KEYS}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=('dump', 'pio-slack'))
    ap.add_argument('--out')
    ap.add_argument('--define', action='append', default=[])
    ap.add_argument('--setap', type=int, default=0)
    a = ap.parse_args(argv)
    L = load()
    if a.cmd == 'pio-slack':
        slack = L.SERVICE_TIMING['closing_allq']['pio'] - L.PIO0
        print('s81_svc_cal: PIO slack %d, SE tap %d' % (slack, a.setap))
        return 0 if a.setap <= slack else 1
    os.makedirs(a.out, exist_ok=True)
    for side, d in (('off', []), ('on', a.define)):
        v = dates(L, d, os.path.join(a.out, side + '_asbuilt.json'))
        for k in KEYS:
            with open(os.path.join(a.out, '%s_%s.json' % (side, k)), 'w') as f:
                json.dump({k: v[k]}, f)
    return 0


if __name__ == '__main__':
    sys.exit(main())
