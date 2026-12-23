import die_pg_stack13 as PG
import die_stack13_grt as G

COMBO = """read_lef /x/asap7_tech_1x_201209.lef
source /work/grt/tracks.tcl
set_routing_layers -signal M4-M7 -clock M8-M9
set_global_routing_layer_adjustment M8 0.4
set_global_routing_layer_adjustment M9 0.4
if {[catch {global_route -congestion_iterations 50} e]} { puts $e }
"""


def test_grt_is_thirteen_layers_with_clock_and_reset_on_m12_m13():
    tracks = "".join(f"make_tracks M{i} -x_offset 0.04 -x_pitch 0.08 -y_offset 0.04 -y_pitch 0.08\n" for i in range(1, 10))
    s = G.convert(COMBO, tracks)
    assert "read_lef /s13/stack13.lef" in s and "set_routing_layers -signal M4-M11 -clock M12-M13" in s
    assert "M13" in s and "M14" not in s
    assert "set_global_routing_layer_adjustment M8 0\n" in s and "setSigType CLOCK" in s
    assert s.index("setSigType CLOCK") < s.index("global_route -congestion")
    assert "M14" not in G.AFTER_PG and "-clock M12-M13" in G.AFTER_PG


def test_pg_contacts_sit_on_the_m12_rows_of_the_net():
    rows = PG.m14_rows(100000, PG.DEFAULTS["w12"])
    pin = (1000, 0, 1288, 50000)
    got, why = PG.contacts13(pin, "VDD", 0, 50000, rows)
    assert got and all(x == 1144 and (y - 2160) % 8640 == 0 and 4411 <= y <= 50000 - 4411 for x, y in got)
    blocked, why = PG.contacts13(pin, "VDD", 0, 50000, rows, metal=[(0, 0, 5000, 100000)])
    assert not blocked and why["block_metal"] == len(got)
    assert PG.PAD_LAYERS[-1] == "M11" and PG.ONE_VIAS[-1] == "VIAM11_M12"


def test_name_map_is_accepted_in_either_direction():
    blk = {"cbf_q00_s2": {}, "glue": {}}
    right = {"qfd_qc_cb_f_q00": "cbf_q00_s2", "qfd_qc_glue_part": "glue"}
    assert PG.master_names(right, blk) == right
    assert PG.master_names({v: k for k, v in right.items()}, blk) == right

def test_t33_19_pad_geometry_overlaps_at_measured_centers():
    reservations = PG.PgPadReservations()
    reservations.add("VSS", 20023122, 11418605, 11418805)
    assert reservations.opposite_y("VDD", 20023392, 11418605, 11418805)
    assert not reservations.opposite_y("VSS", 20023392, 11418605, 11418805)
    assert not reservations.opposite_y("VDD", 20023472, 11418605, 11418805)


def test_a_direct_contact_slides_within_the_original_stripe_and_pin():
    reservations = PG.PgPadReservations()
    reservations.add("VSS", 1270, 9900, 10100)
    pin = (856, 9600, 1144, 10400)
    got, why = PG.contacts13(pin, "VDD", 0, 20000, [(10000, "VDD")], reservations=reservations)
    assert got == [(1000, 9738)]
    assert why["opposite_net_pad_slid"] == 1


def test_short_source_pin_applies_no_overlapping_stack():
    reservations = PG.PgPadReservations()
    reservations.add("VSS", 1270, 9900, 10100)
    pin = (856, 9900, 1144, 10100)
    got, why = PG.contacts13(pin, "VDD", 0, 20000, [(10000, "VDD")], reservations=reservations)
    assert not got and why["opposite_net_pad_blocked"] == 1


def test_jog_selects_second_row_when_another_jog_crosses_nearest_path():
    reservations = PG.PgPadReservations()
    reservations.add("VSS", 1270, 10400, 10600)
    pin = 856, 11000, 1144, 11300
    rows = [(10000, "VDD"), (19440, "VDD")]
    assert PG.jog13(pin, "VDD", rows) == (1000, 11150, 10000)
    assert PG.jog13(pin, "VDD", rows, reservations=reservations) == (1000, 11150, 19440)


def test_exact_t33_19_narrows_the_opposing_pair_without_moving_pin_centers():
    vss = (20023092, 11418570, 20023152, 11418840)
    vdd = (20023248, 11418570, 20023536, 11418840)
    widths = PG.pad_widths([("VDD", vdd), ("VSS", vss)])
    assert widths == {("VDD", vdd): 208, ("VSS", vss): 208}
    seats = PG.PgPadReservations()
    rows = PG.m14_rows(26_000_000)
    for net, pin in (("VDD", vdd), ("VSS", vss)):
        width = widths[net, pin]
        x, yp, yr = PG.jog13(pin, net, rows, reservations=seats, width=width)
        assert pin[0] + 16 <= x <= pin[2] - 16 and pin[1] + 100 <= yp <= pin[3] - 100
        assert not seats.opposite_y(net, x, min(yp, yr) - 100, max(yp, yr) + 100, width)
        seats.add(net, x, min(yp, yr) - 100, max(yp, yr) + 100, width)


def test_narrow_contacts_clear_the_lower_deck_and_keep_the_upper_via_landing():
    top = 208
    lower = PG.lower_pad_width(top)
    assert lower == 150 and 270 - lower == PG.PG_LOWER_SPACING
    assert top >= PG.MIN_PAD_WIDTH and 270 - top == PG.PG_PAD_SPACING
    occupancy = PG.PgPadReservations()
    occupancy.add("VSS", 1000, 9900, 10100, top)
    assert not occupancy.opposite_y("VDD", 1270, 9900, 10100, top)
    assert occupancy.opposite_y("VDD", 1269, 9900, 10100, top)



def test_narrow_access_seats_the_qc_243nm_case_in_contiguous_m7():
    vdd = (9957648, 13522410, 9957654, 13522680)
    rail = (9957654, 13413591, 9957816, 14744169)
    vss = (9957264, 13522410, 9957552, 13522680)
    pins = [("VDD", vdd), ("VDD", rail), ("VSS", vss)]
    width = PG.pad_widths(pins)["VDD", vdd]
    access = PG.narrow_pin_access(pins)
    x = access["VDD", vdd]
    assert access == {("VDD", vdd): 9957664}
    assert vdd[0] == x - PG.M7_VIA_HALF_WIDTH < vdd[2] < x + PG.M7_VIA_HALF_WIDTH < rail[2]
    assert x - 9957408 - PG.lower_pad_width(width) == 134
    rows = PG.m14_rows(26_000_000)
    assert PG.jog13(vdd, "VDD", rows, width=width, access_x=x)[0] == x
    assert not PG.narrow_pin_access([("VDD", vdd), ("VSS", rail)])
    assert not PG.narrow_pin_access([("VDD", vdd), ("VDD", (rail[0] + 1, *rail[1:]))])



def test_t16_22_via78_cut_keeps_its_upper_pads_fixed_and_clears_the_adjacent_pair():
    single = (9914448, 13673610, 9914508, 13698180)
    paired = (9914508, 13413591, 9914736, 14744169)
    opposite = (9914064, 13673610, 9914352, 13698180)
    pins = [("VDD", single), ("VDD", paired), ("VSS", opposite)]
    widths = PG.pad_widths(pins)
    assert widths[("VDD", single)] == 208
    assert PG.via78_cut_deltas(pins, widths) == {("VDD", single): -3}
    assert 9914552 - 9914475 == PG.VIA78_CUT_PITCH
    assert 9914475 - PG.M7_VIA_HALF_WIDTH >= single[0]



def test_west_su_full_contacts_keep_dual_cuts_and_clear_96nm_lower_spacing():
    vss = (12108624, 10919070, 12108912, 10919340)
    vdd = (12109008, 10919070, 12109296, 10919340)
    pins = [("VSS", vss), ("VDD", vdd)]
    widths = PG.pad_widths(pins)
    assert widths == {}
    lower_widths = PG.full_contact_lower_widths(pins, widths)
    assert lower_widths == {("VSS", vss): 264, ("VDD", vdd): 264}
    assert lower_widths[("VDD", vdd)] >= 2 * (70 + 27)
    reservations = PG.PgPadReservations()
    reservations.add("VSS", 12108768, 10919105, 10919305, lower_width=264)
    assert not reservations.opposite_y("VDD", 12109152, 10919105, 10919305, lower_width=264)
    assert reservations.opposite_y("VDD", 12109151, 10919105, 10919305, lower_width=264)



def test_shifted_six_nm_fragments_leave_via78_spacing_to_their_adjoining_rail():
    ctl_pin = (9957648, 13696410, 9957654, 13696680)
    ctl_rail = (9957654, 13413591, 9957816, 14744169)
    su_pin = (12368208, 10318050, 12368214, 10318860)
    su_rail = (12368214, 10276470, 12368484, 11573289)
    pins = [("VDD", p) for p in (ctl_pin, ctl_rail, su_pin, su_rail)]
    access = PG.narrow_pin_access(pins)
    widths = {("VDD", ctl_rail): 264}
    lower_widths = {("VDD", su_rail): 264}
    offsets = PG.via78_neighbor_offsets(pins, widths, lower_widths, access, {})
    assert offsets == {("VDD", ctl_rail): (6,), ("VDD", su_rail): (-48, 70)}
    assert 9957735 + 6 - access[("VDD", ctl_pin)] == PG.VIA78_CUT_PITCH
    assert 12368349 - 48 - access[("VDD", su_pin)] == PG.VIA78_CUT_PITCH



def test_shifted_ctl_fragment_avoids_short_m8_m9_step_without_moving_either_cut():
    pin = (9957648, 13523490, 9957654, 13523760)
    rail = (9957654, 13413591, 9957816, 14744169)
    pins = [("VDD", pin), ("VDD", rail)]
    widths = {("VDD", pin): 180, ("VDD", rail): 264}
    access = PG.narrow_pin_access(pins)
    lower = {}
    PG.clear_lower_feature_edges(pins, widths, lower, access)
    assert lower == {("VDD", rail): 184}
    small_edge = access[("VDD", pin)] - PG.lower_pad_width(widths[("VDD", pin)]) // 2
    large_edge = (rail[0] + rail[2]) // 2 - lower[("VDD", rail)] // 2
    assert large_edge - small_edge == PG.PG_LOWER_FEATURE



def test_m11_cap_bridge_only_extends_existing_same_net_overlap():
    row = {("VDD", 13722480): {9957664: 180, 9957876: 288}}
    reservations = PG.PgPadReservations()
    assert list(PG.m11_cap_bridges(row, reservations)) == [("VDD", (9957754, 13722370, 9957786, 13722590))]
    reservations.add("VSS", 9957900, 13722370, 13722590)
    assert list(PG.m11_cap_bridges(row, reservations)) == []
    # Altering the widths removes the existing horizontal overlap.
    row[("VDD", 13722480)][9957876] = 180
    assert list(PG.m11_cap_bridges(row, PG.PgPadReservations())) == []


def test_blocked_slide_keeps_m12_via_enclosed_for_both_directions():
    # At 440 nm offset the lower 200 nm pad fits but the 360 nm M12
    # landing overhangs by 80 nm, stealing space from the adjacent track.
    pin = (856, 8000, 1144, 12000)
    for sign in (-1, 1):
        for offset in (360, 361, 440):
            edge = 10000 + sign * (offset - 140)
            blocked = [(9000, edge)] if sign > 0 else [(edge, 11000)]
            got, why = PG.contacts13(pin, "VDD", 0, 20000, [(10000, "VDD")], blocked_y=blocked)
            if offset == 360:
                assert got == [(1000, 10000 + sign * offset)]
                assert why["slid"] == 1
            else:
                assert not got and why["no_free_y"] == 1


# real-run case (DIE-HEAD-PIPE real9test, 264 ot_s81hd_tile_p + 12 ot_s81hd_serdes): 1344 of 564,059 M7 PG pin rectangles had no
# contact.  552 had no pad position inside their 270 nm rectangle clear of the block's own M8 / M9 metal; 792 sat 210-237 nm
# beside an opposite-net rectangle of the same height, where the two 288 nm pads need 262-320 nm of vertical offset and the
# rectangle gives 70 nm.
ROWS_REAL = None


def _rows():
    global ROWS_REAL
    if ROWS_REAL is None:
        ROWS_REAL = PG.m14_rows(17997120, PG.DEFAULTS["w12"])
    return ROWS_REAL


def test_pad_may_overhang_its_pin_when_block_metal_leaves_no_room_inside():
    pin = (9949008, 13634190, 9949296, 13634460)            # tile_p VSS, 288 nm pin
    blocked = [(13634420, 13634460)]                        # the block's own M8 / M9 metal in this column
    got = PG.jog13(pin, "VSS", _rows(), blocked_y=blocked, lower_width=264)
    assert got is not None, "no jog although the pad may overhang the pin"
    x, yp, yr = got
    assert yp + 100 + 40 <= 13634420 or yp - 100 - 40 >= 13634460         # same 40 nm clearance as before
    cut = PG.cut_y(pin, yp)
    assert pin[1] + 27 <= cut <= pin[3] - 27 and abs(cut - yp) <= PG.PAD_REACH       # VIA78 cut and its M8 enclosure stay valid
    # a pin with room inside keeps its old pad
    assert PG.jog13(pin, "VSS", _rows(), lower_width=264)[1] == 13634325


def _seat_pair(order, stagger):
    """seat opposite-net pins like build(): jog13 against the reservations made so far."""
    reservations = PG.PgPadReservations()
    seated = {}
    for net, pin, width in order:
        j = PG.jog13(pin, net, _rows(), reservations=reservations, width=width, stagger=stagger.get((net, pin)),
                     bounds=(13400000, 13430000))
        seated[net, pin] = j
        if j:
            x, yp, yr = j
            reservations.add(net, x, min(yp, yr) - 100, max(yp, yr) + 100, width, pad_y=yp)
    return seated, reservations


def test_opposite_net_pins_of_equal_height_stagger_and_both_get_a_jog():
    vss = (9931728, 13413870, 9931842, 13414140)            # 114 nm fragments 210 nm apart, same 270 nm height
    vdd = (9931518, 13413870, 9931632, 13414140)
    pins = [("VSS", vss), ("VDD", vdd)]
    widths = {("VSS", vss): 288, ("VDD", vdd): 288}
    stagger = PG.staggered_pins(pins, widths, {}, {})
    assert stagger == {("VSS", vss): "high", ("VDD", vdd): "low"}
    seated, res = _seat_pair([("VSS", vss, 288), ("VDD", vdd, 288)], stagger)
    assert all(seated.values()), seated
    (_, ys, _), (_, yd, _) = seated["VSS", vss], seated["VDD", vdd]
    assert ys - yd >= 262                                    # M10 / M11: 200 nm pads + 62 nm spacing
    for (net, pin), (x, yp, yr) in seated.items():
        cut = PG.cut_y(pin, yp)
        assert pin[1] + 27 <= cut <= pin[3] - 27
    # the pair is solved whichever pin is seated first
    again, _ = _seat_pair([("VDD", vdd, 288), ("VSS", vss, 288)], stagger)
    assert all(again.values())
    # without the pair solution the second pin is unseatable (the real run's 792)
    plain, _ = _seat_pair([("VSS", vss, 288), ("VDD", vdd, 288)], {})
    assert plain["VSS", vss] and not plain["VDD", vdd]


def test_pins_that_clear_each_other_inside_their_own_rectangles_are_not_staggered():
    tall_a, tall_b = (1000, 0, 1114, 900), (1210, 0, 1324, 900)       # 900 nm tall: pads can sit 700 nm apart
    pins = [("VSS", tall_a), ("VDD", tall_b)]
    assert PG.staggered_pins(pins, {k: 288 for k in pins}, {}, {}) == {}
    far = [("VSS", (1000, 0, 1114, 270)), ("VDD", (2000, 0, 2114, 270))]    # 1 um apart: no conflict at any y
    assert PG.staggered_pins(far, {k: 288 for k in far}, {}, {}) == {}


def test_overhang_tier_keeps_block_metal_and_opposite_net_clearances():
    pin = (1000, 10000, 1288, 10270)                         # 270 nm pin, pad centre inside it: 10100..10170
    rows = [(12000, "VDD")]
    # block M8/M9 metal at 10160..10200 pushes every pad centre to <= 10020, an opposite-net pad below it to >= 9962
    res = PG.PgPadReservations()
    res.add("VSS", 1144, 9650, 9800, 288, pad_y=9725)
    x, yp, yr = PG.jog13(pin, "VDD", rows, blocked_y=[(10160, 10200)], reservations=res)
    assert 9962 <= yp <= 10020, yp
    assert yp + 100 + 40 <= 10160 and not res.opposite_y("VDD", x, yp - 100, yp + 100, 288)
    # block metal on the pad column (the `metal` argument) must stop the overhang pad too
    x, yp, yr = PG.jog13(pin, "VDD", rows, metal=[(0, 10150, 5000, 10400)])
    assert yp + 100 <= 10150, yp
    # the pad never leaves the block instance
    pin = (9949008, 13634190, 9949296, 13634460)
    kw = dict(blocked_y=[(13634420, 13634460)], lower_width=264)
    assert PG.jog13(pin, "VSS", _rows(), bounds=(13634000, 13640000), **kw) is not None
    assert PG.jog13(pin, "VSS", _rows(), bounds=(13634200, 13640000), **kw) is None   # pad would cross the block's lower edge


def test_jog_stack_keeps_via78_in_the_pin_and_the_m8_pad_over_its_enclosure():
    assert PG.PAD_REACH == 80                                # pad half height 100 - VIA78 M8 half height 20
    vss = (9931728, 13413870, 9931842, 13414140)
    vdd = (9931518, 13413870, 9931632, 13414140)
    pins = [("VSS", vss), ("VDD", vdd)]
    stagger = PG.staggered_pins(pins, {k: 288 for k in pins}, {}, {})
    seated, _ = _seat_pair([("VSS", vss, 288), ("VDD", vdd, 288)], stagger)
    overhang = 0
    for (net, pin), (x, yp, yr) in seated.items():
        ops = PG.jog_stack_ops(pin, x, yp, yr, 288, 288, (0,), (0,))
        cuts = [o for o in ops if o[:2] == ("via", "VIA78")]
        pad8 = [o for o in ops if o[:2] == ("box", "M8")][0]
        assert len(cuts) == 1
        cy = cuts[0][3]
        assert pin[1] + 27 <= cy <= pin[3] - 27                          # VIA78 M7-side metal inside the pin
        assert pad8[3] <= cy - 20 and cy + 20 <= pad8[5]                 # VIA78 M8 enclosure inside the M8 pad
        assert [o[3] for o in ops if o[0] == "via" and o[1] != "VIA78"] == [yp] * 3
        overhang += yp - 100 < pin[1] or yp + 100 > pin[3]
    assert overhang == 2                                                 # both pads overhang, in opposite directions
