"""Collect independent routed, marker, and merge-window measurements for the isolated fixture."""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

d=Path(__file__).resolve().parent
def load(name):
    return json.loads((d/name).read_text())
def digest(name):
    h=hashlib.sha256()
    with (d/name).open('rb') as f:
        for chunk in iter(lambda:f.read(1<<20),b''):
            h.update(chunk)
    return h.hexdigest()
def report(name):
    with (d/name).open() as f:
        labels=Counter(line.partition(':')[2].strip() for line in f if line.startswith('violation type:'))
    return dict(bytes=(d/name).stat().st_size,count=sum(labels.values()),classes=dict(labels))
inputs=load('inputs.json')
router=load('fixture_route.json')
shorts=load('short_scan.json')
win=load('window_compare.json')
scope=load('window_geometry.json')
cells=load('parent_cells.json')
log=(d/'route.log').read_text()
routed='V2_ACCESS_ROUTED 1' in log
assert routed and 'V2_ACCESS_FRESH_READBACK_DONE' in (d/'fresh_readback.log').read_text()
assert 'existing=0 added=48 instances=8' in log and 'existing=48 added=0 instances=8' in log
record=dict(scope='Isolated eight-clock v2 fixture. All physical parent power/ground paths and block obstructions kept; other parent signals and cells omitted.',
    time_or_whole_type_signoff=False,pg=inputs['pg'],guard_cuts=48,routed=routed,
    clock_router_metrics=router,router_report=report('router.rpt'),fresh_readback=report('fresh_readback.rpt'),
    short_scan=shorts,window_compare=win,window_size_um=scope['window_um'],
    empty_sram_instances=scope['empty_sram_instances'],empty_sram_window_intersections=scope['empty_sram_window_intersections'],
    strict_missing=cells['missing'],strict_full_merged_pass=False,
    sha256={n:digest(n) for n in ['fixture.def','routed.odb','routed.def','inputs/merge-inputs/pack/kv3_pv_pair__6216df818b34.gds',
    'inputs/v2/kit/run/results/asap7/dp_kv3_pv_v2/base/4_cts.odb','inputs/v2/kit/pv_clock_v5.tcl']})
(d/'measurement.json').write_text(json.dumps(record,indent=2)+'\n')
