"""TOOLFIX 12-23: every key gen_phys / landing_contract read off a clock dict is known to the schema (clock.tap_reserve_snap was read by
both but refused at G0, #879; clock.core_tap_direct was read off the die clock with no die-level key).

Scan (AST, per function): a clock dict is `X.get("clock")` / `X["clock"]` (also `... or {}` / `... if c else {}`), the attribute `.clock`,
a parameter named `clock`, or a name assigned from one of those (aliases, linear per function).  Every `.get("lit")`, `["lit"]` and
`"lit" in` on such a dict is a key.  A key must be in the schema's type-level clock properties or in its die-level clock properties
(the scan does not tell which of the two a given alias is, so it is looser than a per-level check; a key known to neither is a bug).
Limits: only literal keys; names reassigned from anything else un-alias."""
import ast
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import schema as S  # noqa: E402

TYPE_CLOCK = S.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]
DIE_CLOCK = S.SCHEMA["properties"]["clock"]["properties"]


def _is_clock_expr(e, aliases):
    if isinstance(e, ast.BoolOp):                                   # X or {}
        return any(_is_clock_expr(v, aliases) for v in e.values)
    if isinstance(e, ast.IfExp):
        return _is_clock_expr(e.body, aliases) or _is_clock_expr(e.orelse, aliases)
    if isinstance(e, ast.Name):
        return e.id in aliases
    if isinstance(e, ast.Attribute):
        return e.attr == "clock"
    if isinstance(e, ast.Subscript):
        return getattr(e.slice, "value", None) == "clock"
    if isinstance(e, ast.Call) and isinstance(e.func, ast.Attribute) and e.func.attr == "get" and e.args:
        return getattr(e.args[0], "value", None) == "clock"
    return False


def _lit(n):
    return n.value if isinstance(n, ast.Constant) and isinstance(n.value, str) else None


def _reads_in(fn):
    aliases = {a.arg for a in fn.args.args + fn.args.kwonlyargs if a.arg == "clock"}
    keys = set()
    for n in ast.walk(fn):                                           # aliases first (ast.walk is breadth first: order is not source order)
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name) and _is_clock_expr(n.value, aliases):
            aliases.add(n.targets[0].id)
    for n in ast.walk(fn):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "get" and n.args and _lit(n.args[0]):
            if _is_clock_expr(n.func.value, aliases):
                keys.add(_lit(n.args[0]))
        elif isinstance(n, ast.Subscript) and isinstance(n.ctx, ast.Load) and _lit(n.slice) and _is_clock_expr(n.value, aliases):
            keys.add(_lit(n.slice))
        elif isinstance(n, ast.Compare) and len(n.ops) == 1 and isinstance(n.ops[0], ast.In) and _lit(n.left) \
                and _is_clock_expr(n.comparators[0], aliases):
            keys.add(_lit(n.left))
    return keys


def _clock_reads(fname):
    tree = ast.parse((HERE / fname).read_text())
    out = set()
    for fn in ast.walk(tree):
        if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
            out |= _reads_in(fn)
    return out


def test_scan_sees_aliased_reads():
    fn = ast.parse("def f(t):\n ck = t.get('clock') or {}\n a = ck.get('k1')\n b = ck['k2']\n c = 'k3' in ck\n"
                   " d = t['clock'].get('k4')\n e = ck\n g = e.get('k5')\n").body[0]
    assert _reads_in(fn) == {"k1", "k2", "k3", "k4", "k5"}
    fn = ast.parse("def f(P):\n return P.clock.get('k7')\n").body[0]
    assert _reads_in(fn) == {"k7"}
    fn = ast.parse("def f(clock=None):\n return (clock or {}).get('k6')\n").body[0]
    assert _reads_in(fn) == {"k6"}


def test_every_clock_key_read_by_gen_phys_and_landing_contract_is_known():
    reads = _clock_reads("gen_phys.py") | _clock_reads("landing_contract.py")
    assert {"tap_reserve_snap", "edge_clocks", "core_tap_direct"} <= reads      # the scan finds the reads it is meant to find
    known = set(TYPE_CLOCK) | set(DIE_CLOCK)
    assert sorted(k for k in reads if k not in known) == []


def test_core_tap_direct_is_a_die_clock_key():
    assert DIE_CLOCK["core_tap_direct"] == {"type": "boolean"}
