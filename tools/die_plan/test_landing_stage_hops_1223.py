"""KV-WIDE 12-23 / COORD GO: consecutive stages of clock.landing_* chains stay within the 405 um landing reach.  io_ft (1.5 mm hops, the 35 TT-setup fails) is the red case;
frozen rows are report-only; a new or grown chain is an ERROR; a die with no frozen list is report-only."""
import types
import landing_contract as LC


def plan(hops, die="qwen_kvsys", tn="kv3_io_ft", chain="landing_reader_start"):
    xy, x = [[0, 10]], 0
    for h in hops:
        x += h
        xy.append([x, 10])
    P = types.SimpleNamespace()
    P.die = {"name": die}
    P.types = {tn: {"clock": {chain: {"branches": [{"stages": [{"xy_um": p, "name": "s%d" % i} for i, p in enumerate(xy)]}]}}}}
    P.clock = {}
    return P


PATH = "landing_reader_start/branches[0]"


def test_io_ft_style_1p5_mm_hops_are_an_error_with_type_chain_hop_and_length():
    r = LC.check_stage_hops(plan([150, 1527, 190]), frozen={})
    assert len(r["errors"]) == 1 and not r["warnings"]
    e = r["errors"][0]
    assert "kv3_io_ft" in e and PATH in e and "hop 1->2" in e and "1527 um" in e and "new or changed chain" in e
    f = r["findings"][0]
    assert (f["type"], f["chain"], f["hop"], f["length_um"], f["level"]) == ("kv3_io_ft", PATH, 1, 1527.0, "error")


def test_hops_within_405_pass_and_exactly_405_passes():
    assert LC.check_stage_hops(plan([400, 405, 12]), frozen={}) == dict(errors=[], warnings=[], findings=[])


def test_a_frozen_chain_is_report_only_until_it_grows():
    fr = {"kv3_io_ft": {PATH: 1527}}
    r = LC.check_stage_hops(plan([150, 1527]), frozen=fr)
    assert not r["errors"] and "report-only" in r["warnings"][0]
    r = LC.check_stage_hops(plan([150, 1560]), frozen=fr)
    assert r["errors"] and "grew from the frozen 1527" in r["errors"][0]
    r = LC.check_stage_hops(plan([150, 1527], chain="landing_writer_start"), frozen=fr)         # same type, another chain: new row
    assert r["errors"]


def test_a_die_with_no_frozen_list_is_report_only():
    r = LC.check_stage_hops(plan([1527], die="qwen_compute"))
    assert not r["errors"] and "no frozen list" in r["warnings"][0]


def test_the_real_frozen_list_covers_the_kv_sweep_and_flows_through_check():
    doc = LC._frozen_hops()
    assert doc["die"] == "qwen_kvsys" and sum(len(v) for v in doc["chains"].values()) == 2963 and len(doc["chains"]) == 51
    r = LC.check(plan([700], tn="kv3_new"))                       # check() itself carries the finding even with no landing_network
    assert r["errors"] and "kv3_new" in r["errors"][0]
    ty = sorted(doc["chains"])[0]
    chain = sorted(doc["chains"][ty])[0]
    assert "/" in chain or chain.startswith("landing_")


def test_only_landing_clock_keys_are_judged():
    P = plan([1527], chain="ring_wreg")
    assert LC.check_stage_hops(P, frozen={}) == dict(errors=[], warnings=[], findings=[])


def test_check_with_a_landing_network_also_carries_the_hop_errors_and_warnings():
    """the wiring into check(): a plan with a real landing_network (the start-tree test's plan) plus a chain over 405 um"""
    import test_landing_start_tree as ST
    base = LC.check(ST._plan())
    assert not any("stage hop" in e for e in base["errors"])
    P = ST._plan()
    P.die = {"name": "qwen_kvsys"}
    P.types["t_org"]["clock"]["landing_reader_start"] = {"branches": [{"stages": [{"xy_um": [0, 0]}, {"xy_um": [1527, 0]}]}]}
    r = LC.check(P)
    assert [e for e in r["errors"] if "t_org" in e and "stage hop 0->1" in e and "1527 um" in e]
    assert len(r["errors"]) == len(base["errors"]) + 1                       # nothing else changed
    LC.STAGE_HOP_FROZEN = {"die": "qwen_kvsys", "chains": {"t_org": {"landing_reader_start/branches[0]": 1527}}}
    try:
        r2 = LC.check(P)
    finally:
        LC.STAGE_HOP_FROZEN = None
    assert not any("stage hop" in e for e in r2["errors"]) and any("stage hop" in w and "report-only" in w for w in r2["warnings"])


def test_a_missing_frozen_list_is_an_error_for_kv_and_a_visible_warning_elsewhere():
    LC.STAGE_HOP_FROZEN = {"unreadable": "/x/landing_stage_hops_frozen.json"}
    try:
        r = LC.check_stage_hops(plan([100]))                                   # KV die, nothing over the limit: the missing list still shows
        assert r["errors"] and "missing or unreadable" in r["errors"][0]
        r = LC.check_stage_hops(plan([1527]))                                  # KV die with a long hop: error for the missing list AND for the hop (nothing is frozen)
        assert len(r["errors"]) == 2
        r = LC.check_stage_hops(plan([1527], die="qwen_compute"))
        assert not r["errors"] and any("missing or unreadable" in w for w in r["warnings"]) and any("report-only" in w for w in r["warnings"])
    finally:
        LC.STAGE_HOP_FROZEN = None


def test_an_unreadable_file_on_disk_takes_the_same_path(tmp_path, monkeypatch):
    monkeypatch.setattr(LC, "STAGE_HOP_FROZEN", None)
    monkeypatch.setattr(LC, "__file__", str(tmp_path / "landing_contract.py"))              # no list beside it
    r = LC.check_stage_hops(plan([100]))
    assert r["errors"] and "missing or unreadable" in r["errors"][0]
    LC.STAGE_HOP_FROZEN = None


def test_the_frozen_list_names_the_plans_it_was_built_from_and_takes_the_larger_hop():
    doc = LC._frozen_hops()
    assert [p["sha256"][:12] for p in doc["plans"]] == ["2abc80a58bb0", "2625e26cd6f8"]
    assert doc["chains"]["kv3_pv_v12"]["landing_raw_branches[49]"] == 845          # 791 in the v3 plan, 845 in the v1n plan: no ERROR for either
