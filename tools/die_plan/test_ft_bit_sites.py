import copy
import math
import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ft_bit_sites import table, validate_slot

GOOD = dict(name='ft0', width=1, stations=2, bit_site_cell_um=[1.404, .27],
            bit_sites_um=[[[4.32, 4.32], [6.48, 4.32]]])

def test_serializes_epoch_and_internal_stage_one():
    text = table([GOOD])
    assert 'dict set ff_bit_sites {ft0,1,0} {4.32 4.32}' in text
    assert 'dict set ff_bit_sites {ft0,1,1} {6.48 4.32}' in text
    assert 'ft0,0,' not in text

def test_legacy_has_no_explicit_slots():
    assert table([dict(name='old', width=1)]) == table([])

@pytest.mark.parametrize('change', [lambda s:s['bit_sites_um'][0].pop(),
    lambda s:s.update(stations=3),lambda s:s.pop('bit_site_cell_um'),
    lambda s:s['bit_sites_um'][0][0].__setitem__(0,float('nan'))])
def test_rejects_incomplete_or_nonphysical_sites(change):
    slot=copy.deepcopy(GOOD);change(slot)
    with pytest.raises(ValueError):validate_slot(slot)


def test_explicit_stage_zero_serializes_all_payload_and_epoch_sites():
    slot = copy.deepcopy(GOOD)
    slot.update(explicit_stage0=True)
    slot['bit_sites_um'].insert(0, [[8.64, 4.32], [10.8, 4.32]])
    text = table([slot])
    assert 'dict set ff_bit_sites {ft0,0,0} {8.64 4.32}' in text
    assert 'dict set ff_bit_sites {ft0,0,1} {10.8 4.32}' in text
    assert 'dict set ff_bit_sites {ft0,1,0} {4.32 4.32}' in text
    slot['explicit_stage0'] = False
    with pytest.raises(ValueError, match='explicit_stage0'):
        validate_slot(slot)


def test_explicit_stage_zero_keeps_legacy_internal_only_table_identical():
    slot = copy.deepcopy(GOOD)
    slot['explicit_stage0'] = True
    assert table([slot]) == table([GOOD])


def test_snap_moves_offgrid_stage_onto_core_grid():
    from ft_bit_sites import snap_slots
    slot = copy.deepcopy(GOOD)
    slot['bit_sites_um'] = [[[82.9376, 176.8544], [82.9376, 177.1244]]]
    out, moved = snap_slots([slot, dict(name='old', width=1)], (4.32, 4.32))
    assert moved == 2
    assert out[0]['bit_sites_um'] == [[[82.944, 176.85], [82.944, 177.12]]]
    assert out[1] == dict(name='old', width=1)
    assert slot['bit_sites_um'][0][0] == [82.9376, 176.8544]


def test_snap_keeps_ongrid_sites_and_refuses_collisions():
    from ft_bit_sites import snap_slots
    out, moved = snap_slots([GOOD], (4.32, 4.32))
    assert moved == 0 and out[0]['bit_sites_um'] == GOOD['bit_sites_um']
    slot = copy.deepcopy(GOOD)
    slot['bit_sites_um'] = [[[4.32, 4.32], [4.33, 4.33]]]
    with pytest.raises(ValueError, match='snap to one site'):
        snap_slots([slot], (4.32, 4.32))


def _packed_column(n=13, pitch=0.0844, x=30.24, y=1082.9376):
    return dict(name='cws1', width=n - 1, stations=2, bit_site_cell_um=[1.404, .27],
                bit_sites_um=[[[x, round(y + i * pitch, 4)] for i in range(n)]])


def test_footprint_conflicts_finds_subrow_pitch_and_x_step():
    from ft_bit_sites import footprint_conflicts
    assert footprint_conflicts([GOOD], (4.32, 4.32)) == []
    assert len(footprint_conflicts([_packed_column()], (0.0, 0.0))) == 8       # 13 bits in 5 rows
    xs = dict(GOOD, bit_sites_um=[[[4.32, 4.32], [4.374, 4.32]]])      # 0.054 um apart in one row
    assert footprint_conflicts([xs], (4.32, 4.32)) == [('ft0,0,0', 'ft0,0,1')]
    fixed = [('ist:a,0,0', 6.48, 4.32, 1.404, .27)]
    assert footprint_conflicts([GOOD], (4.32, 4.32), fixed=fixed) == [('ist:a,0,0', 'ft0,0,1')]


def test_legalize_spreads_packed_column_onto_rows_and_snap_accepts_it():
    from ft_bit_sites import footprint_conflicts, legalize_slots, snap_slots
    slot = _packed_column()
    with pytest.raises(ValueError, match='snap to one site'):
        snap_slots([slot], (0.0, 0.0))
    out, moves = legalize_slots([slot], (0.0, 0.0), (0.0, 0.0, 200.0, 1200.0))
    assert footprint_conflicts(out, (0.0, 0.0)) == []
    snap_slots(out, (0.0, 0.0))                                            # no collision any more
    rows = sorted(round(y / .27) for _, y in out[0]['bit_sites_um'][0])
    assert len(set(rows)) == 13                                            # one bit per row of the column
    assert len(moves) == 8 and max(m[3] for m in moves) <= 13 * 0.27
    assert slot['bit_sites_um'][0][1] == [30.24, 1083.022]                # input not mutated
    assert out[0]['bit_sites_um'][0][0] == slot['bit_sites_um'][0][0]     # a free site stays exactly as planned


def test_legalize_avoids_blocks_core_edge_and_fixed_sites():
    from ft_bit_sites import footprint_conflicts, legalize_slots
    slot = dict(GOOD, bit_sites_um=[[[4.32, 4.32], [4.32, 4.32]]])
    block = (0.0, 4.59, 100.0, 100.0)                                      # everything above row 4.32 blocked
    fixed = [('ist:a,0,0', 5.724, 4.32, 1.404, .27)]                       # right neighbour taken
    out, moves = legalize_slots([slot], (4.32, 4.32), (4.32, 4.32, 100.0, 100.0), blocks=[block], fixed=fixed)
    (lab, _, to, _), = moves
    assert lab == 'ft0,0,1' and to[1] == 4.32 and to[0] >= 5.724 + 1.404 - 1e-6
    assert footprint_conflicts(out, (4.32, 4.32), fixed=fixed) == []
    with pytest.raises(ValueError, match='no free grid site'):
        legalize_slots([slot], (4.32, 4.32), (4.32, 4.32, 5.9, 4.59))


# FT-SITE-SNAP / FT-SITE-OFFCORE (S81-OWN-LEAF 11-24): core_box clamps into CORE_AREA rows and de-collides
BOX = (4.32, 4.32, 100.0, 100.0)


def _slot(sites, w=1):
    return dict(name='ft0', width=w, stations=2, bit_site_cell_um=[1.404, .27], bit_sites_um=[sites])


def test_core_box_keeps_free_inside_sites_identical():
    from ft_bit_sites import snap_slots
    legacy, n0 = snap_slots([GOOD], (4.32, 4.32))
    out, n1 = snap_slots([GOOD], (4.32, 4.32), core_box=BOX)
    assert out == legacy and n0 == n1 == 0


def test_core_box_moves_colliding_bit_to_nearest_free_site():
    from ft_bit_sites import snap_slots
    s = _slot([[77.76, 212.76 - 200], [77.76, 12.77]])        # both snap to one grid point (t41 ft0,2,151 / 221 class)
    with pytest.raises(ValueError, match='snap to one site'):
        snap_slots([s], (4.32, 4.32))
    out, moved = snap_slots([s], (4.32, 4.32), core_box=BOX)
    a, b = out[0]['bit_sites_um'][0]
    assert a == [77.76, 12.69] and b != a
    assert abs(b[0] - a[0]) + abs(b[1] - a[1]) <= 0.27 + 1e-9    # one row away (y is the cheap axis)
    assert moved == 2


def test_core_box_clamps_offcore_margin_sites_onto_core_rows():
    from ft_bit_sites import snap_slots, site_findings
    s = _slot([[62.64, 4.05], [62.64, 3.24]])                   # t40 ft1,1,183 class: below CORE_AREA y0 4.32
    assert site_findings([s], BOX)['offcore'] == 2
    out, moved = snap_slots([s], (4.32, 4.32), core_box=BOX)
    ys = sorted(xy[1] for xy in out[0]['bit_sites_um'][0])
    assert ys[0] == 4.32 and all(y >= 4.32 for y in ys)
    assert site_findings(out, BOX) == dict(offcore=0, collide=0, sample=[])
    x1 = max(xy[0] for xy in out[0]['bit_sites_um'][0])
    assert x1 + 1.404 <= BOX[2]


def test_core_box_clamps_top_right_inside_the_cell_footprint():
    from ft_bit_sites import snap_slots
    s = _slot([[99.9, 99.9], [99.9, 99.6]])
    out, _ = snap_slots([s], (4.32, 4.32), core_box=BOX)
    for x, y in out[0]['bit_sites_um'][0]:
        assert x + 1.404 <= BOX[2] + 1e-6 and y + 0.27 <= BOX[3] + 1e-6


def test_core_box_moved_bits_avoid_blocks_and_refuse_when_full():
    from ft_bit_sites import snap_slots
    s = _slot([[10.8, 10.8], [10.8, 10.8]])
    blk = (0.0, 10.9, 200.0, 200.0)                              # everything above the first row blocked
    out, _ = snap_slots([s], (4.32, 4.32), core_box=BOX, blocks=[blk])
    b = out[0]['bit_sites_um'][0][1]
    assert b[1] + 0.27 <= 10.9 + 1e-6 or b[1] >= 200
    tiny = (4.32, 4.32, 4.32 + 1.404, 4.32 + 0.27)               # one site only
    with pytest.raises(ValueError, match='move the station inward'):
        snap_slots([_slot([[4.32, 4.32], [4.32, 4.32]])], (4.32, 4.32), core_box=tiny)


def test_pre_ftsite_reports_offcore_and_collisions_warn_only(tmp_path):
    import json as _json
    import plan_gate_pre as G
    t = dict(outline_um=[100.0, 100.0], ft_slots=[_slot([[62.64, 4.05], [62.64, 3.24]]),
                                                  dict(_slot([[20.0, 20.0], [20.005, 20.0]]), name='ft1')])
    ok = dict(outline_um=[100.0, 100.0], ft_slots=[GOOD])
    p = tmp_path / 'plan.json'
    p.write_text(_json.dumps({'die': 's81', 'partition_types': {'leaf_bad': t, 'leaf_ok': ok}}))
    out = G.check_ftsite(str(p))
    assert not [x for x in out if x.startswith('FAIL')]
    assert out[0].startswith('WARN FTSITE leaf_bad: 2 explicit FT bit site(s) off CORE_AREA, 1 on an already used grid point')
    assert out[-1].startswith('WARN FTSITE-SUMMARY 1 type(s), 2 off-core and 1 colliding')
    assert 'FTSITE' in G.CLASSES


def test_legalize_repairs_blocked_singletons_before_and_after_snap():
    from ft_bit_sites import legalize_slots, snap_slots

    # Neither site shares grid occupancy with another register.  The first
    # cell hits the moved SRAM at its raw x only, the second only after snap.
    slot = _slot([[10.013, 10.80], [20.001, 13.50]])
    blocks = [(11.402, 10.8, 15.0, 11.07), (19.0, 13.50, 20.0, 13.77)]
    out, moves = legalize_slots([slot], (0.0, 0.0), (0.0, 0.0, 100.0, 100.0), blocks=blocks)
    assert len(moves) == 2
    snapped, _ = snap_slots(out, (0.0, 0.0))
    for sites in (out[0]["bit_sites_um"][0], snapped[0]["bit_sites_um"][0]):
        for x, y in sites:
            assert all(x + 1.404 <= left or right <= x or y + 0.27 <= bottom or top <= y
                       for left, bottom, right, top in blocks)


def _placed(tmp_path, orient='R0'):
    lef = tmp_path / 'macro.lef'
    lef.write_text('MACRO sx\n SIZE 138.24 BY 164.16 ;\nEND sx\n')
    return dict(inst='u_sx', master='sx', lef=lef, x=596.268, y=1140.492, o=orient)


def test_final_placement_catches_pinband_shift(tmp_path):
    from ft_bit_sites import check_placed_macros
    macro = _placed(tmp_path)
    # SX hrow moves north by 3.456 um after station planning. The epoch bit stays clear.
    bits = [[632.88 + 2.16 * (i // 11), 1305.18 + .27 * (i % 11)] for i in range(358)]
    slot = dict(GOOD, width=358, bit_sites_um=[bits + [[743.04, 1298.43]]])
    check_placed_macros([slot], [macro])
    macro['y'] += 3.456
    with pytest.raises(ValueError, match=r'358 explicit FT .*ft0,1,0 .*u_sx'):
        check_placed_macros([slot], [macro])
    slot['bit_sites_um'] = [[[x, y + 5.94] for x, y in bits] + [[743.04, 1298.43]]]
    check_placed_macros([slot], [macro])


def test_final_placement_rotated_epoch_edge_and_stage_zero(tmp_path):
    from ft_bit_sites import check_placed_macros
    macro = dict(_placed(tmp_path, 'MXR90'), x=0, y=32)
    slot = dict(GOOD, stations=1, explicit_stage0=True, bit_sites_um=[[[164.16, 32], [150, 31.73]]])
    check_placed_macros([slot], [macro])
    slot['bit_sites_um'][0][1][1] += .01
    with pytest.raises(ValueError, match=r'1 explicit FT .*ft0,0,1'):
        check_placed_macros([slot], [macro])


def test_final_placement_needs_size_only_for_explicit_sites(tmp_path):
    from ft_bit_sites import check_placed_macros
    macro = dict(_placed(tmp_path), master='unknown')
    check_placed_macros([dict(name='implicit')], [macro])
    check_placed_macros([GOOD], [])
    with pytest.raises(ValueError, match='missing LEF dimensions'):
        check_placed_macros([GOOD], [macro])


def test_core_moved_after_the_plan_check_gets_its_sites_placed_again(tmp_path):
    """S81 svc_hi rs t6_rs: PINBAND-1 moves a core north by 3.456 um onto sites that cleared its planned box"""
    from ft_bit_sites import check_placed_macros, clear_placed_macros
    core = (4.32, 4.32, 1663.2, 3771.36)
    macro = _placed(tmp_path)
    top = macro['y'] + 164.16
    planned = [(macro['x'] - 1.08, macro['y'] - 1.08, macro['x'] + 139.32, top + 1.08)]
    y0 = 4.32 + .27 * math.ceil((top + 1.08 - 4.32) / .27)
    bits = [[round(4.32 + .054 * (11600 + 40 * (i // 6)), 6), round(y0 + .27 * (i % 6), 6)] for i in range(24)]
    slot = dict(GOOD, width=24, bit_sites_um=[bits + [[4.32, 4.32]]])
    same, moves = clear_placed_macros([slot], [macro], core, blocks=planned)
    assert same[0] is slot and moves == []                            # a kit that passes keeps the identical table
    macro['y'] += 3.456
    with pytest.raises(ValueError, match='overlap final macro placement'):
        check_placed_macros([slot], [macro])
    before = copy.deepcopy(slot)
    out, moves = clear_placed_macros([slot], [macro], core, blocks=planned)
    assert slot == before                                             # the plan row is not edited
    check_placed_macros(out, [macro])
    assert moves and max(m[3] for m in moves) <= 16.2
    new = out[0]['bit_sites_um'][0]
    gone = {m[0]: m[2] for m in moves}
    for bit, (old, xy) in enumerate(zip(slot['bit_sites_um'][0], new)):
        assert gone.get(f'ft0,1,{bit}', old) == xy                    # stage 1 as in ft_bit_sites.tcl; unlisted sites did not move
        assert abs((xy[0] - 4.32) / .054 - round((xy[0] - 4.32) / .054)) < 1e-4 and abs((xy[1] - 4.32) / .27 - round((xy[1] - 4.32) / .27)) < 1e-4
        assert xy[0] >= macro['x'] + 139.32 - 1e-6 or xy[0] + 1.404 <= macro['x'] - 1.08 + 1e-6 or xy[1] >= macro['y'] + 165.24 - 1e-6 or bit == 24
    boxes = sorted((y, x) for x, y in new)
    assert all(b[0] - a[0] > .26 or b[1] - a[1] >= 1.404 - 1e-6 for a, b in zip(boxes, boxes[1:]))    # no two cells overlap
    assert f'{{ft0,1,{moves[0][0].rsplit(",", 1)[1]}}} {{{moves[0][2][0]:.9g} {moves[0][2][1]:.9g}}}' in table(out)


def test_second_attempt_without_a_free_site_still_stops(tmp_path):
    from ft_bit_sites import clear_placed_macros
    macro = _placed(tmp_path)
    mid = [macro['x'] + 69.12, macro['y'] + 82.08]                    # more than radius_um inside the core
    slot = dict(GOOD, bit_sites_um=[[mid, [4.32, 4.32]]])
    with pytest.raises(ValueError, match='no free grid site within'):
        clear_placed_macros([slot], [macro], (4.32, 4.32, 1663.2, 3771.36))
    with pytest.raises(ValueError, match='missing LEF dimensions'):
        clear_placed_macros([slot], [dict(macro, master='unknown')], (4.32, 4.32, 1663.2, 3771.36))


def test_the_generator_uses_the_second_attempt_and_its_sites():
    src = Path(__file__).with_name('gen_phys.py').read_text()
    call = src.index('ft_kit_slots, ft_final_moves = clear_placed_macros(ft_kit_slots, placed if macros else [], _fca')
    assert call < src.index('(kd / "ft_bit_sites.tcl").write_text(ft_bit_sites_table(ft_kit_slots))')
    assert 'check_placed_macros(ft_kit_slots' not in src


def _one_site_on_a_moved_core(tmp_path):
    macro = _placed(tmp_path)
    # on the core grid, one row below the top edge of the core: the nearest free site is north of the halo
    x, y = 4.32 + .054 * 11600, 4.32 + .27 * math.floor((macro['y'] + 164.16 - 4.32) / .27)
    slot = dict(GOOD, bit_sites_um=[[[round(x, 6), round(y, 6)], [4.32, 4.32]]])
    return slot, macro, (4.32, 4.32, 1663.2, 3771.36)


@pytest.mark.parametrize('taken_by', ['internal station', 'planned core box'])
def test_second_attempt_keeps_off_internal_stations_and_planned_boxes(tmp_path, taken_by):
    from ft_bit_sites import clear_placed_macros
    slot, macro, core = _one_site_on_a_moved_core(tmp_path)
    free, _ = clear_placed_macros([slot], [macro], core)
    x, y = free[0]['bit_sites_um'][0][0]                              # the nearest free place, now taken
    taken = (dict(fixed=[('ist:u_x,0,0', x, y, 1.404, .27)]) if taken_by == 'internal station'
             else dict(blocks=[(x, y, x + 1.404, y + .27)]))
    out, moves = clear_placed_macros([slot], [macro], core, **taken)
    u, v = out[0]['bit_sites_um'][0][0]
    assert [m[0] for m in moves] == ['ft0,1,0'] and [u, v] != [x, y]
    assert abs(u - x) >= 1.404 - 1e-6 or abs(v - y) >= .27 - 1e-6     # no overlap with what is there


def test_second_attempt_is_checked_again(tmp_path, monkeypatch):
    import ft_bit_sites as F
    slot, macro, core = _one_site_on_a_moved_core(tmp_path)
    monkeypatch.setattr(F, 'legalize_slots', lambda slots, *a, **k: (slots, []))    # an attempt that clears nothing
    with pytest.raises(F.PlacedMacroOverlap, match='1 explicit FT'):
        F.clear_placed_macros([slot], [macro], core)
