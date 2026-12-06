"""Seat the signed request-ring child on a v7 plan and preserve its routed track phase."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

parser = argparse.ArgumentParser(description=__doc__)
for name in ('plan', 'out', 'report'):
    parser.add_argument(name, type=Path)
for name in ('rt', 'rtl', 'model', 'tree'):
    parser.add_argument('--' + name, type=Path, required=True)
args = parser.parse_args()
sys.path.insert(0, str(args.rt / 'tools/die_plan'))
import cland_band_fit as fit
import hard_ring_seat as hard
import param_wrap

bus = 'i_pvw__u_ctl_req_t'
row = 'kv3_pv_v7'
model = hard.master_dir_entry(args.model)
data = args.plan.read_bytes()
raw = json.loads(data)
text = args.rtl.read_text()
bases = (args.plan.parent, args.tree / 'physical/die_plan/qwen_kvsys/plan_of_record', args.tree)
out, receipt = hard.run(raw, row, text, buses=[bus], drop=(), event='CODEX-Y-W113',
                        bases=bases, master_dirs=[args.model])
assert len(receipt['seated']) == 1, receipt
type_plan = out['partition_types'][row]
core, = [x for x in type_plan['hard_cores'] if x['inst'] == 'cl_' + bus]
assert core['module'] == model['module'] and core['param_wrap']['params'] == model['params']
source = raw['partition_types'][row]
contract = source['clock']['landing_contract']
pin = hard.landing_pin(fit, source, contract, bus)
other_bands = {k: v for k, v in contract['bands'].items() if k != bus and not v.get('hard_core')}
obstacles = fit.obstacles(source, row, None, None, dict(contract, bands=other_bands), bus)
obstacles += hard.station_obstacles(source)
phase = 0.012
def shift(values):
    return [round(x - phase, 6) for x in values]
width, height = model['outline_um']
die_w, die_h = source['outline_um']
origin = hard.seat(shift(contract['bands'][bus]['rect_um']), width, height, die_w - phase,
                   die_h - phase, [shift(box[:4]) for box in obstacles], shift(pin))
assert origin is not None, 'no legal seat for the routed phase'
actual = [round(x + phase, 6) for x in origin]
core.update(origin_um=origin, track_offset_um=[phase, phase])
tap, why = hard.core_tap_row(model, core['inst'], actual, core['orient'], bases, 'CODEX-Y-W113')
assert tap is not None, why
taps = type_plan['clock']['taps']
idx, = [i for i, t in enumerate(taps) if t['name'] == tap['name']]
taps[idx] = tap
# Keep the signed wrapper's declaration order for byte-for-byte comparison.
core['param_wrap']['params'] = dict(model['params'])
_, wrapped, wrappers = param_wrap.wrap_bound(text, [core])
assert len(wrapped) == 1 and wrapped[0]['cycles_changed'] == 0
wrapper, = wrappers.values()
assert wrapper == (args.model / (model['module'] + '.sv')).read_text()
report = dict(type=row, bus=bus, base_sha256=hashlib.sha256(data).hexdigest(),
              master=core['module'], physical_origin_um=actual, orient=core['orient'],
              halo_um=hard.HALO, obstacles=len(obstacles), tap=tap, wrapper=wrapped)
args.out.write_text(json.dumps(out,separators=(',',':'))+'\n')
report['output_sha256'] = hashlib.sha256(args.out.read_bytes()).hexdigest()
args.report.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report),flush=True)
