#!/usr/bin/env python3
"""reclass_next_iteration: re-classify a stopped kit with the CURRENT failfast_rules.py (rt/current), because a kit bound to an old rt
snapshot (KIT_RT_BIND kept) keeps an old kit copy of the classifier (clock-only 'Total 0/0/0' bug: cong.total 0 -> NOT-CONGESTED / fix none).
Read-only on the kit: writes K/NEXT_ITERATION.reclass.json next to NEXT_ITERATION.json; never edits NEXT_ITERATION.json or the kit copy.
    python3 -I reclass_next_iteration.py KIT [--rules PATH/failfast_rules.py] [--macros FILE] [--out FILE|-]

It never classifies on partial input (RECLASS-LOG-PATH 12-16: a stop log renamed 5_1_grt.tmp.log -> 5_1_grt.log after the run was not found,
the layer table was dropped without a word and the tool printed OPEN-HOTSPOT for an H-STARVED kit; a kit without review/macros.tsv was
classified as if it had no macros).  When an input is missing it exits 2 with the reason and every path it tried, and the file it writes
says UNLOCATED with that reason, so an older NEXT_ITERATION.reclass.json cannot be read as current (exit 3 and UNLOCATED on any other
failure: a classifier error, an unreadable rules file or record, a record that cannot be written).
  - final-overflow stop: the GRT log is the recorded name (run/logs/**/<log>), then run/logs/**/5_1_grt.log, then run/reports/**/5_1_grt*.log:
    the first file that holds a final layer table whose Total is the recorded overflow.  Its report is the newest non-empty congestion
    report in the run dir of that log (run/logs/<p>/<d>/<v> -> run/reports/<p>/<d>/<v>) written no later than the log.
  - iteration stop: its congestion-<N>.rpt must exist under run/reports/**, in one run dir only.
  - macros: review/macros.tsv, or --macros FILE (same columns; post_place_review.tcl writes it from the kit's ODB).  Without either the
    kit must show no macro at all (no macros/*.lef, no non-standard-cell LEF or bare $(VAR) in config.mk ADDITIONAL_LEFS); otherwise
    the macros are unknown and it refuses -- unless the kit holds a current run/results/.../ot_cong_macros.tsv (written from its placed
    ODB by grt183_make.sh before the GRT: failfast_rules.cong-macros), which is used.  Every macro master needs its LEF (macros/*.lef or a readable ADDITIONAL_LEFS file)."""
import importlib.util, json, sys
from pathlib import Path
DEFAULT = Path(__file__).resolve().parents[2] / "physical/common_flow/failfast_rules.py"
SCHEMA = "opentallas.next_iteration_reclass.v1"
REPORT_AFTER_LOG_S = 120     # the report of the stop's pass is written before its log ends


class ReclassError(Exception):
    """the reclass failed (an UNLOCATED record was written)"""


class ReclassInputError(ReclassError):
    """an input the class depends on is missing or does not match the record"""


def _mtime(p):
    try:
        return p.stat().st_mtime
    except OSError:
        return -1.0


def _found(kit, pattern):
    """existing files under the kit for a glob pattern, newest first"""
    return sorted((p for p in kit.glob(pattern) if p.is_file()), key=_mtime, reverse=True)


def find_grt_log(kit, recorded, overflow, R):
    """-> the stop's GRT log: the recorded name, then run/logs/**/5_1_grt.log, then run/reports/**/5_1_grt*.log (newest first within a
    pattern); the first file whose last final layer table has the recorded overflow as its Total.  Raises with every pattern and file tried."""
    pats = (["run/logs/**/" + Path(recorded).name] if recorded else []) + ["run/logs/**/5_1_grt.log", "run/reports/**/5_1_grt*.log"]
    seen, why = set(), []
    for pat in pats:
        for p in _found(kit, pat):
            if p in seen:
                continue
            seen.add(p)
            try:
                total, layers = final_table(R, p)
            except OSError as e:
                why.append("%s: unreadable (%s)" % (p, e.strerror or e))
                continue
            if total is None or not layers:
                why.append("%s: no final per-layer table" % p)
            elif overflow is not None and total != overflow:
                why.append("%s: final Total %d is not the recorded overflow %d (another run)" % (p, total, overflow))
            else:
                return p
    if not why:
        raise ReclassInputError("GRT log not found: tried %s under %s (recorded log %r)" % (", ".join(pats), kit, recorded))
    raise ReclassInputError("no GRT log with the stop's layer table (recorded log %r): %s" % (recorded, "; ".join(why)))


def final_table(R, path):
    """-> (total, {layer: overflow}) of the last final layer table in a GRT log, or (None, {})"""
    total, layers, cur = None, {}, {}
    with open(path, errors="replace") as f:
        for ln in f:
            m = R.FINAL_RE.match(ln.rstrip("\n"))
            if m and m[1] == "Total":
                total, layers, cur = int(m[4]), cur, {}
            elif m:
                cur[m[1]] = int(m[4])
    return total, layers


def report_dir(kit, log):
    """the run's report dir for a GRT log: run/logs/<platform>/<design>/<variant> -> run/reports/<same>; a log under run/reports is in it"""
    rel = log.relative_to(kit).parts
    return kit.joinpath("run", "reports", *rel[2:-1])


_FF = None


def _ff(R=None):
    """the rules module holding the kit-side macro evidence (failfast_rules.kit_macro_evidence): the --rules module when it has it, else the
    repository's own copy (an older --rules file predates it)"""
    global _FF
    if R is not None and hasattr(R, "kit_macro_evidence"):
        return R
    if _FF is None:
        _FF = load_rules(DEFAULT)
    return _FF


def config_lefs(kit, R=None):
    """ADDITIONAL_LEFS tokens of config.mk that may be macro LEFs (failfast_rules.config_macro_lefs)"""
    cfg = kit / "config.mk"
    return _ff(R).config_macro_lefs(cfg.read_text(errors="replace")) if cfg.is_file() else []


def macros_expected(kit, R=None):
    """why the kit has hard macros: macros/*.lef, or possible macro LEFs in config.mk ADDITIONAL_LEFS; empty = none in sight"""
    return _ff(R).kit_macro_evidence(str(kit))


def kit_path(kit, t):
    """a config.mk path as seen from the kit (/work/... is the kit inside the container); None for a make expression"""
    if "$" in t:
        return None
    return kit / t[len("/work/"):] if t.startswith("/work/") else Path(t)


def blocked_layers(kit, R, masters, blocked):
    """fill `blocked` ({master: [layers]}) from the ADDITIONAL_LEFS files the kit can read; -> masters still without LEF data"""
    for t in config_lefs(kit, R):
        p = kit_path(kit, t)
        if p is not None and p.is_file():
            for k, v in R.lef_blocked_layers(p.read_text(errors="replace")).items():
                blocked.setdefault(k, v)
    return sorted(m for m in masters if m not in blocked)


def resolve(kit, ni, R, macros=None):
    """NEXT_ITERATION record -> decision for cong_features and the inputs used; raises ReclassInputError on a missing input"""
    dec = {k: ni[k] for k in ("overflow", "iteration") if ni.get(k) is not None}
    used = {}
    if ni.get("iteration") is not None:
        # The stop's own report (ovf_work: congestion-<iteration>.rpt), whether the record names it or the GRT log the iteration came from.
        # Without it an iteration stop has nothing to classify on (no layer table either): the kit's classifier says UNLOCATED too.
        name = "congestion-%d.rpt" % ni["iteration"]
        hits = _found(kit, "run/reports/**/" + name)
        if not hits:
            raise ReclassInputError("congestion report of the iteration stop not found: tried run/reports/**/%s under %s (an iteration "
                                    "stop has no layer table to class on without it)" % (name, kit))
        if len({p.parent for p in hits}) > 1:
            raise ReclassInputError("congestion report of the iteration stop is ambiguous: %s" % ", ".join(map(str, hits)))
        dec["log"] = ni.get("log")      # an iteration stop reads no layer table (cong_features)
    else:
        log = find_grt_log(kit, ni.get("log"), ni.get("overflow"), R)
        dec["log"] = used["log"] = str(log.resolve())   # absolute: cong_features joins it onto the kit's log dir
        # The report of the stop's own pass, in the same run dir as the log (ovf_work: the newest one, _grt_reports).  A later pass (e.g.
        # clock-only) can leave a newer report: prefer one written no later than the log, and never an empty one.
        rd = report_dir(kit, log)
        cands = sorted(_found(rd, "congestion.rpt") + _found(rd, "congestion-[0-9]*.rpt"), key=_mtime, reverse=True)
        full = [p for p in cands if "violation type:" in p.read_text(errors="replace")]
        if not full:
            raise ReclassInputError("congestion report not found: tried congestion.rpt, congestion-[0-9]*.rpt in %s (the run dir of %s)%s"
                                    % (rd, log, "; all empty: " + ", ".join(map(str, cands)) if cands else ""))
        hits = [p for p in full if _mtime(p) <= _mtime(log) + REPORT_AFTER_LOG_S]
        if not hits:
            hits = full
            used["report_note"] = "every report is newer than the log (copied kit?): took the newest non-empty one"
    dec["report"] = used["report"] = str(hits[0])
    mp = Path(macros) if macros else kit / "review" / "macros.tsv"
    if mp.is_file():
        used["macros"] = str(mp)
    elif macros:
        raise ReclassInputError("--macros %s does not exist" % macros)
    else:
        why = macros_expected(kit, R)
        # the macros the kit's grt183_make.sh read from its placed ODB before the GRT (failfast_rules.MACRO_CACHE), when they are current
        got, src = (R.macros_cache_read(R.results_dir(str(kit), dec.get("log"))) if why and hasattr(R, "macros_cache_read")
                    else (None, None))
        if got is not None:
            used["macros"] = src
        elif why:
            raise ReclassInputError("macros unknown: %s has no review/macros.tsv but the kit has macros (%s); dump them from the kit ODB with "
                                    "tools/autopilot/post_place_review.tcl (PPR_OUT=<dir>) and pass --macros <dir>/macros.tsv" % (kit, "; ".join(why)))
        else:
            used["macros"] = "none: no review/macros.tsv, no macros/*.lef, no macro LEF in ADDITIONAL_LEFS"
    return dec, used


def load_rules(rules):
    s = importlib.util.spec_from_file_location("ffr_cur", str(rules)); R = importlib.util.module_from_spec(s); s.loader.exec_module(R)
    return R


def reclass(kit, rules=DEFAULT, out_path=None, macros=None):
    """-> reclass record.  Raises ReclassInputError (after writing an UNLOCATED record) when an input is missing."""
    kit = Path(kit)
    out = {"schema": SCHEMA, "type": None, "was": {}, "rules": str(rules)}
    ni = {}
    try:
        R = load_rules(rules)
        ni = json.loads((kit / "NEXT_ITERATION.json").read_text())
        out["type"] = ni.get("type")
        out["was"] = {"cong_class": ni.get("cong_class"), "fix": ni.get("fix"), "cong_total": (ni.get("cong") or {}).get("total")}
        dec, used = resolve(kit, ni, R, macros)
        kw = {"macros_path": used["macros"]} if macros else {}
        f = R.cong_features(str(kit), dec, **kw)
        if f.get("macros") and f.get("macros_source"):
            used["macros"] = f["macros_source"]      # e.g. a header-only macros.tsv replaced by the kit's current macro cache
        if dec.get("iteration") is None and not f.get("layers"):
            raise ReclassInputError("the classifier read no layer table from %s (rules %s)" % (dec["log"], rules))
        if f.get("macros_unknown"):      # rules that know the macro cache say themselves when the macros are needed and unknown
            raise ReclassInputError(f["macros_unknown"])
        if not hasattr(R, "macros_cache_read") and not f.get("macros") and macros_expected(kit, R):
            raise ReclassInputError("macros unknown: %s holds no macro rows but the kit has macros (%s)" % (used["macros"], "; ".join(macros_expected(kit, R))))
        if f.get("macros"):
            f["blocked"] = dict(f.get("blocked") or {})
            missing = blocked_layers(kit, R, {m[4] for m in f["macros"]}, f["blocked"])
            if missing:
                raise ReclassInputError("no LEF for macro masters %s (not in macros/*.lef or a readable ADDITIONAL_LEFS file): their "
                                        "blocked layers are unknown" % ", ".join(missing[:5]))
        new = R.cong_classify(f)
    except Exception as e:      # noqa: BLE001  any failure leaves an UNLOCATED record, never the previous run's class
        msg = str(e) if isinstance(e, ReclassInputError) else "reclass error: %r" % (e,)
        out["now"] = {"cong_class": "UNLOCATED", "fix": "none", "cong_total": ni.get("overflow"), "evidence": "reclass refused: %s" % msg}
        out["error"] = msg
        try:
            _write(kit, out, out_path)
        except OSError as w:
            msg += "; and the UNLOCATED record could not be written: %s" % w
        if isinstance(e, ReclassInputError):
            raise ReclassInputError(msg) from e
        raise ReclassError(msg) from e
    out["inputs"] = used
    out["now"] = {"cong_class": new.get("class"), "fix": new.get("fix"), "cong_total": new.get("total"), "evidence": new.get("evidence"),
                  "shares": new.get("shares") or {}, "over": new.get("over"), "blocked": new.get("blocked")}
    try:
        _write(kit, out, out_path)
    except OSError as e:
        raise ReclassError("the reclass record could not be written: %s" % e) from e
    return out


def _write(kit, out, out_path):
    if out_path != "-":      # "-" = print only (no file written into the kit)
        Path(out_path or kit / "NEXT_ITERATION.reclass.json").write_text(json.dumps(out, indent=1) + "\n")


def main(argv):
    a = list(argv)
    opts = {}
    for k in ("--rules", "--out", "--macros"):
        for i, x in enumerate(a):
            if x.startswith(k + "="):
                opts[k] = x.split("=", 1)[1]
                del a[i]
                break
            if x == k:
                if i + 1 >= len(a) or (a[i + 1].startswith("--") and a[i + 1] != "-"):
                    print("reclass_next_iteration: %s needs a value\n%s" % (k, __doc__), file=sys.stderr)
                    return 64
                opts[k] = a[i + 1]
                del a[i:i + 2]
                break
    if len(a) != 1 or a[0].startswith("--"):
        print(__doc__, file=sys.stderr)
        return 64
    try:
        out = reclass(a[0], opts.get("--rules", DEFAULT), opts.get("--out"), opts.get("--macros"))
    except ReclassInputError as e:
        print("reclass_next_iteration: %s: %s" % (a[0], e), file=sys.stderr)
        return 2
    except ReclassError as e:
        print("reclass_next_iteration: %s: %s" % (a[0], e), file=sys.stderr)
        return 3
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
