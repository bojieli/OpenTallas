"""P-DEATH-UNCLASSIFIED (FABLE-FLOW-2250 11-28): the 9 'DESIGN-FAIL, no cause line' deaths of 11-28 22:26-22:51, tails verbatim."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_deathclass as dc  # noqa: E402

OTRUN = """ot-run: epyc7          admits   917 GB (avail 970, reserve 0, fresh 0, peak 125.7, headroom 0, waiters 0/0 GB, oldest 0.0 h) load 20/96 running 14 disk 498 GB
ot-run: -> epyc7
ot-run: rt pinned for this unit: OT_TOOLSTALE_RT=/srv/opentallas-scratch2/claude/rt/122e9a702443 (current; TOOLSTALE reference for the whole run)
ot-heavy: admitted on loved-redfish as oth-ubuntu-2470548-1795933758 after 3 s
ot-run: RAN on epyc7 (unit oth-ubuntu-2470548-1795933758): exit 3
"""


def test_admission_bootstrap_failure_is_infra_with_its_cause():
    cls, cause = dc.classify(3, "", OTRUN + "ADMISSION_TOOLS FAIL: name 'HH' is not defined\n" + OTRUN, 12)
    assert cls == "INFRA-FAIL" and "name 'HH' is not defined" in cause


def test_kit_preflight_refusal_names_its_first_issue():
    tail = OTRUN + """KIT_PREFLIGHT ADVISORY no_bc_corner: config.mk CORNERS has no bc corner (unset)
KIT_PREFLIGHT FAIL issues 1
KIT_MACRO_GEOMETRY FINDINGS (advisory) macro_channels=FAIL clock_entry_clear=PASS
  - col_view_eol: staged macro LEFs carry 1182 M5 signal pins with OBS inside the line-end keep-out (limit 16)
KIT_PREFLIGHT ADVISORY macro_channels macro column 1: E vertical channel 8.532 um < 10.8
"""
    cls, cause = dc.classify(1, "", tail, 18)
    assert cls == "PREFLIGHT-FAIL" and cause.startswith("- col_view_eol:")


def test_design_fail_always_carries_a_cause_line():
    cls, cause = dc.classify(1, "", OTRUN + "STAGE X FAIL somewhere odd\n", 300)
    assert cls == "DESIGN-FAIL" and cause != "no cause line" and "FAIL" in cause
