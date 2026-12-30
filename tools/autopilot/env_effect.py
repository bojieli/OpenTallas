#!/usr/bin/env python3
"""LAUNCH-GUARD 11-23 (COORD, class of FAM-S81-MISC kit 1 and the 11-21 private-kit env miss): every OT_* knob a launcher requests in the
gen env must reach the kit's effective config.mk with that value, or the kit builds something other than what was asked.

Scope: a requested key K = v is checked when the CURRENT tools (this tree) write K into a kit config.mk (`export K = ...` in a generator);
OT_GEN_<X> = v is checked as OT_<X> (the gen-time switch of a config knob, e.g. OT_GEN_TAP_GRT_PRE -> OT_TAP_GRT_PRE).  Gen-time-only knobs
(OT_PG_DIE_PHASE, OT_FLOW_TAG, ...) never appear in config.mk and are not checked.  A pinned / older tools tree that ignores a knob the
current tools know is exactly the miss this catches.  Plan fields: PLAN_FIELD_KEYS maps a plan / type field to its config key.

KNOB-REACH (SHARED-GATES 11-29, P-KNOB-NOT-EXPORTED; TOOL-STAGEBAL OT_IST_RANK_BAND=1 sat in the env record while the exporter scanned one Tcl template, so
four A/B arms placed bit-identical DBs): a requested OT_* key that no generator exports at all (so mismatches() cannot see it) must still reach the flow.  It
is REACHED when it is in config.mk (or its OT_GEN_<X> target is), or a python tool reads it from os.environ (reference file:line, found by scan), or
tools/autopilot/knob_consumers.py declares it with a reference (gen-time-only launcher switches).  Otherwise unreached() lists it and the kit-gen check
(kit_wave.env_effect_refusal, every kit and the DEFAULT-FLIP smoke kit) is a hard FAIL: a silent knob is a sign-off-relevant bug.

  env_effect.py check --spec SPEC.json --config config.mk       -> mismatches + unreached knobs, rc 3 when any
  kit_wave.py env-check SPEC.json                                -> the part of this check (and of ENV-PROVENANCE) that the spec alone decides, before generation
  env_effect.py scan [--json]                                     -> also lists, per running kit, every requested knob absent from its config.mk that nothing consumes
  env_effect.py scan [--json]                                     -> static check of the running wave + private kits (reads kits over ssh)
"""
import argparse, glob, json, os, re, shlex, subprocess, sys, time
from pathlib import Path

ROOT = Path(os.environ.get("OT_EE_ROOT") or Path(__file__).resolve().parents[2])      # OT_EE_ROOT: census against another tree (tests / hub)
EXPORT_RE = re.compile(r"export (OT_[A-Z0-9_]+)\s*[:?]?=")
# GEN-SLEW-ENV (S81-SVC-HPWL-CLASS 12-16): gen-time switches of an ORFS (non OT_) config key.  OT_GEN_SLEW_MARGIN=0 is the measured value, so
# without this map the generic OT_GEN_<X> -> OT_<X> rule found no target and unreached() skipped the falsy 0: an older tools tree that ignores the
# knob wrote SLEW_MARGIN = 50 and the arm built its control's kit silently.  The config key is compared numerically, 0 included.
GEN_TARGETS = {"OT_GEN_SLEW_MARGIN": "SLEW_MARGIN"}
ASSIGN_RE = re.compile(r"^\s*(?:export\s+)?(OT_[A-Z0-9_]+|%s)\s*([:?+]?=)\s*(.*?)\s*$" % "|".join(sorted(set(GEN_TARGETS.values()))))
TRUE, FALSE = {"1", "true", "on", "yes"}, {"", "0", "false", "off", "no"}
PLAN_FIELD_KEYS = {"clock.tap_grt_pre": "OT_TAP_GRT_PRE"}
_KNOWN = {}


def known_keys(root=ROOT):
    """-> {OT_key} the generators of `root` write into a kit config.mk"""
    root = str(root)
    if root not in _KNOWN:
        out = set()
        for f in glob.glob(f"{root}/tools/die_plan/*.py") + glob.glob(f"{root}/tools/autopilot/*.py"):
            if os.path.basename(f).startswith("test_"):
                continue
            try:
                out.update(EXPORT_RE.findall(open(f, errors="replace").read()))
            except OSError:
                pass
        _KNOWN[root] = out
    return _KNOWN[root]


PY_READ_RE = re.compile(r"""(?:environ|env|gen_env|genv|e|\))(?:\.get\(|\[)\s*["'](OT_[A-Z0-9_]+)["']|getenv\(\s*["'](OT_[A-Z0-9_]+)["']|\$\{(OT_[A-Z0-9_]+)[:}-]""")
_PYREAD = {}


def python_consumers(root=ROOT):
    """-> {OT_key: 'tools/path.py:line'} of every OT_* key a python tool of `root` reads from os.environ / the gen env dict (env.get / env[...]) or a
    shell snippet it embeds (${OT_X:-...}) -- the first reading site.  Tcl `$::env(OT_X)` reads are NOT counted: those need a config.mk export."""
    root = str(root)
    if root not in _PYREAD:
        out = {}
        for f in sorted(glob.glob(f"{root}/tools/**/*.py", recursive=True)):
            if os.path.basename(f).startswith("test_") or "/__pycache__/" in f:
                continue
            try:
                for i, ln in enumerate(open(f, errors="replace"), 1):
                    for g in PY_READ_RE.findall(ln):
                        for k in g:
                            if k:
                                out.setdefault(k, f"{os.path.relpath(f, root)}:{i}")
            except OSError:
                pass
        _PYREAD[root] = out
    return _PYREAD[root]


class _Declared(dict):
    """KNOB_CONSUMERS plus its KNOB_CONSUMER_PATTERNS (full-match regexes of label families)"""

    def __init__(self, names, patterns):
        super().__init__(names)
        self.patterns = [re.compile(p) for p in patterns]

    def __contains__(self, k):
        return super().__contains__(k) or any(p.fullmatch(str(k)) for p in self.patterns)


def declared_consumers(root=ROOT):
    """-> {OT_key: reference} of tools/autopilot/knob_consumers.py KNOB_CONSUMERS (read as data, never imported from a pinned tree)"""
    try:
        ns = {}
        exec(compile(open(f"{root}/tools/autopilot/knob_consumers.py", errors="replace").read(), "knob_consumers.py", "exec"), ns)
        return _Declared({k: str(v) for k, v in (ns.get("KNOB_CONSUMERS") or {}).items() if str(v).strip()},
                         [p for p, v in (ns.get("KNOB_CONSUMER_PATTERNS") or {}).items() if str(v).strip()])
    except (OSError, SyntaxError, ValueError):
        return {}


STAGE_KEY = "OT_STAGE"        # read by tools/die_plan/stage_profile.py from env OT_STAGE or the kit file <kit>/stage, never from config.mk
PLAN_DRIVEN = {"OT_TAP_CONVERGE": "clock.tap_grid", "OT_TAP_CAP_CASCADE": "clock.tap_grid", "OT_TAP_SPAN_UM": "clock.tap_grid"}   # gen_phys.tap_grid_exports()


def stage_mismatches(gen_env, stage_text):
    """-> [(OT_STAGE, wanted, 'kit stage file', value)] when OT_STAGE is requested and the kit's `stage` file (None = no such file) differs"""
    want = str((gen_env or {}).get(STAGE_KEY, "")).strip()
    if not want:
        return []
    got = None if stage_text is None else str(stage_text).strip()
    return [] if got == want else [(STAGE_KEY, want, "kit stage file", got)]


def unreached(gen_env, cfg_text, root=ROOT, known=None, declared=None, pyread=None):
    """-> [(requested key, value, why)] of OT_* keys that never reach the flow: not in config.mk (nor the OT_GEN_<X> target), no generator exports them
    (those are mismatches()' business), no python tool reads them, and no KNOB_CONSUMERS declaration.  Falsy values (0 / blank / off) are not checked."""
    known = known_keys(root) if known is None else known
    declared = declared_consumers(root) if declared is None else declared
    pyread = python_consumers(root) if pyread is None else pyread
    cfg = parse_mk(cfg_text)
    out = []
    for k, v in sorted((gen_env or {}).items()):
        k = str(k)
        if not k.startswith("OT_") or str(v).strip().lower() in FALSE:
            continue
        t = "OT_" + k[len("OT_GEN_"):] if k.startswith("OT_GEN_") else k
        if t in cfg or k in cfg or target(k, known) or k in pyread or t in pyread or k in declared or t in declared:
            continue
        out.append((k, str(v), "in no config.mk, exported by no generator, read by no python tool, declared in no knob_consumers.py"))
    return out


def describe_unreached(un):
    return "; ".join(f"{k}={v!r} KNOB-NOT-REACHED ({why})" for k, v, why in un)


def parse_mk(text):
    """-> {OT_key: value} of a config.mk (the last assignment wins; ?= keeps an earlier value; comments skipped)"""
    cfg = {}
    for line in str(text or "").splitlines():
        if line.lstrip().startswith("#"):
            continue
        m = ASSIGN_RE.match(line)
        if not m:
            continue
        k, op, v = m.groups()
        if op == "?=" and k in cfg:
            continue
        cfg[k] = (cfg.get(k, "") + " " + v).strip() if op == "+=" else v
    return cfg


LIST_KEYS = {"OT_KEEP_WIRES", "OT_FSM_NONE_WIRES"}          # the generator merges the env names into its own derived list


def same(want, got, key=""):
    if key in LIST_KEYS:
        return set(str(want).replace(",", " ").split()) <= set(str(got or "").replace(",", " ").split())
    w, g = str(want).strip(), (None if got is None else str(got).strip())
    if key in GEN_TARGETS.values():                         # a numeric ORFS key: 0 is a value, not "off"; blank = not requested
        if not w:
            return True
        try:
            return g is not None and float(w) == float(g)
        except ValueError:
            return w == g
    if w.lower() in FALSE:
        return g is None or g.lower() in FALSE
    if g is None:
        return False
    if w.lower() in TRUE and g.lower() in TRUE:
        return True
    try:
        return float(w) == float(g)
    except ValueError:
        return w == g


def target(key, known):
    """-> the config.mk key a requested env key must set, '' when it is gen-time only"""
    if key in GEN_TARGETS:
        return GEN_TARGETS[key]
    if key.startswith("OT_GEN_"):
        t = "OT_" + key[len("OT_GEN_"):]
        return t if t in known else ""
    return key if key in known else ""


def mismatches(gen_env, cfg_text, known=None, plan_fields=None):
    """-> [(requested key, wanted value, config key, value in config.mk or None)] for every requested knob that did not land"""
    known = known_keys() if known is None else known
    cfg = parse_mk(cfg_text)
    out = []
    for k, v in sorted((gen_env or {}).items()):
        t = target(str(k), known)
        if str(k) == STAGE_KEY:                    # the kit stage file, see stage_mismatches()
            continue
        if t and not same(v, cfg.get(t), t):
            out.append((str(k), str(v), t, cfg.get(t)))
    for f, v in sorted((plan_fields or {}).items()):
        t = PLAN_FIELD_KEYS.get(f)
        if t and not same("1" if v is True else "0" if v is False else v, cfg.get(t)):
            out.append((f, str(v), t, cfg.get(t)))
    return out


def describe(mm):
    def one(k, v, t, g):
        if t == "kit stage file":
            return f"{k}={v!r} requested but the kit stage file holds " + ("<absent>" if g is None else repr(g))
        hint = f" (needs {PLAN_DRIVEN[t]} in the plan row: written only by gen_phys.tap_grid_exports)" if t in PLAN_DRIVEN and g is None else ""
        return f"{k}={v!r} requested but config.mk {t}=" + ("<absent>" if g is None else repr(g)) + hint
    return "; ".join(one(*m) for m in mm)


def _ssh_cat(host, path, timeout=60):
    try:
        p = subprocess.run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=10", host, f"cat {shlex.quote(path)}"],
                           capture_output=True, text=True, timeout=timeout)
        return p.stdout if p.returncode == 0 else None
    except (OSError, subprocess.SubprocessError):
        return None


# ENV-HOOK-PASS 12-30 (S81-SERDES OT_CHN_PAD_TARGET / _HOLD_FLOOR): a knob a .tcl hook reads with ::env, which no generator exports and the runner
# does not pass into the container, is silently lost.  config.mk exports reach the hooks, so the requested value is appended there.
HOOK_PASS_MARK = "KW_ENV_PASS"
HOOK_HAVE_MARK = "KW_ENV_HAVE"
_SAFE_WORD = r"[A-Za-z0-9_.,:+/@=^|()\[\]*?-]+"
SAFE_VALUE = re.compile(rf"{_SAFE_WORD}(?: {_SAFE_WORD})*")      # no $ # \ quote or newline: make would not keep them as written


def hook_pass_candidates(gen_env, known=None):
    """-> [(key, value)] of requested OT_* knobs that no generator of the current tools exports (OT_STAGE and the OT_GEN_* gen switches excluded).
    "off" and "0" are values: a hook with a default on reads them."""
    known = known_keys() if known is None else known
    out = []
    for k, v in sorted((gen_env or {}).items()):
        k, s = str(k), str(v).strip()
        if re.fullmatch(r"OT_[A-Z0-9_]+", k) and k != STAGE_KEY and not k.startswith("OT_GEN_") and not target(k, known) and SAFE_VALUE.fullmatch(s):
            out.append((k, s))
    return out


def hook_pass_script(pairs, kit):
    """shell for the kit's host: append `export K = V` to kit/config.mk for every pair a kit hook (*.tcl) reads and neither config.mk nor run_kit.sh
    (-e K / K=) already carries.  Safe to run twice.  Prints `KW_ENV_PASS K` per line added, `KW_ENV_HAVE <line>` per assignment config.mk already
    holds (hook_conflicts() compares it); rc 3 when a line cannot be written."""
    body = [f"cd {shlex.quote(kit)} 2>/dev/null || exit 0", "[ -f config.mk ] || exit 0"]
    for k, v in pairs:
        reads = rf"env\({k}\)|env[[:space:]]+{k}([^A-Z0-9_]|$)"
        in_cfg = rf"^[[:space:]]*(override[[:space:]]+)?(export[[:space:]]+)?{k}[[:space:]]*[:?+]?="
        in_run = rf"""-e[[:space:]]+["']?{k}([^A-Z0-9_]|$)|(^|[^A-Z0-9_]){k}="""
        body.append(f"if ! grep -qsE -e {shlex.quote(reads)} ./*.tcl; then :\n"
                    f"elif grep -qsE -e {shlex.quote(in_cfg)} config.mk; then grep -E -e {shlex.quote(in_cfg)} config.mk | sed 's/^/{HOOK_HAVE_MARK} /'\n"
                    f"elif ! grep -qsE -e {shlex.quote(in_run)} ../run_kit.sh ./run_kit.sh; then\n"
                    f'  [ -z "$(tail -c1 config.mk)" ] || echo >> config.mk\n'
                    f"  printf '%s\\n' {shlex.quote(f'export {k} = {v}')} >> config.mk || exit 3\n"
                    f"  echo {HOOK_PASS_MARK} {k}\nfi")
    return "\n".join(body + ["exit 0"])


def hook_conflicts(pairs, script_out):
    """-> [(key, requested, value in config.mk)] of hook knobs config.mk already sets to something else (the run would use config.mk's value)"""
    lines = re.findall(rf"(?m)^{HOOK_HAVE_MARK} (.*)$", str(script_out or ""))
    have = parse_mk("\n".join(re.sub(r"\s+#.*$", "", re.sub(r"^\s*override\s+", "", ln)) for ln in lines))
    return [(k, v, have[k]) for k, v in pairs if k in have and not same(v, have[k], k)]


def running_kits(ap_dir, now=None, live_s=6 * 3600):
    """-> [(label, gen_env, host, kit dir)] of the wave attempts in flight and the private specs whose run-item is still live"""
    now = time.time() if now is None else now
    ap = Path(ap_dir)
    out = []
    try:
        st = json.loads((ap / "kit_wave_state.json").read_text())
    except (OSError, ValueError):
        st = {}
    for r in (st.get("items") or {}).values():
        if r.get("status") in ("FAIL", "CANCELLED", "RETRY-INFRA", "PASS", "SIGNED", "DONE") or r.get("q_status") in ("FAIL", "CANCELLED", "PASS", "SIGNED"):
            continue
        kit, d = str(r.get("kit") or ""), r.get("dir")
        if ":" not in kit or not d:
            continue
        try:
            sp = json.loads((Path(d) / "spec.json").read_text())
        except (OSError, ValueError):
            continue
        h, k = kit.split(":", 1)
        out.append((f"wave {r.get('die')}/{r.get('item')}@{r.get('attempt')}", sp.get("gen_env") or {}, h, k))
    for spf in glob.glob(str(ap / "private_specs" / "*" / "*" / "spec.json")):
        d = Path(spf).parent
        log = d / "run_item.log"
        if (d / "result.json").exists() or not log.exists() or now - log.stat().st_mtime > live_s:
            continue
        try:
            sp = json.loads(Path(spf).read_text())
        except (OSError, ValueError):
            continue
        out.append((f"private {d.parent.name}/{d.name}", sp.get("gen_env") or {}, sp.get("gen_host"), f"{sp.get('work')}/gen/{sp.get('item')}"))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("--spec", required=True)
    c.add_argument("--config", required=True)
    s = sub.add_parser("scan")
    s.add_argument("--ap-dir", default="/srv/opentallas-scratch2/claude/hub-coord/autopilot")
    s.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "check":
        env = json.loads(Path(a.spec).read_text()).get("gen_env") or {}
        mm = mismatches(env, Path(a.config).read_text())
        un = unreached(env, Path(a.config).read_text())
        print("; ".join(x for x in (describe(mm), describe_unreached(un)) if x) or "ENV-EFFECT OK")
        return 3 if (mm or un) else 0

    bad, n, unread = [], 0, []
    for label, env, host, kit in running_kits(a.ap_dir):
        txt = _ssh_cat(host, f"{kit}/config.mk")
        if txt is None:
            unread.append(label)
            continue
        n += 1
        mm = mismatches(env, txt)
        un = unreached(env, txt)
        if mm or un:
            bad.append({"kit": label, "host": host, "path": kit, "missing": [list(x) for x in mm], "unreached": [list(x) for x in un]})
    if a.json:
        print(json.dumps({"checked": n, "unread": unread, "mismatch": bad}, indent=1))
    else:
        print(f"ENV-EFFECT scan: {n} running kits checked, {len(bad)} mismatch, {len(unread)} unread")
        for b in bad:
            print(f"  MISMATCH {b['kit']} {b['host']}:{b['path']}: " + "; ".join(x for x in (
                describe([tuple(x) for x in b["missing"]]), describe_unreached([tuple(x) for x in b["unreached"]])) if x))
    return 3 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
