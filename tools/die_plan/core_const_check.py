"""CORE-CONST-CHECK (issue #129 request, KV-HG-V3 12-16/12-17): a bound instance of a module that guards its parameters against the
values its hardened cores were built at (`if (P != CORE_P || ...) begin : g_param_mismatch ... <undefined module> ...`) must carry
those values.  Before, the bind emitted view_T4's qkd_ectl3_kiss_st_cols #(.QK_ISSUE_AGE(91), .RESPONSE_LAT(80)) against CORE_QK 37 /
CORE_RL 26 and the contradiction surfaced only as a missing-module yosys error late in gen_lint; now it is a bind error that names
the instance, the parameter, the bound value, the constant and the guard file.

The constants are read from the die tree the bind actually binds (BASE/physical), never from the repository head: two trees may
legitimately carry different signed sets (e.g. CORE_HXK 15 in the view tree the unit binds, 19 in main's).  A bind whose tree and
bound value disagree is refused whichever tree is "right"; WHO sets the value is a plan/core decision, not this check's.

Loud refusals instead of silent passes (each is returned as a finding, and bind.py makes every finding a blocking error):
  - BASE/physical does not exist (the check cannot look at any guard): check_bound_text refuses; bind.py calls check_for_bind
    instead, which SKIPS a bare fixture tree (no physical/ at all: nothing there could hold a guard) with a printed warning and a
    receipt note, and checks every real die tree (one with physical/) in full;
  - one module name defined in several files whose guards disagree;
  - a bound parameter of a guarded module that is not an integer literal (cannot be compared);
  - a parameter list that cannot be parsed to its closing parenthesis.
Multi-line `#( ... )` parameter lists are read.

  python3 tools/die_plan/core_const_check.py BASE BOUND.sv [BOUND.sv ...]     (every finding, exit 1 if any)
Stdlib only."""
import re
import sys
from pathlib import Path

_GUARD = re.compile(r"if\s*\((?P<cond>[^;]*?)\)\s*begin\s*:\s*g_param_mismatch\b", re.S)
_TERM = re.compile(r"\b(?P<p>[A-Za-z_]\w*)\s*!=\s*(?P<c>CORE_\w+|\d+)\b")
_LOCAL = re.compile(r"\blocalparam\s+(?:integer\s+)?(?P<n>CORE_\w+)\s*=\s*(?P<v>\d+)\s*;")
_HEAD = re.compile(r"(?<![\w$.\\])(?P<mod>[A-Za-z_]\w*)\s*#\s*\(")
_TAIL = re.compile(r"\s*(?P<inst>\\\S+|[A-Za-z_]\w*)\s*(?:\[[^\]]*\]\s*)?\(")
_PARAM = re.compile(r"\.(\w+)\s*\(\s*([^()]*?)\s*\)", re.S)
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


def _index(base):
    """-> (guards by module name {mod: [(file, {param: value})]}, error|None); cached per base"""
    key = str(base)
    if key not in _cache:
        phys = Path(base, "physical")
        if not phys.is_dir():
            _cache[key] = ({}, f"core-constant check could not run: {phys} does not exist (no module source to read the guards from)")
        else:
            idx = {}
            for p in phys.rglob("*.sv"):
                g = guards(p.read_text(errors="replace"))
                if g:
                    idx.setdefault(p.stem, []).append((str(p), g))
            _cache[key] = (idx, None)
    return _cache[key]


def _instances(text):
    """-> [(module, instance, params text, error|None)] for every `mod #( ... ) inst (` (multi-line, nested parentheses)"""
    out = []
    for h in _HEAD.finditer(text):
        i, depth = h.end(), 1
        while i < len(text) and depth:
            depth += {"(": 1, ")": -1}.get(text[i], 0)
            i += 1
        if depth:
            out.append((h["mod"], "?", "", "parameter list of %s does not close" % h["mod"]))
            continue
        t = _TAIL.match(text, i)
        if t:
            out.append((h["mod"], t["inst"], text[h.end():i - 1], None))
    return out


def check_for_bind(base, text, where=""):
    """bind.py entry: -> (findings, skipped_note|None).  A tree without physical/ (a bare fixture src/) has no module source that
    could hold a guard: skipped with a note the caller prints and records; a tree WITH physical/ is checked in full."""
    if not Path(base, "physical").is_dir():
        return [], f"core-constant check skipped: {Path(base, 'physical')} does not exist (bare tree)"
    return check_bound_text(base, text, where), None


def check_bound_text(base, text, where=""):
    """-> [str]: one finding per problem; [] only when every guarded instance carries its guard's values"""
    idx, err = _index(base)
    if err:
        return [where + err]
    out = []
    for mod, inst, params, perr in _instances(text):
        if mod not in idx:
            continue
        if perr:
            out.append(f"{where}{perr}: the core-constant check cannot read it")
            continue
        files = idx[mod]
        want = {}
        for f, g in files:
            for p, v in g.items():
                if want.setdefault(p, (v, f))[0] != v:
                    out.append(f"{where}module {mod} is defined in several files whose guards disagree on {p}: "
                               f"{want[p][0]} ({want[p][1]}) vs {v} ({f})")
        got = {k: v for k, v in _PARAM.findall(params)}
        for p, (v, f) in want.items():
            if p not in got:
                continue
            try:
                have = int(got[p].replace("_", ""), 0)
            except ValueError:
                out.append(f"{where}instance {inst} of {mod}: parameter {p} is bound to `{got[p]}` (not an integer literal): "
                           f"cannot compare it with the guard value {v}")
                continue
            if have != v:
                out.append(f"{where}instance {inst} of {mod}: parameter {p} bound {have} but the module's g_param_mismatch "
                           f"guard (the hardened cores' built value) is {v} ({f})")
    return out


if __name__ == "__main__":
    base, files = sys.argv[1], sys.argv[2:]
    bad = []
    for f in files:
        bad += check_bound_text(base, Path(f).read_text(), f"{Path(f).name}: ")
    print("\n".join(bad) or "CORE_CONST_CHECK PASS")
    sys.exit(1 if bad else 0)
