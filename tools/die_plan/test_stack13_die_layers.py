"""q6d: a plan whose die layers are M12 / M13 (stack13 die) gets M12-M13 in Plan.layers and a pad clock may sit on a signal layer <= the raised top;
every other plan is unchanged (q6c checks stay as they were)."""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import schema


def tiny():
    return json.loads(Path(__file__).with_name('examples').joinpath('tiny_plan.json').read_text())


def test_pre_stack13_plan_layers_unchanged():
    p = schema.Plan(tiny())
    assert set(p.layers) == {L['name'] for L in schema.ASAP7_LAYERS}
    assert not schema.is_stack13_die(p.layer_budget)


def test_stack13_die_adds_m12_m13_only_there():
    raw = tiny()
    lb = copy.deepcopy(raw['die'].get('layer_budget') or {})
    lb.update(die_layers=['M12', 'M13'], partition_signal_max='M9')
    raw['die']['layer_budget'] = lb
    p = schema.Plan(raw)
    for n, d in (('M12', 'H'), ('M13', 'V')):
        assert p.layers[n]['dir'] == d
    assert p.layers['M12']['pitch_um'] == 0.72 and 'M10' not in p.layers
    assert schema.is_stack13_die(p.layer_budget)


def test_layer_pattern_accepts_m13_rejects_m14():
    import re
    pat = schema._layer['pattern']
    assert re.match(pat, 'M13') and re.match(pat, 'M9') and not re.match(pat, 'M14') and not re.match(pat, 'M0')


class _R:
    def __init__(self):
        self.errs = []

    def err(self, chk, msg, **kw):
        self.errs.append((chk, msg))

    warn = err


def test_m89_signals_stack13_allows_signal_to_m9_but_not_older_plans():
    import check
    raw = tiny()
    lb = copy.deepcopy(raw['die'].get('layer_budget') or {})
    lb.update(die_layers=['M12', 'M13'], partition_signal_max='M9')
    raw['die']['layer_budget'] = lb
    R = _R()
    check.check_m89_signals(schema.Plan(raw), R)
    assert not [e for e in R.errs if 'partition_signal_max' in e[1]]
    raw2 = tiny()
    raw2['die']['layer_budget'] = dict(copy.deepcopy(raw2['die'].get('layer_budget') or {}), partition_signal_max='M9')
    R2 = _R()
    check.check_m89_signals(schema.Plan(raw2), R2)
    assert [e for e in R2.errs if 'partition_signal_max' in e[1]]       # a pre-stack13 plan still refuses M9 signal


def _geom_errs(raw):
    import check
    R = _R()
    check.check_geometry(schema.Plan(raw), R)
    return [e for e in R.errs if 'is not a multiple' in e[1]]


def _stack13(extra=None):
    raw = tiny()
    lb = copy.deepcopy(raw['die'].get('layer_budget') or {})
    lb.update(die_layers=['M12', 'M13'], partition_signal_max='M9')
    lb.update(extra or {})
    raw['die']['layer_budget'] = lb
    return raw


def test_lattice_check_skips_unlisted_m10_m11_on_stack13():
    raw = _stack13()
    raw['die']['grid_um'] = 8.64
    errs = _geom_errs(raw)
    assert not [e for e in errs if 'M10' in e[1] or 'M11' in e[1] or 'M12' in e[1] or 'M13' in e[1]]   # 8.64 / 0.72 = 12


def test_lattice_check_applies_when_plan_lists_m10_m11():
    raw = _stack13(dict(ft_route_layers=['M10', 'M11']))
    raw['die']['grid_um'] = 8.64
    errs = _geom_errs(raw)
    assert any('M10' in e[1] for e in errs) and any('M11' in e[1] for e in errs)


def test_lattice_check_unchanged_for_pre_stack13_plan():
    raw = tiny()
    raw['die']['grid_um'] = 8.64
    errs = _geom_errs(raw)
    assert not [e for e in errs if 'M1' in e[1].split('pitch')[0][-5:] and ('M10' in e[1] or 'M11' in e[1])]
