"""KV3-PV-V4N-M9 (OWNER 12-06 "1 yes, 2 C"; failfast_rules.py CONG_FIX["OVER-MACRO"]): kv3_pv_v4n's GRT overflow is the
measured OVER-MACRO congestion class (hard-macro pair blocks M1-M5, the free layers over the macro starve: see
physical/common_flow/failfast_rules.py CONG_STARVED_FREE comment "pv pair: M6-M8"). The owner-approved fix is a type-scoped
M9 grant (die reservation first), already implemented end to end in m8_grant.py / rows_kv_m9_grant.py and already measured to
clear this exact class ("pv x3y+M9 0"). This test proves the checked-in qwen_kvsys plan now grants M9 to exactly kv3_pv_v4n
(via the OWNER 12-06 provisional-guide path: m9_provisional_guide.py, used because the die has no routed clock yet in this
frame) and that the grant actually resolves (m8_grant.check_m9_clock passes) without widening to any other type.

    python3 -m pytest -q tools/die_plan/test_kv3_pv_v4n_m9_grant.py
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m8_grant as M  # noqa: E402
import rows_kv_m9_grant as G  # noqa: E402
import schema as S  # noqa: E402

PLAN_DIR = HERE.parent.parent / "physical" / "die_plan" / "qwen_kvsys" / "plan_of_record"
PLAN_PATH = PLAN_DIR / "plan_c.json"
GUIDE_NAME = "m9_PROVISIONAL_kv3_pv_v4n.guide"
GRANTED_TYPE = "kv3_pv_v4n"
# representative types that must stay ungranted: an unrelated KV family (kv3_hg) and a pv sibling the row did not name
UNGRANTED_TYPES = ("kv3_hg", "kv3_pv_v4")


def _raw():
    return json.loads(PLAN_PATH.read_text())


def test_before_fix_the_gap_reproduces():
    """Reproduces the bug: with layer_budget.type_m9_grant absent (today's state before this row), m8_grant refuses M9 to
    every type -- OT_GEN_M9_GRANT=1 alone is a no-op, matching kit_wave.cong_fix_apply's own comment that the env change
    "would end the relaunch at gen" without a die plan carrying the reservation."""
    raw = _raw()
    raw["die"]["layer_budget"].pop("type_m9_grant", None)
    P = S.Plan(raw, str(PLAN_PATH))
    assert M.kit_grant(P, GRANTED_TYPE, layer="M9") is None


def test_plan_grants_exactly_kv3_pv_v4n_on_m9():
    """The checked-in plan's type_m9_grant is the narrow list form (this type only), never a blanket True, and it names the
    provisional guide this row wrote (OWNER 12-06: a block may claim the die's spare M9 once the die's own PG/clock/reset
    reservation is recorded first; the provisional path stands in for a routed die clock in this frame)."""
    cfg = _raw()["die"]["layer_budget"]["type_m9_grant"]
    assert cfg["enable"] is True
    assert cfg["types"] == [GRANTED_TYPE], "must be the narrow per-type list, not a blanket grant"
    assert cfg["guide"] == GUIDE_NAME
    assert "PROVISIONAL" in cfg["note"] and "OWNER 12-06" in cfg["note"]


def test_provisional_guide_file_matches_the_plan_it_was_cut_from():
    guide = PLAN_DIR / GUIDE_NAME
    record = json.loads((PLAN_DIR / (GUIDE_NAME + ".json")).read_text())
    assert guide.is_file() and record["provisional"] is True
    assert record["guide_sha256"] == hashlib.sha256(guide.read_bytes()).hexdigest()
    assert record["types"] == [f"^{GRANTED_TYPE}$"]
    assert record["taps_unvalidated"] == {}, "every tap of the granted type must solve cleanly, not fall back unvalidated"
    assert record["reservation"]["clock"].startswith("PROVISIONAL")
    assert record["reservation"]["reset"]["state"] == "PROVISIONAL", "the reset reservation must be modelled, not silently dropped"
    assert record["lock"]["state"].startswith("PENDING"), "a provisional guide is never a die sign-off input until locked against the real clock route"


def test_grant_resolves_for_kv3_pv_v4n_and_only_kv3_pv_v4n():
    """End-to-end: m8_grant.kit_grant (the same call gen_phys makes under OT_GEN_M9_GRANT=1) must succeed for the granted
    type with real spare M9 tracks left after the die's PG/clock/reset reservation, and must return None (no M9 use) for
    every other type -- proving this is a type-scoped fix, not a die-wide M9 opening."""
    P = S.Plan(_raw(), str(PLAN_PATH))
    g = M.kit_grant(P, GRANTED_TYPE, layer="M9")
    assert g is not None, "check_m9_clock should not refuse: the guide carries a clock segment and the type's own M9 clock taps are covered"
    assert g["type_tracks"] > 0, "the grant must leave real M9 capacity for the type, not an empty grant"
    assert g["die_route_tracks"] > 0 and g["pg_tracks"] > 0, "the die's own PG + clock/reset reservation must be nonzero (OWNER 12-06: reservation first)"
    for tn in UNGRANTED_TYPES:
        assert M.kit_grant(P, tn, layer="M9") is None, f"{tn} must stay ungranted: this is a single-type fix"


def test_row_is_reproducible_from_the_pre_grant_plan():
    """rows_kv_m9_grant.apply() on the plan with the grant stripped reproduces the same scoped addition (the row is the
    one true mechanism; this plan's layer_budget was not hand-edited to something the tool itself would not produce)."""
    raw = _raw()
    raw["die"]["layer_budget"].pop("type_m9_grant", None)
    rep = G.apply(raw, [rf"^{GRANTED_TYPE}$"], GUIDE_NAME)
    assert rep == {"added": [GRANTED_TYPE], "types": 1, "guide": GUIDE_NAME}
    assert raw["die"]["layer_budget"]["type_m9_grant"]["types"] == [GRANTED_TYPE]
