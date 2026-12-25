"""ONE reader for the die a plan belongs to (seven private copies disagreed: plan_gate_pre.plan_die returned str(dict) for the
{name, label, outline_um, ...} form of plan['die'], halo_check.is_kv_plan compared str(dict), real_views accepted only a str).

die_of(plan, path=None, prefer="key") -> str | None
  the plan's own 'die': a non-empty str, or a dict with a non-empty str 'name'
  else the physical/die_plan/<die>/ component of path (prefer="path" asks for the path first)
  else None.  A 'die' that is present but is neither (empty string, dict without a non-empty name, any other type) is a ValueError:
  a malformed die must never read as 'no die' (that silently switched off every gate keyed on the die)."""
from pathlib import Path


def path_die(path):
    if path is None:
        return None
    parts = Path(str(path)).parts
    for i, x in enumerate(parts[:-1]):
        if x == "die_plan" and i + 2 < len(parts):
            return parts[i + 1]
    return None


def key_die(plan):
    if not isinstance(plan, dict) or "die" not in plan or plan["die"] is None:
        return None
    d = plan["die"]
    if isinstance(d, str) and d:
        return d
    if isinstance(d, dict) and isinstance(d.get("name"), str) and d["name"]:
        return d["name"]
    raise ValueError(f"plan 'die' is {d!r}: want a non-empty string or a dict with a non-empty 'name'")


def die_of(plan, path=None, prefer="key"):
    first, second = (lambda: path_die(path)), (lambda: key_die(plan))
    if prefer == "key":
        first, second = second, first
    return first() or second()
