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


def enc_die(pin_half, m8_half, up=20, top=None, pin=None, pad_y=100):
    """stack at x=5000 whose VIA78 has M7-side metal half 16 x 27 and M8-side half 27 x 20; the pin and the M8 pad vary"""
    net = C.Net()
    for y in (2160,):
        net.box(12, 0, y - 540, 100000, y + 540)
        net.via("VIAM12_M13", 50000, y)
    x, y = 5000, 2160
    for lay in (8, 9, 10, 11):
        net.box(lay, x - m8_half, y - pad_y, x + m8_half, y + pad_y)
    net.via("VIA78", x, y, {7: (16, 27), 8: (27, 20)})
    for v in ("VIA89", "VIAM9_M10"):
        net.via(v, x, y, {8: (up, 20), 9: (up, 20), 10: (up, 20)})
    net.via("VIAM10_M11", x, y)
    net.via("VIAM11_M12", x, y, top)
    return {"VDD": net}, [("a", "VDD", pin or (x - pin_half, 1000, x + pin_half, 4000))]


def test_a_via_pad_that_overhangs_the_wire_is_still_connected():
    """connectivity, not legality (COORD ruling): the real kit has a 180 x 220 nm VIAM11_M12 pad on a 288 x 200 nm M11 box; the overhang is the DRC's"""
    nets, pins = enc_die(144, 144, top={11: (90, 110)})
    assert C.check(nets, pins) == []
    nets, pins = enc_die(15, 144)                    # a 30 nm pin under the 32 nm M7 via metal
    assert C.check(nets, pins) == []
    nets, pins = enc_die(144, 26)                    # M8 box narrower than the via's M8 metal
    assert C.check(nets, pins) == []
    nets, pins = enc_die(144, 144, top={11: (150, 20)})
    assert C.check(nets, pins) == []


def test_via_without_recorded_metal_keeps_the_point_rule():
    nets, pins = die()
    assert C.check(nets, pins) == []


def one_layer_net(box8, via_x=5000, other=None, nx=5000, ny=2160):
    """VIA78 at via_x on a 144 nm wide pin; the M8 shape(s) in box8 (same net), the rest of the stack centred on x=5000"""
    net = C.Net()
    net.box(12, 0, 1620, 100000, 2700)
    net.via("VIAM12_M13", 50000, 2160)
    for bx in box8:
        net.box(8, *bx)
    for lay in (9, 10, 11):
        net.box(lay, nx - 144, ny - 100, nx + 144, ny + 100)
    net.via("VIA78", via_x, 2160, {7: (16, 27), 8: (100, 20)})
    for v in ("VIA89", "VIAM9_M10"):
        net.via(v, nx, ny, {8: (20, 20), 9: (20, 20), 10: (20, 20)})
    net.via("VIAM10_M11", nx, ny)
    net.via("VIAM11_M12", nx, ny)
    nets = {"VDD": net}
    if other:
        o = nets["VSS"] = C.Net()
        for bx in other:
            o.box(8, *bx)
    return nets, [("a", "VDD", (via_x - 144, 1000, via_x + 144, 4000))]


def test_connected_when_the_cut_is_in_the_metal_and_the_pad_overlaps():
    nets, pins = one_layer_net([(4856, 2060, 5144, 2260)])
    assert C.check(nets, pins) == []


def test_a_cut_outside_the_metal_is_not_connected_even_when_the_pad_overlaps_it():
    nets, pins = one_layer_net([(5050, 2060, 5300, 2260)], nx=5150)          # pad 4900..5100 overlaps 5050..5100, the cut at 5000 is outside
    assert C.check(nets, pins) == pins


def test_a_pad_that_only_touches_at_an_edge_or_a_corner_is_not_connected():
    nets, pins = one_layer_net([(5100, 2060, 5300, 2260)], nx=5200)          # edge contact: pad right edge 5100
    assert C.check(nets, pins) == pins
    nets, pins = one_layer_net([(5100, 2180, 5300, 2400)], nx=5200, ny=2300)          # corner contact: the pad's corner (5100, 2180)
    assert C.check(nets, pins) == pins


def test_another_nets_metal_never_connects():
    nets, pins = one_layer_net([], other=[(4856, 2060, 5144, 2260)])
    assert C.check(nets, pins) == pins


def test_abutting_same_net_rectangles_are_one_metal_through_the_pad():
    """the cut is in rectangle A; the next via sits only in B, which abuts A and is overlapped by the pad: the pad joins them"""
    net = C.Net()
    net.box(12, 0, 1620, 100000, 2700)
    net.via("VIAM12_M13", 50000, 2160)
    net.box(8, 4900, 2060, 5000, 2260)                              # A: holds the VIA78 cut at 4950
    net.box(8, 5000, 2060, 5100, 2260)                              # B: abuts A, the VIA89 sits here
    for lay in (9, 10, 11):
        net.box(lay, 5000, 2060, 5100, 2260)
    net.via("VIA78", 4950, 2160, {7: (16, 27), 8: (100, 20)})
    net.via("VIA89", 5050, 2160, {8: (20, 20), 9: (20, 20)})
    net.via("VIAM9_M10", 5050, 2160)
    net.via("VIAM10_M11", 5050, 2160)
    net.via("VIAM11_M12", 5050, 2160)
    assert C.check({"VDD": net}, [("a", "VDD", (4800, 1000, 5100, 4000))]) == []
    net.boxes[8, 5000 // C.BIN] = [r for r in net.boxes[8, 5000 // C.BIN] if r[0] != 5000]    # without B nothing is left to carry the via
    assert C.check({"VDD": net}, [("a", "VDD", (4800, 1000, 5100, 4000))]) != []


# ---------------------------------------------------------------- the 94 minutes: set(bad) per pin
def old_joined(pins, bad, block_pins, frame):
    """the code of main before this change (oracle)"""
    import collections
    ok = [p for p in pins if p not in set(bad)]
    by = collections.defaultdict(list)
    for lab, n, r in ok:
        by[lab, n].append(r)
    out = []
    for lab, n, r in bad:
        master, fn = frame.get(lab, (None, None))
        for b in (block_pins.get(master) or {}).get(n, ()):
            def inside(q, b=b, fn=fn):
                q = fn(q)
                return b[0] <= q[0] and b[1] <= q[1] and q[2] <= b[2] and q[3] <= b[3]
            if inside(r) and any(inside(q) for q in by[lab, n]):
                out.append((lab, n, r))
                break
    return out


def old_classify(nets, pins, block_pins, frame, cut):
    bad = C.check(nets, pins)
    via_block = old_joined(pins, bad, block_pins, frame)
    via_block = [p for p in via_block if p not in cut]
    bad = [p for p in bad if p not in set(via_block)]
    return bad, via_block


def test_classify_equals_the_old_code_on_random_cases():
    import random
    for seed in range(300):
        rnd = random.Random(seed)
        nets, _ = die()
        pins = []
        for i in range(rnd.randint(1, 14)):
            x = rnd.choice((5000, 9000, 20000))
            y0 = rnd.choice((1000, 4300, 5800))
            pins.append((rnd.choice("ab"), rnd.choice(("VDD", "VDD", "VSS")), (x - 144 + rnd.randint(0, 3), y0, x + 144, y0 + rnd.choice((200, 3000)))))
        pins = list(dict.fromkeys(pins))
        blocks = {"m": {"VDD": [[rnd.randint(4700, 5000), rnd.randint(0, 5800), rnd.randint(5100, 9500), rnd.randint(4000, 7000)] for _ in range(rnd.randint(0, 3))]}}
        frame = {"a": ("m", lambda r: r), "b": ("m", lambda r: r)}
        cut = rnd.sample(pins, rnd.randint(0, min(2, len(pins))))
        assert C.classify(nets, pins, blocks, frame, cut) == old_classify(nets, pins, blocks, frame, cut), seed
    assert C.classify(nets, pins, blocks, frame, cut)[0] is not None


def count_set_elements(monkeypatch):
    """the module's `set(...)` counts the elements it is asked to hash (a CPython tuple caches its hash from 3.14 on, so counting __hash__ calls measures nothing there)"""
    built = []

    def counting_set(*a):
        s = set(*a)
        built.append(len(s))
        return s
    monkeypatch.setattr(C, "set", counting_set, raising=False)
    return built


def test_membership_sets_are_built_once_not_per_pin(monkeypatch):
    """n pins, every one unconnected (its net is absent): the elements put into sets are a small multiple of n; building set(bad) per pin is n * n"""
    n = 1500
    pins = [("i%d" % i, "VDD", (i, 0, i + 10, 10)) for i in range(n)]
    built = count_set_elements(monkeypatch)
    bad, via_block = C.classify({}, pins, {}, {}, [pins[0]])
    assert len(bad) == n and via_block == []
    assert sum(built) <= 4 * n, (len(built), sum(built))
    built.clear()
    C.joined(pins, pins, {}, {})
    assert sum(built) <= 2 * n and len(built) <= 2


def test_the_counter_sees_a_per_element_rebuild(monkeypatch):
    """the instrument works: the old per-pin form, written with the module's set, costs n * n"""
    n = 300
    pins = [("i%d" % i, "VDD", (i, 0, i + 10, 10)) for i in range(n)]
    built = count_set_elements(monkeypatch)
    [p for p in pins if p not in C.set(pins)]
    assert sum(built) == n * n


def test_excusing_pins_is_linear_too(monkeypatch):
    """n instances, each with a contacted piece, one stub on the same block database rectangle (excused) and one stub outside it (still bad): via_block and bad both have n entries"""
    n = 1200
    nets, _ = die()
    pins, frame = [], {}
    for i in range(n):
        lab = "i%d" % i
        frame[lab] = ("m", lambda r: r)
        pins += [(lab, "VDD", (4856, 1000, 5144, 4000)), (lab, "VDD", (4856, 4500, 5144, 4770)), (lab, "VDD", (4856, 6500, 5144, 6700))]
    built = count_set_elements(monkeypatch)
    bad, via_block = C.classify(nets, pins, {"m": {"VDD": [[4856, 500, 5144, 6000]]}}, frame, [])
    assert len(via_block) == n and len(bad) == n and {p[2][1] for p in bad} == {6500} and {p[2][1] for p in via_block} == {4500}
    assert sum(built) <= 4 * len(pins), (len(built), sum(built))


def test_an_injected_disconnect_is_never_excused_by_a_block_pin_rectangle():
    """the negative control: a pin in `cut` that a database pin rectangle would excuse stays in bad; the same pin not in cut is excused"""
    nets, pins = die()
    stub = ("a", "VDD", (4856, 4500, 5144, 4770))
    pins = pins + [stub]
    blocks, frame = {"m": {"VDD": [[4856, 500, 5144, 6000]]}}, {"a": ("m", lambda r: r), "b": ("m", lambda r: r)}
    assert C.classify(nets, pins, blocks, frame, []) == ([], [stub])
    assert C.classify(nets, pins, blocks, frame, [stub]) == ([stub], [])


def test_a_second_same_net_rectangle_the_pad_only_touches_does_not_carry_the_connection():
    """the cut is in A, the pad (4850..5050) reaches B only at its edge x = 5050: B is not joined, the via above it is unreachable"""
    net = C.Net()
    net.box(12, 0, 1620, 100000, 2700)
    net.via("VIAM12_M13", 50000, 2160)
    net.box(8, 4900, 2060, 5000, 2260)
    net.box(8, 5050, 2060, 5150, 2260)
    for lay in (9, 10, 11):
        net.box(lay, 5050, 2060, 5150, 2260)
    net.via("VIA78", 4950, 2160, {7: (16, 27), 8: (100, 20)})
    for v in ("VIA89", "VIAM9_M10", "VIAM10_M11", "VIAM11_M12"):
        net.via(v, 5100, 2160)
    pins = [("a", "VDD", (4800, 1000, 5000, 4000))]
    assert C.check({"VDD": net}, pins) == pins
    net.enc[7, 4950, 2160] = {7: (16, 27), 8: (101, 20)}             # one nm more: the pad now overlaps B
    assert C.check({"VDD": net}, pins) == []


def test_the_first_failing_step_of_the_furthest_walk_is_named():
    nets, pins = one_layer_net([(5050, 2060, 5300, 2260)], nx=5150)
    assert C.walk(nets["VDD"], pins[0][2]) == (False, "VIA78 (5000, 2160): cut not in this net's M8 metal (or its pad overlaps none)")
    nets, pins = enc_die(144, 144)
    nets["VDD"].top.clear()                                       # no M12-M13 via: the stripe is not fed
    ok, why = C.walk(nets["VDD"], pins[0][2])
    assert not ok and why.startswith("VIAM11_M12 (5000, 2160)")
    ok, why = C.walk(nets["VDD"], (0, 0, 10, 10))
    assert not ok and why.startswith("VIA78: no via")


def test_a_pad_overlapping_the_other_rectangle_in_x_only_or_in_y_only_does_not_join_it():
    """PR-REVIEW-4 #995: the pad must overlap with positive area in BOTH axes.  A holds the cut (and the pad overlaps it); B, which carries the rest of the
    stack, is separate metal that the pad (x 4900..5100, y 2140..2180) overlaps in x only, or in y only"""
    a = (4950, 2150, 5050, 2170)
    nets, pins = one_layer_net([a, (5060, 2300, 5300, 2400)], nx=5200, ny=2350)          # x overlap 5060..5100, y gap 2180..2300
    assert C.check(nets, pins) == pins
    nets, pins = one_layer_net([a, (5200, 2140, 5400, 2180)], nx=5300, ny=2160)          # y overlap, x gap 5100..5200
    assert C.check(nets, pins) == pins
    nets, pins = one_layer_net([a, (5060, 2100, 5300, 2200)], nx=5200, ny=2150)          # overlap in both axes: connected
    assert C.check(nets, pins) == []
