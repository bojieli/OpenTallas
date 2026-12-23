import die_pg_connect_check as C
import die_pg_stack13 as PG


def stack(net, x, y, yr=None):
    for lay in (8, 9, 10, 11):
        net.box(lay, x - 144, y - 100, x + 144, y + 100)
    for v in ("VIA78", "VIA89", "VIAM9_M10"):
        net.via(v, x - 70, y)
        net.via(v, x + 70, y)
    net.via("VIAM10_M11", x, y)
    if yr is None:
        net.via("VIAM11_M12", x, y)
    else:
        net.box(11, x - 144, min(y, yr) - 100, x + 144, max(y, yr) + 100)
        net.via("VIAM11_M12", x, yr)


def die():
    net = C.Net()
    for y in (2160, 10800):
        net.box(12, 0, y - 540, 100000, y + 540)
        net.via("VIAM12_M13", 50000, y)
    stack(net, 5000, 2160)                       # direct contact
    stack(net, 9000, 6000, 10800)                # jogged short rect
    return {"VDD": net}, [("a", "VDD", (4856, 1000, 5144, 4000)), ("b", "VDD", (8856, 5800, 9144, 6200))]


def test_every_rect_connected_and_each_injected_disconnect_is_found():
    nets, pins = die()
    assert C.check(nets, pins) == []
    cut = C.inject(nets, pins, 1)
    assert [c[0] for c in cut] == ["b"] and C.check(nets, pins) == cut
    cut += C.inject(nets, pins, 1)
    assert len(C.check(nets, pins)) == 2


def test_slid_pad_off_the_row_centre_is_connected():
    nets, pins = die()
    stack(nets["VDD"], 20000, 2500)
    assert C.check(nets, [("c", "VDD", (19856, 1000, 20144, 4000))]) == []


def test_unfed_stripe_missing_jog_and_wrong_net_are_not_connected():
    nets, pins = die()
    nets["VDD"].top.pop(10800)
    assert [p[0] for p in C.check(nets, pins)] == ["b"]
    assert C.check({}, pins) == pins


def test_piece_of_one_block_strap_counts_only_on_database_pin_metal():
    nets, pins = die()
    stub = ("a", "VDD", (4856, 4500, 5144, 4770))                  # same instance and strap as the contacted rect a
    pins = pins + [stub]
    bad = C.check(nets, pins)
    assert bad == [stub]
    frame = {"a": ("m", lambda r: r)}
    assert C.joined(pins, bad, {"m": {"VDD": [[4856, 500, 5144, 6000]]}}, frame) == [stub]
    assert C.joined(pins, bad, {"m": {"VDD": [[4856, 4400, 5144, 4800]]}}, frame) == []       # no contacted piece on it
    assert C.joined(pins, bad, {}, frame) == []


def test_jog_reaches_the_nearest_same_net_row_and_respects_blocks():
    rows = PG.m14_rows(100000, PG.DEFAULTS["w12"])
    pin = (1000, 12000, 1288, 14260)                      # 2.26 um: no VDD row (2160 + 8640 k) inside
    assert not PG.contacts13(pin, "VDD", 0, 50000, rows)[0]
    x, yp, yr = PG.jog13(pin, "VDD", rows)
    assert x == 1144 and 12100 <= yp <= 14160 and yr in (10800, 19440) and yr == 10800
    assert PG.jog13(pin, "VDD", rows, blocked_y=[(11000, 11200)])[2] == 10800      # M8 / M9 metal does not block M11
    assert PG.jog13(pin, "VDD", rows, upper_y=[(11000, 11200)])[2] == 19440
    assert PG.jog13(pin, "VDD", rows, blocked_y=[(12000, 14260)]) is None
    assert PG.jog13(pin, "VDD", rows, metal=[(0, 0, 5000, 60000)]) is None


def enc_die(pin_half, m8_half, up=20, top=None):
    """stack at x=5000 whose VIA78 has M7-side metal half 16 x 27 and M8-side half 27 x 20; the pin and the M8 pad vary"""
    net = C.Net()
    for y in (2160,):
        net.box(12, 0, y - 540, 100000, y + 540)
        net.via("VIAM12_M13", 50000, y)
    x, y = 5000, 2160
    for lay in (8, 9, 10, 11):
        net.box(lay, x - m8_half, y - 100, x + m8_half, y + 100)
    net.via("VIA78", x, y, {7: (16, 27), 8: (27, 20)})
    for v in ("VIA89", "VIAM9_M10"):
        net.via(v, x, y, {8: (up, 20), 9: (up, 20), 10: (up, 20)})
    net.via("VIAM10_M11", x, y)
    net.via("VIAM11_M12", x, y, top)
    return {"VDD": net}, [("a", "VDD", (x - pin_half, 1000, x + pin_half, 4000))]


def test_via_metal_must_be_enclosed_by_the_pin_and_by_the_die_pad():
    nets, pins = enc_die(16, 144)
    assert C.check(nets, pins) == []                 # M7 metal 32 nm wide holds the 32 nm via metal
    nets, pins = enc_die(15, 144)
    assert C.check(nets, pins) == pins               # 30 nm pin: the point is inside it, the via metal is not
    nets, pins = enc_die(144, 26)
    assert C.check(nets, pins) == pins               # M8 pad narrower than the M8 metal of the via that lands on it
    nets, pins = enc_die(144, 27, up=28)
    assert C.check(nets, pins) == pins               # the next layer's landing metal does not fit
    nets, pins = enc_die(144, 144, top={11: (150, 20)})
    assert C.check(nets, pins) == pins               # the M11 metal of the via that leaves to M12 does not fit its pad
    nets, pins = enc_die(144, 27)
    assert C.check(nets, pins) == []


def test_via_without_recorded_metal_keeps_the_point_rule():
    nets, pins = die()
    assert C.check(nets, pins) == []
