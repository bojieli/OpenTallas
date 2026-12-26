"""One rule for a missing START root settle count (ot_dp_landing_root SETTLE = count_aligned.root_settle_cycles).

A bind that does not carry the value used to fall back silently to a constant: 64 in the landing generator, the bind
annotator and the stage emitter, 88 in the tree resolver.  On S81 the reset wavefront needs far more, so a constant
starts the die before its last partition has left reset.  For the dies in REQUIRED a missing value is an error that
says where the value is taken from; every other die keeps the constant of its tool.  The value itself always comes
from the plan / sidecar or from the option of the tool, never from here."""

REQUIRED = frozenset({"s81"})


class RootSettleMissing(ValueError):
    pass


def die_of(plan):
    """die name of a plan dict or of a schema.Plan-like object with .raw; None when it names none"""
    raw = plan if isinstance(plan, dict) else getattr(plan, "raw", None)
    die = raw.get("die") if isinstance(raw, dict) else None
    return die.get("name") if isinstance(die, dict) else None


def resolve(value, die, fallback, where):
    """the settle count in force; value None = the bind / the option gives none"""
    if value is not None:
        return int(value)
    if isinstance(die, str) and die.lower() in REQUIRED:
        raise RootSettleMissing(
            f"{where}: die {die} has no root_settle_cycles; refused, the constant {fallback} would start the die before its reset wavefront has "
            "arrived. Take the value from the plan's clock.landing_network.count_aligned_bind or its sidecar "
            "(rows_start_settle.py), or give --root-settle")
    return int(fallback)
