"""CFG7-CLOCK-OPEN 12-16 (issue #96): the POSITIVE macro-pin open check.

macro_pin_landing cannot see an open once the false rectangle has been deleted from the view -- macro_landings records a pin only
while its master still has suspect rectangles, and judge_landings needs the wire to touch one of them.  A kit routed against the
blanket and then regenerated with it removed therefore passes silently, which is the state the 105 held CFG7-CLOCK-OPEN databases
would have been relaunched into.  judge_contacts asks the opposite question and needs no suspect rectangle to answer it.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import odb_short_scan as O  # noqa: E402

REAL = ("M5", (15108, 30000, 15156, 30480))          # the signed child's genuine clk[0] stub
FALSE = ("M5", (4464, 29365, 15960, 30899))          # the blanket the abstract used to advertise as clk[0]
# where the router actually ended, from the pv4593e8e5 hold: die (529560, 885408) is macro-local (11052, 30036) nm -- inside the
# blanket and 4 um clear of the stub.  The blanket OVERLAPS the stub, so a wire box spanning all of it would touch the real pin
# too; only a real contact inside it, away from the stub, reproduces the defect.
CONTACT = ("M5", (11028, 30012, 11076, 30060))


def contact(hit=False, rects=(REAL,), inst="u_bound.u_u_s8", pin="clk[0]"):
    return dict(inst=inst, pin=pin, rects=list(rects), hit=hit)


def test_a_wire_that_reaches_the_pin_is_not_an_open():
    v = O.judge_contacts({"clk_tree": [contact(hit=True)]}, {"clk_tree"})
    assert v["open_no_contact"] == 0 and v["checked"] == 1 and v["rule"] == O.CONTACT_RULE


def test_a_routed_net_that_never_reaches_the_pin_is_an_open():
    v = O.judge_contacts({"clk_tree": [contact(hit=False)]}, {"clk_tree"})
    assert v["open_no_contact"] == 1 and v["checked"] == 1
    assert v["first"][0] == dict(inst="u_bound.u_u_s8", pin="clk[0]", net="clk_tree")


def test_an_unrouted_net_is_left_to_the_connectivity_checks():
    """same rule as judge_landings: no wire is not an open, it is an unrouted net"""
    v = O.judge_contacts({"clk_tree": [contact(hit=False)]}, set())
    assert v["open_no_contact"] == 0 and v["checked"] == 0


def test_it_reports_the_open_the_landing_check_cannot_see():
    """the regression this exists for: the view has been repaired, so there is no suspect rect at all.

    judge_landings has nothing to work with -- macro_landings would not even record the pin -- while the route still ends where the
    blanket used to be.  The positive check calls it, because the wire never reached the real stub."""
    # the landing check, given a repaired view: no suspects, so no landing record, so no verdict
    assert O.suspect_rects({"clk[0]": [("M5", 15.108, 30.0, 15.156, 30.48)]}, [], size=(30.24, 60.48)) == {}
    assert O.judge_landings({}, {"clk_tree": [CONTACT]})["open_on_suspect"] == 0
    # the positive check, same database: the wire is on the deleted blanket and not on the pin
    v = O.judge_contacts({"clk_tree": [contact(hit=False)]}, {"clk_tree"})
    assert v["open_no_contact"] == 1


def test_the_landing_check_still_fires_while_the_blanket_is_present():
    """the two checks are complementary, not a replacement: with the false rect still there, landing reports it"""
    sus = O.suspect_rects({"clk[0]": [("M5", 15.108, 30.0, 15.156, 30.48), ("M5", 4.464, 29.365, 15.96, 30.899)]},
                          [], size=(30.24, 60.48))
    assert sus["clk[0]"] == [("M5", 4.464, 29.365, 15.96, 30.899)]
    land = {"clk_tree": [("u_bound.u_u_s8", "clk[0]", [REAL], [FALSE])]}
    assert O.judge_landings(land, {"clk_tree": [CONTACT]})["open_on_suspect"] == 1
    assert O.judge_landings(land, {"clk_tree": [REAL]})["open_on_suspect"] == 0


def test_every_connected_pin_of_a_routed_net_is_counted():
    nets = {"clk_tree": [contact(hit=True), contact(hit=False, inst="u_bound.u_u_s9")],
            "d0": [contact(hit=True, pin="q6[0]", rects=[("M4", (100, 100, 148, 580))])]}
    v = O.judge_contacts(nets, {"clk_tree", "d0"})
    assert v["checked"] == 3 and v["open_no_contact"] == 1
    assert v["first"][0]["inst"] == "u_bound.u_u_s9"


def test_a_net_with_connections_but_no_wire_entry_is_skipped_not_failed():
    v = O.judge_contacts({"a": [contact(hit=False)], "b": [contact(hit=False)]}, {"b"})
    assert v["checked"] == 1 and v["open_no_contact"] == 1 and v["first"][0]["net"] == "b"
