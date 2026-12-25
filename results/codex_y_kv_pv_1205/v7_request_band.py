"""Widen the v7 request landing band and release its combinational cells to GPL."""
from pathlib import Path
import json
import sys

TYPE = 'kv3_pv_v7'
BUS = 'i_pvw__u_ctl_req_t'
OLD = [318.0379, 1484.512, 382.8379, 1503.36]
NEW = [294.624, 1484.512, 390.96, 1503.36]

def apply(plan):
    part = plan['partition_types'][TYPE]
    band = part['clock']['landing_contract']['bands'][BUS]
    if band.get('rect_um') == NEW and band.get('ring_place') == 'ff' and band.get('spread') == 1.45:
        return
    if band['rect_um'] != OLD or band.get('hard_core') or band.get('ring_place'):
        raise ValueError('v7 request band differs from the measured source')
    def overlap(r):
        return r[0] < NEW[2] and NEW[0] < r[2] and r[1] < NEW[3] and NEW[1] < r[3]
    for name, other in part['clock']['landing_contract']['bands'].items():
        if name != BUS and any(overlap(r) for r in other.get('rects_um', [other['rect_um']])):
            raise ValueError('band conflict: ' + name)
    for core in part['hard_cores']:
        x,y = core['origin_um']
        w,h = core['outline_um']
        if overlap((x,y,x+w,y+h)):
            raise ValueError('macro conflict: ' + core['inst'])
    band.update(rect_um=NEW, ring_place='ff', spread=1.45)
    band['resize'] = 'CODEX-Y v7 request ring: wider FF band, combinational cells to global placement'

if __name__ == '__main__':
    src,dst=map(Path,sys.argv[1:])
    raw=json.loads(src.read_bytes())
    apply(raw)
    dst.write_text(json.dumps(raw,separators=(',',':'))+'\n')
