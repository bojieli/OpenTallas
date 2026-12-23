"""START real cells on bay maps (HEAD-START-SOLVE): the flop bodies stay, a stage of >= 3 flops gets one more bay for its clock cells."""
import types

import pytest

import start_cell_geom as G
import start_tree_resolve as R


@pytest.fixture(autouse=True)
def real_cells():
    old = G.model()
    G.set_model("real")
    yield
    G.set_model(old)


class Bays:
    """bays every 2 um along y = 0 (nm); nearest() offers them in order of distance to the target"""
    def __init__(self, n=8, body=(1620, 270)):
        self.body, self.xs = body, [100000 + 2000 * i for i in range(n)]

    def nearest(self, x, y, accept=None, max_um=60):
        for cx in sorted((v for v in self.xs if abs(v - x) <= max_um * 1000), key=lambda v: abs(v - x)):
            if accept(cx, 0):
                return (cx, 0)
        return None


def placer(bays, columns=None):
    return R.Placer([("grid", "T", (0, -50, 5000, 50))], bays={"T": bays}, to_type=lambda n, xy: xy,
                    to_die=lambda n, xy: xy, columns=columns)


def test_flops_stay_in_the_bay_bodies_and_a_three_flop_stage_gets_a_clock_bay():
    site = placer(Bays()).place((100.0, 0.0), 3)
    r, flops, ty = site                                          # still unpacks as before
    assert ty == "T" and len(flops) == 3 and all(abs((f[2] - f[0]) - 1.62) < 1e-6 for f in flops)
    c = site.clock
    assert c is not None and abs((c[2] - c[0]) - 1.62) < 1e-6
    assert all(not R.Placer.hit_local(c, [f]) for f in flops)    # not one of the flop bays


def test_small_stages_and_the_legacy_model_have_no_clock_bay():
    assert placer(Bays()).place((100.0, 0.0), 2).clock is None
    G.set_model("legacy")
    assert placer(Bays()).place((100.0, 0.0), 3).clock is None


def test_bay_narrower_than_the_real_flop_pitch_is_refused():
    with pytest.raises(R.ResolveError, match="narrower than the real START flop pitch 1296 nm"):
        placer(Bays(body=(1080, 270))).place((100.0, 0.0), 1)


def test_no_free_bay_for_the_clock_cells_means_no_site():
    assert placer(Bays(n=3)).place((100.0, 0.0), 3) is None     # three flop bays, none left: the stage does not place
    G.set_model("legacy")
    assert placer(Bays(n=3)).place((100.0, 0.0), 3) is not None


def test_clock_bay_needs_the_halo_clear_column_too():
    cols = {"T": lambda x, y: x != 106000}                       # the only bay left is not openable
    assert placer(Bays(n=4), columns=cols).place((100.0, 0.0), 3) is None
    assert placer(Bays(n=4), columns={"T": lambda x, y: True}).place((100.0, 0.0), 3) is not None


def test_clock_bay_search_respects_what_is_taken():
    pl = placer(Bays(n=4))
    site = pl.place((100.0, 0.0), 3)
    for f in site[1] + [site.clock]:
        pl.take(f)
    assert pl.clock_bay((100.0, 0.0)) is None                    # every bay is held


def fake_tree(stages):
    N = {}
    for i, (flops, bay) in enumerate(stages):
        fl = [[100.0 + 2 * (i * 4 + k), 0.0, 101.62 + 2 * (i * 4 + k), 0.27] for k in range(flops)]
        N[i] = types.SimpleNamespace(id=f"s{i}", flops=flops, rect=list(fl[0]), sites=dict(flops=fl, bay_type=bay, clock_bay=None))
    return types.SimpleNamespace(N=N, order=lambda: list(N))


def test_seat_clock_bays_only_for_bay_stages_of_three_or_more_flops():
    tree = fake_tree([(3, "T"), (2, "T"), (3, None), (8, "T")])
    log = []
    R.seat_clock_bays(tree, lambda: placer(Bays(n=40)), log)
    got = {n.id: n.sites["clock_bay"] is not None for n in tree.N.values()}
    assert got == {"s0": True, "s1": False, "s2": False, "s3": True}
    assert log[0]["clock_bays"] == 2 and log[0]["clock_bay_missing"] == 0
    allf = [f for n in tree.N.values() for f in n.sites["flops"]]
    for n in tree.N.values():
        c = n.sites["clock_bay"]
        assert c is None or not any(R.Placer.hit_local(c, [f]) for f in allf)       # a clock bay is never a flop bay of any stage


def test_seat_clock_bays_fails_when_a_stage_has_no_bay():
    tree = fake_tree([(3, "T")])
    with pytest.raises(R.ResolveError, match="no free halo-clear bay"):
        R.seat_clock_bays(tree, lambda: placer(Bays(n=0)), [])


def test_clock_bay_reach_is_a_parameter():
    tree = fake_tree([(3, "T")])
    far = Bays(n=0)
    far.xs = [100000 + 100000]                                   # one free bay, 100 um away from the stage
    with pytest.raises(R.ResolveError, match="within 60 um"):
        R.seat_clock_bays(tree, lambda: placer(far), [])
    log = []
    R.seat_clock_bays(tree, lambda: placer(far), log, max_um=150)
    assert log[0]["clock_bays"] == 1 and log[0]["clock_bay_max_um"] > 90


def test_clock_bay_is_searched_around_the_flop_bays_not_the_target():
    bays = Bays(n=3)
    bays.xs = [100000, 102000, 104000, 170000]                   # three flop bays near 100 um, one more bay 68 um beyond them
    assert placer(bays).place((125.0, 0.0), 3) is None           # target 125 um is 45 um from that bay, the flops' centroid is not
    bays.xs = [100000, 102000, 104000, 150000]                   # 48 um from the centroid: found
    assert placer(bays).place((125.0, 0.0), 3).clock is not None


def test_default_clock_bay_reach_is_60_um():
    import argparse
    assert R.clock_reach(argparse.Namespace()) == 60.0 and R.clock_reach(argparse.Namespace(clock_bay_reach=None)) == 60.0
    assert R.clock_reach(argparse.Namespace(clock_bay_reach=90)) == 90.0
    tree = fake_tree([(3, "T")])
    far = Bays(n=0)
    far.xs = [100000 + 100000]                                   # one free bay 100 um away: the default reach refuses it
    with pytest.raises(R.ResolveError, match="within 60 um"):
        R.seat_clock_bays(tree, lambda: placer(far), [])


def test_a_seated_clock_bay_is_held_against_the_next_stage():
    tree = fake_tree([(3, "T"), (3, "T")])
    for n in tree.N.values():                                    # both stages at the same spot: they compete for one extra bay
        n.rect = [100.0, 0.0, 101.62, 0.27]
    bays = Bays(n=0)
    bays.xs = [150000]                                           # one free bay for two stages
    with pytest.raises(R.ResolveError, match="1 stages"):
        R.seat_clock_bays(tree, lambda: placer(bays), [])
    assert sum(1 for n in tree.N.values() if n.sites["clock_bay"]) == 1
