"""KV-HUBC / COORD 12-19: the KV hub types adopt the KV-PIN-TALL rule (landing_contract.pin_tall) in the plan of record file plan_c.json, so an edge clock pin
(0.768 um die-spine tap) is no longer judged at 0.432 um beside a scalar one 0.576 um away (measured 12-19: hub_Wi 16 and hub_C 16 same-layer M7 pairs).
The rule moves pins: every routed or signed block of these types needs a rebuild to adopt it; the plan owner decides.
Scope: this file only.  The live kits are built from DERIVED plans (hub_C d933236c, hub_Wi 73c3286d, private copies): they change only when regenerated from
a plan that carries the key (KV-HUBC's private copies already do).
    python3 -m pytest -q tools/die_plan/test_plan_c_pin_tall.py"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import landing_contract as LC  # noqa: E402
import schema as S  # noqa: E402

PLAN = HERE.parent.parent / "physical" / "die_plan" / "qwen_kvsys" / "plan_of_record" / "plan_c.json"
HUBS = ("kv3_hub_C", "kv3_hub_Ei", "kv3_hub_Wi", "kv3_hub_Wo")


def test_the_four_kv_hub_types_set_the_rule_and_no_other_type_does():
    d = json.loads(PLAN.read_text())
    assert d["partition_types"]["kv3_hub_C"]["pin_tall_rule"] is True
    assert sorted(t for t, v in d["partition_types"].items() if v.get("pin_tall_rule")) == sorted(HUBS)
    assert not (d.get("die") or {}).get("pin_tall_rule")           # opt-in per type, not die-wide: no other type moves a pin


def test_the_plan_loads_and_the_landing_contract_reads_the_rule():
    d = json.loads(PLAN.read_text())
    P = S.Plan(S.load(str(PLAN)), PLAN)
    for t in HUBS:
        assert LC.pin_tall(P, d["partition_types"][t]) is True, t
    other = next(t for t in d["partition_types"] if t not in HUBS)
    assert LC.pin_tall(P, d["partition_types"][other]) is False, other
