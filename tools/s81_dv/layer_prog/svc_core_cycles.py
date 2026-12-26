"""Register cycles the hard cores of the service slices have more than their RTL source, from the core list of the bound plan.

A core hardened with physical/common_flow/ot_pin_regs.tcl has one register at every data input and output and two on its reset; the RTL source
the slices are written against does not know them.  The dates of the programme have to (lower_svc.set_core_dates).
VIEWS: what the netlist of each built view has.  A view that is not in it, a slice without its cores, or two slices with different
cores stop: none of that may count as 0 cycles.  The merge core also needs OT_SVC_MERGE_PR of the same size in the define list: without it
the beat number of a P.V word leaves the engine that many cycles before the word."""
import collections
import gzip
import json
import re
from pathlib import Path

MERGE = 'ot_s81_svc_merge_h4'
PVQ_WR_MAX = 4
PER_SLICE = {'ot_s81_su_sml_fold2': 8, 'ot_s81_su_smd_fold2': 4, 'ot_s81_su_smc': 1, 'ot_s81_su_smr': 1, MERGE: 8}
# module -> sha256 of the built view's LEF (first 8, as in its directory name) -> register cycles through the core beyond its source
# (gate netlists, one register per bit on every data input and output, S81-SLICE 12-25; bench of the wrapped cores: SVC-RTL 12-25)
VIEWS = {'ot_s81_su_sml_fold2': {'52e58a04': 2}, 'ot_s81_su_smd_fold2': {'82d501d8': 2}, 'ot_s81_su_smc': {'94856c74': 2},
         'ot_s81_su_smr': {'0d3e81d8': 2}, MERGE: {'45369d92': 2}}
SLICE = re.compile(r'svc_(\d+)(?:_rs|_att)?$')


class CoreCycleError(ValueError):
    pass


def number_of(defines, name):
    """the number of one define of a list (NAME=value, -D or +define+ in front), 0 when it is not there"""
    got = sorted({v for n, _, v in (re.sub(r'^(?:-D|\+define\+)', '', d).partition('=') for d in defines) if n == name})
    if len(got) > 1 or (got and not got[0].isdigit()):
        raise CoreCycleError(f'{name} in the define list has no single number: {got}')
    return int(got[0]) if got else 0


def merge_pr(defines):
    return number_of(defines, 'OT_SVC_MERGE_PR')


def pvq_wr(defines):
    """OT_SVC_PVQ_WR: register stages in front of the P.V buffer's write port; every one takes a cycle from the drain"""
    n = number_of(defines, 'OT_SVC_PVQ_WR')
    if n > PVQ_WR_MAX:
        raise CoreCycleError(f'OT_SVC_PVQ_WR is {n} in the define list, dates exist for 0..{PVQ_WR_MAX}')
    return n


def of_plan(plan, defines):
    """bound plan file + the define list of its slices -> dict(sm=cycles of the softmax cores, merge=cycles of the merge core, pvq_wr=.., views=..)"""
    raw = Path(plan).read_bytes()
    doc = json.loads(gzip.decompress(raw) if raw[:2] == b'\x1f\x8b' else raw)
    types, slices = doc.get('partition_types') or {}, collections.defaultdict(collections.Counter)
    for p in doc.get('partitions') or []:
        m = SLICE.match(p.get('name', ''))
        if m:
            for c in (types.get(p.get('type')) or {}).get('hard_cores') or []:
                if c.get('module') in PER_SLICE:
                    view = re.search(r'_([0-9a-f]{8})$', Path(c.get('lef') or '').parent.name)
                    slices[int(m[1])][c['module'], view[1] if view else str(c.get('lef'))] += 1
    if sorted(slices) != list(range(16)):
        raise CoreCycleError(f'core list of {Path(plan).name}: service cores in slices {sorted(slices)}, expected 0..15')
    cycles, views = {}, {}
    for s in sorted(slices):
        have = collections.Counter()
        for (mod, view), n in slices[s].items():
            have[mod] += n
            if view not in VIEWS[mod]:
                raise CoreCycleError(f'slice {s:02d}: {mod} view {view} is not in svc_core_cycles.VIEWS: read its netlist, do not assume 0 cycles')
            cycles.setdefault(mod, set()).add(VIEWS[mod][view])
            views.setdefault(mod, set()).add(view)
        if have != PER_SLICE:
            raise CoreCycleError(f'slice {s:02d}: cores {dict(have)}, expected {PER_SLICE}')
    sm = set().union(*(cycles[m] for m in PER_SLICE if m != MERGE))
    if len(sm) != 1 or len(cycles[MERGE]) != 1:
        raise CoreCycleError(f'service cores with different cycles have no common dates: { {m: sorted(c) for m, c in cycles.items()} }')
    out = dict(sm=sm.pop(), merge=min(cycles[MERGE]), pvq_wr=pvq_wr(defines), views={m: sorted(v) for m, v in sorted(views.items())})
    if merge_pr(defines) != out['merge']:
        raise CoreCycleError(f'OT_SVC_MERGE_PR is {merge_pr(defines)} in the define list, the merge core has {out["merge"]} more cycles than its '
                             'source: the beat numbers of the P.V words would be off by the difference')
    return out
