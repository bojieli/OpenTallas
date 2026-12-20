"""DIE-PADS-UNCHECKED 12-16 (issue #115): odb_short_scan wrote an all-zero die_pads record whenever a block yielded no pad site, and that
record was byte-indistinguishable from a real clean scan to any reader looking at pg_hits -- "nothing to check" read as "nothing wrong".

This is the acceptance test for a count-integrity fix: ot_s81sl_leaf__t15 carries LEAF-PAD-HITS-CAUSE-OPEN against its counted database and
its rebuild arm RESERVES DIE BAYS to clear the hits, which changes what die_pads_of() returns -- exactly the condition under which a disarmed
scan reports pg_hits 0 and looks like success.  Calibration from the counted database's own scan (EXTRACTED,
S81-PAD-RESCAN/rescan/ot_s81sl_leaf__t15/short_scan.json): pg_pads 93342, tap_pads 93, shapes_checked 47967, pg_hits 394, tap_hits 23.

    python3 -m pytest -q tools/die_plan/test_die_pads_unchecked.py"""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[0] / "fleet"))
import odb_short_scan as OSS  # noqa: E402
import signoff as S  # noqa: E402

# the shape of a real, non-vacuous record (t15's counted database, scaled down only in the list fields)
REAL = dict(pg_pads=93342, tap_pads=93, shapes_checked=47967, pg_hits=0, tap_hits=0, own_net_excluded=0, first=[], checked=True)
PER_LAYER = {"M8": {"shapes": 47967}, "M9": {"shapes": 0}}


class Block:
    """the scanned block as die_pads_record() sees it: no layer metal, so shapes_checked comes out 0 unless pads say otherwise"""
    lay, special, owners = {}, set(), []

    def __init__(self, pads=None, unpadded=(), edge=()):
        if pads is not None:
            self.die_pads = pads
        self.die_pads_unpadded, self.die_pads_edge = list(unpadded), list(edge)


def record(**kw):
    """the die_pads record odb_short_scan actually writes -- the real function, not a re-implementation of it"""
    pads = kw.pop("pads", None)
    return dict(OSS.die_pads_record(Block(pads)), **kw)


# ----------------------------------------------------------------- the record says whether it looked

def test_a_record_with_no_pad_site_says_it_did_not_look():
    """The whole defect: zeros alone cannot tell 'no foreign metal' from 'no pad site examined'."""
    vacuous, real = record(pads=[]), record(pads=[(0, 0, 10, 10, "pg", None, None)])
    assert vacuous["pg_hits"] == real["pg_hits"] == 0                 # the field a reader looks at is identical...
    assert vacuous["checked"] is False and real["checked"] is True    # ...and only `checked` separates them
    assert vacuous["pg_pads"] == 0 and real["pg_pads"] == 1
    assert "reason" in vacuous and "reason" not in real               # a checked record carries no excuse


def test_the_scan_records_why_it_did_not_look():
    """pads None (collection never ran) and pads [] (block has no pad site) are different reasons; both come from the real function."""
    never_ran = OSS.die_pads_record(Block())                   # no die_pads attribute at all: OT_DIE_PADS was not 1
    no_sites = OSS.die_pads_record(Block([]))                  # collection ran, block has no pad site
    assert never_ran["checked"] is False and no_sites["checked"] is False
    assert "OT_DIE_PADS was not 1" in never_ran["reason"]
    assert "no die PG or tap pad site" in no_sites["reason"]
    assert never_ran["reason"] != no_sites["reason"]           # the two cases are distinguishable, not one generic excuse


def report(dp, per_layer=None):
    """an odb_short_scan JSON as signoff.short_scan_result() receives it: die_pads lives under stats there, not at top level"""
    return dict(scanner_version=S.SHORT_SCAN_SCANNER_VERSION, shorts=0, shapes=137103432, per_layer=per_layer if per_layer is not None else PER_LAYER,
                stats=dict(wired=132131, die_pads=dp))


# ----------------------------------------------------------------- the sign-off gate must not accept it

@pytest.fixture
def enforce_kit(tmp_path):
    (tmp_path / "config.mk").write_text("export MAX_ROUTING_LAYER = M9\n")      # die_pad_rule returns None below M8
    (tmp_path / "stack13_kit.json").write_text("{}")
    assert S.die_pad_rule(tmp_path) == "enforce"
    return tmp_path


def scan(dp, **kw):
    return dict(dict(verdict="PASS", die_pads=dp, tech_top=13, wire_layers={"M9": 3}, per_layer=PER_LAYER), **kw)


CHECK = {"verdict": "PASS", "max_routing_layer": "M9"}


def test_a_good_database_still_passes(enforce_kit):
    got = S.reservation_geometry(enforce_kit, dict(CHECK), scan(dict(REAL)))
    assert got["verdict"] == "PASS" and got["geometry"]["die_pads"]["shapes_checked"] == 47967


def test_an_unchecked_record_cannot_pass_the_enforce_gate(enforce_kit):
    dp = record(pads=None, reason="this block yielded no die PG or tap pad site: no pad site was examined")
    got = S.reservation_geometry(enforce_kit, dict(CHECK), scan(dp))
    assert got["verdict"] == "FAIL"
    assert "nothing to check" in got["reason"] or "examined no pad site" in got["reason"], got["reason"]


def test_checked_false_fails_even_with_pad_counts_present(enforce_kit):
    """A record that claims pads but says it did not look is still not a clean result: `checked` is decisive on its own."""
    dp = dict(REAL, checked=False, reason="die pad collection did not run (OT_DIE_PADS was not 1 when this block was scanned)")
    got = S.reservation_geometry(enforce_kit, dict(CHECK), scan(dp))
    assert got["verdict"] == "FAIL" and "examined no pad site" in got["reason"]


def test_zero_shapes_examined_against_upper_layer_metal_is_looking_nowhere(enforce_kit):
    """Pads found, but not one M8-M11 shape examined while the record's own per_layer census shows 47967 of them."""
    got = S.reservation_geometry(enforce_kit, dict(CHECK), scan(dict(REAL, shapes_checked=0)))
    assert got["verdict"] == "FAIL" and "looked nowhere" in got["reason"] and "47967" in got["reason"]


def test_a_database_with_no_upper_layer_metal_is_not_failed_for_checking_no_shapes(enforce_kit):
    """The one honest zero: nothing on M8-M11 means nothing can be inside a pad, so 0 shapes checked is not 'looked nowhere'."""
    got = S.reservation_geometry(enforce_kit, dict(CHECK), scan(dict(REAL, shapes_checked=0), per_layer={"M8": {"shapes": 0}}))
    assert got["verdict"] == "PASS", got.get("reason")


def test_an_old_record_missing_shapes_checked_is_not_newly_failed(enforce_kit):
    """6 records on the fleet (12-16) predate the shapes_checked field and have it ABSENT, not 0 -- e.g.
    slw_hc1__cl68f9248e__cle683a076, pg_pads 22796 / tap_pads 173 / shapes_checked absent.  They probably did look and simply did not
    count, so absent must not be read as zero.  They keep whatever verdict the pad counts give them."""
    old = {k: v for k, v in REAL.items() if k != "shapes_checked"}
    old.pop("checked")                                             # a pre-12-16 record has neither field
    assert "shapes_checked" not in old and "checked" not in old
    got = S.reservation_geometry(enforce_kit, dict(CHECK), scan(old))
    assert got["verdict"] == "PASS", got.get("reason")
    rec = S.short_scan_result(report(old), 0, die_pads_mode="enforce")
    assert rec["verdict"] == "PASS", rec.get("reason")


def test_real_hits_still_fail(enforce_kit):
    got = S.reservation_geometry(enforce_kit, dict(CHECK), scan(dict(REAL, pg_hits=394, tap_hits=23)))
    assert got["verdict"] == "FAIL" and "foreign signal metal" in got["reason"]


# ----------------------------------------------------------------- the record verdict (short_scan_result)

def test_an_unchecked_pad_record_cannot_produce_a_pass_record():
    """The record verdict is what a counting gate reads, so this is the one that decides a count."""
    got = S.short_scan_result(report(record(pads=None, reason="this block yielded no die PG or tap pad site")), 0, die_pads_mode="enforce")
    assert got["verdict"] == "FAIL" and "could not be judged" in got["reason"] or "examined no pad site" in got["reason"], got["reason"]

    got = S.short_scan_result(report(dict(REAL, checked=False, reason="OT_DIE_PADS was not 1")), 0, die_pads_mode="enforce")
    assert got["verdict"] == "FAIL" and "examined no pad site" in got["reason"], got["reason"]

    got = S.short_scan_result(report(dict(REAL, shapes_checked=0)), 0, die_pads_mode="enforce")
    assert got["verdict"] == "FAIL" and "looked nowhere" in got["reason"] and "47967" in got["reason"], got["reason"]


def test_a_real_clean_pad_record_still_passes():
    got = S.short_scan_result(report(dict(REAL)), 0, die_pads_mode="enforce")
    assert got["verdict"] == "PASS" and got["shorts"] == 0 and got["die_pads"]["shapes_checked"] == 47967


def test_a_bare_upper_stack_is_not_failed_for_examining_no_shape():
    got = S.short_scan_result(report(dict(REAL, shapes_checked=0), per_layer={"M8": {"shapes": 0}}), 0, die_pads_mode="enforce")
    assert got["verdict"] == "PASS", got.get("reason")


# ----------------------------------------------------------------- the gate inside the scanner itself

def test_the_scanners_own_gate_requires_that_it_looked():
    """die_pads_bad() is the single predicate main()'s --fail-exit uses: pg_hits == 0 is never enough on its own."""
    assert OSS.die_pads_bad(dict(REAL)) is None                                        # the only clean case
    assert OSS.die_pads_bad(None) is None                                              # no record at all is not a pad failure
    assert "examined no pad site" in OSS.die_pads_bad(record(pads=[]))                  # vacuous
    assert "examined no pad site" in OSS.die_pads_bad(dict(REAL, checked=False))        # claims pads, did not look
    assert "looked nowhere" in OSS.die_pads_bad(dict(REAL, shapes_checked=0))           # pads but no shape examined
    assert "nothing to check" in OSS.die_pads_bad(dict(REAL, pg_pads=0))
    assert "foreign signal metal" in OSS.die_pads_bad(dict(REAL, pg_hits=394))
    old = {k: v for k, v in REAL.items() if k not in ("shapes_checked", "checked")}      # pre-12-16 record: absent, not zero
    assert OSS.die_pads_bad(old) is None
