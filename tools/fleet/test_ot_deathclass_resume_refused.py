import ot_deathclass as D

LOG = """KIT_PREFLIGHT SKIP macro_pin_grid place_macro by instance name: no plan contents (pass --plan or --plan-dir) to resolve macro masters
REVIEWED PLACE REFUSED: stock resume cannot reuse the reviewed detailed placement (inputs newer than synth: .rt_pin_run.json); physical runner not started
ot-run: RAN on epyc8 (unit oth-x): exit 3
"""


def test_reviewed_place_refusal_is_the_cause():
    cls, cause = D.classify(3, "--mem 48", LOG, 27)
    assert cls == "RESUME-REFUSED" and cause.startswith("REVIEWED PLACE REFUSED")


def test_missing_input_path_is_not_cut():
    p = "/srv/opentallas-scratch2/claude/HEAD-INT-R3/HEAD-TILE-R3/dieclock/" + "d" * 80 + "/eco_in.json"
    cls, cause = D.classify(78, "x", "NOT-RUN SETUP missing input " + p + "\n", 4)
    assert cls == "NOT-RUN" and p in cause
