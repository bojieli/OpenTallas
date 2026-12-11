"""PUSH-GATE (R46-19): parse a pytest junit xml into a counted summary, so a gate never passes on a hand tally of dots.

summarize(path)            -> dict(passed, failed, errors, skipped, total, time, files, failures[nodeid], errored[nodeid], skips[nodeid]) or None
format_line(s, label)      -> one `PYTEST-SUMMARY: ...` line (passed/failed/skipped/errors, totals, file count)
gate_verdict(s, nfiles)    -> '' when the run is a real pass, else the reason (no xml, nothing ran, any failed/error)
load_known(path)           -> set of known-failing node ids (one per line, '#' comments)
classify(s, known)         -> (new_failures, known_failures, fixed_known) for the full-suite run
"""
import xml.etree.ElementTree as ET


def _nodeid(case):
    """junit classname is the dotted module path (+ Class); rebuild path/to/test_x.py::Class::name"""
    cls = case.get("classname", "")
    name = case.get("name", "")
    if not cls and "." in name and "[" not in name and "::" not in name:       # a collection error: name is the dotted module
        return name.replace(".", "/") + ".py"
    parts = cls.split(".") if cls else []
    mod_end = len(parts)
    for i, p in enumerate(parts):
        if i > 0 and p[:1].isupper() and parts[i - 1].startswith("test_"):
            mod_end = i
            break
    mod = ("/".join(parts[:mod_end]) + ".py") if parts else ""
    rest = "::".join(parts[mod_end:] + [name])
    return f"{mod}::{rest}" if mod else rest


def summarize(path):
    """-> summary dict, or None when the xml is missing or unreadable (pytest died before writing it)"""
    try:
        root = ET.parse(path).getroot()
    except (OSError, ET.ParseError):
        return None
    s = dict(passed=0, failed=0, errors=0, skipped=0, total=0, time=0.0, files=set(), failures=[], errored=[], skips=[])
    for case in root.iter("testcase"):
        nid = _nodeid(case)
        s["total"] += 1
        s["files"].add(nid.split("::")[0])
        if case.find("failure") is not None:
            s["failed"] += 1
            s["failures"].append(nid)
        elif case.find("error") is not None:
            s["errors"] += 1
            s["errored"].append(nid)
        elif case.find("skipped") is not None:
            s["skipped"] += 1
            s["skips"].append(nid)
        else:
            s["passed"] += 1
        try:
            s["time"] += float(case.get("time") or 0)
        except ValueError:
            pass
    s["files"] = sorted(s["files"])
    return s


def format_line(s, label="PYTEST-SUMMARY"):
    return (f"{label}: passed={s['passed']} failed={s['failed']} skipped={s['skipped']} errors={s['errors']} "
            f"total={s['total']} files={len(s['files'])} time={s['time']:.0f}s")


def gate_verdict(s, nfiles):
    """a run passes only when a summary exists, at least one test ran, and nothing failed or errored"""
    if s is None:
        return "no pytest summary (junit xml missing or unreadable): a run without a summary is not a pass"
    if nfiles and s["total"] == 0:
        return f"{nfiles} test file(s) selected but pytest ran 0 tests"
    if s["failed"] or s["errors"]:
        return f"{s['failed']} failed, {s['errors']} errors"
    return ""


def load_known(path):
    known = set()
    try:
        for ln in open(path, errors="replace"):
            ln = ln.split("#", 1)[0].strip()
            if ln:
                known.add(ln.split()[0])
    except OSError:
        pass
    return known


def classify(s, known):
    bad = s["failures"] + s["errored"]
    new = [b for b in bad if b not in known]
    old = [b for b in bad if b in known]
    ran = set(s["files"])
    fixed = sorted(k for k in known if k.split("::")[0] in ran and k not in set(bad))
    return new, old, fixed
