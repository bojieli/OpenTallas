"""CORE-CONST-CHECK (issue #129 request, KV-HG-V3 12-16): a bound instance of a module that guards its parameters against the values
its hardened cores were built at (`if (P != CORE_P || ...) begin : g_param_mismatch ... <undefined module> ...`) must carry those
values.  Before, the bind emitted view_T4's qkd_ectl3_kiss_st_cols #(.QK_ISSUE_AGE(91), .RESPONSE_LAT(80)) against CORE_QK 37 /
CORE_RL 26 and the contradiction surfaced only as a missing-module yosys error late in gen_lint; now it is a bind error that names
the instance, the parameter, the bound value and the constant.

  python3 tools/die_plan/core_const_check.py BASE BOUND.sv [BOUND.sv ...]     (every mismatch, exit 1 if any)
BASE = the die tree (module sources are found under BASE/physical).  Stdlib only."""
import re
import sys
from pathlib import Path

_GUARD = re.compile(r"if\s*\((?P<cond>[^;]*?)\)\s*begin\s*:\s*g_param_mismatch\b", re.S)
_TERM = re.compile(r"\b(?P<p>[A-Za-z_]\w*)\s*!=\s*(?P<c>CORE_\w+|\d+)\b")
_LOCAL = re.compile(r"\blocalparam\s+(?:integer\s+)?(?P<n>CORE_\w+)\s*=\s*(?P<v>\d+)\s*;")
_INST = re.compile(r"^[ \t]+(?P<mod>\w+)[ \t]+#\((?P<params>[^\n]*?)\)[ \t]+(?P<inst>\w+)[ \t]*\(", re.M)
_PARAM = re.compile(r"\.(\w+)\s*\(\s*([^()]*?)\s*\)")
_cache = {}


def guards(text):
    """-> {param: int} the values a module's g_param_mismatch guard compares each parameter against (CORE_* resolved through the
    module's own localparams; a literal stays a literal); {} when the module has no such guard"""
    consts = {m["n"]: int(m["v"]) for m in _LOCAL.finditer(text)}
    out = {}
    for g in _GUARD.finditer(text):
        for t in _TERM.finditer(g["cond"]):
            c = t["c"]
            v = int(c) if c.isdigit() else consts.get(c)
            if v is not None:
                out[t["p"]] = v
    return out


def _sources(base):
    key = str(base)
    if key not in _cache:
        idx = {}
        for p in Path(base, "physical").rglob("*.sv"):
            idx.setdefault(p.stem, []).append(p)
        _cache[key] = idx
    return _cache[key]


def check_bound_text(base, text, where=""):
    """-> [str]: one line per bound instance parameter that differs from its module's guarded value"""
    out = []
    idx = _sources(base)
    seen = {}
    for m in _INST.finditer(text):
        mod = m["mod"]
        if mod not in seen:
            gs = {}
            for f in idx.get(mod, []):
                gs.update(guards(f.read_text(errors="replace")))
            seen[mod] = gs
        want = seen[mod]
        if not want:
            continue
        got = {k: v for k, v in _PARAM.findall(m["params"])}
        for p, v in want.items():
            if p not in got:
                continue
            try:
                have = int(got[p].replace("_", ""), 0)
            except ValueError:
                continue
            if have != v:
                out.append(f"{where}instance {m['inst']} of {mod}: parameter {p} bound {have} but the module's g_param_mismatch "
                           f"guard (the hardened cores' built value) is {v}")
    return out


if __name__ == "__main__":
    base, files = sys.argv[1], sys.argv[2:]
    bad = []
    for f in files:
        bad += check_bound_text(base, Path(f).read_text(), f"{Path(f).name}: ")
    print("\n".join(bad) or "CORE_CONST_CHECK PASS")
    sys.exit(1 if bad else 0)
