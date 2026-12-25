from pathlib import Path
import sys

import pytest

k = pytest.importorskip('klayout.db')
sys.path.insert(0, str(Path(__file__).resolve().parent))
from prl_tip_plan import plan, Pair
from prl_tip_geometry import check_extensions


def box(*args):
    return k.Region(k.Box(*args))


def setup(layer):
    p = Pair(layer, 99, 100, 12, 36, 'tip', 'pin')
    bars = {0: [0, 100], 48: [99, 220]}
    def section(a, b, c, d):
        return box(a, b, c, d) if layer == 'M4' else box(b, a, d, c)
    parent = section(0, -12, 100, 12)
    child = section(99, 36, 220, 60)
    kwargs = dict(parent=parent, child=child, cuts=k.Region(), exclusions=k.Region(),
                  owners={'tip': parent}, protected=set(), dbu_per_nm=1)
    edits, blocked = plan(bars, {0: bars[0]}, [p], {(0, 100): ('tip', 43)})
    assert not blocked
    return edits, [p], kwargs


@pytest.mark.parametrize('layer', ['M4', 'M5'])
def test_applies_planner_batch_without_mutating_source(layer):
    edits, pairs, opts = setup(layer)
    extra = check_extensions(layer, edits, pairs, **opts)
    assert extra.area() == 24 * 43
    assert opts['parent'].area() == 24 * 100


@pytest.mark.parametrize('key', ['child', 'cuts', 'exclusions', 'parent'])
def test_contact_rejected(key):
    edits, pairs, opts = setup('M4')
    opts[key] = opts[key] + box(143, 0, 165, 20)
    with pytest.raises(ValueError):
        check_extensions('M4', edits, pairs, **opts)


def test_signal_guard_and_missing_pair():
    edits, pairs, opts = setup('M5')
    for key, value in [('protected', {'tip'}), ('owners', {}), ('child', k.Region())]:
        with pytest.raises(ValueError):
            check_extensions('M5', edits, pairs, **dict(opts, **{key: value}))
    with pytest.raises(ValueError, match='new merged M5.S.5'):
        check_extensions('M5', [(0, 100, 120, 'tip')], pairs, **opts)


def test_adjacent_track_introduces_different_short_run():
    edits, pairs, opts = setup('M5')
    opts['child'] += box(-60, 120, -36, 280)
    with pytest.raises(ValueError, match='M5.S.5'):
        check_extensions('M5', edits, pairs, **opts)


def test_two_edits_compete_for_gap():
    edits, pairs, opts = setup('M5')
    other = box(-12, 200, 12, 330)
    opts['parent'] = opts['parent'] + other
    opts['owners']['other'] = other
    opts['child'] += box(-60, 80, -36, 201)
    pairs.append(Pair('M5', 200, 201, -36, -12, 'fixed', 'other'))
    with pytest.raises(ValueError, match='M5.S.2'):
        check_extensions('M5', edits + [(0, 200, 157, 'other')], pairs, **opts)


def test_parent_only_run_hidden_by_child_metal():
    # CL911. The new 48 nm merged projection looks legal. The parent
    # sees only 31 nm because its neighboring metal starts 17 nm later.
    tip = box(0, -96, 24, 11)
    options = dict(parent=tip + box(-48, 17, -24, 71), child=box(-48, 0, -24, 84),
                   owners={'tip': tip}, cuts=k.Region(), exclusions=k.Region(),
                   protected=set(), dbu_per_nm=1)
    pair = Pair('M5', 0, 11, -24, 0, 'child', 'tip')
    with pytest.raises(ValueError, match='parent M5.S.5'):
        check_extensions('M5', [(12, 11, 48, 'tip')], [pair], **options)
    # Even at 64 nm the planner forbids crossing the facing parent
    # tip at 17 nm. Passing local projection checks is insufficient.
    with pytest.raises(ValueError, match='parent facing clearance'):
        check_extensions('M5', [(12, 11, 64, 'tip')], [pair], **options)


def test_ambiguous_or_incomplete_anchor():
    edits, pairs, opts = setup('M4')
    opts['owners']['another'] = box(99, -4, 100, 4)
    with pytest.raises(ValueError, match='ambiguous'):
        check_extensions('M4', edits, pairs, **opts)
    opts['owners'] = {'tip': box(0, -12, 99, 12)}
    with pytest.raises(ValueError, match='missing owner'):
        check_extensions('M4', edits, pairs, **opts)


@pytest.mark.parametrize('net,blocked', [(r'bus\[282\]', 'bus[282]'), ('bus[282]', r'bus\[282\]')])
def test_protection_aliases_never_grant_ownership(net, blocked):
    _, _, opts = setup('M4')
    p = Pair('M4', 99, 100, 12, 36, net, 'pin')
    edit = (0, 100, 143, net)
    opts['owners'] = {net: opts['parent']}
    opts['protected'] = {blocked}
    with pytest.raises(ValueError, match='unavailable owner'):
        check_extensions('M4', [edit], [p], **opts)
    opts['owners'] = {blocked: opts['parent']}
    opts['protected'] = set()
    with pytest.raises(ValueError, match='unavailable owner'):
        check_extensions('M4', [edit], [p], **opts)


@pytest.mark.parametrize('mask', ['tip', b'tip', [None], ['   '], [chr(92)]])
def test_malformed_protected_list_rejected(mask):
    edits, pairs, opts = setup('M4')
    opts['protected'] = mask
    with pytest.raises(ValueError):
        check_extensions('M4', edits, pairs, **opts)


def test_ambiguous_owner_aliases_rejected_even_without_direct_overlap():
    edits, pairs, opts = setup('M4')
    opts['owners'][r't\ip'] = box(0, 140, 180, 164)
    with pytest.raises(ValueError, match='ambiguous owner aliases'):
        check_extensions('M4', edits, pairs, **opts)


@pytest.mark.parametrize('gap', [3, 13, 33, 39, 40])
def test_diagonal_facing_budget_on_opposite_track(gap):
    edits, pairs, opts = setup('M5')
    opts['child'] += box(-60, 143 + gap, -36, 350)
    if gap == 40:
        check_extensions('M5', edits, pairs, **opts)
    else:
        with pytest.raises(ValueError, match='facing clearance'):
            check_extensions('M5', edits, pairs, **opts)


@pytest.mark.parametrize('layer', ['M4', 'M5'])
@pytest.mark.parametrize('gap', [40, 47, 48])
def test_same_track_facing_budget(layer, gap):
    edits, pairs, opts = setup(layer)
    fixed = box(143 + gap, -12, 330, 12) if layer == 'M4' else box(-12, 143 + gap, 12, 330)
    opts['parent'] = opts['parent'] + fixed
    if gap == 48:
        check_extensions(layer, edits, pairs, **opts)
    else:
        with pytest.raises(ValueError, match='facing clearance'):
            check_extensions(layer, edits, pairs, **opts)


def test_facing_budget_is_shared_by_opposing_edits():
    edits, pairs, opts = setup('M5')
    other = box(-12, 230, 12, 330)
    opts['parent'] = opts['parent'] + other
    opts['owners']['other'] = other
    opts['child'] = box(36, 99, 60, 145) + box(-60, 185, -36, 231)
    pairs.append(Pair('M5', 230, 231, -36, -12, 'fixed', 'other'))
    # Each moves 43 nm into 130 nm of free space. Together only 44 nm
    # remain, sufficient for S.2 but below the 48 nm planner guard.
    with pytest.raises(ValueError, match='facing clearance'):
        check_extensions('M5', edits + [(0, 230, 187, 'other')], pairs, **opts)
